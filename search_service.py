from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential

from app.config import (
    AZURE_SEARCH_ENDPOINT,
    AZURE_SEARCH_KEY,
    AZURE_SEARCH_INDEX
)

client = SearchClient(
    endpoint=AZURE_SEARCH_ENDPOINT,
    index_name=AZURE_SEARCH_INDEX,
    credential=AzureKeyCredential(
        AZURE_SEARCH_KEY
    )
)

def retrieve_documents(query: str):

    results = client.search(
        search_text=query,
        top=3
    )

    docs = []

    for item in results:

        docs.append(
            {
                "title": item.get("title"),
                "content": item.get("content")
            }
        )

    return docs