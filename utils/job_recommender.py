def recommend_jobs(skills):

    jobs = []

    if any(skill in skills for skill in [
        "python",
        "machine learning",
        "tensorflow",
        "pytorch"
    ]):
        jobs.append(
            "Machine Learning Engineer"
        )


    if any(skill in skills for skill in [
        "opencv",
        "deep learning"
    ]):
        jobs.append(
            "Computer Vision Engineer"
        )


    if "sql" in skills:
        jobs.append(
            "Data Analyst"
        )


    if "docker" in skills:
        jobs.append(
            "AI Developer"
        )


    return jobs