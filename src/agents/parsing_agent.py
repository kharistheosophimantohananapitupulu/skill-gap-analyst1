class ParsingAgent:
    def run(self, cv_path: str) -> dict:
        with open(cv_path, "r", encoding="utf-8") as f:
            text = f.read()

        # naive parser (dummy fordemo)
        return {
            "name": "John Doe",
            "education": ["MSc Computer Science"],
            "experience": ["AI Engineer at XYZ (3 years)"],
            "skills": ["Python", "TensorFlow", "SQL"],
            "projects": ["Built NLP chatbot using BERT"]
        }
## Parsing Agent is responsible for reading the raw CV file (sample_cv.txt) and converting it into structured data (dict).  
## Later, it can be improved using an NLP parser.  

