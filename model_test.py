import json
import time

from config import client, MODELS
from prompts import build_person_prompt, build_invoice_prompt

from schemas.person import Person
from schemas.invoice import Invoice

# ============================
# Select Model
# ============================

print("\nAvailable Models\n")

for key, value in MODELS.items():
    print(f"{key}. {value['name']}")

model_choice = input("\nChoose Model: ").strip()

if model_choice not in MODELS:
    print("Invalid Model")
    exit()

selected_model = MODELS[model_choice]

# ============================
# Select Test
# ============================

TESTS = {
    "1": {
        "name": "Person",
        "file": "test_data/person.txt",
        "schema": Person,
        "prompt": build_person_prompt,
    },
    "2": {
        "name": "Invoice",
        "file": "test_data/invoice.txt",
        "schema": Invoice,
        "prompt": build_invoice_prompt,
    },
}

print("\nAvailable Tests\n")

for key, value in TESTS.items():
    print(f"{key}. {value['name']}")

test_choice = input("\nChoose Test: ").strip()

if test_choice not in TESTS:
    print("Invalid Test")
    exit()

selected_test = TESTS[test_choice]

# ============================
# Read Test Document
# ============================

with open(selected_test["file"], "r") as f:
    document = f.read()

# ============================
# Start Timer
# ============================

start = time.perf_counter()

# ============================
# LLM Call
# ============================

result = client.chat.completions.create(
    model=selected_model["id"],
    response_model=selected_test["schema"],
    messages=[
        {
            "role": "user",
            "content": selected_test["prompt"](document),
        }
    ],
)

# ============================
# Stop Timer
# ============================

end = time.perf_counter()

# ============================
# Print Result
# ============================

print("=" * 60)
print(f"Model : {selected_model['name']}")
print(f"Test  : {selected_test['name']}")
print(f"Execution Time : {end-start:.2f} sec")
print("=" * 60)

print(result.model_dump())

# ============================
# Save Output
# ============================

filename = (
    f"outputs/{selected_model['name'].lower().replace(' ', '_')}_{selected_test['name'].lower()}.json"
)

with open(filename, "w") as f:
    json.dump(result.model_dump(), f, indent=4)

# ============================
# Success Message
# ============================

print(f"\n✅ Output saved to: {filename}")