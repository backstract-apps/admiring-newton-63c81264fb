from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_transactions(db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_parking_spots(db: Session):

    query = db.query(models.ParkingSpots)

    parking_spots_all = query.all()
    parking_spots_all = (
        [new_data.to_dict() for new_data in parking_spots_all]
        if parking_spots_all
        else parking_spots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_all": parking_spots_all},
    }
    return res


async def get_reservations(db: Session):

    query = db.query(models.Reservations)

    reservations_all = query.all()
    reservations_all = (
        [new_data.to_dict() for new_data in reservations_all]
        if reservations_all
        else reservations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_all": reservations_all},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def post_facilities(db: Session, raw_data: schemas.PostFacilities):
    operator_id: int = raw_data.operator_id
    name: str = raw_data.name
    total_capacity: int = raw_data.total_capacity
    hourly_base_rate: float = raw_data.hourly_base_rate
    geometry: str = raw_data.geometry
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "geometry": geometry,
        "created_at": created_at,
        "operator_id": operator_id,
        "total_capacity": total_capacity,
        "hourly_base_rate": hourly_base_rate,
    }
    new_facilities = models.Facilities(**record_to_be_added)
    db.add(new_facilities)
    db.commit()
    db.refresh(new_facilities)
    facilities_inserted_record = new_facilities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_inserted_record": facilities_inserted_record},
    }
    return res


async def get_zones_id(db: Session, id: int):

    query = db.query(models.Zones)
    query = query.filter(and_(models.Zones.id == id))

    zones_one = query.first()

    zones_one = (
        (zones_one.to_dict() if hasattr(zones_one, "to_dict") else vars(zones_one))
        if zones_one
        else zones_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_one": zones_one},
    }
    return res


async def post_zones(db: Session, raw_data: schemas.PostZones):
    facility_id: int = raw_data.facility_id
    name: str = raw_data.name
    zone_capacity: int = raw_data.zone_capacity
    surcharge_multiplier: float = raw_data.surcharge_multiplier
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "facility_id": facility_id,
        "zone_capacity": zone_capacity,
        "surcharge_multiplier": surcharge_multiplier,
    }
    new_zones = models.Zones(**record_to_be_added)
    db.add(new_zones)
    db.commit()
    db.refresh(new_zones)
    zones_inserted_record = new_zones.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_inserted_record": zones_inserted_record},
    }
    return res


async def put_zones_id(db: Session, raw_data: schemas.PutZonesId):
    id: int = raw_data.id
    facility_id: int = raw_data.facility_id
    name: str = raw_data.name
    zone_capacity: int = raw_data.zone_capacity
    surcharge_multiplier: float = raw_data.surcharge_multiplier
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Zones)
    query = query.filter(and_(models.Zones.id == id))
    zones_edited_record = query.first()

    if zones_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "facility_id": facility_id,
            "zone_capacity": zone_capacity,
            "surcharge_multiplier": surcharge_multiplier,
        }.items():
            setattr(zones_edited_record, key, value)

        db.commit()
        db.refresh(zones_edited_record)

        zones_edited_record = (
            zones_edited_record.to_dict()
            if hasattr(zones_edited_record, "to_dict")
            else vars(zones_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_edited_record": zones_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_price_rules_id(db: Session, id: int):

    query = db.query(models.PriceRules)
    query = query.filter(and_(models.PriceRules.id == id))

    price_rules_one = query.first()

    price_rules_one = (
        (
            price_rules_one.to_dict()
            if hasattr(price_rules_one, "to_dict")
            else vars(price_rules_one)
        )
        if price_rules_one
        else price_rules_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_rules_one": price_rules_one},
    }
    return res


async def put_price_rules_id(db: Session, raw_data: schemas.PutPriceRulesId):
    id: int = raw_data.id
    facility_id: int = raw_data.facility_id
    rule_name: str = raw_data.rule_name
    rule_type: str = raw_data.rule_type
    multiplier: float = raw_data.multiplier
    priority: int = raw_data.priority
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.PriceRules)
    query = query.filter(and_(models.PriceRules.id == id))
    price_rules_edited_record = query.first()

    if price_rules_edited_record:
        for key, value in {
            "id": id,
            "priority": priority,
            "is_active": is_active,
            "rule_name": rule_name,
            "rule_type": rule_type,
            "created_at": created_at,
            "multiplier": multiplier,
            "facility_id": facility_id,
        }.items():
            setattr(price_rules_edited_record, key, value)

        db.commit()
        db.refresh(price_rules_edited_record)

        price_rules_edited_record = (
            price_rules_edited_record.to_dict()
            if hasattr(price_rules_edited_record, "to_dict")
            else vars(price_rules_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_rules_edited_record": price_rules_edited_record},
    }
    return res


async def get_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(db: Session, raw_data: schemas.PostTransactions):
    reservation_id: int = raw_data.reservation_id
    amount: float = raw_data.amount
    payment_processor_ref: str = raw_data.payment_processor_ref
    status: str = raw_data.status
    transaction_date: str = convert_to_datetime(raw_data.transaction_date)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "reservation_id": reservation_id,
        "transaction_date": transaction_date,
        "payment_processor_ref": payment_processor_ref,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(db: Session, raw_data: schemas.PutTransactionsId):
    id: int = raw_data.id
    reservation_id: int = raw_data.reservation_id
    amount: float = raw_data.amount
    payment_processor_ref: str = raw_data.payment_processor_ref
    status: str = raw_data.status
    transaction_date: str = convert_to_datetime(raw_data.transaction_date)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "reservation_id": reservation_id,
            "transaction_date": transaction_date,
            "payment_processor_ref": payment_processor_ref,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()
        db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_price_rules(db: Session):

    query = db.query(models.PriceRules)

    price_rules_all = query.all()
    price_rules_all = (
        [new_data.to_dict() for new_data in price_rules_all]
        if price_rules_all
        else price_rules_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_rules_all": price_rules_all},
    }
    return res


async def post_price_rules(db: Session, raw_data: schemas.PostPriceRules):
    facility_id: int = raw_data.facility_id
    rule_name: str = raw_data.rule_name
    rule_type: str = raw_data.rule_type
    multiplier: float = raw_data.multiplier
    priority: int = raw_data.priority
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "priority": priority,
        "is_active": is_active,
        "rule_name": rule_name,
        "rule_type": rule_type,
        "created_at": created_at,
        "multiplier": multiplier,
        "facility_id": facility_id,
    }
    new_price_rules = models.PriceRules(**record_to_be_added)
    db.add(new_price_rules)
    db.commit()
    db.refresh(new_price_rules)
    price_rules_inserted_record = new_price_rules.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_rules_inserted_record": price_rules_inserted_record},
    }
    return res


