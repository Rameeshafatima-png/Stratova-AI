from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
def esc(s):
    return str(s or '').replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('\n','<br/>')
def create_pdf(data,path):
    doc=SimpleDocTemplate(path,pagesize=letter,leftMargin=45,rightMargin=45,topMargin=42,bottomMargin=42)
    st=getSampleStyleSheet();st.add(ParagraphStyle(name='TitleX',parent=st['Title'],textColor=colors.HexColor('#183458'),fontSize=22))
    st.add(ParagraphStyle(name='HeadX',parent=st['Heading2'],textColor=colors.HexColor('#3867c7'),spaceBefore=12))
    story=[Paragraph('STRATOVA AI',st['TitleX']),Paragraph('Startup Strategy Report',st['Heading1']),Spacer(1,12),Paragraph('Startup idea',st['HeadX']),Paragraph(esc(data.get('idea')),st['BodyText'])]
    for title,key in [('Idea Validation','validation'),('Market Research','market_research'),('Competitor Analysis','competitor_analysis'),('Business Model','business_model'),('Financial Planning','financial_plan'),('Investor Pitch','investor_pitch')]:
        story += [Paragraph(title,st['HeadX']),Paragraph(esc(data.get(key)),st['BodyText']),Spacer(1,6)]
    for title,items in data.get('swot',{}).items():
        story += [Paragraph(title,st['HeadX']),Paragraph(esc('\n'.join('- '+str(x) for x in items)),st['BodyText'])]
    story.append(Paragraph('Business Model Canvas',st['HeadX']))
    for k,v in data.get('business_model_canvas',{}).items():story.append(Paragraph('<b>'+esc(k)+':</b> '+esc(v),st['BodyText']))
    doc.build(story)
