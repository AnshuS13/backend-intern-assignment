from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

import models

from database import (
    engine,
    SessionLocal
)

from schemas import (
    UserCreate,
    LoginRequest,
    NoteCreate,
    NoteUpdate
)

from auth import (
    hash_password,
    verify_password,
    create_access_token
)

models.Base.metadata.create_all(
    bind=engine
)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():

    return {
        "message":
        "Backend Assignment Running"
    }


@app.post("/register")
def register(user: UserCreate):

    db: Session = SessionLocal()

    existing_user = (
        db.query(models.User)
        .filter(
            models.User.username == user.username
        )
        .first()
    )

    if existing_user:

        return {
            "message":
            "Username already exists"
        }

    hashed_password = hash_password(
        user.password
    )

    new_user = models.User(
        username=user.username,
        password=hashed_password,
        role=user.role
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message":
        "User registered successfully"
    }
@app.post("/login")
def login(user: LoginRequest):

    db: Session = SessionLocal()

    db_user = (
        db.query(models.User)
        .filter(
            models.User.username
            == user.username
        )
        .first()
    )

    if not db_user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(
        user.password,
        db_user.password
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = create_access_token(
        {
            "username":
            db_user.username,

            "role":
            db_user.role
        }
    )

    return {
        "access_token": token,
        "role": db_user.role
    }
@app.post("/notes")
def create_note(note: NoteCreate):

    db: Session = SessionLocal()

    new_note = models.Note(
        title=note.title,
        content=note.content,
        owner_id=1
    )

    db.add(new_note)

    db.commit()

    db.refresh(new_note)

    return {
        "message": "Note created",
        "id": new_note.id
    }
@app.get("/notes")
def get_notes():

    db: Session = SessionLocal()

    notes = db.query(
        models.Note
    ).all()

    return notes
@app.put("/notes/{note_id}")
def update_note(
        note_id: int,
        note: NoteUpdate):

    db: Session = SessionLocal()

    db_note = (
        db.query(models.Note)
        .filter(
            models.Note.id == note_id
        )
        .first()
    )

    if not db_note:

        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db_note.title = note.title
    db_note.content = note.content

    db.commit()

    return {
        "message":
        "Note updated"
    }
@app.delete("/notes/{note_id}")
def delete_note(note_id: int):

    db: Session = SessionLocal()

    db_note = (
        db.query(models.Note)
        .filter(
            models.Note.id == note_id
        )
        .first()
    )

    if not db_note:

        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.delete(db_note)

    db.commit()

    return {
        "message":
        "Note deleted"
    }
