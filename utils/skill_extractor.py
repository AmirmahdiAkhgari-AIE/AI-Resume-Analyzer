def extract_skills(text):
    skills_database = [
        "python",
        "machin learning",
        "deep learning",
        "tensorflow",
        "pytorch",
        "sql",
        "docker",
        "git",
        "opencv",
        "numpy",
        "pandas"        
    ]
    found_skills =[]
    
    text = text.lower()
    
    for skill in skills_database:
        if skill in text:
            found_skills.append(skill)
            
    return found_skills