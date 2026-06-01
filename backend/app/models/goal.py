from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Numeric

from app.database.base import Base


class Goal(Base):
    __tablename__ = "goals"

    id = Column(Integer, primary_key=True)

    title = Column(String(255))

    category = Column(String(100))

    status = Column(String(50))

    target_value = Column(Numeric)

    current_value = Column(Numeric)