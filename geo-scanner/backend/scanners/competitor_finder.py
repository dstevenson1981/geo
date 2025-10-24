"""
Find competitors using web search and AI
"""
import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")


class CompetitorFinder:
    @staticmethod
    async def find_competitors(brand_name: str, description: str, num_competitors: int = 5) -> list:
        """Find top competitors using AI"""
        
        prompt = f"""Who are the competitors of {brand_name}?

Website: {brand_name}
Description: {description}

Find {num_competitors} direct competitors for this business. Return as JSON:

[
  {{"name": "Company Name", "url": "https://website.com", "reason": "Why they compete"}},
  ...
]

Return ONLY the JSON array, no other text."""

        try:
            response = openai.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are a competitive intelligence analyst. Find direct competitors for the given business. Return only valid JSON with real companies and their websites."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            import json
            competitors_text = response.choices[0].message.content.strip()
            # Remove markdown code blocks if present
            if competitors_text.startswith("```"):
                competitors_text = competitors_text.split("```")[1]
                if competitors_text.startswith("json"):
                    competitors_text = competitors_text[4:]
            
            competitors = json.loads(competitors_text)
            return competitors
        except Exception as e:
            print(f"Error finding competitors: {str(e)}")
            return []



