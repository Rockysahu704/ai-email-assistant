# agents.py
from crewai import Agent
import os
from dotenv import load_dotenv


load_dotenv()

content_agent = Agent(
    role="Email Content Creator",
    goal="Generate email subject and content",
    backstory="Expert in writing professional emails",
    llm="groq/llama-3.3-70b-versatile"
)

formatter_agent = Agent(
    role="Email Formatter",
    goal="Format email content properly",
    backstory="Expert in structuring emails",
    llm="groq/llama-3.3-70b-versatile"
)

sender_agent = Agent(
    role="Email Sender",
    goal="Send email to recipients",
    backstory="Handles SMTP email sending",
    llm="groq/llama-3.3-70b-versatile"
)