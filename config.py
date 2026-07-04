import os
from dotenv import load_dotenv
from openai import OpenAI
import instructor

load_dotenv()

# ===========================
# OpenRouter Client
# ===========================
client = instructor.from_openai(
    OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
    ),
    mode=instructor.Mode.JSON,
)

# ===========================
# Available Models
# ===========================
MODELS = {
    "1": {
        "name": "GPT OSS",
        "id": "openai/gpt-oss-20b:free",
    },
    "2": {
        "name": "Laguna",
        "id": "poolside/laguna-xs-2.1:free",
    },
}

