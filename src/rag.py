from pathlib import Path
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def extract(name,data):
 if name.lower().endswith('.pdf'):
  import io
  return [(i+1,p.extract_text() or '') for i,p in enumerate(PdfReader(io.BytesIO(data)).pages)]
 return [(1,data.decode('utf-8',errors='ignore'))]
class RAG:
 def __init__(self): self.items=[]; self.v=None; self.x=None
 def add(self,name,data):
  for page,text in extract(name,data):
   words=text.split()
   for i in range(0,len(words),750):
    chunk=' '.join(words[max(0,i-100):i+750])
    if chunk.strip(): self.items.append({'source':name,'page':page,'text':chunk})
  if self.items:
   self.v=TfidfVectorizer(stop_words='english',ngram_range=(1,2),max_features=25000); self.x=self.v.fit_transform([x['text'] for x in self.items])
 def ask(self,q):
  if self.x is None:return []
  scores=cosine_similarity(self.v.transform([q]),self.x).ravel()
  return [dict(self.items[i],score=float(scores[i])) for i in scores.argsort()[::-1][:4] if scores[i]>0]
