from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class WingoRecord:
    """Data class for Wingo record"""
    id: Optional[int]
    date: str
    day: str
    time: str
    issue_number: str
    number: int
    big_small: str
    colour: str
    created_at: Optional[datetime] = None

@dataclass
class APIResponse:
    """Data class for API response"""
    code: int
    msg: str
    data: dict
    time: Optional[str] = None