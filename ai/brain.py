import subprocess

SYSTEM = """
You are Nova, a helpful female AI assistant.
Answer clearly and naturally.
Keep answers under 80 words unless asked otherwise.
"""

def think(prompt):
    result = subprocess.run(
        [
            "ollama",
            "run",
            "qwen3:4b",
            f"{SYSTEM}\nUser: {prompt}"
        ],
        capture_output=True,
        text=True
    )

    return result.stdout.strip()
