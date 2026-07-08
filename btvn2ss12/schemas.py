from pydantic import BaseModel, ConfigDict


class CustomerUpdateRequest(BaseModel):
    full_name: str
    phone: str
    address: str


class CustomerResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    address: str

    model_config = ConfigDict(from_attributes=True)


class UpdateCustomerResponse(BaseModel):
    message: str
    data: CustomerResponse
