
import json
from main import open_app


OPEN_APP_TOOL = {
    "type": "function",
    "function": {
        "name": "open_app",
        "description": "Open an installed application on Windows and check that its window appears.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "The application name, e.g. 'Notepad', 'Brave', 'Calculator'."
                }
            },
            "required": ["name"]
        }
    }
}

ALL_TOOLS = [OPEN_APP_TOOL]




def execute_tool(name: str, arguments: str) -> dict:
    args = json.loads(arguments)
    if name == "open_app":
        return open_app(args["name"])
    return {"ok": False, "error": f"Unknown tool: {name}"}