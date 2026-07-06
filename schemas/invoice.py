from pydantic import BaseModel


class Invoice(BaseModel):
    invoice_number: str
    customer_name: str
    gstin: str
    invoice_date: str
    amount: float