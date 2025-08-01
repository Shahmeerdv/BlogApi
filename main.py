from fastapi import FastAPI
from routers import user_routes, post_routes

app = FastAPI()

app.include_router(user_routes.router)
app.include_router(post_routes.router)
