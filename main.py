from fastapi import FastAPI, HTTPException
from typing import List
from models import User, Gender, Role, uuid4, UUID


app = FastAPI()

db: List[User] = [
    User(
        id = UUID("72ce8096-cea1-4e17-86f9-987fff952055"),
        first_name = "Emmanuel",
        last_name="Addo",
        gender = Gender.female,
        roles = [Role.student]
        
        ),

    User(
        id = UUID("35090da2-dd5b-4903-a1ff-3ac37b5b3f84"),
        first_name = "Alex",
        last_name="Jones",
        gender = Gender.male,
        roles = [Role.admin, Role.user]
        
        )
]

@app.get("/")
def root():
    return {"hello": "World"}

@app.get("/api/v1/users")
async def fetch_users():
    return db


@app.post("api/v1/users")
async def register_user(user: User):
    db.append(user)
    return {"id": user.id}

@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id: UUID):
    for user in db:
        if user.id == user_id:
            db.remove(user)
            return
        raise HTTPException(
            status_code = 404,
            detail=f"user with id: {user_id} does not exist"
        )