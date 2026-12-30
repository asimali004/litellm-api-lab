"""BudgetBridge: deterministic offline routing by worst-case fixture budget."""
import argparse, json, socket, os, math
from dataclasses import dataclass
from pathlib import Path
from contextlib import contextmanager
from importlib.metadata import distribution, version

OFFLINE = {
    "LITELLM_OFFLINE_MODE": "true", "LITELLM_LOCAL_ANTHROPIC_BETA_HEADERS": "true",
    "LITELLM_LOCAL_MODEL_COST_MAP": "True", "LITELLM_TELEMETRY": "False",
    "LITELLM_TELEMETRY_DISABLED": "true", "LITELLM_LOG": "ERROR",
    "HF_HUB_OFFLINE": "1", "HF_HUB_DISABLE_TELEMETRY": "1",
    "OTEL_SDK_DISABLED": "true", "AWS_EC2_METADATA_DISABLED": "true",
}
@contextmanager
def offline():
    """Fail closed for Python socket connections; run only in a dedicated process."""
    previous = (socket.socket.connect, socket.socket.connect_ex, socket.create_connection)
    attempts = []
    def deny(*args, **kwargs):
        attempts.append('blocked socket')
        raise RuntimeError('Offline fixture attempted networking')
    os.environ.update(OFFLINE)
    cache = distribution('litellm').locate_file('litellm/litellm_core_utils/tokenizers')
    os.environ['TIKTOKEN_CACHE_DIR'] = os.environ['CUSTOM_TIKTOKEN_CACHE_DIR'] = str(cache)
    socket.socket.connect = socket.socket.connect_ex = socket.create_connection = deny
    try:
        yield attempts
    finally:
        socket.socket.connect, socket.socket.connect_ex, socket.create_connection = previous
        if attempts:
            raise RuntimeError(f'Offline guard blocked {len(attempts)} connection attempts')

@dataclass(frozen=True)
class Request:
    name: str
    task: str
    max_input_tokens: int
    max_output_tokens: int
    primary_unavailable: bool = False
    backup_unavailable: bool = False
    def __post_init__(self):
        if self.task not in ('summary', 'structured'):
            raise ValueError('Unknown task')
        if not 0 < self.max_input_tokens <= 1024 or not 0 < self.max_output_tokens <= 256:
            raise ValueError('Fixture token envelope out of range')

# All prices in integer microdollars, deliberately fictional.
PRICES = {'economy': (1, 2), 'backup': (2, 3), 'structured': (3, 5)}
def quote(route, req):
    i,o = PRICES[route]
    return i*req.max_input_tokens + o*req.max_output_tokens

def adapter_probe(llm, req):
    """Actual OpenAI-compatible adapter serialization and response parsing in memory."""
    import httpx2, openai
    calls=[]
    def handler(request):
        assert request.url.host == 'offline.invalid'
        assert request.url.path.endswith('/chat/completions')
        body=json.loads(request.read())
        calls.append(body)
        return httpx2.Response(200,json={'id':'fixture','object':'chat.completion',
            'created':0,'model':'gpt-4o-mini',
            'choices':[{'index':0,'message':{'role':'assistant','content':'adapter-local'},'finish_reason':'stop'}],
            'usage':{'prompt_tokens':1,'completion_tokens':1,'total_tokens':2}})
    with openai.OpenAI(api_key='fake-fixture',base_url='https://offline.invalid/v1',
            http_client=httpx2.Client(transport=httpx2.MockTransport(handler)),max_retries=0) as client:
        messages=[{'role':'user','content':req.name}]
        response=llm.completion(model='openai/gpt-4o-mini',messages=messages,client=client,api_key='fake-fixture')
    assert len(calls)==1 and calls[0]['messages']==messages
    return response.choices[0].message.content

def dispatch(requests, budget, *, probe=True):
    """Charge worst-case fixture reservations; deny before calling Router if insufficient."""
    if not isinstance(budget,int) or budget<0:
        raise ValueError('Nonnegative integer budget required')
    events=[]
    with offline():
        import litellm as llm
        llm.telemetry=False
        assert version('litellm') == '1.116.0'
        spent=0
        for req in requests:
            # Reserve both routes for the summary workflow regardless of expected failure.
            routes=['structured'] if req.task=='structured' else ['economy','backup']
            reserved=sum(quote(r,req) for r in routes)
            if spent+reserved>budget:
                events.append({'request':req.name,'state':'denied','reserved':reserved,'charged':0})
                continue
            primary=routes[0]
            results={'economy':'economy-result','backup':'backup-result','structured':'{"category":"fixture"}'}
            deployments=[]
            for name in routes:
                output='litellm.RateLimitError' if ((name=='economy' and req.primary_unavailable) or (name=='backup' and req.backup_unavailable)) else results[name]
                deployments.append({'model_name':name,'litellm_params':{'model':'openai/gpt-4o-mini','api_key':'fake-fixture','mock_response':output}})
            kwargs={'num_retries':0,'max_fallbacks':1,'disable_cooldowns':True}
            if len(routes)>1: kwargs['fallbacks']=[{'economy':['backup']}]
            router=llm.Router(model_list=deployments,**kwargs)
            # Verify fixture prices using SDK per-token cost calculation.
            for name in routes:
                key='openai/budgetbridge-'+name
                i,o=PRICES[name]
                llm.register_model({key:{'input_cost_per_token':i/1_000_000,'output_cost_per_token':o/1_000_000,
                    'max_tokens':1280,'max_input_tokens':1024,'max_output_tokens':256,'litellm_provider':'openai','mode':'chat'}},persist_across_reloads=False)
                ci,co=llm.cost_per_token(model=key,prompt_tokens=req.max_input_tokens,completion_tokens=req.max_output_tokens)
                assert math.isclose((ci+co)*1_000_000,quote(name,req))
            # Charge first, ensuring even an exception cannot exceed the cap.
            spent += reserved
            try:
                result=router.completion(model=primary,messages=[{'role':'user','content':req.name}])
            except llm.RateLimitError:
                events.append({'request':req.name,'state':'failed','reserved':reserved,'charged':reserved,'reason':'fixture routes exhausted'})
                continue
            content=result.choices[0].message.content
            final=next(name for name in routes if content==results[name])
            if req.task=='structured':
                assert json.loads(content)['category']=='fixture'
            events.append({'request':req.name,'state':'accepted','reserved':reserved,'charged':reserved,
                'selected':final,'fallback':final!=primary,'fixture_response':content})
        probe_result=adapter_probe(llm,Request('adapter contract','summary',1,1)) if probe else None
    assert sum(event['charged'] for event in events)==spent<=budget
    return {'budget_microdollars':budget,'reserved_microdollars':spent,'remaining_microdollars':budget-spent,
            'events':events,'native_adapter_fixture':probe_result,'network_attempts':0,'real_charges':0}

def demo_requests():
    return [Request('Summarize inventory','summary',12,4),Request('Service outage','summary',12,4,True),
            Request('Classify ticket','structured',8,4),Request('Large report','summary',300,100)]

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget',type=int,default=200,help='fictional microdollars')
    args=parser.parse_args()
    print(json.dumps(dispatch(demo_requests(),args.budget),indent=2))
