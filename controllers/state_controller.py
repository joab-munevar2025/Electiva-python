from database.connection import SessionLocal
from models.state import State

def create_state(data):
    db = SessionLocal()
    state = State(**data)
    db.add(state)
    db.commit()
    db.refresh(state)
    db.close()
    return state

def get_states():
    db = SessionLocal()
    states = db.query(State).all()
    db.close()
    return states

def get_state_by_id(state_id):
    db = SessionLocal()
    state = db.query(State).get(state_id)
    db.close()
    return state

def update_state(state_id, data):
    db = SessionLocal()
    state = db.query(State).get(state_id)
    if state:
        for key, value in data.items():
            setattr(state, key, value)
        db.commit()
        db.refresh(state)
    db.close()
    return state

def delete_state(state_id):
    db = SessionLocal()
    state = db.query(State).get(state_id)
    if state:
        db.delete(state)
        db.commit()
    db.close()