from career_mentor.tools import get_career_roadmap
from career_mentor.runner import Runner

def main():
    tools = {
        "get_career_roadmap": get_career_roadmap,
    }
    runner = Runner(tools)
    context = {
        "interests": ["data", "visualization", "business"],
        "chosen_path": "Data Analyst",  # you can change this to try others
    }
    result = runner.run("CareerAgent", context)
    print("=== Career Mentor Agent ===")
    print("Chosen Path:", result["chosen_path"])
    print("Top Skills:", ", ".join(result["roadmap"]["skills"]))
    print("Milestones:", " -> ".join(result["roadmap"]["milestones"]))
    print("Sample Roles:", [r["title"] for r in result["roles"]])
    print("\n-- Handoff Trace --")
    for step in result["_trace"]:
        print(step)

if __name__ == "__main__":
    main()
