from datetime import datetime


def generate_markdown(sector, analysis):

    date = datetime.now().strftime("%Y-%m-%d")

    report = f"""
# {sector.title()} Sector Trade Opportunity Report

Generated on: {date}

---

{analysis}

---

### Disclaimer
This report is AI-generated and for informational purposes only.
"""

    return report