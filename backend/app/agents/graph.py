from langgraph.graph import StateGraph, END

from app.agents.state import AgentState
from app.services.groq_service import ask_groq
from app.services.ai_extractor import extract_interaction
from app.services.intent_classifier import classify_intent

from app.agents.tools import (
    log_interaction,
    edit_interaction,
    summarize_interactions,
    recommend_followup,
    next_best_action,
)


def chatbot(state: AgentState):

    intent = classify_intent(state["user_input"])
    #print("Intent:", intent)

    # -----------------------------
    # Tool 1 : Log Interaction
    # -----------------------------
    if intent == "log_interaction":

        extracted = extract_interaction(state["user_input"])

        return {
            "response": log_interaction.invoke({
                "hcp_name": extracted["hcp_name"],
                "interaction_type": extracted["interaction_type"],
                "discussion": extracted["discussion"],
                "sentiment": extracted["sentiment"],
                "follow_up": extracted["follow_up"],
            })
        }

    # -----------------------------
    # Tool 2 : Edit Interaction
    # -----------------------------
    elif intent == "edit_interaction":

        extracted = extract_interaction(state["user_input"])

        return {
            "response": edit_interaction.invoke({
                "interaction_id": 0,
                "hcp_name": extracted["hcp_name"],
                "interaction_type": extracted["interaction_type"],
                "discussion": extracted["discussion"],
                "sentiment": extracted["sentiment"],
                "follow_up": extracted["follow_up"],
            })
        }

    # -----------------------------
    # Tool 3 : Summarize
    # -----------------------------
    elif intent == "summarize":

        return {
            "response": summarize_interactions.invoke({})
        }

    # -----------------------------
    # Tool 4 : Recommend Follow-up
    # -----------------------------
    elif intent == "recommend_followup":

        extracted = extract_interaction(state["user_input"])

        return {
            "response": recommend_followup.invoke({
                "sentiment": extracted["sentiment"]
            })
        }
    # -----------------------------
    # Tool 5 : Next Best Action
    # -----------------------------
    elif intent == "next_best_action":

        extracted = extract_interaction(state["user_input"])

        return {
            "response": next_best_action.invoke({
                "sentiment": extracted["sentiment"]
            })
        }

    # -----------------------------
    # Normal Chat
    # -----------------------------
    response = ask_groq(state["user_input"])

    return {
        "response": response
    }


def build_graph():

    workflow = StateGraph(AgentState)

    workflow.add_node("chatbot", chatbot)

    workflow.set_entry_point("chatbot")

    workflow.add_edge("chatbot", END)

    return workflow.compile()