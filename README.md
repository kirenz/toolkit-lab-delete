# Gradio + Gemini Examples

![Python Version](https://img.shields.io/badge/python-3.12+-blue.svg)
![uv](https://img.shields.io/badge/uv-managed-430f8e.svg?style=flat&logo=python&logoColor=white)
![Gradio Version](https://img.shields.io/badge/gradio-6.0+-orange.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

This repository contains practical Gradio examples that demonstrate how to build interactive web interfaces for AI applications using Google's Gemini API. From simple API testing to full-featured chatbots with conversation memory, these examples showcase the power of combining Gradio's intuitive UI framework with Google's advanced language models.

[Gradio](https://www.gradio.app/) is a Python framework that enables you to create interactive web applications for machine learning and AI without frontend knowledge. The examples in this repository demonstrate both fundamental concepts and practical implementations.

>[!WARNING]
>This project uses Gradio version 6.0 or higher and requires Python 3.12+.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Overview of Examples](#overview-of-examples)
- [Configuring Gemini API](#configuring-gemini-api)
- [Running the Applications](#running-the-applications)
- [What to Expect](#what-to-expect)
- [Troubleshooting](#troubleshooting)
- [Additional Resources](#additional-resources)
- [License](#license)

## Prerequisites

- [uv](https://github.com/astral-sh/uv) installed (manages dependencies and virtual environment)
- A Google API key from [Google AI Studio](https://aistudio.google.com/api-keys)
- Python 3.12 or higher (automatically managed by uv)

## Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/kirenz/gradio-gemini.git
   ```

2. Change into the project directory:

   ```bash
   cd gradio-gemini
   ```

3. Install dependencies (this also creates the virtual environment):

   ```bash
   uv sync
   ```

4. Open the project in your code editor, such as VS Code.

## Overview of Examples

### 1. API Verification

- **`test/gemini_api.py`** - Verify your Gemini API setup
  - Loads a Gemini client and sends a single test prompt
  - Confirms that your API key is configured correctly
  - Ideal first step before building interactive applications
  - Demonstrates basic API usage without a UI

### 2. Interactive Chatbot

- **`chatbot.py`** - Full-featured Gradio chatbot connected to Gemini
  - Provides a complete chat interface with Gradio's ChatInterface
  - Calls Gemini for every user message
  - Shows real-time interaction with the AI model
  - Demonstrates basic streaming responses

### 3. Chatbot with Memory

- **`chatbot_memory.py`** - Enhanced chatbot with conversation memory
  - Maintains conversation context across multiple turns
  - Concatenates roles and messages before sending to Gemini
  - Provides a more natural, context-aware chat experience
  - Shows how to implement stateful conversations

## Configuring Gemini API

All examples require a `.env` file with your API key:

1. Rename the `.example.env` file to `.env`.

2. Get your free API key from [Google AI Studio](https://aistudio.google.com/api-keys).

3. Add your API key:
   ```
   GEMINI_API_KEY=YourApiKeyHere
   ```

**Important:** The `.env` file is already included in `.gitignore` and will **not** be committed to the repository, keeping your key private.



## Running the Applications

All examples can be started directly using uv. Always run these commands from the project directory; uv automatically handles the virtual environment.

>[!WARNING]
>Only run one Gradio app at a time. To stop a running app, switch to the terminal and press `Ctrl + C` (macOS/Linux/Windows). Only then execute the next `uv run` command.

**Verify Gemini API setup**

```bash
uv run test/gemini_api.py
```

**Launch the basic chatbot**

```bash
uv run chatbot.py
```

**Launch the chatbot with memory**

```bash
uv run chatbot_memory.py
```

## What to Expect

After starting a Gradio application:

1. **Local Server**: Gradio automatically starts a local web server (default port 7860)
2. **Browser Access**: The URL will be displayed in the terminal (e.g., `http://127.0.0.1:7860`)
3. **Auto-Open**: In most cases, a browser tab opens automatically
4. **Interactive UI**: You'll see a web-based interface for chatting with the AI
5. **Live Interaction**: Type messages and receive AI-generated responses in real-time
6. **Restart Required**: Code changes require restarting the app to take effect

### Understanding the Examples

- **API Test (`test/gemini_api.py`)**:
  - Command-line only, no web interface
  - Prints the AI response directly to the terminal
  - Quick way to verify your setup

- **Basic Chatbot (`chatbot.py`)**:
  - Web-based chat interface
  - Each message is independent (no conversation history)
  - Fast and simple implementation

- **Chatbot with Memory (`chatbot_memory.py`)**:
  - Web-based chat interface with conversation history
  - AI remembers previous messages in the conversation
  - More context-aware and natural interactions
  - Better for extended conversations

## Troubleshooting

### Port Already in Use

**Problem**: `OSError: [Errno 48] Address already in use`

**Solution**:
- Another Gradio app is still running. Stop it with `Ctrl + C`
- Or start on a different port by modifying the code:
  ```python
  demo.launch(server_port=7861)
  ```

### Gemini API Errors

**Problem**: `AuthenticationError` or `API key not found`

**Solution**:
- Verify that the `.env` file exists in the project root directory
- Ensure the API key is entered correctly (without quotation marks)
- Check that your API key is active in Google AI Studio
- Confirm the variable name is `GEMINI_API_KEY` (not `GOOGLE_API_KEY`)

### Python Version Issues

**Problem**: Wrong Python version being used

**Solution**:
- `uv` automatically manages the correct Python version (3.12+)
- If problems persist: run `uv sync` again

### Missing Dependencies

**Problem**: `ModuleNotFoundError`

**Solution**:
```bash
uv sync
```

### Rate Limit Errors

**Problem**: `429 Too Many Requests` from Gemini API

**Solution**:
- Free API keys have rate limits
- Wait a moment before sending more requests

## Additional Resources

- [Official Gradio Documentation](https://www.gradio.app/docs/)
- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [Google GenAI Python SDK](https://github.com/googleapis/python-genai)
- [uv Package Manager](https://github.com/astral-sh/uv)

