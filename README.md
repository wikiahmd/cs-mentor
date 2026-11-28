# CS Mentor – AI Computer Science Tutor

## Project Overview

CS Mentor is a domain-specific AI chatbot designed to assist Computer Science students in understanding programming, databases, artificial intelligence, algorithms and other technical concepts.

## Technologies Used

- Python
- Streamlit
- Groq API
- GPT-OSS 120B
- Prompt Engineering
- GitHub

## System Prompt Design

The chatbot uses a structured system prompt to define its role, audience, expertise, domain restrictions and response style. It is instructed to politely decline unrelated questions and prioritize educational explanations.

## Model Configuration

| Parameter | Value |
|---|---|
| Temperature | 0.3 |
| Maximum completion tokens | 2048 |

A low temperature was selected to encourage consistent technical explanations. The completion token limit balances response detail with resource consumption.

## Features

- Domain-specific conversations
- Multi-turn conversation history
- Off-topic question handling
- API error handling
- Conversation reset functionality
- Web-based chat interface

## Running Locally

Install the project dependencies using `pip install -r requirements.txt`.

Create `.streamlit/secrets.toml` and configure your Groq API key and model.

Start the application using `streamlit run app.py`.

## Limitations

The chatbot may occasionally generate inaccurate information or fail to follow its domain restrictions. Conversation history is retained within the current session and is not permanently stored.

## Live Demo

Insert deployed Streamlit application link here.