from src.agents.parsing_agent import ParsingAgent
from src.agents.skill_analyst import SkillAnalyst
from src.agents.market_intel import MarketIntel
from src.agents.report_agent import ReportAgent

class Orchestrator:
    def run(self, cv_path="data/sample_cv.txt", role="Senior AI Engineer"):
        parser = ParsingAgent()
        analyst = SkillAnalyst()
        market = MarketIntel()
        reporter = ReportAgent()

        cv_data = parser.run(cv_path)  # step 1: parsing CV
        skills = analyst.run(cv_data)  # step 2: analisis skills
        market_data = market.run(role) # step 3: cari kebutuhan pasar
        report = reporter.run(cv_data, skills, market_data, "outputs/report.md") # step 4: buat laporan

        print(" Report generated at outputs/report.md")
        return report
