import os
import logging,uuid,datetime
from pathlib import Path
from fastapi import FastAPI,HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.schemas import AnalyzeRequest,ApprovalRequest
from app.graph import run_strategy
from app.database import init_db,save_strategy,update_strategy,get_strategy,list_strategies
from app.report import create_pdf
logging.basicConfig(level=logging.INFO,format='%(asctime)s %(levelname)s %(name)s: %(message)s')
log=logging.getLogger('stratova')
app=FastAPI(title='Stratova AI',description='Six-agent startup strategy advisor',version='1.0.0')
BASE = Path(__file__).resolve().parent
STATIC = BASE / "static"

if os.environ.get("VERCEL"):
    PDFDIR = Path("/tmp/generated")
else:
    PDFDIR = BASE.parent / "generated"

PDFDIR.mkdir(parents=True, exist_ok=True)
def startup():init_db();log.info('Database initialized')
@app.get('/api/health')
def health():
    from app.config import GROQ_API_KEY
    return {'status':'ok','mode':'AI-powered' if GROQ_API_KEY else 'Baseline mode','groq_configured':bool(GROQ_API_KEY)}
@app.post('/api/analyze')
def analyze(req:AnalyzeRequest):
    sid=str(uuid.uuid4());created=datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        result=run_strategy(req.model_dump());data=result['report'];data.update({'status':'pending_approval','created_at':created,'strategy_id':sid,'agents':result.get('agents',[])})
        save_strategy(sid,created,req.idea,req.industry,'pending_approval',data)
        return {'id':sid,'status':'pending_approval','report':data,'agents':data['agents']}
    except Exception as e:
        log.exception('Analysis failed');raise HTTPException(500,'Strategy analysis failed. Please retry. '+str(e)[:180])
@app.post('/api/strategies/{sid}/approve')
def approve(sid:str,req:ApprovalRequest):
    rec=get_strategy(sid)
    if not rec:raise HTTPException(404,'Strategy not found')
    d=rec['data'];status='approved' if req.approved else 'rejected';d['status']=status
    if req.approved:d['approved_at']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    update_strategy(sid,status,d);return {'status':status,'report':d}
@app.get('/api/strategies')
def history():return {'items':list_strategies()}
@app.get('/api/strategies/{sid}')
def detail(sid:str):
    r=get_strategy(sid)
    if not r:raise HTTPException(404,'Strategy not found')
    return r
@app.get('/api/strategies/{sid}/pdf')
def pdf(sid:str):
    r=get_strategy(sid)
    if not r:raise HTTPException(404,'Strategy not found')
    if r['status']!='approved':raise HTTPException(403,'Approve report before PDF export.')
    path=PDFDIR/(sid+'.pdf')
    try:create_pdf(r['data'],str(path))
    except Exception:log.exception('PDF export error');raise HTTPException(500,'PDF export failed')
    return FileResponse(path,media_type='application/pdf',filename='Stratova-Strategy-Report.pdf')
app.mount('/static',StaticFiles(directory=STATIC),name='static')
@app.get('/')
def root():return FileResponse(STATIC/'index.html')
