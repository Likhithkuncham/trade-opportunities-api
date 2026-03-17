import requests
import xml.etree.ElementTree as ET


def search_sector_news(sector: str):

    url = f"https://news.google.com/rss/search?q={sector}+sector+India&hl=en-IN&gl=IN&ceid=IN:en"

    try:
        response = requests.get(url)
        root = ET.fromstring(response.content)

        news = []

        for item in root.findall(".//item")[:5]:
            title = item.find("title").text
            news.append(title)

        return news

    except Exception as e:
        return [f"Error fetching news: {str(e)}"]