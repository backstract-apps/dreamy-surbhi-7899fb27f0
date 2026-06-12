from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CollaborationRequests(BaseModel):
    idea_id: int
    requester_user_id: int
    status: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCollaborationRequests(BaseModel):
    idea_id: int
    requester_user_id: int
    status: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    idea_id: int
    user_id: int
    content: str
    parent_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadComments(BaseModel):
    idea_id: int
    user_id: int
    content: str
    parent_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class IdeaTags(BaseModel):
    idea_id: int
    tag_name: str
    created_at_dt: Optional[Any]=None


class ReadIdeaTags(BaseModel):
    idea_id: int
    tag_name: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Ideas(BaseModel):
    user_id: int
    title: str
    description: str
    stage: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadIdeas(BaseModel):
    user_id: int
    title: str
    description: str
    stage: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    recipient_user_id: int
    actor_user_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    entity_type: Optional[str]=None
    entity_id: Optional[Union[int, float]]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    recipient_user_id: int
    actor_user_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    entity_type: Optional[str]=None
    entity_id: Optional[Union[int, float]]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Upvotes(BaseModel):
    user_id: int
    idea_id: int
    created_at_dt: Optional[Any]=None


class ReadUpvotes(BaseModel):
    user_id: int
    idea_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    bio: Optional[str]=None
    skills: Optional[str]=None
    location: Optional[str]=None
    social_links: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    bio: Optional[str]=None
    skills: Optional[str]=None
    location: Optional[str]=None
    social_links: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostIdeaTags(BaseModel):
    idea_id: Union[int, float] = Field(...)
    tag_name: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeaTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Union[int, float] = Field(...)
    tag_name: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    bio: Optional[str]=None
    skills: Optional[str]=None
    location: Optional[str]=None
    social_links: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    bio: Optional[str]=None
    skills: Optional[str]=None
    location: Optional[str]=None
    social_links: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCollaborationRequests(BaseModel):
    idea_id: Union[int, float] = Field(...)
    requester_user_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCollaborationRequestsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Union[int, float] = Field(...)
    requester_user_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    idea_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    content: str = Field(..., max_length=100)
    parent_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    content: str = Field(..., max_length=100)
    parent_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUpvotes(BaseModel):
    user_id: Union[int, float] = Field(...)
    idea_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUpvotesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    idea_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    recipient_user_id: Union[int, float] = Field(...)
    actor_user_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    entity_type: Optional[str]=None
    entity_id: Optional[Union[int, float]]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    recipient_user_id: Union[int, float] = Field(...)
    actor_user_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    entity_type: Optional[str]=None
    entity_id: Optional[Union[int, float]]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostIdeas(BaseModel):
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: str = Field(..., max_length=100)
    stage: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeasId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: str = Field(..., max_length=100)
    stage: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetIdeaTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_idea_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeaTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_idea_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCollaborationRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_collaboration_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUpvotesIdQueryParams(BaseModel):
    """Query parameter validation for get_upvotes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUpvotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_upvotes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCollaborationRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_collaboration_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdeasIdQueryParams(BaseModel):
    """Query parameter validation for get_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeasIdQueryParams(BaseModel):
    """Query parameter validation for delete_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
