from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Facilities(Base):
    __tablename__ = 'facilities'
    id = Column(Integer, primary_key=True, autoincrement=True )
    operator_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    total_capacity = Column(Integer, primary_key=False )
    hourly_base_rate = Column(Float, primary_key=False )
    geometry = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Zones(Base):
    __tablename__ = 'zones'
    id = Column(Integer, primary_key=True, autoincrement=True )
    facility_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    zone_capacity = Column(Integer, primary_key=False )
    surcharge_multiplier = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ParkingSpots(Base):
    __tablename__ = 'parking_spots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    zone_id = Column(Integer, primary_key=False )
    spot_number = Column(String, primary_key=False )
    spot_type = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    sensor_id = Column(String, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    license_plate = Column(String, primary_key=False )
    make = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Reservations(Base):
    __tablename__ = 'reservations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    spot_id = Column(Integer, primary_key=False )
    vehicle_id = Column(Integer, primary_key=False )
    start_time = Column(DateTime, primary_key=False )
    end_time_expected = Column(DateTime, primary_key=False )
    actual_exit_time = Column(DateTime, primary_key=False )
    reservation_status = Column(String, primary_key=False )
    final_cost = Column(Float, primary_key=False )


class Transactions(Base):
    __tablename__ = 'transactions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    reservation_id = Column(Integer, primary_key=False )
    amount = Column(Float, primary_key=False )
    payment_processor_ref = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    transaction_date = Column(DateTime, primary_key=False )


class PriceRules(Base):
    __tablename__ = 'price_rules'
    id = Column(Integer, primary_key=True, autoincrement=True )
    facility_id = Column(Integer, primary_key=False )
    rule_name = Column(String, primary_key=False )
    rule_type = Column(String, primary_key=False )
    multiplier = Column(Float, primary_key=False )
    priority = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


