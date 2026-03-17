from fastapi import APIRouter, Depends
from app.services.search_service import search_sector_news
from app.services.ai_service import analyze_market
from app.services.report_generator import generate_markdown
from app.security.auth import verify_api_key

router = APIRouter()


@router.get("/analyze/{sector}")
async def analyze_sector(
    sector: str,
    api_key: str = Depends(verify_api_key)
):

    # Step 1: Collect sector news
    news = search_sector_news(sector)

    # Step 2: AI analysis
    analysis = analyze_market(sector, news)

    # Step 3: Generate markdown report
    report = generate_markdown(sector, analysis)

    return {
        "sector": sector,
        "market_data": news,
        "report": report
    }