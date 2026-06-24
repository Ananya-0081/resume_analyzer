SKILLS = [
    "Python",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "NumPy",
    "Pandas",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Machine Learning",
    "Deep Learning",
    "NLP"
]

def extract_skills(resume_text):

    detected_skills = []

    for skill in SKILLS:

        if skill.lower() in resume_text.lower():
            detected_skills.append(skill)

    return detected_skills