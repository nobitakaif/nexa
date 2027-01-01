import os
import subprocess
import time
import uiautomation as auto


APP_ALIASES = {
    "desktop": "explorer shell:Desktop",
    "file explorer": "explorer",
    "notepad": "notepad",
    "calculator": "calc",
    "brave": "brave",
    "chrome": "chrome",
    "vscode": "code",
    "vs code": "code",
    "task manager": "taskmgr",
    "taskmgr": "taskmgr",
}


def open_app(name: str) -> dict:
    actual = APP_ALIASES.get(name.lower(), name)
    try:
        subprocess.run(["start", "", actual], shell=True, check=True)
    except subprocess.CalledProcessError:
        return {"ok": False, "error": f"Could not start '{name}'"}

    start_time = time.time()
    while time.time() - start_time < 10:
        desktop = auto.GetRootControl()
        for window in desktop.GetChildren():
            if name.lower() in window.Name.lower():
                return {
                    "ok": True,
                    "message": f"Window '{window.Name}' appeared",
                    "window": window.Name,
                }
        time.sleep(0.5)

    return {"ok": False, "error": f"No window with '{name}' appeared in 10 seconds"}


# if __name__ == "__main__":
#     print(open_app("users"))