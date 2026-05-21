
from pydantic import BaseModel
from app.workflows.content_pipeline import run_pipeline
router = APIRouter()
class ContentRequest(BaseModel):
    topic: str
    audience: str
@router.post("/generate-content")
def generate_content(data: ContentRequest):
    result = run_pipeline(data.topic, data.audience)
    return result
