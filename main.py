## This is the project entry point. When running python main.py, it will call the Orchestrator to execute all agents.  

from src.orchestrator import Orchestrator

if __name__ == "__main__":
    orch = Orchestrator()
    orch.run()
