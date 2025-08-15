from typing import Dict, Any
from career_mentor.agents import CareerAgent, SkillAgent, JobAgent
from importlib import import_module

class Runner:
    def __init__(self, tools: Dict[str, Any]):
        self.tools = tools
        self.agent_map = {
            "CareerAgent": CareerAgent(self.tools),
            "SkillAgent": SkillAgent(self.tools),
            "JobAgent": JobAgent(self.tools),
        }

    def run(self, start_agent: str, context: Dict[str, Any]) -> Dict[str, Any]:
        trace = []
        current = start_agent
        while current:
            agent = self.agent_map[current]
            result = agent.run(context)
            context = result.context
            trace.append(result.trace)
            current = result.next_agent
        context["_trace"] = trace
        return context
