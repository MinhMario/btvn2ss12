# Chứa tất cả các bảng trong DATABASE
import database
from sqlalchemy import Column, Integer, String


class CustomerModel(database.Base):
    # Tên bảng trong database
    __tablename__ = "customers"

    # Các thuộc tính, cột của bảng

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=False)
    address = Column(String(255), nullable=False)
