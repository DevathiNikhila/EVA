import datetime

from pydantic import BaseModel


class ReminderRequest(BaseModel):
    title: str
    description: str
    schedule_time: datetime.datetime
    next_schedule_time: datetime.time
    is_active: bool = True
    is_deleted: bool = False
    is_archived: bool = False
