def get_career_roadmap(path: str) -> dict:
    base = {
        "Data Analyst": ["Python", "SQL", "Pandas", "Data Viz", "Statistics"],
        "Frontend Developer": ["HTML", "CSS", "JavaScript", "React", "Testing"],
        "Cloud Engineer": ["Linux", "Networking", "AWS", "Terraform", "CI/CD"],
    }
    skills = base.get(path, ["Critical Thinking", "Problem Solving"])
    milestones = [
        "Learn fundamentals",
        "Build 2 portfolio projects",
        "Contribute to open-source",
        "Prepare resume + mock interviews",
    ]
    return {"path": path, "skills": skills, "milestones": milestones}
