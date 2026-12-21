"""Read-only MCP workshop. Only bundled examples, never a connected service."""
from pathlib import Path
import json, sys
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT/'docs'))
import lab

APP = FastMCP('engineering-tools')
READ = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False)
SAMPLES = json.loads((HERE/'examples.json').read_text('utf8'))
def sample(name, args):
    example=SAMPLES[name]
    if args != example['args']:
        return {'status':'unknown','example':True,'expected':example['args']}
    return {'example':True, **example['data']}

@APP.tool(annotations=READ)
def lookup_policy(policy:str,environment:str):
    """Look up the example export_format policy in test."""
    return sample('lookup_policy',locals())

@APP.tool(annotations=READ)
def lookup_template(name:str,limit:int):
    """Show a truncated sample for Weekly with limit 2."""
    return sample('lookup_template',locals())

@APP.tool(annotations=READ)
def lookup_job(request_key:str,environment:str):
    """Show job evidence for sample-1 in test."""
    return sample('lookup_job',locals())

@APP.tool(annotations=READ)
def lookup_role(role:str,operation:str):
    """Check the sample viewer role for export."""
    return sample('lookup_role',locals())

@APP.tool(annotations=READ)
def lookup_api(symbol:str):
    """Inspect the documented submit signature."""
    return sample('lookup_api',locals())

@APP.tool(annotations=READ)
def search_source(term:str,scope:str):
    """Show the fixed draft capacity example. No arbitrary file access."""
    return sample('search_source',locals())

@APP.tool(annotations=READ)
def lookup_reload(changed:str,environment:str):
    """Return local or production example advice. Neither label contacts a service."""
    if environment not in ('local','production'):
        return {'status':'unavailable','executed':False,'example':True}
    return {'example':True, **lab.reload_advice(changed,environment)}

@APP.tool(annotations=READ)
def lookup_qa(criterion:str):
    """Recheck one training criterion and return only status fields."""
    absent={'example':True,'runtime_verified':False}
    try:
        report=json.loads((ROOT/'docs/workshop-data.json').read_text('utf8'))
        c=next((c for c in report['criteria'] if c['id']==criterion),None)
        if c is None:
            return {**absent,'status':'unknown'}
        item=report['items'][criterion]
        pins={'source':lab.digest((ROOT/'docs/lab.py').read_text('utf8')),
              'fixture':lab.digest(c['fixture']),'contract':lab.digest(c)}
        if criterion in ('EX-02','QA-01'):
            pins['trials']=lab.digest(list(lab.trials()))
        if pins!=item['pins'] or lab.digest([criterion,pins])!=item['subject']:
            return {**absent,'status':'stale'}
        return {**absent,'status':'recorded',**{k:item[k] for k in ('automation','integrity','review','acceptance')}}
    except (ValueError,TypeError,KeyError,OSError):
        return {**absent,'status':'unavailable'}

if __name__ == '__main__':
    APP.run(transport='stdio')
