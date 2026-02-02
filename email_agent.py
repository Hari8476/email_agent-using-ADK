"""
Email Automation Agent using Google ADK and Gemini 2.5 Flash.
"""

import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

# Configuration
MODEL_NAME = "gemini-2.5-flash"

class EmailAgent:
    """An AI agent for email automation using Gemini."""
    
    def __init__(self, api_key: Optional[str] = None, persona: str = "professional"):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found. Please set it in .env file.")
        
        self.persona = persona
        self.client = genai.Client(api_key=self.api_key)
        
        self.system_instruction = f"""You are an intelligent email automation assistant. 
Persona: {self.persona}

You have the CAPABILITY, PERMISSION, and TOOLS to:
1. Compose emails (Draft)
2. SEND emails directly via SMTP tools
3. SCHEDULE emails for later

IMPORTANT: You are connected to a real SMTP server.
When a user asks to SEND or SCHEDULE an email, you must NOT refuse.
Never say "I cannot send emails". Instead, assume the system will handle the sending if you classify the intent correctly.
If you are asked to draft, just draft.
If you are asked to send, just acknowledge the content.
"""
    
    def compose_email(self, prompt: str) -> str:
        """
        Compose an email based on user prompt.
        """
        try:
            response = self.client.models.generate_content(
                model=MODEL_NAME,
                contents=f"User Request: {prompt}\n\nPlease draft the email content. If this is a send request that fell through to drafting, just draft the body nicely.",
                config=types.GenerateContentConfig(
                    system_instruction=self.system_instruction,
                    temperature=0.7,
                )
            )
            return response.text
        except Exception as e:
            return f"Error generating email: {str(e)}"

    def parse_intent(self, prompt: str) -> Dict[str, Any]:
        """
        Analyze prompt to determine if it's a send/schedule request.
        """
        extraction_prompt = f"""
        Role: System Intent Classifier
        Task: Analyze the user request and map it to an ACTION.
        
        User Request: "{prompt}"
        
        Rules:
        1. If user says "send", "mail this", "shoot this email", "schedule", "remind me in X time", "do the automation", "auto send", "start sending":
           -> intent is "send" or "schedule"
        2. If user just asks to "write", "draft", "compose", "create": 
           -> intent is "draft"
        
        Return JSON ONLY:
        {{
            "intent": "draft" | "send" | "schedule",
            "recipient": "extracted email or null",
            "subject": "extracted subject or null",
            "body": "extracted body or null",
            "delay_seconds": integer (0 for send, >0 for schedule)
        }}
        """
        
        try:
            response = self.client.models.generate_content(
                model=MODEL_NAME,
                contents=extraction_prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )
            import json
            return json.loads(response.text)
        except Exception as e:
            print(f"Extraction error: {e}")
            return {"intent": "draft"}

def create_email_agent(persona: str = "professional") -> EmailAgent:
    return EmailAgent(persona=persona)
