# agents/planner_agent.py
from groq import Groq

client = Groq(api_key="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")

class PlannerAgent:
    def plan(self, user_input):
        """
        Extracts key concepts and keywords from the user query
        to improve retrieval precision and minimize hallucinations.
        """
        prompt = (
            f"Extract the most relevant keywords and key phrases from the following research query.\n"
            f"Return only concise search terms (comma-separated) that best represent the topic.\n\n"
            f"Query: {user_input}"
        )

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            # --- ADD THIS LINE ---
            max_tokens=100  # Keywords don't need many tokens
        )

        keywords = response.choices[0].message.content.strip()
        print(f"🧩 Extracted Keywords: {keywords}")
        return keywords