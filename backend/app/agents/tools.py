from langchain_core.tools import tool
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.schemas.interaction import InteractionCreate
from app.models.interaction import Interaction

from app.services.interaction_service import (
    create_interaction_service,
    update_interaction_service,
    find_interaction_by_hcp_name,
)


@tool
def log_interaction(
    hcp_name: str,
    interaction_type: str,
    discussion: str,
    sentiment: str,
    follow_up: str,
):
    """
    Save an HCP interaction into the CRM database.
    """

    db: Session = SessionLocal()

    try:
        interaction = InteractionCreate(
            hcp_name=hcp_name,
            interaction_type=interaction_type,
            discussion=discussion,
            sentiment=sentiment,
            follow_up=follow_up,
        )

        create_interaction_service(interaction, db)

        return "Interaction saved successfully."

    finally:
        db.close()


@tool
def edit_interaction(
    interaction_id: int,
    hcp_name: str,
    interaction_type: str,
    discussion: str,
    sentiment: str,
    follow_up: str,
):
    """
    Edit an existing HCP interaction.
    """

    db: Session = SessionLocal()

    try:
        interaction = InteractionCreate(
            hcp_name=hcp_name,
            interaction_type=interaction_type,
            discussion=discussion,
            sentiment=sentiment,
            follow_up=follow_up,
        )

        # If interaction_id is not provided, find it using the HCP name
        if interaction_id <= 0:
            existing = find_interaction_by_hcp_name(
                hcp_name,
                db,
            )

            if existing is None:
                return "Interaction not found."

            interaction_id = existing.id

        updated = update_interaction_service(
            interaction_id,
            interaction,
            db,
        )
        if updated is None:
            return "Interaction not found."

        return "Interaction updated successfully."

    finally:#12.2
        db.close()


@tool
def summarize_interactions():
    """
    Generate a summary of all HCP interactions.
    """
    # 12.3
    db: Session = SessionLocal()

    try:
        interactions = db.query(Interaction).all()

        if not interactions:
            return "No interactions available."

        summary = ""

        for interaction in interactions:
            summary += (
                f"HCP: {interaction.hcp_name}\n"
                f"Type: {interaction.interaction_type}\n"
                f"Discussion: {interaction.discussion}\n"
                f"Sentiment: {interaction.sentiment}\n\n"
            )

        return summary

    finally:
        db.close()

@tool
def recommend_followup(sentiment: str):
    """
    Recommend the next follow-up action based on interaction sentiment.
    """
    # 12.4
    sentiment = sentiment.lower()

    if sentiment == "positive":
        return (
            "Schedule a follow-up meeting within one week and "
            "share the requested materials."
        )

    elif sentiment == "neutral":
        return (
            "Send additional product information and check back "
            "within two weeks."
        )

    elif sentiment == "negative":
        return (
            "Escalate concerns, address objections, and arrange "
            "a follow-up discussion as soon as possible."
        )

    return "No recommendation available."


@tool
def next_best_action(sentiment: str):
    """
    Suggest the next best action for the sales representative.
    """
    #12.5
    sentiment = sentiment.lower()

    actions = {
        "positive": (
            "Arrange a product demonstration and discuss long-term "
            "collaboration opportunities."
        ),
        "neutral": (
            "Share clinical evidence and schedule a follow-up call."
        ),
        "negative": (
            "Escalate the issue to the medical team and resolve the "
            "doctor's concerns before the next visit."
        ),
    }

    return actions.get(
        sentiment,
        "Collect more information before deciding the next action."
    )