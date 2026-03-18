from database.connection import SessionLocal
from models.person import Person

def create_person(data):
    db = SessionLocal()
    person = Person(**data)
    db.add(person)
    db.commit()
    db.refresh(person)
    db.close()
    return person

def get_people():
    db = SessionLocal()
    people = db.query(Person).all()
    db.close()
    return people

def get_person_by_id(person_id):
    db = SessionLocal()
    person = db.query(Person).get(person_id)
    db.close()
    return person

def update_person(person_id, data):
    db = SessionLocal()
    person = db.query(Person).get(person_id)
    if person:
        for key, value in data.items():
            setattr(person, key, value)
        db.commit()
        db.refresh(person)
    db.close()
    return person

def delete_person(person_id):
    db = SessionLocal()
    person = db.query(Person).get(person_id)
    if person:
        db.delete(person)
        db.commit()
    db.close()