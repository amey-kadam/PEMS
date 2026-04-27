from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.project import Project
from app.schemas.project_schema import ProjectCreate, ProjectUpdate


def _validate_project_dates(start_date, deadline) -> None:
    if deadline is not None and deadline < start_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Deadline cannot be earlier than start date.",
        )


def create_project(db: Session, project_in: ProjectCreate) -> Project:
    _validate_project_dates(project_in.start_date, project_in.deadline)

    project = Project(**project_in.model_dump())
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def get_projects(db: Session) -> list[Project]:
    return db.query(Project).order_by(Project.created_at.desc()).all()


def get_project_by_id(db: Session, project_id: int) -> Project:
    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found.",
        )
    return project


def update_project(db: Session, project_id: int, project_in: ProjectUpdate) -> Project:
    project = get_project_by_id(db, project_id)

    update_data = project_in.model_dump(exclude_unset=True)
    proposed_start_date = update_data.get("start_date", project.start_date)
    proposed_deadline = update_data.get("deadline", project.deadline)
    _validate_project_dates(proposed_start_date, proposed_deadline)

    for field, value in update_data.items():
        setattr(project, field, value)

    db.commit()
    db.refresh(project)
    return project


def delete_project(db: Session, project_id: int) -> None:
    project = get_project_by_id(db, project_id)
    db.delete(project)
    db.commit()
