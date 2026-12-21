import os
from pathlib import Path

import anthropic
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env.local")

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
buggy_code = """
function add(a, b) {
  return a - b;
}
"""

response = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=2048,
    system="You are a senior code reviewer. Give feedback in one paragraph.",
    messages=[
        {"role": "user", "content": f"Review this code:\n{buggy_code}"},
    ],
)

for block in response.content:
    if block.type == "text":
        print(block.text)

