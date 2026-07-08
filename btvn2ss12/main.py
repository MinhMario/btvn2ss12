from fastapi import FastAPI, Depends, HTTPException, status
from database import Base, engine
from models import *
from sqlalchemy.orm import Session
from database import *
from schemas import *
from customerservice import *

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Chạy dự án thành công"}


# Code API để cập nhật thông tin khách hàng
@app.put("/customers/{customer_id}", response_model=UpdateCustomerResponse, status_code=status.HTTP_200_OK)
def handle_update_customer(customer_id: int, customer_update: CustomerUpdateRequest, db: Session = Depends(get_database)):
    updated_customer_db = update_customer_service(customer_id=customer_id, customer_update=customer_update, db=db)
    if not updated_customer_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Khong tim thay khach hang")
    return {
        'message': 'Customer updated successfully',
        'data': updated_customer_db
    }
