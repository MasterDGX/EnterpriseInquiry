# schemas/company.py

from pydantic import BaseModel


class CompanyInfo(BaseModel):
    company_name: str
    website: str | None = None
    description: str | None = None
    industry: str | None = None
    source: str | None = None