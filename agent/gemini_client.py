"""Gemini API client for the trade agent."""
import google.generativeai as genai
from typing import Optional
from .prompts import build_system_prompt


class GeminiAgent:
    """Conversational agent powered by Google Gemini."""
    
    def __init__(self, api_key: str, model_name: str = "gemini-2.5-flash"):
        """Initialize the Gemini agent.
        
        Args:
            api_key: Google AI API key
            model_name: Gemini model to use
        """
        genai.configure(api_key=api_key)
        self.model_name = model_name
        self.model = None
        self.chat = None
        self.profile = None
    
    def set_persona(self, profile) -> None:
        """Configure the agent with a trader persona.
        
        Args:
            profile: TraderProfile instance
        """
        self.profile = profile
        system_prompt = build_system_prompt(profile)
        
        # Create model with system instruction
        self.model = genai.GenerativeModel(
            model_name=self.model_name,
            system_instruction=system_prompt
        )
        
        # Start a new chat session
        self.chat = self.model.start_chat(history=[])
    
    def send_message(self, message: str) -> str:
        """Send a message and get a response.
        
        Args:
            message: User's message
            
        Returns:
            Agent's response text
        """
        if not self.chat:
            return "Error: Persona not set. Please initialize the agent with a trader profile first."
        
        try:
            response = self.chat.send_message(message)
            return response.text
        except Exception as e:
            return f"Error communicating with Gemini: {str(e)}"
    
    def get_profile_summary(self) -> str:
        """Get a summary of the current trader profile."""
        if not self.profile:
            return "No profile loaded."
        return str(self.profile)
