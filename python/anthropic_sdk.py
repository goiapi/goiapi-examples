"""Call a Claude model through GoiAPI with the Anthropic Python SDK.

pip install anthropic
export GOIAPI_API_KEY="sk-..."
"""

import os

import anthropic

client = anthropic.Anthropic(base_url="https://api.goiapi.com", api_key=os.environ["GOIAPI_API_KEY"])

message = client.messages.create(
    model="goiapi/claude-sonnet-5-5",
    max_tokens=512,
    messages=[{"role": "user", "content": "Xin chào"}],
)
print(message.content[0].text)
