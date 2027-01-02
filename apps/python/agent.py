# agent.py
from llm import LLM
from apps.python.tool import ALL_TOOLS, execute_tool

MAX_STEPS = 8


def run_agent(user_input: str):
    llm = LLM()

    
    messages = [
        {"role": "system", "content": "You are a Windows desktop agent. Use the tools to complete the user's task. When done, reply with plain text."},
        {"role": "user", "content": user_input},
    ]

    for step in range(MAX_STEPS):
        print(f"\n--- step {step + 1} ---")

        response = llm.ask(messages, tools=ALL_TOOLS)
        message = response.choices[0].message

    
        if not message.tool_calls:
            print("Agent:", message.content)
            return message.content

    
        messages.append(message)

        for call in message.tool_calls:
            print(f"LLM wants: {call.function.name}({call.function.arguments})")
            result = execute_tool(call.function.name, call.function.arguments)
            print(f"Result: {result}")

    
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": str(result),
            })

    print("Hit max steps — stopping.")
    return "max steps reached"