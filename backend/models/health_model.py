from pydantic import BaseModel

class HealthRequest(BaseModel):
    inputs: list[float]

class HealthResponse(BaseModel):
    response: int
