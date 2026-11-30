
import logging
from app.config import GROQ_API_KEY, GROQ_MODEL

log = logging.getLogger("stratova.agents")

# =========================================================
# GROQ CLIENT
# =========================================================

client = None

if GROQ_API_KEY:
    try:
        from groq import Groq

        client = Groq(
            api_key=GROQ_API_KEY,
            timeout=90.0,
            max_retries=2
        )

        log.info("Groq AI initialized successfully")

    except Exception:
        log.exception("Groq initialization failed")


# =========================================================
# SPECIALIZED AGENT INSTRUCTIONS
# =========================================================

AGENT_INSTRUCTIONS = {
    "Idea Validation Agent": """
Analyze whether the startup idea is worth pursuing.
Focus ONLY on:
- Problem severity and frequency
- Target customer
- Proposed solution and value proposition
- Feasibility and major risks
- 3 validation experiments
- Verdict: Promising, Needs Validation, or Weak

Do not perform market sizing, competitor research, financial projections,
or write an investor pitch.
""",

    "Market Research Agent": """
Analyze the market opportunity.
Focus ONLY on:
- Target market segments
- Customer demand drivers
- TAM, SAM and SOM methodology
- Market trends and opportunities
- Geographic considerations
- 3 market research actions

If market data is unavailable, label figures as estimates.
Never invent verified statistics or market sizes.

Do not repeat idea validation or discuss financial projections.
""",

    "Competitor Analysis Agent": """
Perform competitive analysis.
Focus ONLY on:
- Direct competitor categories
- Indirect alternatives
- Competitor comparison criteria
- Existing customer alternatives
- Market gaps
- 3 differentiation strategies

Name specific competitors ONLY when you confidently know they exist.
Never invent competitor names, prices, features or market shares.

Do not repeat market sizing or idea validation.
""",

    "Business Model Agent": """
Design a practical business model.
Focus ONLY on:
- Primary revenue model
- Pricing tiers or pricing experiment
- Revenue streams
- Customer acquisition channels
- Customer retention strategy
- Key business metrics

Recommend a realistic model based on the startup idea and budget.
Do not produce financial forecasts or repeat market research.
""",

    "Financial Planning Agent": """
Create a concise financial planning framework.
Focus ONLY on:
- Initial startup costs
- Monthly operating costs
- Revenue assumptions
- Conservative, base and optimistic scenarios
- Break-even approach
- Financial risks

Use illustrative assumptions when actual data is unavailable.
Clearly label estimates. Never present invented numbers as verified facts.

Avoid repeating business model descriptions, market research or pitch content.
""",

    "Investor Pitch Agent": """
Create a concise investor-ready startup pitch summary.
Focus ONLY on:
- Problem
- Solution
- Unique value proposition
- Target customer
- Business model
- Go-to-market strategy
- Competitive advantage
- Milestones
- Funding requirement approach

Use the preceding agent findings.
Do not repeat their detailed analysis.
Do not invent traction, customers, partnerships, revenue or funding.
If evidence is unavailable, explicitly say it is not yet validated.
"""
}


# =========================================================
# AI GENERATION
# =========================================================

def ai(name, idea, context, knowledge, fallback):

    if client is None:
        return fallback

    instructions = AGENT_INSTRUCTIONS.get(
        name,
        "Provide a practical, concise and structured startup analysis."
    )

    prompt = f"""
STARTUP IDEA:
{idea}

SPECIALIST ROLE:
{name}

YOUR TASK:
{instructions}

PREVIOUS AGENT CONTEXT:
{context or "No previous agent findings available."}

RETRIEVED KNOWLEDGE:
{knowledge or "No relevant knowledge retrieved."}

STRICT RULES:
- Maximum 180 words per agent.
- Use concise headings and bullets.
- Never label information as FACT unless supported by retrieved knowledge or user-provided evidence.
- Label unsupported claims as ASSUMPTION.
- Never invent statistics, competitor pricing, market size or customer traction.
- If evidence is missing, explicitly state "Not verified".
- Focus exclusively on your assigned agent responsibility.
- Do not repeat information from other agents.
- Return complete analysis; do not leave unfinished sentences.
"""

    try:

        out = client.chat.completions.create(
            model=GROQ_MODEL,

            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an experienced startup strategy consultant "
                        "working within a multi-agent advisory system. "
                        "Each agent has a distinct responsibility. "
                        "Be analytical, honest, concise and practical. "
                        "Never fabricate evidence."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.2,
            max_tokens=500
        )

        result = (
            out.choices[0].message.content or ""
        ).strip()

        if result:
            log.info("%s completed successfully", name)
            return result

        return fallback

    except Exception as e:
        log.exception("%s failed", name)
        return fallback + f"\n\nAI unavailable ({type(e).__name__}). Baseline analysis displayed."


# =========================================================
# BASELINE AGENT RESPONSES
# =========================================================

