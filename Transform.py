import re
import pandas as pd

def clean_text(text: str) -> str:
    """Remove non-ASCII characters and normalize spaces."""
    text = text.encode("ascii", "ignore").decode()
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def transform_pdf(text: str) -> pd.DataFrame:
    """
    Transform raw PDF text into a structured Pandas DataFrame
    with columns ready for SQL Server insert.
    """
    cleaned_text = clean_text(text)

    # Split into lines
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    # Extract structured fields
    title = lines[0] if lines else "Untitled"
    summary = " ".join(lines[1:5]) if len(lines) > 4 else cleaned_text[:300]
    keywords = list(set(re.findall(r"\b[A-Z][a-zA-Z]{3,}\b", cleaned_text)))[:10]
    body = " ".join(lines[5:]) if len(lines) > 5 else cleaned_text

    # Convert to DataFrame (each PDF = 1 row)
    df = pd.DataFrame([{
        "title": title,
        "summary": summary,
        "keywords": ", ".join(keywords) if keywords else "None",
        "body": body
    }])

    return df
