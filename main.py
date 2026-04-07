from fastapi import FastAPI
from app.database import Base, engine
from users.routers import user_routes
from app.routers import note_routers

Base.metadata.create_all(engine)

app = FastAPI(title="An advanced note taking app")
app.include_router(user_routes)
app.include_router(note_routers)
