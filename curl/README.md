# curl

## OpenAI format (Chat Completions)

```bash
curl https://api.goiapi.com/v1/chat/completions \
  -H "Authorization: Bearer $GOIAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "goiapi/claude-sonnet-5-5",
    "messages": [{"role": "user", "content": "Xin chào"}]
  }'
```

## Anthropic format (Messages)

```bash
curl https://api.goiapi.com/v1/messages \
  -H "x-api-key: $GOIAPI_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "goiapi/claude-sonnet-5-5",
    "max_tokens": 512,
    "messages": [{"role": "user", "content": "Xin chào"}]
  }'
```

## List models

```bash
curl https://api.goiapi.com/v1/models -H "Authorization: Bearer $GOIAPI_API_KEY"
```

Docs: https://goiapi.com/docs/tich-hop/curl
