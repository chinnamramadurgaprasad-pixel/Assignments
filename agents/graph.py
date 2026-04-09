from langgraph.graph import StateGraph
from agents.planner import planner_agent
from agents.researcher import research_agent

def build_graph():

    graph = StateGraph(dict)

    graph.add_node("planner", planner_agent)
    graph.add_node("researcher", research_agent)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "researcher")

    graph.set_finish_point("researcher")

    return graph.compile()