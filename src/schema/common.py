from pydantic import BaseModel

class ResponseList(BaseModel):
    
    data: list[dict]
    message: str = "OK"
    status_code: int
    total: int = 0
    success: bool = True
    
    model_config = {
        "from_attributes": True
    }

class ResponseData(BaseModel):
    
    data: dict
    message: str = "OK"
    status_code: int
    success: bool = True