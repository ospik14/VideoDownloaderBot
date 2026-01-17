from pydantic import BaseModel
from typing import Optional

class TaskRequests(BaseModel):
    url: str
    compression: bool

class TaskResponse(BaseModel):
    id: Optional[str] = None
    status: str
    message: Optional[str] = None
    file_path: Optional[str] = None