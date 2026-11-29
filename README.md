# Stratova AI
### AI-Powered Startup Strategy Advisor

Stratova AI transforms startup ideas into structured business strategies through a collaborative multi-agent AI system. It analyzes ideas across multiple business dimensions and generates actionable insights to help founders evaluate, plan, and refine their ventures.

The platform combines AI agent orchestration, business analysis, market research workflows, financial planning, and structured report generation in one integrated application.

---

## Overview

Building a startup requires research, strategic planning, financial evaluation, competitive analysis, and a clear business model. Stratova AI brings these processes together through specialized AI agents that collaborate to analyze a startup idea and produce a comprehensive strategic report.

Users can submit an idea, run a multi-agent analysis, review the generated strategy, explore individual agent insights, and save their reports for future reference.

---

## Key Features

### Multi-Agent AI Analysis
A coordinated workflow of specialized AI agents designed to analyze different aspects of a startup idea.

### Idea Validation
Evaluates the startup concept, its problem-solution alignment, target audience, potential value proposition, and feasibility.

### Market Research
Analyzes the market opportunity, customer segments, industry context, potential demand, and growth considerations.

### Competitor Analysis
Identifies competitive factors, market positioning, differentiation opportunities, and potential competitive challenges.

### Business Model Development
Develops a structured business model covering value proposition, customer segments, revenue streams, channels, and operational considerations.

### Financial Planning
Generates preliminary financial considerations, revenue assumptions, cost categories, financial projections, and sustainability insights.

### Investor Pitch Generation
Organizes startup strategy into an investor-oriented overview covering the business concept, opportunity, positioning, and growth strategy.

### SWOT Analysis
Generates a structured assessment of strengths, weaknesses, opportunities, and threats.

### Business Model Canvas
Provides a structured business model canvas to help visualize the startup's core business components.

### AI-Generated Reports
Combines the outputs of the analysis workflow into an organized strategic report.

### Report History
Stores previous analyses in a local database for reviewing and accessing generated reports.

### PDF Export
Allows users to export their completed strategy reports for documentation and presentation.

### AI and Baseline Modes
Supports AI-powered analysis through Groq and a baseline fallback mode when AI credentials are unavailable.

---

## System Architecture

Stratova AI follows a modular architecture combining a FastAPI application, a LangGraph-based agent workflow, AI-powered analysis, persistent storage, and a browser-based interface.

```text
                    USER
                     |
                     v
              STRATOVA AI UI
              HTML / CSS / JS
                     |
                     v
                 FASTAPI
                     |
                     v
              LANGGRAPH WORKFLOW
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Idea      Market    Competitor
     Validation  Research   Analysis
          |          |          |
          +----------+----------+
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Business   Financial   Investor
        Model     Planning     Pitch
                     |
                     v
              STRATEGY REPORT
                     |
          +----------+----------+
          |          |          |
          v          v          v
        SWOT      Business     PDF
                  Canvas      Export
                     |
                     v
               SQLITE DATABASE
```

---

## AI Agents

| Agent | Responsibility |
|---|---|
| Idea Validation Agent | Evaluates startup feasibility and the core business concept |
| Market Research Agent | Analyzes the target market, customer segments, and opportunity |
| Competitor Analysis Agent | Evaluates competitive positioning and differentiation |
| Business Model Agent | Develops business model components and revenue strategies |
| Financial Planning Agent | Estimates financial considerations and planning assumptions |
| Investor Pitch Agent | Synthesizes the strategy into an investor-oriented narrative |

The agents operate through a coordinated workflow, passing relevant strategic information between stages to produce a comprehensive final analysis.

---

## Technology Stack

### Backend
- Python
- FastAPI
- LangGraph
- Groq API
- Pydantic

### Frontend
- HTML5
- CSS3
- JavaScript
- Responsive UI
- Interactive analysis interface

### Database
- SQLite

### AI & Workflow
- Large Language Models
- Multi-Agent Workflow
- Graph-Based Orchestration
- Structured AI Outputs
- Knowledge-Based Context

### Reporting
- PDF Report Generation
- SWOT Analysis
- Business Model Canvas
- Strategic Report Formatting

---

## Project Structure

```text
Stratova-AI/
│
├── app/
│   ├── main.py
│   ├── graph.py
│   ├── agents.py
│   ├── database.py
│   ├── rag.py
│   ├── report.py
│   ├── schemas.py
│   ├── config.py
│   │
│   └── static/
│       ├── index.html
│       ├── styles.css
│       └── app.js
│
├── knowledge/
│   └── startup_knowledge.md
│
├── tests/
│   └── test_health.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── render.yaml
├── ARCHITECTURE.md
├── DEMO_SCRIPT.md
└── README.md
```

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Rameeshafatima-png/Stratova-AI.git
cd Stratova-AI
```

### 2. Create a Virtual Environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and configure the required environment variables.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

AI credentials are required for Groq-powered analysis. The application also supports baseline mode when AI credentials are not configured.

### 5. Run the Application

```bash
uvicorn app.main:app --reload
```

### 6. Open the Application

Visit:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Workflow

1. Enter a startup idea.
2. Provide relevant business context.
3. Start the strategic analysis.
4. Follow the multi-agent workflow.
5. Review individual agent outputs.
6. Explore the consolidated strategy.
7. Review SWOT and business model insights.
8. Approve and export the report.
9. Access previous analyses through report history.

---

## Example Startup Ideas

The application can be tested with ideas such as:

- AI-powered personal finance assistant
- Online marketplace for local food businesses
- Appointment and management platform for clinics
- AI-powered educational learning assistant
- Sustainable fashion marketplace
- Smart inventory management platform

---

## API

The application exposes API endpoints through FastAPI.

| Endpoint | Description |
|---|---|
| `GET /` | Serves the web application |
| `GET /health` | Health check |
| `POST /analyze` | Runs startup strategy analysis |
| `GET /reports` | Retrieves saved report history |
| `GET /reports/{id}` | Retrieves a report |
| `POST /reports/{id}/approve` | Approves a report |
| `GET /reports/{id}/pdf` | Exports a report as PDF |

Refer to the interactive API documentation at `/docs` for available endpoints and request schemas.

---

## Environment Configuration

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key for Groq-powered AI analysis |
| `GROQ_MODEL` | Model identifier used by the AI workflow |

Never commit your `.env` file or API credentials to version control.

---

## Testing

Run the test suite using:

```bash
pytest
```

---

## Design

Stratova AI features a dark, modern interface designed around a premium AI SaaS aesthetic.

- Dark visual foundation
- Violet and purple gradient accents
- Responsive layouts
- Interactive strategy generation
- Structured report cards
- Agent workflow progress
- Report history
- Business strategy visualization

---

## Limitations

AI-generated market insights and financial projections are preliminary analytical outputs. They may contain assumptions, estimates, or incomplete information.

Market claims, financial projections, and business recommendations should be independently validated before making real-world business or investment decisions.

---

## Future Improvements

- Real-time external market research integrations
- Enhanced competitor intelligence
- More advanced financial modeling
- Industry-specific strategy templates
- User authentication and workspaces
- Cloud database integration
- Collaboration and shared reports
- Improved export and presentation formats

---

## Author

**Rameesha Fatima**

AI & Data Science Student | AI Developer

GitHub: [Rameeshafatima-png](https://github.com/Rameeshafatima-png)

---

## License

This project was developed as an AI and Data Science portfolio and capstone project.
