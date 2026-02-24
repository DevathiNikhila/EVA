import datetime

from pydantic import BaseModel

class ReminderResponse(BaseModel):
    id: str
    title: str
    description: str
    schedule_time: datetime.datetime
    next_schedule_time: datetime.time
    is_active: bool
    is_deleted: bool
    is_archived: bool