"""
crew_engine.py — Framework-Free Sovereign Agent Swarm Orchestrator
Pure asyncio, zero LangChain dependencies.
Part of Trishula Sovereign Fleet (Trishula Software)
"""

import asyncio
from typing import Dict, Any, List, Callable, Optional
from pydantic import BaseModel

class SovereignAgent(BaseModel):
    name: str
    role: str
    backstory: str
    goal: str

class SovereignTask(BaseModel):
    description: str
    assigned_agent: str
    expected_output: str

class SovereignCrew:
    """Async orchestration queue for coordinating specialist agents."""
    def __init__(self, agents: List[SovereignAgent], tasks: List[SovereignTask]):
        self.agents = {a.name: a for a in agents}
        self.tasks = tasks

    async def kickoff_sequential(self, executor_fn: Callable[[SovereignAgent, SovereignTask, str], Any]) -> Dict[str, Any]:
        """Executes tasks in sequential pipeline, passing context downstream."""
        context = ""
        results = []
        for task in self.tasks:
            agent = self.agents.get(task.assigned_agent)
            if not agent:
                continue
            output = await executor_fn(agent, task, context)
            results.append({"task": task.description, "output": output})
            context += f"\nOutput from {agent.name}:\n{output}"
        return {"status": "SUCCESS", "results": results}
