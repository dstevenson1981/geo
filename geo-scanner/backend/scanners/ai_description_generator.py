"""
AI Description Generator
Scrapes company websites and uses OpenAI GPT-4 to generate business descriptions
"""
import requests
from bs4 import BeautifulSoup
from openai import OpenAI
import os
from typing import Optional
import re
from urllib.parse import urljoin, urlparse
import time

class AIDescriptionGenerator:
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    @staticmethod
    async def generate_description(brand_name: str, website_url: str, industry_hints: str = "") -> str:
        """Generate AI-powered business description from website content"""
        generator = AIDescriptionGenerator()
        return await generator._generate_description(brand_name, website_url, industry_hints)
    
    async def _generate_description(self, brand_name: str, website_url: str, industry_hints: str = "") -> str:
        """Main method to generate description"""
        try:
            # Step 1: Scrape website content
            scraped_content = await self._scrape_website(website_url)
            
            if not scraped_content:
                return f"{brand_name} is a company with a website at {website_url}. Please provide more details about your business."
            
            # Step 2: Generate description using OpenAI
            description = await self._generate_with_openai(website_url, scraped_content, industry_hints)
            
            return description
            
        except Exception as e:
            print(f"Error generating description: {str(e)}")
            return f"Unable to generate description for {brand_name}. Please provide a manual description of your business."
    
    async def _scrape_website(self, url: str) -> str:
        """Scrape website content with error handling"""
        try:
            # Ensure URL has protocol
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            # Add timeout and retry logic
            response = self.session.get(url, timeout=10, allow_redirects=True)
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            
            # Extract key content
            content_parts = []
            
            # Get title
            title = soup.find('title')
            if title:
                content_parts.append(f"Title: {title.get_text().strip()}")
            
            # Get meta description
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            if meta_desc and meta_desc.get('content'):
                content_parts.append(f"Meta Description: {meta_desc.get('content').strip()}")
            
            # Get H1 tags
            h1_tags = soup.find_all('h1')
            for h1 in h1_tags[:3]:  # Limit to first 3
                text = h1.get_text().strip()
                if text:
                    content_parts.append(f"H1: {text}")
            
            # Get H2 tags
            h2_tags = soup.find_all('h2')
            for h2 in h2_tags[:5]:  # Limit to first 5
                text = h2.get_text().strip()
                if text:
                    content_parts.append(f"H2: {text}")
            
            # Get paragraphs
            paragraphs = soup.find_all('p')
            for p in paragraphs[:10]:  # Limit to first 10 paragraphs
                text = p.get_text().strip()
                if text and len(text) > 20:  # Only meaningful paragraphs
                    content_parts.append(f"Paragraph: {text}")
            
            # Get list items
            lists = soup.find_all(['ul', 'ol'])
            for ul in lists[:3]:  # Limit to first 3 lists
                items = ul.find_all('li')
                for li in items[:5]:  # Limit to first 5 items per list
                    text = li.get_text().strip()
                    if text:
                        content_parts.append(f"List Item: {text}")
            
            # Combine all content
            scraped_content = "\n".join(content_parts)
            
            # Clean up content
            scraped_content = re.sub(r'\s+', ' ', scraped_content)  # Remove extra whitespace
            scraped_content = scraped_content.strip()
            
            # Limit content length to avoid token limits
            if len(scraped_content) > 3000:
                scraped_content = scraped_content[:3000] + "..."
            
            return scraped_content
            
        except requests.exceptions.Timeout:
            print(f"Timeout error scraping {url}")
            return ""
        except requests.exceptions.ConnectionError:
            print(f"Connection error scraping {url}")
            return ""
        except requests.exceptions.HTTPError as e:
            print(f"HTTP error scraping {url}: {e}")
            return ""
        except Exception as e:
            print(f"Error scraping {url}: {str(e)}")
            return ""
    
    async def _generate_with_openai(self, url: str, scraped_content: str, industry_hints: str = "") -> str:
        """Generate description using OpenAI GPT-4"""
        try:
            # Prepare prompt
            prompt = f"""Based on this website content, write a 2-3 sentence description of what this company does, their target audience, and their main offerings. Be specific and factual.

Website: {url}
Content: {scraped_content}"""

            if industry_hints:
                prompt += f"\n\nAdditional context: {industry_hints}"
            
            # Call OpenAI API
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert business analyst. Write clear, concise, and factual business descriptions based on website content. Focus on what the company does, who they serve, and their main value proposition."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=200,
                temperature=0.3
            )
            
            description = response.choices[0].message.content.strip()
            
            # Clean up the description
            description = re.sub(r'\s+', ' ', description)  # Remove extra whitespace
            description = description.strip()
            
            return description
            
        except Exception as e:
            print(f"Error calling OpenAI API: {str(e)}")
            return f"Unable to generate AI description. Please provide a manual description of your business."