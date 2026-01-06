from dotenv import load_dotenv

import uvicorn
import yfinance as yf

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import SystemMessage,HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver

from pydantic import BaseModel

from models.analysis_models import RequestModel


load_dotenv()

model = ChatOpenAI(
    model="c1/openai/gpt-5/v-20251230",
    base_url="https://api.thesys.dev/v1/embed",
)

checkpointer = InMemorySaver()


@tool("get_stock_data",description='A function that return realtime stock data based on a ticker symbol')
def get_stock_data(ticker: str):
    print(ticker)
    return yf.Ticker(ticker).info

@tool("get_stock_news",description='A function that return realtime stock news based on a ticker symbol')
def get_stock_news(ticker: str):
    print(ticker)
    return yf.Ticker(ticker).news

@tool("get_stock_historical_data",description='A function that return realtime stock historical data based on a ticker symbol')
def get_stock_historical_data(ticker: str):
    print(ticker)
    return yf.Ticker(ticker).history(period="1d")

agent = create_agent(
    model = model,
    tools=[get_stock_data,get_stock_news,get_stock_historical_data],
    checkpointer=checkpointer
)

app = FastAPI()

@app.post("/api/chat")
async def chat(request: RequestModel):
    config = {'configurable': {'thread_id': request.threadId}}

    def generate():
        for chunk,_ in agent.stream({
            'configurable': {'thread_id': request.threadId},
            'messages': [
                SystemMessage(content="You are a Stock market analyst assistant. You have ability to get real-time and historical stock market data and analyze it. You can use this data to make predictions about future stock prices. You can use this data to make predictions about future stock prices."),
                HumanMessage(content=request.prompt.content)
            ]
        },
        stream_mode="messages",
        config=config
        ):
            yield chunk.content 

    return StreamingResponse(generate(), media_type="text/event-stream",
    headers={
        "Cache-Control": "no-cache, no-transform",
        "Connection": "keep-alive",
    }   )    


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8888)
