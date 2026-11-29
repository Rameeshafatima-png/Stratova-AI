import logging
from typing import TypedDict
from langgraph.graph import StateGraph,END
from app.agents import ai,validation,market,competition,business,finance,pitch,swot,canvas
from app.rag import retrieve
log=logging.getLogger('stratova.graph')
class State(TypedDict,total=False):
    idea:str;industry:str;target_market:str;location:str;budget:str;founder_context:str;knowledge:str
    validation:str;market_research:str;competitor_analysis:str;business_model:str;financial_plan:str;investor_pitch:str;agents:list;report:dict
def node(name,key,fn,context_keys=()):
    def run(s):
        context='\n'.join(s.get(k,'') for k in context_keys)
        fallback=fn(s['idea'],s.get('target_market','')) if key=='validation' else fn(s['idea'],s.get('industry',''),s.get('location',''),s.get('target_market','')) if key=='market_research' else fn(s['idea'],s.get('industry','')) if key=='competitor_analysis' else fn(s['idea'],s.get('budget',''))
        # financial/business fallback signatures are (idea,budget)
        if key in ('business_model','financial_plan'):fallback=fn(s['idea'],s.get('budget',''))
        result=ai(name,s['idea'],context,s.get('knowledge',''),fallback)
        return {key:result,'agents':s.get('agents',[])+[{'name':name,'status':'complete'}]}
    return run
def validation_node(s):
    f=validation(s['idea'],s.get('target_market',''));r=ai('Idea Validation Agent',s['idea'],'',s['knowledge'],f)
    return {'validation':r,'agents':s.get('agents',[])+[{'name':'Idea Validation','status':'complete'}]}
def market_node(s):
    f=market(s['idea'],s.get('industry',''),s.get('location',''),s.get('target_market',''));r=ai('Market Research Agent',s['idea'],s.get('validation',''),s['knowledge'],f)
    return {'market_research':r,'agents':s.get('agents',[])+[{'name':'Market Research','status':'complete'}]}
def comp_node(s):
    f=competition(s['idea'],s.get('industry',''));r=ai('Competitor Analysis Agent',s['idea'],s.get('validation','')+s.get('market_research',''),s['knowledge'],f)
    return {'competitor_analysis':r,'agents':s.get('agents',[])+[{'name':'Competitor Analysis','status':'complete'}]}
def business_node(s):
    f=business(s['idea'],s.get('budget',''));r=ai('Business Model Agent',s['idea'],s.get('market_research','')+s.get('competitor_analysis',''),s['knowledge'],f)
    return {'business_model':r,'agents':s.get('agents',[])+[{'name':'Business Model','status':'complete'}]}
def finance_node(s):
    f=finance(s['idea'],s.get('budget',''));r=ai('Financial Planning Agent',s['idea'],s.get('business_model',''),s['knowledge'],f)
    return {'financial_plan':r,'agents':s.get('agents',[])+[{'name':'Financial Planning','status':'complete'}]}
def pitch_node(s):
    ctx='\n'.join(s.get(k,'') for k in ['validation','market_research','competitor_analysis','business_model','financial_plan'])
    r=ai('Investor Pitch Agent',s['idea'],ctx,s['knowledge'],pitch(s['idea']))
    report={k:s.get(k,'') for k in ['idea','industry','validation','market_research','competitor_analysis','business_model','financial_plan']}
    report.update({'investor_pitch':r,'swot':swot(),'business_model_canvas':canvas(),'knowledge_context':s.get('knowledge',''),'agents':s.get('agents',[])+[{'name':'Investor Pitch','status':'complete'}]})
    return {'investor_pitch':r,'report':report,'agents':report['agents']}
g=StateGraph(State)
for n,f in [('validation',validation_node),('market',market_node),('competitors',comp_node),('business',business_node),('finance',finance_node),('pitch',pitch_node)]:g.add_node(n,f)
g.set_entry_point('validation')
g.add_edge('validation','market');g.add_edge('market','competitors');g.add_edge('competitors','business');g.add_edge('business','finance');g.add_edge('finance','pitch');g.add_edge('pitch',END)
workflow=g.compile()
def run_strategy(payload):
    return workflow.invoke({**payload,'knowledge':retrieve(payload['idea']+' '+payload.get('industry','')),'agents':[]})
