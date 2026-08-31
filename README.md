# Medical Assistant — folder layout

Empty skeleton only. Put PDFs in `data/raw`; keep Streamlit in `app/`; keep RAG logic in `src/`.

```
medical_assistant/
├── app/                 # Streamlit UI
│   └── pages/           # extra Streamlit pages
├── config/              # paths, models, chunk sizes
├── data/
│   ├── raw/             # original PDFs
│   └── processed/       # optional intermediate files
├── indexes/             # persisted vector store (not committed)
├── src/
│   ├── ingestion/       # load PDFs, chunk
│   ├── indexing/        # embed + persist
│   ├── retrieval/       # search + RAG chain
│   └── llm/             # chat model
└── tests/
```