def validation(idea, market):

    return f"""
PROBLEM
The startup aims to solve a problem described in the proposed idea.
Its frequency and severity still need customer validation.

TARGET CUSTOMER
{market or "A specific customer segment needs to be defined."}

FEASIBILITY
Develop a focused MVP that solves one core problem.

VALIDATION EXPERIMENTS
- Interview 8–12 potential customers.
- Test a landing page or prototype.
- Measure willingness to use or pay.

VERDICT
Needs Validation. No customer evidence has been provided.
"""


def market(idea, industry, location, target):

    return f"""
MARKET SEGMENT
{target or "A narrow initial customer segment must be identified."}

INDUSTRY
{industry or "Industry needs further definition."}

GEOGRAPHY
{location or "Initial launch geography is not defined."}

MARKET SIZING
- TAM: All potential customers × annual value.
- SAM: Customers reachable in the chosen segment/geography.
- SOM: Realistic early share based on execution capacity.

OPPORTUNITY
Start with a narrow underserved segment.

RESEARCH NEEDED
Validate demand, customer spending, market size and adoption trends.

All market sizing currently requires external validation.
"""


def competition(idea, industry):

    return f"""
DIRECT COMPETITORS
Identify products offering a similar primary solution in:
{industry or "the relevant industry"}.

INDIRECT COMPETITORS
- Existing software and platforms
- Manual workflows
- Consultants or service providers
- Customers doing nothing

COMPARISON CRITERIA
- Pricing
- Ease of use
- Product quality
- Customer trust
- Features
- Customer experience

DIFFERENTIATION
Choose one measurable advantage for the initial customer niche.

RESEARCH REQUIRED
Verify real competitor names, features and pricing before making claims.
"""


def business(idea, budget):

    return f"""
REVENUE MODEL
Test a model appropriate to the product:
subscription, freemium, transaction fee or service-based.

REVENUE STREAMS
- Core product
- Premium features
- Optional services

PRICING
Test multiple price points with potential customers.

ACQUISITION CHANNELS
- Direct outreach
- Communities
- Partnerships
- Referrals
- Content marketing

RETENTION
Improve onboarding, customer support and recurring product value.

BUDGET
{budget or "Not provided."}
"""


def finance(idea, budget):

    return f"""
INITIAL COSTS
- MVP development
- Domain and branding
- Launch and administration

MONTHLY COSTS
- Hosting and software
- Marketing
- Support
- Operations

REVENUE
Paying customers × average revenue per customer.

SCENARIOS
- Conservative: slower adoption
- Base: expected adoption
- Optimistic: stronger adoption

BREAK-EVEN
Estimate fixed costs against contribution per customer.

BUDGET
{budget or "Not supplied. Create a lean budget first."}

All figures must be validated using actual prices and customer data.
"""


def pitch(idea):

    return f"""
STARTUP
{idea}

PROBLEM
A specific customer problem that requires validation.

SOLUTION
A focused product addressing that problem.

VALUE PROPOSITION
Deliver a measurable benefit to the target customer.

BUSINESS MODEL
A revenue model that will be tested with early customers.

GO-TO-MARKET
Launch a small MVP, conduct pilots and collect feedback.

MILESTONES
Validate demand → Build MVP → Pilot → Measure retention → Scale.

FUNDING
Determine funding needs using validated costs and milestones.

EVIDENCE
Customer traction, revenue and partnerships have not been provided.
"""


# =========================================================
# SWOT ANALYSIS
# =========================================================

def swot():

    return {
        "Strengths": [
            "Focused problem-solving concept",
            "Potential to test with a small MVP",
            "Ability to iterate using customer feedback"
        ],

        "Weaknesses": [
            "Demand not yet validated",
            "Execution resources unknown",
            "Differentiation requires testing"
        ],

        "Opportunities": [
            "Underserved customer niches",
            "Partnership opportunities",
            "Pilot-driven product improvements"
        ],

        "Threats": [
            "Established alternatives",
            "Uncertain customer adoption",
            "Execution and operating costs",
            "Privacy and regulatory risks"
        ]
    }


# =========================================================
# BUSINESS MODEL CANVAS
# =========================================================

def canvas():

    return {
        "Customer Segments":
            "Primary niche users, early adopters and future adjacent segments",

        "Value Propositions":
            "Solve a specific customer problem with a measurable outcome",

        "Channels":
            "Outreach, communities, partnerships, referrals and content",

        "Customer Relationships":
            "Onboarding, feedback, support and self-service",

        "Revenue Streams":
            "Subscription, usage-based, transaction or service revenue",

        "Key Resources":
            "Product, technology, team, expertise and customer insights",

        "Key Activities":
            "Build, validate, acquire users, deliver and improve",

        "Key Partnerships":
            "Pilot users, suppliers, distribution and ecosystem partners",

        "Cost Structure":
            "Development, hosting, marketing, support and operations"
    }
