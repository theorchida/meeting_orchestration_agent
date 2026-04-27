## AI will return the meeting tasks in this format, so we can easily parse it and use it in our application.

from pydantic import BaseModel

class MeetingTask(BaseModel):
    name: str
    description: str

class MeetingTaskList(BaseModel):
    tasks: list[MeetingTask]