from database.connection import SessionLocal
from models.conversation import Conversation

def create_conversation(data):
    db = SessionLocal()
    conversation = Conversation(**data)
    db.add(conversation)
    db.commit()
    db.refresh(conversation)
    db.close()
    return conversation

def get_conversations():
    db = SessionLocal()
    conversations = db.query(Conversation).all()
    db.close()
    return conversations