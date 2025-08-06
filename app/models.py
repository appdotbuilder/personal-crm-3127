from sqlmodel import SQLModel, Field, Relationship, JSON, Column
from datetime import datetime, date
from typing import Optional, List, Dict
from enum import Enum


class ReminderType(str, Enum):
    FOLLOW_UP = "follow_up"
    BIRTHDAY = "birthday"
    ANNIVERSARY = "anniversary"
    CUSTOM = "custom"


class ReminderStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    DISMISSED = "dismissed"


class DiscussionType(str, Enum):
    PHONE_CALL = "phone_call"
    EMAIL = "email"
    IN_PERSON = "in_person"
    VIDEO_CALL = "video_call"
    TEXT_MESSAGE = "text_message"
    OTHER = "other"


# Persistent models (stored in database)
class Contact(SQLModel, table=True):
    __tablename__ = "contacts"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=200, index=True)
    email: Optional[str] = Field(default=None, max_length=255)
    phone: Optional[str] = Field(default=None, max_length=50)
    workplace: Optional[str] = Field(default=None, max_length=200)
    job_title: Optional[str] = Field(default=None, max_length=200)
    birthday: Optional[date] = Field(default=None)
    anniversary: Optional[date] = Field(default=None)
    notes: str = Field(default="", max_length=2000)
    tags: List[str] = Field(default=[], sa_column=Column(JSON))
    social_media: Dict[str, str] = Field(default={}, sa_column=Column(JSON))
    address: Optional[str] = Field(default=None, max_length=500)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    discussions: List["Discussion"] = Relationship(back_populates="contact", cascade_delete=True)
    reminders: List["Reminder"] = Relationship(back_populates="contact", cascade_delete=True)


