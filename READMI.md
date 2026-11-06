*This project has been created as part of the 42 curriculum by dosorio-.*

# RAG Against the Machine

## Description
This project implements a **Retrieval-Augmented Generation (RAG)** system that answers user questions using a private document base and a language model.  
Its main goal is to improve answer quality and factual grounding by combining semantic retrieval with generation.

The pipeline ingests documents, splits them into chunks, embeds them, stores vectors, retrieves the most relevant chunks for a question, and generates a final answer using retrieved context.

## System architecture
The system is organized into the following components:
1. **Ingestion layer**: loads raw sources (PDF, TXT, Markdown, etc.).
2. **Chunking layer**: segments documents into searchable units.
3. **Embedding layer**: converts chunks and queries into vector representations.
4. **Vector index**: stores embeddings and metadata for fast retrieval.
5. **Retriever/ranker**: finds top-k chunks and reorders them by relevance.
6. **Generation layer**: sends prompt + retrieved context to the LLM.
7. **Evaluation layer**: measures retrieval quality and response performance.

Interaction flow:
- Documents -> ingestion -> chunking -> embeddings -> vector index
- User query -> query embedding -> retrieval/rerank -> prompt assembly -> LLM answer

## Chunking strategy
The project uses **semantic-friendly fixed-size chunking with overlap**:
- Chunk size: tuned for model context limits.
- Overlap: preserves continuity between adjacent chunks.
- Metadata: source id, page/section, and position for traceability.

This approach balances recall and precision while reducing context fragmentation.

## Retrieval method
Retrieval uses dense vector similarity (cosine similarity) to obtain top-k candidates.  
A ranking stage is applied to improve ordering, prioritizing chunks with:
- higher semantic similarity,
- better metadata match (source/section relevance),
- optional reranking score from a cross-encoder.

Final context is assembled from the highest-ranked chunks under token budget limits.

## Performance analysis
Performance is evaluated primarily with **Recall@k**:
- **Recall@1**: percentage of queries where the relevant chunk is the top result.
- **Recall@3 / Recall@5**: percentage where relevance appears in top 3/5.

Observed behavior:
- Increasing `k` improves recall but may add noise.
- Overlap improves recall for long documents.
- Reranking improves answer grounding and reduces irrelevant context.

Key system metrics to track:
- Recall@k,
- retrieval latency,
- end-to-end response time,
- answer grounding quality (manual/automatic review).

## Design decisions
Main implementation choices:
- **Vector database** for scalable nearest-neighbor search.
- **Chunk overlap** to preserve local context.
- **Metadata-first traceability** to audit cited sources.
- **Top-k + rerank** to optimize quality under context window constraints.
- **Modular pipeline** to swap embedding, retriever, or model components independently.

## Challenges faced
1. **Chunk boundary quality**
   - Challenge: relevant facts split across chunks.
   - Solution: overlap + boundary tuning.

2. **Precision vs recall trade-off**
   - Challenge: higher `k` introduces noise.
   - Solution: reranking and prompt context filtering.

3. **Latency growth with corpus size**
   - Challenge: slower retrieval at scale.
   - Solution: efficient vector indexing and cached embeddings.

4. **Hallucination control**
   - Challenge: model may answer beyond evidence.
   - Solution: strict prompt instructions and source-grounded responses.

## Instructions
### Installation
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Indexing documents
```bash
python3 ingest.py --input ./data --index ./index
```

### Running queries
```bash
python3 query.py --index ./index --question "What are the system requirements?" --k 5
```

### Optional evaluation
```bash
python3 evaluate.py --dataset ./eval/qa.json --index ./index --k 1 3 5
```

## Example usage
Example query:
```bash
python3 query.py --index ./index --question "How does chunk overlap help retrieval?" --k 5
```

Expected behavior:
- retrieve top relevant chunks,
- generate an answer based on retrieved context,
- return source references used in the response.

## Resources
### Classic references
- Lewis et al., **Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks** (NeurIPS 2020)
- FAISS documentation
- LangChain and LlamaIndex documentation
- Sentence Transformers documentation
- OpenAI API / model provider documentation

### AI usage in this project
AI was used as an assistant for:
- improving README structure and technical wording,
- validating section completeness against assignment requirements,
- refining explanations for architecture, retrieval, and evaluation.

AI was **not** used to replace implementation decisions; it supported documentation quality and clarity.
