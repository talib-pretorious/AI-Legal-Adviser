# tools/legal_precedent_search_tool.py

import os
from urllib.parse import urlparse

from dotenv import load_dotenv
from crewai.tools import tool
from tavily import TavilyClient


load_dotenv()


LEGAL_DOMAIN = "indiankanoon.org"


# ---------------------------------------------------------
# Check whether URL belongs to an Indian Kanoon document
# ---------------------------------------------------------

def _is_legal_judgment(url: str) -> bool:
    """
    Allow only Indian Kanoon document pages.
    """

    try:

        parsed = urlparse(url)

        hostname = parsed.hostname
        path = parsed.path

        if not hostname:
            return False

        hostname = hostname.lower()

        # Only Indian Kanoon
        if hostname != LEGAL_DOMAIN:
            return False

        # Only document pages
        if not path.startswith("/doc/"):
            return False

        document_id = (
            path.replace("/doc/", "")
            .strip("/")
        )

        return bool(document_id)

    except Exception:

        return False


# ---------------------------------------------------------
# Search Legal Precedents
# ---------------------------------------------------------

@tool("Legal Precedent Search Tool")
def search_legal_precedents(query: str) -> list[dict]:
    """
    Search Indian judicial precedents using Tavily
    and Indian Kanoon.

    The tool performs the external search.

    The agent must use only the returned information.

    The agent must NOT open external URLs.
    """

    # -----------------------------------------------------
    # Load Tavily API key
    # -----------------------------------------------------

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:

        raise ValueError(
            "TAVILY_API_KEY not found in .env file"
        )

    client = TavilyClient(
        api_key=api_key
    )

    # -----------------------------------------------------
    # Build search query
    # -----------------------------------------------------

    search_query = (
        f"site:indiankanoon.org/doc "
        f'"{query}" '
        f'Indian Supreme Court High Court '
        f'judgment precedent criminal case'
    )

    # -----------------------------------------------------
    # Tavily search
    # -----------------------------------------------------

    response = client.search(

        query=search_query,

        max_results=10,

        search_depth="advanced"
    )

    raw_results = response.get(
        "results",
        []
    )

    legal_results = []

    seen_urls = set()

    # -----------------------------------------------------
    # Process search results
    # -----------------------------------------------------

    for item in raw_results:

        url = item.get(
            "url",
            ""
        )

        title = item.get(
            "title",
            "Unknown Case"
        ).strip()

        # -------------------------------------------------
        # Validate URL
        # -------------------------------------------------

        if not _is_legal_judgment(url):

            continue

        # -------------------------------------------------
        # Remove statutory/legal-code pages
        # -------------------------------------------------

        excluded_terms = [

            "section ",

            "the indian penal code",

            "indian penal code",

            "the bharatiya nyaya sanhita",

            "bharatiya nyaya sanhita",

            "code of criminal procedure",

            "criminal procedure code",

            "indian evidence act",

            "bharatiya nagarik suraksha sanhita",

            "bharatiya sakshya adhiniyam"
        ]

        title_lower = title.lower()

        if any(
            term in title_lower
            for term in excluded_terms
        ):

            continue

        # -------------------------------------------------
        # Remove duplicate URLs
        # -------------------------------------------------

        if url in seen_urls:

            continue

        seen_urls.add(url)

        # -------------------------------------------------
        # Store precedent
        # -------------------------------------------------

        legal_results.append({

            "case_title": title,

            "case_summary": item.get(
                "content",
                "No case summary available."
            ),

            "source_url": url,

            "source": "Indian Kanoon"

        })

    # -----------------------------------------------------
    # No relevant results
    # -----------------------------------------------------

    if not legal_results:

        return [

            {
                "case_title":
                    "No relevant legal precedents found",

                "case_summary":
                    (
                        "No relevant judicial precedent "
                        "was found from the approved "
                        "Indian legal source."
                    ),

                "source_url":
                    None,

                "source":
                    "Indian Kanoon"
            }

        ]

    # -----------------------------------------------------
    # Return results
    # -----------------------------------------------------

    return legal_results


# ---------------------------------------------------------
# Direct Testing
# ---------------------------------------------------------

if __name__ == "__main__":

    test_query = (
        "house trespass theft robbery "
        "criminal intimidation knife"
    )

    results = search_legal_precedents.func(
        test_query
    )

    for result in results:

        print("\n" + "=" * 70)

        print("CASE TITLE:")
        print(result["case_title"])

        print("\nSUMMARY:")
        print(result["case_summary"])

        print("\nSOURCE URL:")
        print(result["source_url"])

        print("\nSOURCE:")
        print(result["source"])