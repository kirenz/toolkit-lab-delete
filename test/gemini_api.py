"""Minimal Gemini API example to verify your environment configuration."""

from google import genai
from dotenv import load_dotenv

# Load API credentials from a local .env file (GEMINI_API_KEY).
load_dotenv()

# Instantiate the Gemini client 
client = genai.Client()

# Make a simple content generation request
response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Hello, how are you",
)

print(response.text)
