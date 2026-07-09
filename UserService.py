from models import ShipmentModel
from schema import ShipmentUpdate
from sqlalchemy.orm import Session


def update_shipment(ship: ShipmentUpdate, db: Session, shipment_id: str):
    shipment = (
        db.query(ShipmentModel)
        .filter(ShipmentModel.tracking_code == shipment_id)
        .first()
    )
    if shipment is None:
        return 0

    shipment.receiver_name = ship.receiver_name
    shipment.delivery_address = ship.delivery_address

    db.commit()
    db.refresh(shipment)
    return shipment
