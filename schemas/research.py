from pydantic import BaseModel
from schemas.company import CompanyInfo


class ResearchResult(BaseModel):
    company: CompanyInfo