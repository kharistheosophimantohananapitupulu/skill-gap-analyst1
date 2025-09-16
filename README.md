# AI-Powered Skill Gap Analyst

## Project Objective 
Build a simple multi-agent system to help recruiters automatically analyze candidate CVs.  
This system:
1. Parses CV into structured data.
2. Identifies explicit & implicit skills.
3. Collects market requirements for a specific role (for example Senior AI Engineer).
4. Generates skill-gap report & upskilling recommendations.

## Architecture Overview
- **CV Parsing Agent** -> parse CV .txt to JSON.  
- **Skill Analyst Agent** -> analyze explicit + implicit skills.  
- **Market Intelligence Agent** -> fetch market requirements (simulated).  
- **Report Agent** -> combine results into Markdown report.  
- **LangGraph/State Machine Flow** -> manage orchestration between agents.  

## Setup Environment
1. Clone repository:
   ```bash
   git clone https://github.com/username/skill-gap-analyst.git
   cd skill-gap-analyst
2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate     # Windows
# or
source venv/bin/activate  # Mac/Linux
3. Install Dependencies
pip install -r requirements.txt
langchain
langgraph
openai
pandas
## Run the Application
python main.py
outputs/report.md