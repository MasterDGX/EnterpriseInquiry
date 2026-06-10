from duckduckgo_search import DDGS
from schemas.company import CompanyInfo
from tools.base.base_tool import BaseTool

class CompanySearchTool(BaseTool):
    """
    企业基础信息搜索工具
    """

    name = "company_search"

    description = "Search basic company information"

    def run(self, company_name: str) -> CompanyInfo:

        query = f"{company_name} 官网"

        website = None
        description = None

        try:

            with DDGS() as ddgs:

                results = list(
                    ddgs.text(
                        query,
                        max_results=5
                    )
                )

            if results:

                first = results[0]

                website = first.get("href")

                description = first.get("body")

        except Exception as e:

            print(f"[CompanySearchTool] Error: {e}")

        return CompanyInfo(
            company_name=company_name,
            website=website,
            description=description,
            industry=None,
            source="duckduckgo"
        )


if __name__ == "__main__":

    tool = CompanySearchTool()

    result = tool.run("江苏苏盐井神股份有限公司")

    print(result.model_dump())