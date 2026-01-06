
from pydantic import BaseModel


class PromptModel(BaseModel):
    content: str
    id: str
    role: str

class RequestModel(BaseModel):
    prompt: PromptModel
    threadId: str   
    responseId: str 


