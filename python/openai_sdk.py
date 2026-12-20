"""Call a model through GoiAPI with the OpenAI Python SDK.

pip install openai
export GOIAPI_API_KEY="sk-..."
"""

import os

from openai import OpenAI

client = OpenAI(base_url="https://api.goiapi.com/v1", api_key=os.environ["GOIAPI_API_KEY"])

reply = client.chat.completions.create(
    model="goiapi/claude-sonnet-5-5",
    messages=[{"role": "user", "content": "Xin chào"}],
)
print(reply.choices[0].message.content)