async def delete_price_rules_id(db: Session, id: int):

    query = db.query(models.PriceRules)
    query = query.filter(and_(models.PriceRules.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        price_rules_deleted = record_to_delete.to_dict()
    else:
        price_rules_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_rules_deleted": price_rules_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    parking_spots_one = query.first()

    parking_spots_one = (
        (
            parking_spots_one.to_dict()
            if hasattr(parking_spots_one, "to_dict")
            else vars(parking_spots_one)
        )
        if parking_spots_one
        else parking_spots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_one": parking_spots_one},
    }
    return res


async def post_parking_spots(db: Session, raw_data: schemas.PostParkingSpots):
    zone_id: int = raw_data.zone_id
    spot_number: str = raw_data.spot_number
    spot_type: str = raw_data.spot_type
    status: str = raw_data.status
    sensor_id: str = raw_data.sensor_id
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "zone_id": zone_id,
        "sensor_id": sensor_id,
        "spot_type": spot_type,
        "updated_at": updated_at,
        "spot_number": spot_number,
    }
    new_parking_spots = models.ParkingSpots(**record_to_be_added)
    db.add(new_parking_spots)
    db.commit()
    db.refresh(new_parking_spots)
    parking_spots_inserted_record = new_parking_spots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_inserted_record": parking_spots_inserted_record},
    }
    return res


async def put_parking_spots_id(db: Session, raw_data: schemas.PutParkingSpotsId):
    id: int = raw_data.id
    zone_id: int = raw_data.zone_id
    spot_number: str = raw_data.spot_number
    spot_type: str = raw_data.spot_type
    status: str = raw_data.status
    sensor_id: str = raw_data.sensor_id
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))
    parking_spots_edited_record = query.first()

    if parking_spots_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "zone_id": zone_id,
            "sensor_id": sensor_id,
            "spot_type": spot_type,
            "updated_at": updated_at,
            "spot_number": spot_number,
        }.items():
            setattr(parking_spots_edited_record, key, value)

        db.commit()
        db.refresh(parking_spots_edited_record)

        parking_spots_edited_record = (
            parking_spots_edited_record.to_dict()
            if hasattr(parking_spots_edited_record, "to_dict")
            else vars(parking_spots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_edited_record": parking_spots_edited_record},
    }
    return res


async def delete_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_spots_deleted = record_to_delete.to_dict()
    else:
        parking_spots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_deleted": parking_spots_deleted},
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "make": make,
        "user_id": user_id,
        "created_at": created_at,
        "is_default": is_default,
        "license_plate": license_plate,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "make": make,
            "user_id": user_id,
            "created_at": created_at,
            "is_default": is_default,
            "license_plate": license_plate,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def post_reservations(db: Session, raw_data: schemas.PostReservations):
    user_id: int = raw_data.user_id
    spot_id: int = raw_data.spot_id
    vehicle_id: int = raw_data.vehicle_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time_expected: str = convert_to_datetime(raw_data.end_time_expected)
    actual_exit_time: str = convert_to_datetime(raw_data.actual_exit_time)
    reservation_status: str = raw_data.reservation_status
    final_cost: float = raw_data.final_cost

    record_to_be_added = {
        "spot_id": spot_id,
        "user_id": user_id,
        "final_cost": final_cost,
        "start_time": start_time,
        "vehicle_id": vehicle_id,
        "actual_exit_time": actual_exit_time,
        "end_time_expected": end_time_expected,
        "reservation_status": reservation_status,
    }
    new_reservations = models.Reservations(**record_to_be_added)
    db.add(new_reservations)
    db.commit()
    db.refresh(new_reservations)
    reservations_inserted_record = new_reservations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_inserted_record": reservations_inserted_record},
    }
    return res


