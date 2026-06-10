# schemas/website.py

from pydantic import BaseModel


class WebsiteInfo(BaseModel):
    url: str

    title: str | None = None

    company_intro: str | None = None

    products: list[str] = []

    news_links: list[str] = []

    source: str | None = None