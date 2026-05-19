from llm.client import call_llm
from utils.json_parser import extract_json

class DomainAnalyzer:

    def analyze(self, chunks):

        context = "\n\n".join(chunks[:10])

        prompt = f"""
Analyze the following knowledge base context.

Identify:
- chatbot domain
- business purpose
- supported workflows
- user intents

Return concise JSON ONLY:

{{
  "domain": "...",
  "purpose": "...",
  "workflows": ["..."],
  "intents": ["..."]
}}

KB:
{context}
"""

        response = call_llm(prompt)
        return extract_json(response)