from langchain.tools import tool

import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient

import os
from dotenv import load_dotenv


load_dotenv()


# Tavily client
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not TAVILY_API_KEY:
    raise ValueError(
        "TAVILY_API_KEY is missing. "
        "Please add it to your .env file."
    )

tavily = TavilyClient(
    api_key=TAVILY_API_KEY
)


# Web Search Tool
@tool
def web_search(query: str) -> str:
    """
    Search the web for recent and reliable information
    on a topic. Returns titles, URLs and snippets.
    """

    try:

        results = tavily.search(
            query=query,
            max_results=5
        )

        search_results = results.get(
            "results",
            []
        )

        if not search_results:
            return "No search results found."

        out = []

        for r in search_results:

            title = r.get(
                "title",
                "No title"
            )

            url = r.get(
                "url",
                "No URL"
            )

            content = r.get(
                "content",
                "No snippet available"
            )

            out.append(
                f"Title: {title}\n"
                f"URL: {url}\n"
                f"Snippet: {content[:300]}"
            )

        return "\n\n----\n\n".join(out)

    except Exception as e:

        return f"Web search error: {str(e)}"


# URL Scraper Tool
@tool
def scrape_url(url: str) -> str:
    """
    Scrape and return clean text content
    from a given URL for deeper reading.
    """

    try:

        response = requests.get(
            url,
            timeout=8,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Remove unnecessary HTML elements
        for tag in soup(
            ["script", "style", "nav", "footer"]
        ):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        if not text:
            return "No readable content found on this URL."

        return text[:3000]

    except requests.exceptions.RequestException as e:

        return f"Could not access URL: {str(e)}"

    except Exception as e:

        return f"Scraping error: {str(e)}"