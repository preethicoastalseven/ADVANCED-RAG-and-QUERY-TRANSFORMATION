# Advanced RAG & Query Transformation

## Overview

This project demonstrates **Advanced Retrieval-Augmented Generation (RAG)** using Python, LangChain, Groq LLM, Qdrant Vector Database, and Sentence Transformers.

Unlike traditional Naive RAG, this project explores advanced retrieval and query transformation techniques to improve document retrieval, contextual understanding, and response quality.

The system processes PDF documents, converts text into chunks, generates vector embeddings, stores them in Qdrant, and retrieves relevant information to generate context-aware answers using an LLM.

## Key Features

- PDF document loading and text extraction
- Text chunking and preprocessing
- Semantic embeddings using Sentence Transformers
- Vector storage and similarity search using Qdrant
- LLM-powered query transformation
- Multiple retrieval strategies
- Context-aware answer generation using Groq LLM

## Advanced RAG Concepts

### 1. Naive RAG

The basic Retrieval-Augmented Generation approach.

**Workflow:**
1. User submits a question.
2. Convert the question into an embedding.
3. Retrieve relevant document chunks.
4. Pass retrieved context to the LLM.
5. Generate an answer.

### 2. Query Transformation

Query Transformation improves the original user query before retrieval. It helps the retriever understand the user's intent and find more relevant information.

This project explores the following techniques:

#### Query Rewriting
Reformulates the original question into a clearer and more effective search query without changing its meaning.

#### Step-Back Prompting
Generates a broader, more general question from the original query to retrieve high-level concepts and background information.

#### Query Decomposition
Breaks a complex question into smaller, manageable sub-questions. Each sub-question can be retrieved and answered separately.

#### Multi-Query Retrieval
Generates multiple alternative versions of the original query to retrieve relevant information from different perspectives.

#### RAG Fusion (Reciprocal Rank Fusion)

Combines multiple ranked retrieval results into a unified ranking using Reciprocal Rank Fusion (RRF).

This helps improve retrieval coverage and ranking quality.

#### HyDE (Hypothetical Document Embeddings)

Generates a hypothetical answer or document using an LLM, embeds that generated text, and uses the embedding to search for relevant real documents.

## Project Architecture

```text
             User Question
