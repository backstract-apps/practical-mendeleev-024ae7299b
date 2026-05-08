from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    auth_provider: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    auth_provider: Optional[str]=None
    class Config:
        from_attributes = True


class Events(BaseModel):
    user_id: Optional[Union[int, float]]=None
    slug: Optional[str]=None
    name: Optional[str]=None
    location_url: Optional[str]=None
    event_date_dt: Optional[Any]=None


class ReadEvents(BaseModel):
    user_id: Optional[Union[int, float]]=None
    slug: Optional[str]=None
    name: Optional[str]=None
    location_url: Optional[str]=None
    event_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Rsvps(BaseModel):
    event_id: Optional[Union[int, float]]=None
    guest_name: Optional[str]=None
    guest_email: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRsvps(BaseModel):
    event_id: Optional[Union[int, float]]=None
    guest_name: Optional[str]=None
    guest_email: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEvents(BaseModel):
    user_id: Optional[Union[int, float]]=None
    slug: Optional[str]=None
    name: Optional[str]=None
    location_url: Optional[str]=None
    event_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    slug: Optional[str]=None
    name: Optional[str]=None
    location_url: Optional[str]=None
    event_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRsvps(BaseModel):
    event_id: Optional[Union[int, float]]=None
    guest_name: Optional[str]=None
    guest_email: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRsvpsId(BaseModel):
    id: Union[int, float] = Field(...)
    event_id: Optional[Union[int, float]]=None
    guest_name: Optional[str]=None
    guest_email: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    auth_provider: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    auth_provider: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRsvpsIdQueryParams(BaseModel):
    """Query parameter validation for get_rsvps_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRsvpsIdQueryParams(BaseModel):
    """Query parameter validation for delete_rsvps_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
