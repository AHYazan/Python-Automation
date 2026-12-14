from app.services.search_service import (
    retrieve_documents
)

from app.services.llm_service import (
    generate_answer
)

def ask_question(question: str):

    documents = retrieve_documents(
        question
    )

    context = ""

    sources = []

    for doc in documents:

        context += (
            f"\n\n{doc['content']}"
        )

        sources.append(
            doc["title"]
        )

    prompt = f"""
    Documentation Context:

    {context}

    User Question:

    {question}

    Provide a concise answer.
    Include troubleshooting steps.
    """

    answer = generate_answer(
        prompt
    )

    return {
        "answer": answer,
        "sources": sources
    }