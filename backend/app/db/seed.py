from sqlalchemy.orm import Session
from app.models.user import User
from app.models.vehicle import Vehicle
from app.core.security import hash_password

def seed_data(db: Session):
    if db.query(User).count() == 0:
        users = [
            User(name="Admin User", email="admin@voltwatch.com", hashed_password=hash_password("Admin@123"), role="admin"),
            User(name="Ops User", email="ops@voltwatch.com", hashed_password=hash_password("Ops@12345"), role="ops"),
            User(name="Viewer User", email="viewer@voltwatch.com", hashed_password=hash_password("View@12345"), role="viewer"),
        ]
        db.add_all(users)

    if db.query(Vehicle).count() == 0:
        vehicles = [
            Vehicle(vin="VW-2W-0001", model_name="E-Scooter X1", fleet_name="CityFleet", battery_capacity_kwh=3.2, odometer_km=12000, status="active"),
            Vehicle(vin="VW-2W-0002", model_name="E-Bike Pro", fleet_name="CityFleet", battery_capacity_kwh=2.8, odometer_km=18000, status="active"),
            Vehicle(vin="VW-3W-0003", model_name="E-Rickshaw Max", fleet_name="UrbanMove", battery_capacity_kwh=8.5, odometer_km=32000, status="active"),
        ]
        db.add_all(vehicles)

    db.commit()