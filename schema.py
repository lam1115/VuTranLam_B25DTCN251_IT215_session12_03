from pydantic import BaseModel, ConfigDict
from datetime import datetime


class ShipmentUpdate(BaseModel):
    receiver_name: str
    delivery_address: str


class ShipmentResponse(BaseModel):
    receiver_name: str
    delivery_address: str

    model_config = ConfigDict(from_attributes=True)


class ApiResponse(BaseModel):
    statusCode: int
    message: str
    data: ShipmentResponse | None = None
    error: str | None = None
    path: str
    timestamp: datetime
