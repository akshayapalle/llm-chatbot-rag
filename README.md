# LLM Chatbot with Memory and Basic RAG

A beginner project exploring how Large Language Models work under the hood — built from scratch to understand context windows, conversation memory, system prompts, and the core idea behind Retrieval Augmented Generation (RAG).

## What's in this repo

### 1. `chatbot.py`
A command-line chatbot powered by Groq's LLM API (Llama 3.1 8B).

**Features:**
- Maintains conversation memory — the AI remembers earlier messages in the same session
- Custom system prompt — the AI's personality/behavior can be configured
- Built to understand how context windows work, since LLMs have no memory by default

**How it works:**
Every message (both user and AI) is stored in a growing list (`conversation_history`) and sent back to the LLM on each new request. This is how the illusion of "memory" is created in LLM-based chat applications.

### 2. `rag_basic.py`
A simple, foundational implementation of RAG (Retrieval Augmented Generation).

**What it does:**
Reads a text file (`company_info.txt`) containing information about a fictional company, and answers user questions using *only* that information — not the LLM's general training knowledge.

**Why this matters:**
LLMs don't know about private or custom data (your documents, company info, personal notes) unless you provide it. This script demonstrates the core RAG idea: injecting external knowledge into the prompt so the LLM can answer accurately from a specific source.

**Note:** This is the simplest version of RAG — the entire document is passed directly into the prompt. It does not yet use embeddings or vector search, which are needed for scaling RAG to larger documents. That's the next step in this project.

### 3. `company_info.txt`
A sample knowledge file (fictional company "NovaTech Solutions") used to test the RAG script. Since this company doesn't exist anywhere else, any correct answer proves the AI is using the provided document, not prior knowledge.

## Tech Stack
- Python
- Groq API (LLM inference)
- Model used: `llama-3.1-8b-instant`

## How to Run

1. Clone this repository
   ```
   git clone https://github.com/akshayapalle/llm-chatbot-rag.git
   ```

2. Install dependencies
   ```
   pip install groq
   ```

3. Set your Groq API key as an environment variable
   ```
   set GROQ_API_KEY=your_api_key_here
   ```

4. Run the chatbot
   ```
   python chatbot.py
   ```

5. Or run the RAG demo
   ```
   python rag_basic.py
   ```

## What I learned building this
- How LLM APIs work (sending messages, receiving structured responses)
- Why LLMs have no memory by default, and how conversation history solves that
- How system prompts shape AI behavior and personality
- The fundamental concept behind RAG — grounding LLM responses in external data

## Next Steps
- Implement proper RAG using embeddings and vector search (for larger documents)
- Add support for multiple documents
- Explore agentic workflows (tool use, multi-step reasoning)
