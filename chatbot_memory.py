"""
Gradio Chatbot with Memory - Full Conversation Context.

This script demonstrates how to build a chatbot that remembers the entire
conversation history by sending all previous messages to Gemini with each request.

=== Difference from Simple Chatbot ===
The simple chatbot sends only the latest message to Gemini without context.
This memory-enabled chatbot sends the ENTIRE conversation history, allowing:
- Context-aware responses
- Follow-up questions
- References to earlier parts of the conversation
- More coherent multi-turn dialogues

=== How Memory Works ===
1. User sends a message
2. We combine ALL previous messages + the new message
3. Send the complete history to Gemini
4. Gemini generates a response based on full context
5. Add both user message and bot response to history
6. Repeat for next turn

=== Message Format Conversion ===
Gradio 6 uses: {"role": "user/assistant", "content": "..."}
Gemini expects: {"role": "user/model", "parts": [{"text": "..."}]}

We convert between these formats to maintain compatibility.

=== Performance Considerations ===
Sending full history uses more tokens and takes longer.
For very long conversations, consider:
- Summarizing older messages
- Limiting context window
- Using a sliding window of recent messages
"""

from collections.abc import Iterable  # For type checking
import gradio as gr  # Gradio framework for web interface
from dotenv import load_dotenv  # Loads variables from .env file
from google import genai  # Google GenAI Client
from google.genai import types  # Data types for configuration


# ============================================================================
# Configuration and Initialization
# ============================================================================
# Initialize the Gemini client once at startup for efficiency.
# ============================================================================

# --- Load environment variables ---
# load_dotenv() looks for a .env file in the current directory
# and loads all variables as environment variables.
# This is safer than having API keys directly in code.
load_dotenv()

# --- Create client ---
# The client is the main object for API communication.
# It's created ONCE and then reused for all requests.
# The client manages authentication, connections, and retries.
client = genai.Client()

# --- Model as constant ---
# Defining the model as a constant makes it easy to
# switch between different models:
# - gemini-2.0-flash: Fast and cheap, good for most tasks
# - gemini-2.5-pro: More powerful, longer context
MODEL_NAME = "gemini-2.0-flash"


# ============================================================================
# Helper Functions
# ============================================================================
# These utility functions handle format conversions between
# Gradio's message format and Gemini's expected format.
# ============================================================================

def _to_text(content):
    """
    Normalize Gradio message content into a plain string.

    Gradio messages can contain:
    - Simple strings: "Hello"
    - Complex content: [{"text": "Hello"}, {"text": "World"}]

    This function extracts all text parts and combines them.

    Args:
        content: Message content from Gradio (string or iterable)

    Returns:
        Plain text string extracted from the content
    """
    # If already a string, return as-is
    if isinstance(content, str):
        return content

    # If iterable (list/dict), extract text parts
    if isinstance(content, Iterable):
        parts = []
        for part in content:
            # Each part might be a dict with a "text" key
            text = part.get("text") if isinstance(part, dict) else None
            if text:
                parts.append(text)
        # Combine all text parts with newlines
        return "\n".join(parts)

    # Fallback for unexpected types
    return ""


def _convert_to_gemini_format(conversation):
    """
    Convert Gradio message format to Gemini's expected format.

    Gradio format:
        [{"role": "user", "content": "Hello"},
         {"role": "assistant", "content": "Hi there!"}]

    Gemini format:
        [{"role": "user", "parts": [{"text": "Hello"}]},
         {"role": "model", "parts": [{"text": "Hi there!"}]}]

    Key differences:
    - Gemini uses "model" instead of "assistant" for bot messages
    - Gemini wraps text in "parts" array with "text" objects

    Args:
        conversation: List of messages in Gradio format

    Returns:
        List of messages in Gemini format
    """
    gemini_messages = []

    for entry in conversation:
        # Get role, convert "assistant" to "model" for Gemini
        role = entry.get("role", "user")
        if role == "assistant":
            role = "model"

        # Extract and normalize the content text
        content = _to_text(entry.get("content", ""))

        # Create Gemini-format message
        gemini_messages.append({
            "role": role,
            "parts": [{"text": content}]
        })

    return gemini_messages


# ============================================================================
# Chatbot Response Function with Memory
# ============================================================================
# This function maintains conversation context by sending the full history
# to Gemini with each request.
# ============================================================================

def respond_with_memory(message, history):
    """
    Process user message with full conversation context and generate response.

    This function implements memory by:
    1. Combining previous history with the new user message
    2. Converting all messages to Gemini's format
    3. Sending the complete conversation to Gemini
    4. Returning updated history with the bot's response

    The key difference from the simple chatbot is that we send ALL previous
    messages, not just the latest one. This allows Gemini to:
    - Reference earlier parts of the conversation
    - Maintain consistent context
    - Answer follow-up questions correctly
    - Provide more coherent multi-turn responses

    Args:
        message: The user's current message (string)
        history: List of previous conversation messages
                 Format: [{"role": "user", "content": "..."},
                          {"role": "assistant", "content": "..."}, ...]

    Returns:
        Updated history list with the new exchange appended
    """
    # --- Build complete conversation ---
    # Add the new user message to the history
    # Note: We don't modify the original history yet,
    # we create a new list for sending to Gemini
    conversation = history + [{"role": "user", "content": message}]

    # --- Convert to Gemini format ---
    # Gemini expects a specific message structure
    # different from Gradio's format
    gemini_messages = _convert_to_gemini_format(conversation)

    # --- Send to Gemini API ---
    # Pass the entire conversation history as contents
    # This gives Gemini full context for generating the response
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=gemini_messages,
        # Optional: Configure generation parameters
        # Lower temperature for more consistent, context-aware responses
        config=types.GenerateContentConfig(temperature=0.5)
    )

    # --- Extract response text ---
    # response.text contains the generated reply
    bot_message = response.text

    # --- Update history ---
    # Add both the user message and bot response to history
    # This maintains the complete conversation for future turns
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": bot_message})

    return history


# ============================================================================
# Gradio User Interface
# ============================================================================
# We use gr.Blocks() for full control over the layout.
# The UI is similar to the simple chatbot but emphasizes memory capability.
# ============================================================================

with gr.Blocks(title="Gemini Chatbot with Memory") as demo:

    # --- Header ---
    # Explain the memory feature to users
    gr.Markdown("# Gemini Chatbot with Memory")
    gr.Markdown(
        "This chatbot remembers the entire conversation. "
        "Ask follow-up questions and refer to earlier messages!"
    )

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
    # Connect user interactions to the respond_with_memory function
    # Both button clicks and Enter key presses trigger the same logic:
    # 1. Send message with full history to Gemini
    # 2. Update chatbot display with response
    # 3. Clear input field

    # Handle button click
    # The .then() method chains another action after the first completes
    submit_btn.click(
        respond_with_memory,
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
        respond_with_memory,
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
# Start the Gradio web server
# The chatbot will maintain conversation context across all interactions
# ============================================================================

demo.launch()
