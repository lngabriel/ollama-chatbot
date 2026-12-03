# Ollama Chatbot

A simple Python chatbot running a local LLM with Ollama. 

## Technologies

- Python
- Ollama
- OpenAI SDK
- Qwen 2.5 (3B parameters)

## Features

- Interactive terminal chatbot
- Conversation history and context
- Local inference without API costs

## Installation

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Install Ollama:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Download and run the model:

```bash
ollama run qwen2.5:3b
```

Type `/bye` to exit the Ollama interactive session.

## Usage

Make sure Ollama is running and execute:

```bash
python3 chatbot.py
```

Type `quit` to end the conversation.