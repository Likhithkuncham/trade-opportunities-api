from google import genai
import os
from dotenv import load_dotenv

# load environment variables
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def analyze_market(sector, news_data):

    prompt = f"""
You are a financial market analyst.

Analyze the Indian {sector} sector using the following information:

{news_data}

Create a structured report with:

1. Market Overview
2. Opportunities
3. Risks
4. Future Outlook
5. Trade Insights

Return the response in markdown format.
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"AI analysis failed: {str(e)}"