import streamlit as st
from src.rag import RAG
st.title('DocuMind — Private Document Q&A'); st.caption('Local TF-IDF retrieval with source/page evidence; no paid LLM or API key.')
if 'rag' not in st.session_state: st.session_state.rag=RAG()
files=st.file_uploader('Upload PDF or TXT files',type=['pdf','txt'],accept_multiple_files=True)
if st.button('Index documents'):
 r=RAG()
 for f in files or []: r.add(f.name,f.getvalue())
 st.session_state.rag=r; st.success(f'Indexed {len(r.items)} text chunks.')
q=st.text_input('Ask a question about the uploaded documents')
if st.button('Retrieve evidence') and q:
 hits=st.session_state.rag.ask(q)
 if not hits: st.warning('No relevant passage found. Index documents first or rephrase.')
 for h in hits:
  st.markdown(f"**{h['source']} — page {h['page']} · relevance {h['score']:.2f}**"); st.write(h['text']); st.divider()
