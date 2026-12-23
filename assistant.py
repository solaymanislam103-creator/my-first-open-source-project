
import json
import urllib.request
import urllib.error

MODEL = "qwen2.5:1.5b"
API_URL = "http://localhost:11434/api/chat"

print("=" * 40)
print("       SOLAYMAN AI ASSISTANT")
print("=" * 40)
print("Type 'exit' to quit.\n")

messages = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    data = {
        "model": MODEL,
        "messages": messages,
        "stream": False
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result["message"]["content"]
        print("\nAssistant:", answer, "\n")

        messages.append({
            "role": "assistant",
            "content": answer
        })

    except urllib.error.URLError:
        print("\nAssistant: Ollama is not running.\n")
    except Exception as error:
        print("\nError:", error, "\n")
