from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Facilities(BaseModel):
    operator_id: Optional[int]=None
    name: Optional[str]=None
    total_capacity: Optional[int]=None
    hourly_base_rate: Optional[float]=None
    geometry: Optional[str]=None
    created_at: Optional[Any]=None


class ReadFacilities(BaseModel):
    operator_id: Optional[int]=None
    name: Optional[str]=None
    total_capacity: Optional[int]=None
    hourly_base_rate: Optional[float]=None
    geometry: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Zones(BaseModel):
    facility_id: Optional[int]=None
    name: Optional[str]=None
    zone_capacity: Optional[int]=None
    surcharge_multiplier: Optional[float]=None
    created_at: Optional[Any]=None


class ReadZones(BaseModel):
    facility_id: Optional[int]=None
    name: Optional[str]=None
    zone_capacity: Optional[int]=None
    surcharge_multiplier: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    zone_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    status: Optional[str]=None
    sensor_id: Optional[str]=None
    updated_at: Optional[Any]=None


class ReadParkingSpots(BaseModel):
    zone_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    status: Optional[str]=None
    sensor_id: Optional[str]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None


class ReadVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time_expected: Optional[Any]=None
    actual_exit_time: Optional[Any]=None
    reservation_status: Optional[str]=None
    final_cost: Optional[float]=None


class ReadReservations(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time_expected: Optional[Any]=None
    actual_exit_time: Optional[Any]=None
    reservation_status: Optional[str]=None
    final_cost: Optional[float]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    reservation_id: Optional[int]=None
    amount: Optional[float]=None
    payment_processor_ref: Optional[str]=None
    status: Optional[str]=None
    transaction_date: Optional[Any]=None


class ReadTransactions(BaseModel):
    reservation_id: Optional[int]=None
    amount: Optional[float]=None
    payment_processor_ref: Optional[str]=None
    status: Optional[str]=None
    transaction_date: Optional[Any]=None
    class Config:
        from_attributes = True


class PriceRules(BaseModel):
    facility_id: Optional[int]=None
    rule_name: Optional[str]=None
    rule_type: Optional[str]=None
    multiplier: Optional[float]=None
    priority: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadPriceRules(BaseModel):
    facility_id: Optional[int]=None
    rule_name: Optional[str]=None
    rule_type: Optional[str]=None
    multiplier: Optional[float]=None
    priority: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostFacilities(BaseModel):
    operator_id: Optional[int]=None
    name: Optional[str]=None
    total_capacity: Optional[int]=None
    hourly_base_rate: Optional[Any]=None
    geometry: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostZones(BaseModel):
    facility_id: Optional[int]=None
    name: Optional[str]=None
    zone_capacity: Optional[int]=None
    surcharge_multiplier: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutZonesId(BaseModel):
    id: int = Field(...)
    facility_id: Optional[int]=None
    name: Optional[str]=None
    zone_capacity: Optional[int]=None
    surcharge_multiplier: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPriceRulesId(BaseModel):
    id: int = Field(...)
    facility_id: Optional[int]=None
    rule_name: Optional[str]=None
    rule_type: Optional[str]=None
    multiplier: Optional[Any]=None
    priority: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    reservation_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_processor_ref: Optional[str]=None
    status: Optional[str]=None
    transaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: int = Field(...)
    reservation_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_processor_ref: Optional[str]=None
    status: Optional[str]=None
    transaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PostPriceRules(BaseModel):
    facility_id: Optional[int]=None
    rule_name: Optional[str]=None
    rule_type: Optional[str]=None
    multiplier: Optional[Any]=None
    priority: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpots(BaseModel):
    zone_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    status: Optional[str]=None
    sensor_id: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: int = Field(...)
    zone_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    status: Optional[str]=None
    sensor_id: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time_expected: Optional[str]=None
    actual_exit_time: Optional[str]=None
    reservation_status: Optional[str]=None
    final_cost: Optional[Any]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time_expected: Optional[str]=None
    actual_exit_time: Optional[str]=None
    reservation_status: Optional[str]=None
    final_cost: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFacilitiesId(BaseModel):
    id: int = Field(...)
    operator_id: Optional[int]=None
    name: Optional[str]=None
    total_capacity: Optional[int]=None
    hourly_base_rate: Optional[Any]=None
    geometry: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetZonesIdQueryParams(BaseModel):
    """Query parameter validation for get_zones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPriceRulesIdQueryParams(BaseModel):
    """Query parameter validation for get_price_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePriceRulesIdQueryParams(BaseModel):
    """Query parameter validation for delete_price_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteZonesIdQueryParams(BaseModel):
    """Query parameter validation for delete_zones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFacilitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_facilities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFacilitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_facilities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
