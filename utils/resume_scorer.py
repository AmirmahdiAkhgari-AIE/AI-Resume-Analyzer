def calculate_score(text, skills):
    score = 0

    if len(skills) >= 3:
        score += 30
    elif len(skills) > 0:
        score += 15

    if "project" in text:
        score += 20

    if "experience" in text:
        score += 20

    if "education" in text or "degree" in text:
        score += 15

    if "github" in text:
        score += 10

    if score > 100:
        score = 100

    return score
