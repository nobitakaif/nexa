from langgraph.graph import StateGraph, START, END
from schema.agent_state import AgentState
from config import call_llm, call_tools, route_after_llm 

def build_graph():
    graph = StateGraph(AgentState)
    graph.add("llm", call_llm)
    graph.add_node("tools" , call_tools)

    graph.add_edge(START, "llm")
    graph.add_conditional_edges(
        "llm", route_after_llm,
        { "tools" : "tools", "end" : END}
    )
    graph.add_edge("tools", "llm")
    return graph.compile()