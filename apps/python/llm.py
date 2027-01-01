from openai import OpenAI
import os
from dotenv import load_dotenv
from tools import ALL_TOOLS, execute_tool

load_dotenv()

class LLM:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.environ['GROQ_API_KEY'],
            base_url="https://api.groq.com/openai/v1"
        )
        self.model = os.environ.get("LLM_MODEL", os.environ['GROQ_MODEL'])
    
    def ask(self, messages, tools=None):
        kwargs = {
            "model": self.model,
            "messages": messages,
        }
        if tools is not None:
            kwargs["tools"] = tools
        return self.client.chat.completions.create(**kwargs)
        
llm =  LLM()

user_input = input("you: ")

response = llm.ask(
    messages=[{"role": "user", "content": user_input}],
    tools=ALL_TOOLS,
)

message = response.choices[0].message

if message.tool_calls:
    for call in message.tool_calls:
        result = execute_tool(call.function.name, call.function.arguments)
        print("Tool result:", result)
else:
    print("LLM said:", message.content)