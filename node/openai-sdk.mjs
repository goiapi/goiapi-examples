// Call a model through GoiAPI with the OpenAI Node.js SDK.
// npm install openai
// GOIAPI_API_KEY="sk-..." node openai-sdk.mjs
import OpenAI from 'openai';

const client = new OpenAI({
  baseURL: 'https://api.goiapi.com/v1',
  apiKey: process.env.GOIAPI_API_KEY,
});

const reply = await client.chat.completions.create({
  model: 'goiapi/claude-sonnet-5-5',
  messages: [{ role: 'user', content: 'Xin chào' }],
});
console.log(reply.choices[0].message.content);