class Discussion(SQLModel, table=True):
    __tablename__ = "discussions"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    contact_id: int = Field(foreign_key="contacts.id", index=True)
    title: str = Field(max_length=300)
    content: str = Field(max_length=5000)
    discussion_type: DiscussionType = Field(default=DiscussionType.OTHER)
    discussion_date: datetime = Field(default_factory=datetime.utcnow)
    tags: List[str] = Field(default=[], sa_column=Column(JSON))
    follow_up_needed: bool = Field(default=False)
    follow_up_date: Optional[date] = Field(default=None)
    attachments: Dict[str, str] = Field(default={}, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    contact: Contact = Relationship(back_populates="discussions")


class Reminder(SQLModel, table=True):
    __tablename__ = "reminders"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    contact_id: int = Field(foreign_key="contacts.id", index=True)
    title: str = Field(max_length=300)
    description: str = Field(default="", max_length=1000)
    reminder_type: ReminderType = Field(default=ReminderType.CUSTOM)
    reminder_date: date = Field(index=True)
    reminder_time: Optional[datetime] = Field(default=None)
    status: ReminderStatus = Field(default=ReminderStatus.PENDING, index=True)
    is_recurring: bool = Field(default=False)
    recurrence_pattern: Optional[str] = Field(default=None, max_length=100)
    notification_sent: bool = Field(default=False)
    completed_at: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    contact: Contact = Relationship(back_populates="reminders")


# Non-persistent schemas (for validation, forms, API requests/responses)
class ContactCreate(SQLModel, table=False):
    name: str = Field(max_length=200)
    email: Optional[str] = Field(default=None, max_length=255)
    phone: Optional[str] = Field(default=None, max_length=50)
    workplace: Optional[str] = Field(default=None, max_length=200)
    job_title: Optional[str] = Field(default=None, max_length=200)
    birthday: Optional[date] = Field(default=None)
    anniversary: Optional[date] = Field(default=None)
    notes: str = Field(default="", max_length=2000)
    tags: List[str] = Field(default=[])
    social_media: Dict[str, str] = Field(default={})
    address: Optional[str] = Field(default=None, max_length=500)


class ContactUpdate(SQLModel, table=False):
    name: Optional[str] = Field(default=None, max_length=200)
    email: Optional[str] = Field(default=None, max_length=255)
    phone: Optional[str] = Field(default=None, max_length=50)
    workplace: Optional[str] = Field(default=None, max_length=200)
    job_title: Optional[str] = Field(default=None, max_length=200)
    birthday: Optional[date] = Field(default=None)
    anniversary: Optional[date] = Field(default=None)
    notes: Optional[str] = Field(default=None, max_length=2000)
    tags: Optional[List[str]] = Field(default=None)
    social_media: Optional[Dict[str, str]] = Field(default=None)
    address: Optional[str] = Field(default=None, max_length=500)
    is_active: Optional[bool] = Field(default=None)


class DiscussionCreate(SQLModel, table=False):
    contact_id: int
    title: str = Field(max_length=300)
    content: str = Field(max_length=5000)
    discussion_type: DiscussionType = Field(default=DiscussionType.OTHER)
    discussion_date: Optional[datetime] = Field(default=None)
    tags: List[str] = Field(default=[])
    follow_up_needed: bool = Field(default=False)
    follow_up_date: Optional[date] = Field(default=None)
    attachments: Dict[str, str] = Field(default={})


class DiscussionUpdate(SQLModel, table=False):
    title: Optional[str] = Field(default=None, max_length=300)
    content: Optional[str] = Field(default=None, max_length=5000)
    discussion_type: Optional[DiscussionType] = Field(default=None)
    discussion_date: Optional[datetime] = Field(default=None)
    tags: Optional[List[str]] = Field(default=None)
    follow_up_needed: Optional[bool] = Field(default=None)
    follow_up_date: Optional[date] = Field(default=None)
    attachments: Optional[Dict[str, str]] = Field(default=None)


class ReminderCreate(SQLModel, table=False):
    contact_id: int
    title: str = Field(max_length=300)
    description: str = Field(default="", max_length=1000)
    reminder_type: ReminderType = Field(default=ReminderType.CUSTOM)
    reminder_date: date
    reminder_time: Optional[datetime] = Field(default=None)
    is_recurring: bool = Field(default=False)
    recurrence_pattern: Optional[str] = Field(default=None, max_length=100)


class ReminderUpdate(SQLModel, table=False):
    title: Optional[str] = Field(default=None, max_length=300)
    description: Optional[str] = Field(default=None, max_length=1000)
    reminder_type: Optional[ReminderType] = Field(default=None)
    reminder_date: Optional[date] = Field(default=None)
    reminder_time: Optional[datetime] = Field(default=None)
    status: Optional[ReminderStatus] = Field(default=None)
    is_recurring: Optional[bool] = Field(default=None)
    recurrence_pattern: Optional[str] = Field(default=None, max_length=100)
    notification_sent: Optional[bool] = Field(default=None)


# Response schemas for API endpoints
class ContactResponse(SQLModel, table=False):
    id: int
    name: str
    email: Optional[str]
    phone: Optional[str]
    workplace: Optional[str]
    job_title: Optional[str]
    birthday: Optional[date]
    anniversary: Optional[date]
    notes: str
    tags: List[str]
    social_media: Dict[str, str]
    address: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime


class DiscussionResponse(SQLModel, table=False):
    id: int
    contact_id: int
    title: str
    content: str
    discussion_type: DiscussionType
    discussion_date: datetime
    tags: List[str]
    follow_up_needed: bool
    follow_up_date: Optional[date]
    attachments: Dict[str, str]
    created_at: datetime
    updated_at: datetime


class ReminderResponse(SQLModel, table=False):
    id: int
    contact_id: int
    title: str
    description: str
    reminder_type: ReminderType
    reminder_date: date
    reminder_time: Optional[datetime]
    status: ReminderStatus
    is_recurring: bool
    recurrence_pattern: Optional[str]
    notification_sent: bool
    completed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
