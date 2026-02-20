from fastapi import FastAPI, HTTPException

app = FastAPI()

users = {}
notes = {}
current_id = 1

@app.post("/users")
def create_user(username: str):
    global current_id
    
    if username in [u["username"] for u in users.values()]:
        raise HTTPException(status_code=409, detail="Username exists")

    users[current_id] = {"id": current_id, "username": username}
    notes[current_id] = []
    current_id += 1

    return users[current_id - 1]


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return users[user_id]


@app.post("/users/{user_id}/notes")
def add_note(user_id: int, text: str):
    notes[user_id].append(text)
    return notes[user_id]


@app.get("/users/{user_id}/notes")
def get_notes(user_id: int):
    return notes[user_id]