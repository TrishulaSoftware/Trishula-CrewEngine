from crew_engine import SovereignAgent, SovereignTask, SovereignCrew

def create_sample_crew():
    analyst = SovereignAgent(name="Analyst", role="Intelligence Officer", backstory="Examines raw telemetry", goal="Find alpha")
    task = SovereignTask(description="Review target", assigned_agent="Analyst", expected_output="Tactical brief")
    return SovereignCrew(agents=[analyst], tasks=[task])
