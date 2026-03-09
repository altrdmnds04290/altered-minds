from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy.sql import func

from ..db import Base


class Event(Base):
    __tablename__ = 'events'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)
    description = Column(Text, default='')
    starts_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
