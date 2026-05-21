
from app.routes.content_routes import router
app = FastAPI(title="Autonomous Content Pipeline")
app.include_router(router)
@app.get("/")
def home():
    return {"message": "Content Pipeline Running"}
