from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Clients(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None


class ReadClients(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class StaffResources(BaseModel):
    name: Optional[str]=None
    details: Optional[str]=None


class ReadStaffResources(BaseModel):
    name: Optional[str]=None
    details: Optional[str]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    details: Optional[str]=None


class ReadServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    details: Optional[str]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    appointment_datetime: Optional[Any]=None
    client_id: Optional[int]=None
    resource_id: Optional[int]=None
    service_id: Optional[int]=None


class ReadAppointments(BaseModel):
    appointment_datetime: Optional[Any]=None
    client_id: Optional[int]=None
    resource_id: Optional[int]=None
    service_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostClients(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsClientId(BaseModel):
    client_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostStaffResources(BaseModel):
    name: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PutStaffResourcesResourceId(BaseModel):
    resource_id: Optional[int]=None
    name: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicesServiceId(BaseModel):
    service_id: Optional[int]=None
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    appointment_datetime: Optional[str]=None
    client_id: Optional[int]=None
    resource_id: Optional[int]=None
    service_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutAppointmentsAppointmentId(BaseModel):
    appointment_id: Optional[int]=None
    appointment_datetime: Optional[str]=None
    client_id: Optional[int]=None
    resource_id: Optional[int]=None
    service_id: Optional[int]=None

    class Config:
        from_attributes = True

