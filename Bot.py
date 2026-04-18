
from typing import TypedDict
from langgraph.graph import StateGraph, END

class State(TypedDict):
    query: str
    category: str
    sentiment: str
    response: str
    escalate: bool

def categorize(state: State):
    q = state["query"].lower()

    if any(w in q for w in ["error", "issue", "problem", "not working", "crash"]):
        return {"category": "Technical"}
    elif any(w in q for w in ["bill", "payment", "refund", "charge"]):
        return {"category": "Billing"}
    else:
        return {"category": "General"}

def analyze_sentiment(state: State):
    q = state["query"].lower()

    if any(w in q for w in ["angry", "frustrated", "worst", "hate"]):
        return {"sentiment": "Negative", "escalate": True}
    elif any(w in q for w in ["thanks", "good", "great"]):
        return {"sentiment": "Positive", "escalate": False}
    else:
        return {"sentiment": "Neutral", "escalate": False}

def respond(state: State):
    if state["escalate"]:
        return {"response": "Your issue has been escalated to a human agent."}

    if state["category"] == "Technical":
        return {"response": "Please restart the system and check your connection."}
    elif state["category"] == "Billing":
        return {"response": "Please review your invoice in the billing portal."}
    else:
        return {"response": "Thank you for contacting support."}

graph = StateGraph(State)

graph.add_node("categorize", categorize)
graph.add_node("sentiment", analyze_sentiment)
graph.add_node("respond", respond)

graph.set_entry_point("categorize")
graph.add_edge("categorize", "sentiment")
graph.add_edge("sentiment", "respond")
graph.add_edge("respond", END)

app = graph.compile()

if __name__ == "__main__":
    query = input("Enter customer query: ")
    result = app.invoke({"query": query})

    print("\n--- RESULT ---")
    print("Category:", result["category"])
    print("Sentiment:", result["sentiment"])
    print("Escalate:", result["escalate"])
    print("Response:", result["response"])





































"""from typing import TypedDict
from langgraph.graph import StateGraph, END

# -----------------------------
# State
# -----------------------------
class State(TypedDict):
    query: str
    category: str
    sentiment: str
    response: str
    escalate: bool


# -----------------------------
# Simple NLP logic (offline)
# -----------------------------
def categorize(state: State):
    q = state["query"].lower()

    if any(word in q for word in ["error", "issue", "problem", "not working", "crash"]):
        return {"category": "Technical"}
    elif any(word in q for word in ["bill", "payment", "refund", "charge"]):
        return {"category": "Billing"}
    else:
        return {"category": "General"}


def analyze_sentiment(state: State):
    q = state["query"].lower()

    if any(word in q for word in ["angry", "frustrated", "bad", "worst", "hate"]):
        return {"sentiment": "Negative", "escalate": True}
    elif any(word in q for word in ["thanks", "good", "great", "happy"]):
        return {"sentiment": "Positive", "escalate": False}
    else:
        return {"sentiment": "Neutral", "escalate": False}


def respond(state: State):
    if state["escalate"]:
        return {"response": "Your issue is escalated to human support."}

    if state["category"] == "Technical":
        return {"response": "Please restart the system and check your connection."}
    elif state["category"] == "Billing":
        return {"response": "Please verify your invoice in the billing dashboard."}
    else:
        return {"response": "Thank you for contacting support. How can we help you?"}


# -----------------------------
# Graph
# -----------------------------
graph = StateGraph(State)

graph.add_node("categorize", categorize)
graph.add_node("sentiment", analyze_sentiment)
graph.add_node("respond", respond)

graph.set_entry_point("categorize")
graph.add_edge("categorize", "sentiment")
graph.add_edge("sentiment", "respond")
graph.add_edge("respond", END)

app = graph.compile()

# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    query = "My internet is not working and I am very frustrated"

    result = app.invoke({"query": query})

    print("\n--- RESULT ---")
    print("Query:", query)
    print("Category:", result["category"])
    print("Sentiment:", result["sentiment"])
    print("Escalate:", result["escalate"])
    print("Response:", result["response"])"""
