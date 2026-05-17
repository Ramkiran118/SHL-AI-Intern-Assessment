from fastapi import FastAPI
from app.models import (
    ChatRequest,
    ChatResponse,
    Recommendation
)
from app.catalog_loader import load_catalog
from app.retrieval import SHLRetriever
from app.conversation import (
    extract_user_context,
    needs_clarification
)
from app.safety import is_off_topic

app = FastAPI()

catalog_df = load_catalog()
retriever = SHLRetriever("data/shl_catalog.csv")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    messages = [m.dict() for m in request.messages]

    user_context = extract_user_context(messages)

    if is_off_topic(user_context):
        return {
            "reply": "I can only assist with SHL assessment recommendations.",
            "recommendations": [],
            "end_of_conversation": False
        }

    if needs_clarification(user_context):
        return {
            "reply": "Could you share the role, experience level, and whether you need technical, cognitive, or personality assessments?",
            "recommendations": [],
            "end_of_conversation": False
        }

    retrieved = retriever.search(user_context, k=5)

    recommendations = []

    for item in retrieved:
        recommendations.append(
            Recommendation(
                name=item["name"],
                url=item["url"],
                test_type=item["test_type"]
            )
        )

    return {
        "reply": "Here are the best matching SHL assessments based on your hiring requirements.",
        "recommendations": recommendations,
        "end_of_conversation": False
    }