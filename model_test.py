import json
import time

from config import client, MODELS
from prompts import EXTRACT_PERSON_PROMPT
from schema import Person

# ============================
# Select Model
# ============================

print("\nAvailable Models\n")

for key, value in MODELS.items():
    print(f"{key}. {value['name']}")

choice = input("\nChoose Model (1/2): ").strip()

if choice not in MODELS:
    print("❌ Invalid Choice!")
    exit()

selected_model = MODELS[choice]

print(f"\nUsing {selected_model['name']}...\n")

# ============================
# Start Timer
# ============================

start = time.perf_counter()

# ============================
# LLM Call
# ============================

person = client.chat.completions.create(
    model=selected_model["id"],
    response_model=Person,
    messages=[
        {
            "role": "user",
            "content": EXTRACT_PERSON_PROMPT,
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

print("=" * 50)
print(f"Model          : {selected_model['name']}")
print(f"Execution Time : {end - start:.2f} sec")
print("=" * 50)

print(person.model_dump())

# ============================
# Save Output
# ============================

filename = (
    f"outputs/{selected_model['name'].lower().replace(' ', '_')}.json"
)

with open(filename, "w") as f:
    json.dump(person.model_dump(), f, indent=4)

# ============================
# Success Message
# ============================

print(f"\n✅ Output saved to: {filename}")