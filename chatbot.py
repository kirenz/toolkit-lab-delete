"""
Gradio Chatbot with Google Gemini - Interactive AI Conversations.

This script demonstrates how to build a simple chatbot interface using
Gradio's Components API with gr.Blocks() and Google's Gemini model.

=== What is Google Gemini? ===
Gemini is Google's multimodal AI model.
It can:
- Understand and generate text
- Analyze images (multimodal)
- Write and explain code
- Answer questions
- Create creative texts

=== The google-genai Package ===
The `google-genai` package is the official Python library
for Google's generative AI models. It provides:
- Simple client creation with API key
- Synchronous and asynchronous calls
- Configurable generation parameters
- Streaming support for long responses

=== Getting an API Key ===
1. Visit https://aistudio.google.com/
2. Sign in with a Google account
3. Create an API key under "Get API key"
4. Save the key in a .env file as GEMINI_API_KEY=...

=== Chatbot Architecture ===
The chatbot consists of:
1. Message history display (gr.Chatbot component)
2. User input field (gr.Textbox)
3. Send button (gr.Button)
4. Event handlers for user interactions
"""

import gradio as gr  # Gradio framework for web interface
from dotenv import load_dotenv  # Loads variables from .env file
from google import genai  # Google GenAI Client
from google.genai import types  # Data types for configuration


# ============================================================================
# Configuration and Initialization
# ============================================================================
# Initialization should happen ONCE at startup, not with every function call.
# This saves resources and speeds up responses.
# ============================================================================

# --- Load environment variables ---
# load_dotenv() looks for a .env file in the current directory
# and loads all variables as environment variables.
# This is safer than having API keys directly in code.
load_dotenv()

# --- Create client ---
# The client is the main object for API communication.
# It's created ONCE and then reused for all requests.
# The client manages:
# - Authentication with the API key
# - HTTP connections to the API
# - Retry logic on errors
client = genai.Client()

# --- Model as constant ---
# Defining the model as a constant makes it easy to
# switch between different models: https://ai.google.dev/gemini-api/docs/models
# - gemini-2.0-flash: Fast and cheap, good for most tasks
# - gemini-2.5-pro: More powerful, longer context
MODEL_NAME = "gemini-2.0-flash"


# ============================================================================
# Chatbot Response Function
# ============================================================================
# This function handles the chatbot logic:
# - Receives the user's message and conversation history
# - Sends the message to Gemini
# - Returns the updated conversation history with the bot's response
# ============================================================================

def respond(message, history):
    """
    Process user message and generate a response from Gemini.

    This function takes the user's message, sends it to the Gemini API,
    and returns the conversation history updated with the bot's response.

    The temperature parameter controls "creativity":
    - 0.0: Very deterministic, always similar answers
    - 0.5: Balanced (default in this example)
    - 1.0: Very creative, but sometimes unpredictable

    Use low temperature for factual questions, higher for creative tasks.

    Args:
        message: The user's current message (string)
        history: List of previous conversation messages
                 Format: [{"role": "user", "content": "..."},
                          {"role": "assistant", "content": "..."}, ...]

    Returns:
        Updated history list with the new exchange appended
    """
    # Send the user's message to the Gemini API
    # generate_content() is the main call for text generation
    # Parameters:
    # - model: Which model to use
    # - contents: The input text (can also be a list of messages)
    # - config: Optional configuration for generation
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=message,
        # GenerateContentConfig contains all generation parameters
        # Other options:
        # - max_output_tokens: Maximum response length
        # - top_p: Nucleus sampling parameter
        # - top_k: Top-K sampling parameter
        # - stop_sequences: Strings where generation should stop
        config=types.GenerateContentConfig(temperature=0.5)
    )

    # Extract the generated text from the response
    # response.text gets the generated text
    # The full response also contains metadata like token counts
    bot_message = response.text

    # Append the new exchange to the conversation history
    # In Gradio 6, each message is a dictionary with 'role' and 'content'
    # - role: Either "user" or "assistant"
    # - content: The actual message text
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": bot_message})

    return history


# ============================================================================
# Gradio User Interface
# ============================================================================
# We use gr.Blocks() for more flexibility.
# The UI shows:
# - Conversation history in a chatbot display
# - Input field for user messages
# - Send button to submit messages
# ============================================================================

with gr.Blocks(title="Gemini Chatbot") as demo:

    # --- Header ---
    # Brief explanation of what the app does
    gr.Markdown("# Gemini Chatbot")
    gr.Markdown("Ask Gemini a question and get AI-powered responses.")

    # --- Chatbot Display ---
    # gr.Chatbot() shows the conversation history
    # - height: Controls the display area size
    # - In Gradio 6, messages use dictionary format:
    #   {"role": "user"/"assistant", "content": "message text"}
    chatbot = gr.Chatbot(
        height=400,
        label="Conversation"
    )

    # --- Input Area ---
    # Use gr.Row() to arrange input field and button horizontally
    with gr.Row():
        # Textbox for user to type their message
        # - placeholder: Hint text shown in empty field
        # - scale=4: Takes up more space than the button
        # - container=False: Removes the border around the textbox
        msg_input = gr.Textbox(
            label="Your message",
            placeholder="Type your message here...",
            scale=4,
            container=False
        )

        # Button to submit the message
        # - scale=1: Smaller than the textbox
        submit_btn = gr.Button("Send", scale=1)

    # --- Event Handlers ---
    # We connect two events to the same function:
    # 1. Clicking the "Send" button
    # 2. Pressing Enter in the textbox (.submit())
    #
    # Both events:
    # - Call the respond() function
    # - Pass the current message and history as inputs
    # - Update the chatbot display with the new history
    # - Clear the input field after sending

    # Handle button click
    # The .then() method chains another action after the first completes
    submit_btn.click(
        respond,
        inputs=[msg_input, chatbot],
        outputs=[chatbot]
    ).then(
        # After responding, clear the input field
        # lambda returns empty string to reset the textbox
        lambda: "",
        outputs=[msg_input]
    )

    # Handle Enter key in textbox
    # .submit() is triggered when user presses Enter
    msg_input.submit(
        respond,
        inputs=[msg_input, chatbot],
        outputs=[chatbot]
    ).then(
        # Clear the input field after sending
        lambda: "",
        outputs=[msg_input]
    )


# ============================================================================
# Launch the Application
# ============================================================================
# launch() makes the app accessible at http://127.0.0.1:7860
# By default, it opens a browser window and starts a local server
# ============================================================================

demo.launch()
