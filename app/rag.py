from pathlib import Path
P=Path(__file__).resolve().parent.parent/'knowledge'/'startup_knowledge.md'
def retrieve(query,limit=3):
    text=P.read_text(encoding='utf-8')
    sections=[x.strip() for x in text.split('\n## ') if x.strip()]
    terms={w.lower() for w in query.split() if len(w)>3}
    ranked=sorted(((sum(t in s.lower() for t in terms),s) for s in sections),reverse=True)
    selected=[s for score,s in ranked[:limit] if score]
    return '\n\n'.join(selected) or text[:1800]
