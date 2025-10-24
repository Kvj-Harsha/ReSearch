# agents/summarizer_agent.py
from groq import Groq

client = Groq(api_key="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")

class SummarizerAgent:
    def summarize(self, abstract):
        prompt = (
            f"Summarize this research abstract into four sections:\n"
            f"Problem, Method, Results, and Limitations.\n\nAbstract:\n{abstract}"
        )
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            # --- ADD THIS LINE ---
            max_tokens=1024  # Prevents runaway generation
        )
        return response.choices[0].message.content