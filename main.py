from fastapi import FastAPI, HTTPException, status, Depends, Request
from sqlalchemy.orm import Session
from datetime import datetime

from database import engine, get_db, Base
from models import ShipmentModel
from schema import ShipmentUpdate, ApiResponse
from UserService import update_shipment

Base.metadata.create_all(bind=engine)
app = FastAPI()


@app.put(
    "/shipments/{shipment_id}",
    response_model=ApiResponse,
    status_code=status.HTTP_200_OK,
)
def update_ship(
    request: Request,
    shipment_id: str,
    ship: ShipmentUpdate,
    db: Session = Depends(get_db),
):
    shipment = update_shipment(ship, db, shipment_id)

    if shipment == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found"
        )

    return {
        "statusCode": 200,
        "message": "Update shipment successfully",
        "data": shipment,
        "error": None,
        "path": request.url.path,
        "timestamp": datetime.now(),
    }
