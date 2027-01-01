import time
from whisperpipe import pipeStream
from agent import run_agent

transcriber = pipeStream(
    model="small",
    language="en",              
    finalization_delay=3.0,     
    debug_mode=True
)
def on_speech(text:str):
    print(f"you said : {text}" )
    transcriber.pause_streaming()
    try:
        run_agent(text)
    finally:
        transcriber.resume_streaming()


transcriber.set_def_callback(on_speech)
transcriber.start_streaming()

print("Listening... speak into the microphone, press Ctrl+C to exit")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    transcriber.stop_streaming()
    print("\nStopped.")