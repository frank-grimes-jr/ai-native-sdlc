"""Requires mcp. Run with Python assertions enabled."""
from pathlib import Path
import asyncio, sys, json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test():
    here=Path(__file__).resolve().parent
    data=json.loads((here/'examples.json').read_text('utf8'))
    params=StdioServerParameters(command=sys.executable,args=[str(here/'server.py')])
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        tools=(await session.list_tools()).tools
        assert len(tools)==8 and all(t.annotations.readOnlyHint for t in tools)
        assert set(data)=={t.name for t in tools}
        for name,case in data.items():
            reply=await session.call_tool(name,case['args'])
            assert not reply.isError, name
            actual=json.loads(reply.content[0].text)
            assert actual['example'] is True
            assert all(actual[k]==v for k,v in case['data'].items()),name
        reply=await session.call_tool('lookup_reload',dict(changed='export_rule',environment='production'))
        assert json.loads(reply.content[0].text)['status']=='unknown'
        print('Eight contracts and the unknown-key control passed.')
if __name__=='__main__':
    asyncio.run(test())
