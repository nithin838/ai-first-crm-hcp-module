from sqlalchemy.orm import Session

from app import models, schemas


# ----------------------------
# Create Interaction
# ----------------------------

def create_interaction(db: Session, interaction: schemas.InteractionCreate):

    db_interaction = models.Interaction(
        hcp_name=interaction.hcp_name,
        interaction_type=interaction.interaction_type,
        interaction_date=interaction.interaction_date,
        interaction_time=interaction.interaction_time,
        discussion_notes=interaction.discussion_notes,
        outcome=interaction.outcome,
        follow_up_action=interaction.follow_up_action
    )

    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)

    return db_interaction


# ----------------------------
# Get All Interactions
# ----------------------------

def get_interactions(db: Session):

    return db.query(models.Interaction).all()


# ----------------------------
# Update Interaction
# ----------------------------

def update_interaction(
    db: Session,
    interaction_id: int,
    interaction: schemas.InteractionCreate
):

    db_interaction = (
        db.query(models.Interaction)
        .filter(models.Interaction.id == interaction_id)
        .first()
    )

    if not db_interaction:
        return None

    db_interaction.hcp_name = interaction.hcp_name
    db_interaction.interaction_type = interaction.interaction_type
    db_interaction.interaction_date = interaction.interaction_date
    db_interaction.interaction_time = interaction.interaction_time
    db_interaction.discussion_notes = interaction.discussion_notes
    db_interaction.outcome = interaction.outcome
    db_interaction.follow_up_action = interaction.follow_up_action

    db.commit()
    db.refresh(db_interaction)

    return db_interaction


# ----------------------------
# Delete Interaction
# ----------------------------

def delete_interaction(
    db: Session,
    interaction_id: int
):

    db_interaction = (
        db.query(models.Interaction)
        .filter(models.Interaction.id == interaction_id)
        .first()
    )

    if not db_interaction:
        return {
            "message": "Interaction not found"
        }

    db.delete(db_interaction)
    db.commit()

    return {
        "message": "Interaction deleted successfully"
    }