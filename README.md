# Career Mentor Agent

**Agents:** CareerAgent → SkillAgent → JobAgent
**Tools:** get_career_roadmap

## How it Works
- The **Runner** starts with `CareerAgent` and orchestrates **handoffs** between agents.
- Each agent returns a `next_agent` key and a `context` update.
- Tools are registered in `tools.py` and called by agents.

## Run
```bash
python career_mentor/main.py
```

- The script will print a **handoff trace** you can screenshot for submission.
