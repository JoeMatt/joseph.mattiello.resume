"""Check both release assets, including the clickable link in the resume."""

from pathlib import Path
from pypdf import PdfReader
import yaml

resume = PdfReader("output/resume.pdf")
portfolio = PdfReader("output/portfolio.pdf")
url = yaml.safe_load(Path("resume.yaml").read_text())["contact"]["portfolio"]
links = [
    a.get_object().get("/A", {}).get("/URI") for a in resume.pages[0].get("/Annots", [])
]
if url not in links or not url.endswith("/releases/latest/download/portfolio.pdf"):
    raise ValueError("Missing latest portfolio download on resume page one")
if len(portfolio.pages) != 6 or any(
    not page.images or not page.extract_text() for page in portfolio.pages
):
    raise ValueError("Expected six illustrated portfolio pages")
