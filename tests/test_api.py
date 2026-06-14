import requests
import json

API_URL = "http://127.0.0.1:8000/ask"

# Random questions generated using gpt models

test_questions = [
    "How do I reverse a list in Python?",
    "What is the difference between a list and tuple?",
    "How do I read a CSV file using pandas?",
    "How do I create a virtual environment?",
    "Explain Python decorators.",
    "How to play cricket?",
    "What is the capital of France?",
    "Write a complete e-commerce website in Python.",
    "Write code for DFS in C++ and Java?",
    "sdvah ssdgs"
]

results = []

for question in test_questions:

    response = requests.post(
        API_URL,
        json={"question": question}
    )

    try:
        response_json = response.json()
    except Exception:
        response_json = {"error": "Invalid JSON response"}

    result = {
        "question": question,
        "status_code": response.status_code,
        "response": response_json
    }

    results.append(result)


    print("\n" + "=" * 80)
    print("QUESTION:")
    print(question)

    print("\nSTATUS:")
    print(response.status_code)

    print("\nRESPONSE:")
    print(json.dumps(response_json, indent=2))

with open("test_cases.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4, ensure_ascii=False)
