import requests
import json
import os

def llm_answer():
    # Load prompt from file
    with open("prompt.txt", "r") as f:
        prompt = f.read()

    # API call
    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": "Bearer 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",  # replace with your key
            "Content-Type": "application/json"
        },
        data=json.dumps({
            "model": "nvidia/nemotron-3-super-120b-a12b:free",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        })
    )

    # Convert response to JSON
    res_json = response.json()

    # # Debug (optional)
    # print(json.dumps(res_json, indent=2))

    answer=""
    # Clean output
    if "choices" in res_json:
        content = res_json["choices"][0]["message"]["content"]

        print("\nFINAL OUTPUT:\n")

        for line in content.split("\n"):
            if ":" in line:
                key = line.split(":")[0].lower()
                if key in ["title", "start", "end", "explanation"]:
                    answer+=line
        return answer
    else:
        return "API error"
    