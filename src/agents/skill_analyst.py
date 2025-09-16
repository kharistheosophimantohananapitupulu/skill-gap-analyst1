class SkillAnalyst:
    def run(self, cv_data: dict) -> dict:
        explicit = cv_data.get("skills", [])
        implicit = []

        # contoh infer implicit skills
        if "TensorFlow" in explicit:
            implicit.append("Deep Learning")
        if any("chatbot" in p.lower() for p in cv_data.get("projects", [])):
            implicit.append("NLP")

        return {
            "explicit": explicit,
            "implicit": implicit
        }
