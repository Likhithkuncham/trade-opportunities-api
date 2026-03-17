import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def analyze_market(sector, news_data):

    prompt = f"""
    You are a financial market analyst.

    Analyze the Indian {sector} sector using the following information:

    {news_data}

    Provide:
    - Market Overview
    - Opportunities
    - Risks
    - Future Outlook
    - Trade Insights
    """

    response = model.generate_content(prompt)

    return response.text