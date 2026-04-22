"""
arXiv Research Tool — Enhanced with multi-query search for broader coverage.
Searches arXiv with multiple query variations to find more relevant papers.
"""
import arxiv
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)

def search_arxiv(query: str, max_results: int = 10) -> List[Dict]:
    """Search arXiv for papers with error handling."""
    try:
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance
        )
        
        papers = []
        for result in search.results():
            papers.append({
                "title": result.title,
                "authors": [author.name for author in result.authors],
                "summary": result.summary,
                "published": result.published.strftime("%Y-%m-%d"),
                "url": result.pdf_url,
                "id": result.entry_id
            })
        
        return papers
    except Exception as e:
        logger.error(f"arXiv search failed for '{query}': {e}")
        return []

def search_arxiv_multi(topic: str, max_results: int = 15) -> List[Dict]:
    """
    Search arXiv with multiple query variations for broader research coverage.
    Deduplicates by paper title to avoid repeats.
    """
    # Generate multiple search queries from the topic
    queries = [
        topic,                                     # exact topic
        f"survey {topic}",                         # survey papers
        f"{topic} recent advances",                # recent work
    ]
    
    all_papers = {}  # title -> paper (dedup by title)
    per_query = max(max_results // len(queries), 3)
    
    for query in queries:
        papers = search_arxiv(query, per_query)
        for paper in papers:
            # Deduplicate by normalized title
            key = paper["title"].lower().strip()
            if key not in all_papers:
                all_papers[key] = paper
    
    result = list(all_papers.values())[:max_results]
    logger.info(f"Found {len(result)} unique papers for '{topic}'")
    return result

if __name__ == "__main__":
    results = search_arxiv_multi("AI in healthcare", 10)
    print(f"\nFound {len(results)} unique papers:")
    for i, paper in enumerate(results, 1):
        print(f"\n{i}. {paper['title']}")
        print(f"   Authors: {', '.join(paper['authors'][:3])}")
        print(f"   Published: {paper['published']}")