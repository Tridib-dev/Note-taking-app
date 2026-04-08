from sqlalchemy import DateTime, Integer, String, Column, UUID, ForeignKey, Boolean
from app.database import Base
from datetime import datetime
import uuid


class Notemodel(Base):
    __tablename__ = "notes"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    priority = Column(Integer, nullable=False)
    description = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=None)
    img_url = Column(String, default=None, nullable=True)
    video_url = Column(String, default=None, nullable=True)
    doc_url = Column(String, default=None, nullable=True)
    bookmark = Column(Boolean, default=False, nullable=False)
    mark_as_read = Column(Boolean, default=False, nullable=False)

    user_id = Column(UUID, ForeignKey("users.id", ondelete="CASCADE"))
