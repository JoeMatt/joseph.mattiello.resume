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

pages = portfolio.pages
if len(pages) != 11 or len(portfolio.outline) != 11:
    raise ValueError("Expected ten projects and a bookmarked index")
if "Project index" not in pages[-1].extract_text():
    raise ValueError("Missing project index")
for i, page in enumerate(pages):
    if i < 10 and (not page.images or not page.extract_text()):
        raise ValueError(f"Missing illustration or text on page {i + 1}")
    destinations = [
        a.get_object()["/Dest"][0].idnum
        for a in page.get("/Annots", [])
        if "/Dest" in a.get_object()
    ]
    expected = pages[:10] if i == 10 else [pages[-1]]
    if destinations != [target.indirect_reference.idnum for target in expected]:
        raise ValueError(f"Broken project navigation on page {i + 1}")
