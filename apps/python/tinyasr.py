import queue
import sounddevice as sd
from faster_tinyasr import Recognizer

asr = Recognizer("en")
audio_queue = queue.Queue()

def callback(indata, frames, time, status):
    audio_queue.put(bytes(indata))

stream = sd.RawInputStream(
    samplerate=16000, channels=1, dtype="int16", callback=callback,
)

print("Listening... speak into the microphone (Ctrl+C to exit)")

with stream:
    recognizer_stream = asr.stream(sample_rate=16000)
    try:
        while True:
            chunk = audio_queue.get()
            for event in recognizer_stream.feed(chunk):
                if event.type == "partial":
                    
                    print(f"\r{event.text}", end="", flush=True)
                elif event.type == "final":
                    
                    print(f"\n {event.text}")
    except KeyboardInterrupt:
        recognizer_stream.finish()
        print("\nStopped.")