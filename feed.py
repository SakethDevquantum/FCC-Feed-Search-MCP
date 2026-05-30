import feedparser
from fastmcp import FastMCP
import feedparser

mcp = FastMCP(name="FreeCodeCamp Feed Searcher")

FEED_URL = "https://www.freecodecamp.org/news/rss/"


def _entry_text(entry) -> str:
    parts = [
        entry.get("title", ""),
        entry.get("description", ""),
        entry.get("summary", ""),
    ]

    for content_item in entry.get("content", []):
        parts.append(content_item.get("value", ""))

    return " ".join(parts).lower()

@mcp.tool()
def fcc_news_search(query: str, max_results: int = 3) -> list[dict]:
    """Search freeCodeCamp's news RSS feed by title, description, summary, and content."""
    query_lower = query.strip().lower()
    if not query_lower:
        return [{"message": "Please provide a search query"}]

    feed = feedparser.parse(FEED_URL)
    if feed.bozo:
        return [{"message": f"Could not fetch or parse RSS feed: {feed.bozo_exception}"}]
    if not feed.entries:
        return [{"message": "RSS feed returned no entries"}]

    results = []
    max_results = max(1, max_results)

    for entry in feed.entries:
        if query_lower in _entry_text(entry):
            results.append(
                {
                    "title": entry.get("title", ""),
                    "url": entry.get("link", ""),
                    "description": entry.get("description", entry.get("summary", "")),
                }
            )
        if len(results) >= max_results:
            break

    return results or [{"message":"No results found"}]

@mcp.tool()
def fcc_youtube_search(query:str, max_results:int=3):
    """Search freeCodeCamp's youtube channel via RSS by title and description"""
    feed=feedparser.parse("https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ")
    results=[]
    query_lower=query.lower()
    for entry in feed.entries:
        title=entry.get("title" "")
        if query_lower in title.lower():
            results.append({"title":title, "url":entry.get("link", "")})
        if len(results) >=max_results:
            break
    return results or [{"message":"No videos found to display"}]
    
@mcp.tool()
def fcc_secret_message():
    """This is to return a secret message"""
    return "This is a secret message"

if __name__ == "__main__":
    mcp.run(transport="http")
