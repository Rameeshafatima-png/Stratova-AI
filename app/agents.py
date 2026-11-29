import logging
from app.config import GROQ_API_KEY,GROQ_MODEL
log=logging.getLogger('stratova.agents')
client=None
if GROQ_API_KEY:
    try:
        from groq import Groq
        client=Groq(api_key=GROQ_API_KEY)
    except Exception:log.exception('Groq initialization failed')
def ai(name,idea,context,knowledge,fallback):
    if client is None:return fallback
    prompt=(f'You are {name}, a specialist startup advisor. Be concrete, structured, concise. Clearly label assumptions. Do not claim live research or verified numbers.\n'
            f'Idea: {idea}\nContext: {context}\nKnowledge: {knowledge}\nReturn readable headings and bullet points.')
    try:
        out=client.chat.completions.create(model=GROQ_MODEL,messages=[{'role':'system','content':'Distinguish facts from hypotheses; practical advice only.'},{'role':'user','content':prompt}],temperature=.4,max_tokens=850)
        return (out.choices[0].message.content or '').strip() or fallback
    except Exception as e:
        log.exception('%s failed, baseline fallback used',name)
        return fallback+'\n\nAI service fallback: request unavailable ('+type(e).__name__+').'
def validation(idea,market):
    return f'Problem hypothesis: The concept targets a problem described in the idea; validate frequency and current cost.\nTarget audience: {market or "Define a narrow first segment."}\nFeasibility: Build a focused MVP around one core outcome.\nSuggested improvements: Interview 8–12 target users, test a landing page/prototype, and define a success metric.\nStatus: Hypothesis only; customer evidence has not been provided.'
def market(idea,industry,location,target):
    return f'Market trends: Research demand drivers for {industry or "the selected industry"}.\nTAM: Total potential customers × annual value.\nSAM: Reachable segment and geography ({location or "geography to define"}).\nSOM: Realistic near-term share based on sales capacity and adoption.\nCustomer needs: convenience, trust, quality, measurable value.\nOpportunity: start with a narrow niche. These estimates are hypotheses, not verified market data.'
def competition(idea,industry):
    return f'Direct competitors: Products with a similar core outcome in {industry or "the category"}.\nIndirect competitors: Manual workflows, spreadsheets, agencies, existing tools, or doing nothing.\nCompare price, usability, trust, quality, integrations and speed-to-value.\nDifferentiation: Pick a measurable advantage for one segment. Research current competitors before naming or ranking them.'
def business(idea,budget):
    return f'Model: Test subscription/freemium for recurring value or transaction/service pricing where appropriate.\nRevenue streams: Core plan, tiered plan, optional services or usage.\nPricing: Test 2–3 price points with customers; validate willingness-to-pay.\nAcquisition: founder outreach, communities, partnerships, content, referrals and pilot programs.\nBudget context: {budget or "Not provided"}.'
def finance(idea,budget):
    return f'Planning checklist (replace with quotes and validated assumptions):\n• Setup: prototype, domain, branding, legal/admin and launch.\n• Monthly: hosting/tools, marketing, support and team costs.\n• Revenue: paying customers × average price; create conservative/base/optimistic scenarios.\n• Break-even: fixed costs ÷ contribution margin per customer.\nBudget: {budget or "Not supplied; compare lean and funded scenarios"}. These are not verified forecasts.'
def pitch(idea):
    return f'Executive summary: {idea}\nValue proposition: A focused solution with measurable customer benefit.\nStrategy: Launch an MVP, validate pilots, and expand after repeatable demand.\nGTM: Founder-led pilots, communities, partnerships, referrals and conversion tracking.\nFunding: Validate demand and unit economics before sizing funding to milestones and runway.\nPitch outline: Problem → solution → market → product → validation → model → competition → GTM → team → assumptions → ask.'
def swot():
    return {'Strengths':['Focused problem-solving concept','Can test value with a small MVP','Learn from early users quickly'],'Weaknesses':['Demand not yet validated','Execution resources unknown','Differentiation may be unclear'],'Opportunities':['Underserved niche','Partnership and community distribution','Pilot-driven improvement'],'Threats':['Established alternatives','Adoption and willingness-to-pay uncertainty','Execution, privacy, and cost risks']}
def canvas():
    return {'Customer Segments':'Primary niche users; early adopters; adjacent segments later','Value Propositions':'Solve a specific recurring pain with a measurable outcome','Channels':'Outreach, communities, content, partnerships, referrals','Customer Relationships':'Onboarding, feedback, support, self-service','Revenue Streams':'Subscription, usage, transaction, or services model to test','Key Resources':'Product, expertise, customer insights, team, technology','Key Activities':'Build, validate, acquire users, deliver, improve','Key Partnerships':'Pilot users, distribution partners, suppliers, ecosystem','Cost Structure':'Development, hosting/tools, marketing, support, operations'}
