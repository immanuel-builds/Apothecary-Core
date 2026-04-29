import os
from groq import Groq

class GroqService:
    def __init__(self):
        # We assume the key is in environment variables
        self.api_key = os.getenv("GROQ_API_KEY")
        if self.api_key:
            self.client = Groq(api_key=self.api_key)
        else:
            self.client = None

    def explain_interaction(self, drug_a, drug_b, mechanism, severity):
        if not self.client:
            return "AI Explanation unavailable: No Groq API Key found."

        prompt = f"""
        Act as a senior clinical pharmacologist.
        Explain the following drug-drug interaction in a structured, concise way for a medical professional:
        - Drugs: {drug_a} + {drug_b}
        - Mechanism: {mechanism}
        - Severity: {severity}

        Format the output as follows:
        1. CLINICAL SIGNIFICANCE: (1 sentence)
        2. PATHWAY: (How they interact)
        3. RECOMMENDATION: (What the doctor should do)

        DO NOT invent new medical facts. Stick to the provided mechanism.
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama3-70b-8192",
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            return f"AI Explanation error: {str(e)}"

    def validate_consistency(self, mechanism, severity):
        if not self.client:
            return None

        prompt = f"""
        Check if this pharmacological interaction data is internally consistent:
        - Mechanism: {mechanism}
        - Assigned Severity: {severity}

        If they are inconsistent (e.g., severe mechanism but low severity), explain why.
        If consistent, reply with 'CONSISTENT'.
        """

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama3-8b-8192",
            )
            return chat_completion.choices[0].message.content
        except:
            return None
