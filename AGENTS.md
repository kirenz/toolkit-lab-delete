# AGENTS.md

## Project Overview

This is a learning project for first steps with the Gemini API in Gradio applications. It includes several example scripts demonstrating different functionalities using Gemini models.

## Technology Stack

- **Python 3.12+** - Programming language
- **Gradio 6.1.0** - Python framework for rapid UI development of ML/AI applications
- **Google Gemini API** - AI model for conversational applications

## Prerequisites

- Python 3.12 or higher
- Google Gemini API key
- uv package manager

## Package Management

This project uses **uv** as the package manager.

**Project Setup:**
```bash
uv sync
```

**Installing Packages:**
```bash
uv add <package_name>
```

**Running Scripts:**
```bash
uv run <filename>.py
```

## Example Scripts

### chatbot.py
Basic Gemini chatbot implementation using Gradio Blocks and Components.

### chatbot_memory.py
Advanced chatbot with conversation memory and context management.

## Code Style

- Use comments for learning purposes
- Keep the code simple and well-documented
- Each file should function as a standalone example
- Follow Python best practices and PEP 8 guidelines

## Learning Objectives

- Understand the basics of how to use Gemini in Gradio (not the Interface but the Blocks and Components)
- Learn to build interactive AI applications with Gradio
- Explore conversation memory and state management