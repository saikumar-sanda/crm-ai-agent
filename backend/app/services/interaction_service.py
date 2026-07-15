from sqlalchemy.orm import Session

from app.models.interaction import Interaction
from app.schemas.interaction import InteractionCreate


def create_interaction_service(
    interaction: InteractionCreate,
    db: Session,
):
    new_interaction = Interaction(
        hcp_name=interaction.hcp_name,
        interaction_type=interaction.interaction_type,
        discussion=interaction.discussion,
        sentiment=interaction.sentiment,
        follow_up=interaction.follow_up,
    )

    db.add(new_interaction)
    db.commit()
    db.refresh(new_interaction)

    return new_interaction


def get_interactions_service(db: Session):
    return db.query(Interaction).all()


def update_interaction_service(
    interaction_id: int,
    interaction: InteractionCreate,
    db: Session,
):
    db_interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if not db_interaction:
        return None

    db_interaction.hcp_name = interaction.hcp_name
    db_interaction.interaction_type = interaction.interaction_type
    db_interaction.discussion = interaction.discussion
    db_interaction.sentiment = interaction.sentiment
    db_interaction.follow_up = interaction.follow_up

    db.commit()
    db.refresh(db_interaction)

    return db_interaction


def delete_interaction_service(
    interaction_id: int,
    db: Session,
):
    interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if not interaction:
        return None

    db.delete(interaction)
    db.commit()

    return {"message": "Deleted successfully"}

def find_interaction_by_hcp_name(
    hcp_name: str,
    db: Session,
):
    """
    Find the first interaction for a given HCP name.
    """

    return (
        db.query(Interaction)
        .filter(Interaction.hcp_name.ilike(f"%{hcp_name}%"))
        .first()
    )