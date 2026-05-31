import os
from openai import OpenAI
import google.generativeai as genai
from loguru import logger
# import anthropic  # Optional alternative

class AIHealer:
    def __init__(self, provider="openai"):
        self.provider = provider
        self.client = None
        
        if provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if api_key:
                self.client = OpenAI(api_key=api_key)
        elif provider == "gemini":
            api_key = os.getenv("GEMINI_API_KEY")
            if api_key:
                genai.configure(api_key=api_key)
                self.client = genai.GenerativeModel('gemini-pro')

    def generate_fix(self, bug_report: str, code_snippet: str):
        """Sends bug info to AI and gets a fix suggestion."""
        logger.info(f"Generating fix using {self.provider} for bug: {bug_report[:50]}...")
        if not self.client:
            return "Error: AI API client not initialized. Please set OPENAI_API_KEY environment variable."

        prompt = f"""
        You are an AI specialized in software reliability. 
        Predicted Bug: {bug_report}
        Code Snippet:
        ```python
        {code_snippet}
        ```
        
        Provide a .patch format fix or a corrected version of the code snippet.
        Only return the code/patch without extra explanation.
        """

        try:
            if self.provider == "openai":
                response = self.client.chat.completions.create(
                    model="gpt-4",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.2
                )
                return response.choices[0].message.content
            elif self.provider == "gemini":
                response = self.client.generate_content(prompt)
                return response.text
        except Exception as e:
            return f"AI Generation Failed ({self.provider}): {str(e)}"

# Mock healer for testing without API keys
class MockHealer:
    def generate_fix(self, bug_report: str, code_snippet: str):
        return f"# AI SUGGESTED FIX FOR: {bug_report}\n# [Corrected Logic Here]\n{code_snippet}"

def get_healer():
    provider = os.getenv("AI_PROVIDER", "openai").lower()
    if provider == "gemini" and os.getenv("GEMINI_API_KEY"):
        return AIHealer(provider="gemini")
    if os.getenv("OPENAI_API_KEY"):
        return AIHealer(provider="openai")
    return MockHealer()
