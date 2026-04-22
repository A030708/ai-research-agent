"""
Citation Agent — Generates properly formatted academic citations.
Supports IEEE and APA formats.
"""

def format_ieee_citation(papers: list) -> str:
    """Generate IEEE format references from paper metadata."""
    references = []
    for i, paper in enumerate(papers, 1):
        authors = paper.get("authors", [])
        # IEEE format: first 3 authors, then et al.
        if len(authors) > 3:
            author_str = ", ".join(authors[:3]) + " et al."
        else:
            author_str = ", ".join(authors)
        
        title = paper["title"]
        year = paper.get("published", "")[:4]
        url = paper.get("url", "")
        
        ref = f'[{i}] {author_str}, "{title}," arXiv preprint, {year}. [Online]. Available: {url}'
        references.append(ref)
    
    return "\n".join(references)

def format_apa_citation(papers: list) -> str:
    """Generate APA format references from paper metadata."""
    references = []
    for paper in papers:
        authors = paper.get("authors", [])
        if len(authors) > 3:
            author_str = ", ".join(authors[:3]) + ", et al."
        else:
            author_str = ", ".join(authors)
        
        title = paper["title"]
        year = paper.get("published", "")[:4]
        url = paper.get("url", "")
        
        ref = f'{author_str} ({year}). {title}. arXiv preprint. {url}'
        references.append(ref)
    
    # Sort alphabetically by first author (APA convention)
    references.sort()
    return "\n".join(references)

def format_citations(papers: list, style: str = "IEEE") -> str:
    """Format citations in the requested style."""
    if style.upper() == "APA":
        return format_apa_citation(papers)
    return format_ieee_citation(papers)

if __name__ == "__main__":
    papers = [
        {"title": "Deep Learning in Medical Imaging", "authors": ["John Smith", "Jane Doe", "Bob Wilson", "Alice Brown"], "published": "2024-01-15", "url": "http://arxiv.org/abs/2401.12345"},
        {"title": "AI for Drug Discovery", "authors": ["Tom Lee"], "published": "2023-06-20", "url": "http://arxiv.org/abs/2306.54321"},
    ]
    print("=== IEEE ===")
    print(format_ieee_citation(papers))
    print("\n=== APA ===")
    print(format_apa_citation(papers))