from sqlalchemy import DateTime, Integer, String, Column, UUID, ForeignKey
from app.database import Base, engine
from datetime import datetime
import uuid
from users.models import Usermodel
from sqlalchemy.orm import relationship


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

    user_id = Column(UUID, ForeignKey("users.id", ondelete="CASCADE"))
