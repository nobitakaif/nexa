from llm import LLM
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage, SystemMessage
from schema.agent_state import AgentState
import json
from tool import ALL_TOOLS, execute_tool

def to_lc_messages(messages) ->list:
    """Convert our dic/OpenAI messages into Langchain message objects"""
    result = []
    for m in messages:
        if isinstance(m, (HumanMessage, AIMessage, ToolMessage, SystemMessage)):
            result.append(m)
            continue
        
        role = m.get("role") if isinstance(m, dict) else m.role
        
        content = m.get("content") if isinstance(m,dict) else m.content
        if role == "user":
            result.append(HumanMessage(content=content))
        
        elif role == "system":
            result.append(SystemMessage(content=content))
        elif role == "assistant":
            result.append(AIMessage(content=content or ""))
        elif role == "tool":
            call_id = m.get("tool_call_id") if isinstance(m,dict) else getattr(m, "tool_call_id", "")
            result.append(ToolMessage(content=str(content), tool_call_id = call_id))
    return result


_llm = LLM()

def call_llm (state:AgentState) -> dict:
    """Send the conversation to the LLM get its next move"""
    lc_messages = to_lc_messages(state["messages"])
    response = _llm.ask(lc_messages, tools=ALL_TOOLS)
    message = response.choices[0].message

    ai = AIMessage(content=message.content or "")
    if message.tool_call:
        ai.tool_calls = [
            {
                "id" : c.id,
                "name" : c.function.name,
                "args" : json.loads(c.function.arguments)
            }
            for c in message.tool_calls
        ]
    return {
        "messages" : [ai],
        "steps" : state["steps"] +1
    }
    
def call_tools(state : AgentState) -> dict:
    """Run every tool the last AI message asked for."""
    last = state["messages"][-1]
    result = []

    for call in last.tool_calls:
        result = execute_tool(call["name"], json.dumps(call["args"]))
        result.append(
            ToolMessage(
                content=str(result),
                tool_call_id= call["id"]
            )
        )
    return {
        "messages" : result
    }
    

def route_after_llm(state:AgentState) ->str:
    """Decide where to go next after the LLM node."""

    last = state["messages"][-1]
    if state["steps"] >= MAX_STEPS:
        return "end"
    if getattr(last, "tool_calls", None):
        return "tools"

    return "end"