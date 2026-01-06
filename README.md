# pyAIStockAssistant

A powerful AI-driven stock market analyst assistant capable of real-time data analysis and price predictions.

## Project Structure

- `backend/`: Python/FastAPI backend using LangChain and OpenAI.
- `storefront/`: React/TypeScript frontend using Vite.

## Setup & Running

### Backend

Initialize `uv` and install dependencies:

```bash
uv init
uv add fastapi uvicorn pydantic "langchain[openai]" yfinance python-dotenv
```

Run the backend:

```bash
uv run main.py
```

### Storefront

Create the Vite app (if starting fresh) and install dependencies:

```bash
npm create vite@latest . -- --template react-ts
npm install @thesysai/genui-sdk
npm install @crayonai/react-ui
```

Run the development server:

```bash
npm run dev
```