async def put_reservations_id(db: Session, raw_data: schemas.PutReservationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    spot_id: int = raw_data.spot_id
    vehicle_id: int = raw_data.vehicle_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time_expected: str = convert_to_datetime(raw_data.end_time_expected)
    actual_exit_time: str = convert_to_datetime(raw_data.actual_exit_time)
    reservation_status: str = raw_data.reservation_status
    final_cost: float = raw_data.final_cost

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))
    reservations_edited_record = query.first()

    if reservations_edited_record:
        for key, value in {
            "id": id,
            "spot_id": spot_id,
            "user_id": user_id,
            "final_cost": final_cost,
            "start_time": start_time,
            "vehicle_id": vehicle_id,
            "actual_exit_time": actual_exit_time,
            "end_time_expected": end_time_expected,
            "reservation_status": reservation_status,
        }.items():
            setattr(reservations_edited_record, key, value)

        db.commit()
        db.refresh(reservations_edited_record)

        reservations_edited_record = (
            reservations_edited_record.to_dict()
            if hasattr(reservations_edited_record, "to_dict")
            else vars(reservations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_edited_record": reservations_edited_record},
    }
    return res


async def get_zones(db: Session):

    query = db.query(models.Zones)

    zones_all = query.all()
    zones_all = (
        [new_data.to_dict() for new_data in zones_all] if zones_all else zones_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_all": zones_all},
    }
    return res


async def delete_zones_id(db: Session, id: int):

    query = db.query(models.Zones)
    query = query.filter(and_(models.Zones.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        zones_deleted = record_to_delete.to_dict()
    else:
        zones_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_deleted": zones_deleted},
    }
    return res


async def get_facilities(db: Session):

    query = db.query(models.Facilities)

    facilities_all = query.all()
    facilities_all = (
        [new_data.to_dict() for new_data in facilities_all]
        if facilities_all
        else facilities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_all": facilities_all},
    }
    return res


async def get_facilities_id(db: Session, id: int):

    query = db.query(models.Facilities)
    query = query.filter(and_(models.Facilities.id == id))

    facilities_one = query.first()

    facilities_one = (
        (
            facilities_one.to_dict()
            if hasattr(facilities_one, "to_dict")
            else vars(facilities_one)
        )
        if facilities_one
        else facilities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_one": facilities_one},
    }
    return res


async def put_facilities_id(db: Session, raw_data: schemas.PutFacilitiesId):
    id: int = raw_data.id
    operator_id: int = raw_data.operator_id
    name: str = raw_data.name
    total_capacity: int = raw_data.total_capacity
    hourly_base_rate: float = raw_data.hourly_base_rate
    geometry: str = raw_data.geometry
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Facilities)
    query = query.filter(and_(models.Facilities.id == id))
    facilities_edited_record = query.first()

    if facilities_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "geometry": geometry,
            "created_at": created_at,
            "operator_id": operator_id,
            "total_capacity": total_capacity,
            "hourly_base_rate": hourly_base_rate,
        }.items():
            setattr(facilities_edited_record, key, value)

        db.commit()
        db.refresh(facilities_edited_record)

        facilities_edited_record = (
            facilities_edited_record.to_dict()
            if hasattr(facilities_edited_record, "to_dict")
            else vars(facilities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_edited_record": facilities_edited_record},
    }
    return res


async def delete_facilities_id(db: Session, id: int):

    query = db.query(models.Facilities)
    query = query.filter(and_(models.Facilities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        facilities_deleted = record_to_delete.to_dict()
    else:
        facilities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_deleted": facilities_deleted},
    }
    return res


async def get_reservations_id(db: Session, id: int):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    reservations_one = query.first()

    reservations_one = (
        (
            reservations_one.to_dict()
            if hasattr(reservations_one, "to_dict")
            else vars(reservations_one)
        )
        if reservations_one
        else reservations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_one": reservations_one},
    }
    return res


async def delete_reservations_id(db: Session, id: int):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reservations_deleted = record_to_delete.to_dict()
    else:
        reservations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_deleted": reservations_deleted},
    }
    return res
