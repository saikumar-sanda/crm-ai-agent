from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.interaction import (
    InteractionCreate,
    InteractionResponse,
)

from app.services.interaction_service import (
    create_interaction_service,
    get_interactions_service,
    update_interaction_service,
    delete_interaction_service,
)#11.6

router = APIRouter(
    prefix="/interactions",
    tags=["Interactions"]
)


# 5.4
@router.post("/", response_model=InteractionResponse)
def create_interaction(
    interaction: InteractionCreate,
    db: Session = Depends(get_db)
):
    return create_interaction_service(interaction, db)


# 5.5
@router.get("/", response_model=list[InteractionResponse])
def get_interactions(
    db: Session = Depends(get_db)
):
    return get_interactions_service(db)


# 5.6
@router.put("/{interaction_id}", response_model=InteractionResponse)
def update_interaction(
    interaction_id: int,
    interaction: InteractionCreate,
    db: Session = Depends(get_db)
):
    updated = update_interaction_service(
        interaction_id,
        interaction,
        db,
    )

    return updated


# 5.7
@router.delete("/{interaction_id}")
def delete_interaction(
    interaction_id: int,
    db: Session = Depends(get_db)
):
    return delete_interaction_service(
        interaction_id,
        db,
    )