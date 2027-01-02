from fastapi import FastAPI, WebSocket
from faster_tinyasr import Recognizer
import numpy as np
from llm import LLM
from tools import ALL_TOOLS, execute_tool

app = FastAPI()
asr = Recognizer("en")
llm = LLM()


@app.websocket("/ws/transcribe")
async def transcribe(ws: WebSocket):
    await ws.accept()
    stream = asr.stream(sample_rate=16000)

    try:
        while True:
            data = await ws.receive_bytes()
            chunk = np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0
            for event in stream.feed(chunk):
                if event.type == "partial":
                    await ws.send_json({"type": "partial", "text": event.text})
                elif event.type == "final":
                    await ws.send_json({"type": "final", "text": event.text})
                    # Final result arrives → call LLM
                    await handle_command(ws, event.text)

    except Exception:
        pass
    finally:
        for event in stream.finish():
            if event.type == "final":
                await ws.send_json({"type": "final", "text": event.text})


async def handle_command(ws: WebSocket, text: str):
    """Send recognized text to LLM, execute tools, return reply"""
    messages = [
        {"role": "system", "content": "You are a Windows desktop agent. Use tools to complete the task. Reply with plain text when done."},
        {"role": "user", "content": text},
    ]

    for step in range(8):
        response = llm.ask(messages, tools=ALL_TOOLS)
        message = response.choices[0].message

        if not message.tool_calls:
            await ws.send_json({"type": "agent", "text": message.content})
            return

        messages.append(message)
        for call in message.tool_calls:
            result = execute_tool(call.function.name, call.function.arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": str(result),
            })
            await ws.send_json({
                "type": "tool",
                "name": call.function.name,
                "result": result,
            })

    await ws.send_json({"type": "agent", "text": "Max steps reached"})