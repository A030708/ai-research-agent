"""
Researcher Agent — Fetches and summarizes relevant papers from arXiv.
Uses multi-query search for comprehensive research coverage.
"""
import os
import logging
from dotenv import load_dotenv
from tools.arxiv_tool import search_arxiv_multi

logger = logging.getLogger(__name__)
load_dotenv()

def research_topic(topic: str, num_papers: int = 15) -> list:
    """
    Research a topic by fetching papers from arXiv with multi-query search.
    Returns list of paper dicts with title, summary, published, url, authors.
    """
    logger.info(f"Researching: {topic} (max {num_papers} papers)")
    
    papers = search_arxiv_multi(topic, num_papers)
    
    paper_summaries = []
    for paper in papers:
        paper_summaries.append({
            "title": paper["title"],
            "summary": paper["summary"],
            "published": paper["published"],
            "url": paper["url"],
            "authors": paper["authors"]
        })
    
    logger.info(f"Found {len(paper_summaries)} papers for '{topic}'")
    return paper_summaries

if __name__ == "__main__":
    topic = "AI in healthcare"
    papers = research_topic(topic, 10)
    print(f"\nFound {len(papers)} papers:")
    for i, p in enumerate(papers, 1):
        print(f"\n{i}. {p['title']}")
        print(f"   Year: {p['published'][:4]}")
        print(f"   Authors: {', '.join(p['authors'][:3])}")