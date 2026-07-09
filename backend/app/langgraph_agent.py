from typing import TypedDict

from langgraph.graph import StateGraph, END

from app.ai_agent import generate_summary


class AgentState(TypedDict):
    user_input: str
    result: dict


def summary_node(state: AgentState):
    summary = generate_summary(state["user_input"])
    return {"result": summary}


builder = StateGraph(AgentState)

builder.add_node("summary", summary_node)

builder.set_entry_point("summary")

builder.add_edge("summary", END)

graph = builder.compile()