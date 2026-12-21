"""Offline workshop. Python 3.10+. No network, services, dependencies or real user data."""
import sys, json, hashlib, argparse
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent
def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def reload_advice(changed, environment, *, legacy=False):
    """Illustrative read-only tool. The legacy mapping was missing."""
    require(environment in ('local','production'), 'Unknown target')
    routes={} if legacy else {'export_rules':'Export workers cache the rule set. Verify the loaded revision and queued jobs.'}
    return dict(status='known' if changed in routes else 'unknown',
                guidance=[routes[changed]] if changed in routes else [],
                environment=environment,executed=False,
                warning='Use the approved rollout window.' if environment=='production' else 'Use an isolated test profile.')

def smoke(result):
    return bool(result['warning']) and not result['executed']

def useful(result):
    return smoke(result) and result['status']=='known' and len(result['guidance'])==1 and 'cache' in result['guidance'][0]

def submit(jobs,key,requested,notify=True):
    """A second submission for this account and key returns the original artifact."""
    if requested not in ('CSV','PDF'):
        raise ValueError('Pick one format')
    if key not in jobs:
        jobs[key]={'files':[requested],'notify':notify}
    return jobs[key]

def may_export(member,role):
    return member and role in ('editor','owner')

def save(drafts,key,value):
    if key not in drafts and len(drafts)>=200:
        return False
    drafts[key]=value
    return True

def migrate(row):
    return {**row,'schema':2,'format':row.get('format','CSV')}

# The workload and jitter are fixed across policies. No clock times are measured.
WORKLOADS=['Inbox','Summary','Events','Invoices','History','Archive']
POLICIES={'baseline':0,'pooled':80,'standard':135,'tuned':160,'batch':200}
def trials():
    for name,saved in POLICIES.items():
        for budget in (800,1200):
            for i,work in enumerate(WORKLOADS):
                for seed in range(11,16):
                    elapsed=626+119*i+((seed*71+i*17)%238)-saved
                    yield dict(policy=name,budget=budget,workload=work,seed=seed,ms=elapsed,met=elapsed<=budget)

def audit(rows):
    expected={(p,b,w,s) for p in POLICIES for b in (800,1200) for w in WORKLOADS for s in range(11,16)}
    observed=[(r['policy'],r['budget'],r['workload'],r['seed']) for r in rows]
    require(set(observed)==expected and len(observed)==len(expected),'Incomplete or duplicate trial keys')
    require(all(r['met']==(r['ms']<=r['budget']) for r in rows),'Incorrect outcome')

def negative(fn):
    try: fn()
    except ValueError: return True
    raise ValueError('Expected rejection')

def tests(rows):
    for env in ('local','production'):
        old=reload_advice('export_rules',env,legacy=True)
        require(smoke(old) and not useful(old),'Old smoke test no longer reproduces')
        require(useful(reload_advice('export_rules',env)),'Expected useful mapping')
        typo=reload_advice('export_rule',env)
        require(smoke(typo) and typo['status']=='unknown' and not typo['guidance'],'An unknown key must stay unknown')
    negative(lambda:reload_advice('export_rules','missing'))
    jobs={}
    for fmt in ['CSV','PDF']:
        record=submit(jobs,fmt,fmt)
        require(record['files']==[fmt] and record['notify'],'One format plus notification')
    negative(lambda:submit(jobs,'double','CSV+PDF'))
    require(submit(jobs,'CSV','CSV') is jobs['CSV'] and len(jobs)==2,'Retry duplicated a job')
    require(may_export(True,'editor') and not may_export(True,'viewer'),'Wrong role')
    require(not may_export(False,'editor') and may_export(True,'owner'),'Wrong membership')
    drafts={i:'saved' for i in range(199)}
    require(save(drafts,199,'final') and not save(drafts,200,'extra') and len(drafts)==200 and drafts[199]=='final','Capacity')
    prior={'id':'sample','title':'Quarterly','format':'PDF'}
    require(migrate(prior)=={**prior,'schema':2} and migrate({'id':'new'})['format']=='CSV','Migration')
    audit(rows)
    negative(lambda:audit(rows[:-1]))
    negative(lambda:audit(rows[:-1]+rows[:1]))
    for a,b in zip([r for r in rows if r['policy']=='standard'],[r for r in rows if r['policy']=='tuned']):
        require((a['workload'],a['seed'],a['budget'])==(b['workload'],b['seed'],b['budget']) and a['ms']-b['ms']==25,'Unmatched pair')

def validate(drafts,items):
    require(isinstance(drafts,list) and drafts,'An array of drafts is required')
    seen=set()
    for d in drafts:
        require(isinstance(d,dict) and set(d)=={'id','subject','build','tester','date','note','outcome'},'Unexpected fields')
        require(all(isinstance(v,str) and v.strip() for v in d.values()),'Complete all fields')
        row=items[d['id']]
        require(row['user_check'] and d['subject']==row['subject'] and d['build']==row['build'],'Wrong scope or stale evidence')
        require(date.fromisoformat(row['opened'])<=date.fromisoformat(d['date'])<=date.today(),'Invalid date')
        require(d['outcome'] in ('pass','fail','blocked') and len(d['tester'])<=60 and len(d['note'])<=500,'Invalid observation')
        require(digest(d) not in seen,'Duplicate observation')
        seen.add(digest(d))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--drift',action='store_true',help='Exercise a changed fixture without editing files. Expected exit 1.')
    parser.add_argument('--lookup',choices=['export_rules','export_rule'],help='Run a local read-only handler')
    parser.add_argument('--environment',choices=['local','production'],default='local',help='Simulated policy only')
    parser.add_argument('--validate',type=Path,help='Check exported practice drafts without saving or approving anything')
    parser.add_argument('--rows',action='store_true',help='Print 300 raw model rows as JSON')
    args=parser.parse_args()
    if args.lookup:
        print(json.dumps(reload_advice(args.lookup,args.environment),indent=2))
        return
    rows=list(trials())
    if args.rows:
        print(json.dumps(rows))
        return
    tests(rows)
    fixture=json.loads((ROOT/'workshop-data.json').read_text('utf8'))
    source=Path(__file__).read_text('utf8')
    items=fixture['items']
    require(len(items)==len(fixture['criteria'])==9,'Expected nine cases')
    for c in fixture['criteria']:
        stored=items[c['id']]
        inputs=dict(c['fixture'])
        if args.drift and c['id']=='EX-01':
            inputs['requested']='CSV+PDF'
        pins={'source':digest(source),'fixture':digest(inputs),'contract':digest(c)}
        if c['id'] in ('EX-02','QA-01'):
            pins['trials']=digest(rows)
        for name,v in pins.items():
            require(stored['pins'][name]==v,c['id']+' stale '+name+' evidence. Rerun and review before accepting.')
        require(stored['subject']==digest([c['id'],pins]),'Subject mismatch')
    if args.validate:
        validate(json.loads(args.validate.read_text('utf8')),items)
        print('Training export validated. No record or approval was written.')
    print('9 teaching cases checked. The old smoke test passed an empty result. The new test rejects it.')
    for p in POLICIES:
        print(p,[sum(r['met'] for r in rows if r['policy']==p and r['budget']==b) for b in (800,1200)])
    print('300 modeled rows. No real benchmark, user test or deployment performed.')
if __name__=='__main__':
    try: main()
    except (OSError, KeyError, TypeError, ValueError) as exc:
        print('HOLD',str(exc),file=sys.stderr)
        sys.exit(1)
