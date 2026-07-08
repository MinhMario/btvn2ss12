from schemas import CustomerUpdateRequest
from sqlalchemy.orm import Session
from models import *


def update_customer_service(customer_id: int, customer_update: CustomerUpdateRequest, db: Session):
    find_customer_db = db.query(CustomerModel).filter(CustomerModel.id == customer_id).first()

    if not find_customer_db:
        return None

    find_customer_db.full_name = customer_update.full_name
    find_customer_db.phone = customer_update.phone
    find_customer_db.address = customer_update.address

    db.commit()
    db.refresh(find_customer_db)

    return find_customer_db
