from openai import OpenAI
client = OpenAI()

class SummarizerAgent:
    def summarize(self, abstract):
        prompt = f"Summarize this research abstract into: Problem, Method, Results, Limitations:\n\n{abstract}"
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.contentdont 
