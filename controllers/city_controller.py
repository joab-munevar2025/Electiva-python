from database.connection import SessionLocal
from models.city import City

def create_city(data):
    db = SessionLocal()
    city = City(**data)
    db.add(city)
    db.commit()
    db.refresh(city)
    db.close()
    return city

def get_cities():
    db = SessionLocal()
    cities = db.query(City).all()
    db.close()
    return cities

def get_city_by_id(city_id):
    db = SessionLocal()
    city = db.query(City).get(city_id)
    db.close()
    return city

def update_city(city_id, data):
    db = SessionLocal()
    city = db.query(City).get(city_id)
    if city:
        for key, value in data.items():
            setattr(city, key, value)
        db.commit()
        db.refresh(city)
    db.close()
    return city

def delete_city(city_id):
    db = SessionLocal()
    city = db.query(City).get(city_id)
    if city:
        db.delete(city)
        db.commit()
    db.close()