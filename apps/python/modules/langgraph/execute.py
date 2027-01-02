from agent import build_graph

def run_agent(user_input: str):
    graph = build_graph()
    state = {
        "messages": [
            {"role": "system", "content": "You are a Windows desktop agent. Use tools to complete the task. Reply with plain text when done."},
            {"role": "user", "content": user_input},
        ],
        "steps": 0,
    }
    result = graph.invoke(state)
    final = result["messages"][-1]
    print("\nAgent:", final.content)
    return final.content


if __name__ == "__main__":
    run_agent("Open Notepad")