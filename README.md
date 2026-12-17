<<<<<<< HEAD
# AI-Chatbot-using-Groq-API
A beginner-friendly AI chatbot built using Python and the Groq API. This project uses the OpenAI GPT-OSS-120B model to generate intelligent responses and answer Python programming questions.
A simple interactive AI chatbot developed using Python and the Groq API. This chatbot uses the **GPT-OSS-120B** model to answer Python programming questions in simple and understandable 3-line explanations.

## Features

- Interactive command-line chatbot.
- Uses Groq API for AI-powered responses.
- Powered by GPT-OSS-120B model.
- Maintains conversation history.
- Answers Python questions in 3 lines.
- Supports continuous conversations.
- Type `exit` to stop the chatbot.

## Technologies Used

- Python
- Groq API
- GPT-OSS-120B
- python-dotenv

sample.py – Single-Line Answer Chatbot
A simple AI chatbot built using Python and Groq API that generates concise, single-line answers to user queries.

sample2.py – Multi-Turn Chatbot
A conversational AI chatbot built using Python and Groq API that supports multi-turn conversations by maintaining chat history and contextual responses.

sample3.py – Step-by-Step Math Assistant
An AI-powered Math Assistant built using Python and Groq API that solves mathematical problems step by step with brief explanations and final answers.

## Project Structure

```text
python-groq-ai-chatbot/
│
|__ sample3.py
├── sample2.py
|__ sample.py
├── .env
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd python-groq-ai-chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Required Libraries

```bash
pip install groq python-dotenv
```

### 5. Configure API Key

Create a `.env` file in your project folder.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### 6. Run the Project

```bash
python sample2.py
```

## Example Output

```text
>>> explain variables

Variables are names used to store data in Python.
Example: age = 21
Here, age is a variable storing the value 21.

>>> explain loops

Loops are used to repeat a block of code.
Python has for loops and while loops.
They help reduce repetitive code.

>>> exit
```

## How It Works

1. `load_dotenv()` loads the API key from the `.env` file.
2. `Groq()` creates a Groq API client.
3. `messages` stores the system instructions and conversation history.
4. `while True` keeps the chatbot running.
5. `messages.append()` adds user questions and AI responses.
6. `client.chat.completions.create()` sends the conversation to the AI model.
7. `resp.choices[0].message.content` retrieves the AI response.

## Learning Outcomes

- Python programming fundamentals.
- Working with APIs.
- Generative AI integration.
- Chatbot development.
- Conversation history management.
- Environment variable management.

## Future Improvements

- Add a graphical user interface.
- Support Telugu and English conversations.
- Add voice input and output.
- Add chat history storage.

## Author

Created as part of my Generative AI learning journey.

**Project:** Python AI Chatbot using Groq API

**Domain:** Generative AI | Python | Large Language Models
=======
# ADVANCED-RAG-and-QUERY-TRANSFORMATION
An Advanced Retrieval-Augmented Generation (RAG) system built using Python, LangChain, Groq LLM, Sentence Transformers, and Qdrant. Implements multiple query transformation and retrieval strategies, including Query Rewriting, Step-Back Prompting, Query Decomposition, Multi-Query Retrieval, RAG Fusion (Reciprocal Rank Fusion)
>>>>>>> 73b4458d38c38dd1533dd7acccc933ad18af083e
