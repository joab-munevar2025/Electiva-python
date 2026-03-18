from database.connection import SessionLocal
from models.channel import Channel

def create_channel(data):
    db = SessionLocal()
    channel = Channel(**data)
    db.add(channel)
    db.commit()
    db.refresh(channel)
    db.close()
    return channel

def get_channels():
    db = SessionLocal()
    channels = db.query(Channel).all()
    db.close()
    return channels