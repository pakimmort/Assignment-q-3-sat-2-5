from dataclasses import dataclass, field
from typing import Dict, Any, Callable
from llm import get_llm, Message

@dataclass
class AgentResult:
    next_agent: str | None
    context: Dict[str, Any]
    trace: str = ""

class CareerAgent:
    def __init__(self, tools: Dict[str, Callable]):
        self.tools = tools
        self.llm = get_llm()

    def run(self, context: Dict[str, Any]) -> AgentResult:
        user_interests = context.get("interests", ["tech", "problem-solving"])
        _ = self.llm.chat([Message(role="user", content=f"career suggestions for {user_interests}")])
        # Suggest 3 paths directly (deterministic for offline)
        suggestions = ["Data Analyst", "Frontend Developer", "Cloud Engineer"]
        context["suggestions"] = suggestions
        context["chosen_path"] = context.get("chosen_path", suggestions[0])
        trace = f"[CareerAgent] suggestions={suggestions}, chosen={context['chosen_path']}"
        return AgentResult(next_agent="SkillAgent", context=context, trace=trace)

class SkillAgent:
    def __init__(self, tools: Dict[str, Callable]):
        self.tools = tools

    def run(self, context: Dict[str, Any]) -> AgentResult:
        path = context["chosen_path"]
        roadmap = self.tools["get_career_roadmap"](path)
        context["roadmap"] = roadmap
        trace = f"[SkillAgent] roadmap for {path}: {roadmap['skills'][:3]}..."
        return AgentResult(next_agent="JobAgent", context=context, trace=trace)

class JobAgent:
    def __init__(self, tools: Dict[str, Callable]):
        self.tools = tools

    def run(self, context: Dict[str, Any]) -> AgentResult:
        path = context["chosen_path"]
        roles = [
            {"title": "Junior " + path, "req": "0-1 yrs"},
            {"title": path + " Intern", "req": "Internship"},
            {"title": path + " Assistant", "req": "Entry-level"},
        ]
        context["roles"] = roles
        trace = f"[JobAgent] roles surfaced: {[r['title'] for r in roles]}"
        return AgentResult(next_agent=None, context=context, trace=trace)
