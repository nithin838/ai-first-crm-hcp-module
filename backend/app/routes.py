from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.database import get_db
from app import crud, schemas
from app.langgraph_agent import graph

router = APIRouter()


# ----------------------------
# AI Request Schema
# ----------------------------

class AIRequest(BaseModel):
    text: str


# ----------------------------
# Create Interaction
# ----------------------------

@router.post("/interactions", response_model=schemas.InteractionResponse)
def create_interaction(
    interaction: schemas.InteractionCreate,
    db: Session = Depends(get_db)
):
    return crud.create_interaction(db, interaction)


# ----------------------------
# Get All Interactions
# ----------------------------

@router.get("/interactions", response_model=list[schemas.InteractionResponse])
def get_interactions(db: Session = Depends(get_db)):
    return crud.get_interactions(db)


# ----------------------------
# Update Interaction
# ----------------------------

@router.put("/interactions/{interaction_id}", response_model=schemas.InteractionResponse)
def update_interaction(
    interaction_id: int,
    interaction: schemas.InteractionCreate,
    db: Session = Depends(get_db)
):
    return crud.update_interaction(db, interaction_id, interaction)


# ----------------------------
# Delete Interaction
# ----------------------------

@router.delete("/interactions/{interaction_id}")
def delete_interaction(
    interaction_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_interaction(db, interaction_id)


# ----------------------------
# AI Summary Endpoint
# ----------------------------

@router.post("/generate-summary")
def generate_ai_summary(request: AIRequest):

    result = graph.invoke(
        {
            "user_input": request.text
        }
    )

    return result["result"]