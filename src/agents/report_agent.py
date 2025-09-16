from pathlib import Path

class ReportAgent:
    def run(self, cv_data: dict, skills: dict, market: dict, output_path: str):
        explicit = skills["explicit"]
        implicit = skills["implicit"]
        in_demand = market["in_demand"]

        missing = [s for s in in_demand if s not in explicit + implicit]

        report = f"""# Candidate Skill Gap Report

## Candidate Summary
- Name: {cv_data['name']}
- Education: {", ".join(cv_data['education'])}
- Experience: {", ".join(cv_data['experience'])}

## Explicit Skills
- {", ".join(explicit)}

## Implicit Skills
- {", ".join(implicit)}

## Market Demands ({'Senior AI Engineer'})
- {", ".join(in_demand)}

## Skill Gap
- Missing: {", ".join(missing) if missing else 'None'}

## Recommendations
- Learn: {", ".join(missing) if missing else 'Already strong profile'}
"""

        Path(output_path).write_text(report, encoding="utf-8")
        return report
