class MarketIntel:
    def run(self, role: str) -> dict:
       # for demo: hardcoded, can be replaced with job market API
        if role.lower() == "senior ai engineer":
            in_demand = ["Python", "Deep Learning", "MLOps", "Cloud", "Docker"]
        else:
            in_demand = ["Python", "SQL"]

        return {"in_demand": in_demand}
# For demo -> market requirements are hardcoded (Senior AI Engineer).  
# But can be improved -> use API (e.g., LinkedIn Jobs, Indeed).  