from tools.company.company_search import CompanySearchTool
from schemas.research import ResearchResult


class ResearchService:
    """
    企业调研服务

    当前版本：
        企业名称
            ↓
        CompanySearchTool
            ↓
        返回企业基础信息
    """

    def __init__(self):

        self.company_tool = CompanySearchTool()

    def research(self, company_name: str) -> ResearchResult:

        company_info = self.company_tool.run(company_name)

        return ResearchResult(
            company=company_info
        )


if __name__ == "__main__":

    service = ResearchService()

    result = service.research(
        "阿里巴巴科技有限公司"
    )

    print(result.model_dump())