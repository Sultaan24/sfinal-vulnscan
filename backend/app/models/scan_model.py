from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.database.db import Base


class ScanHistory(Base):

    __tablename__ = "scan_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    url = Column(String)

    score = Column(Integer)

    ssl_status = Column(String)

    cms_name = Column(String)

    scan_time = Column(String)
