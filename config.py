import os
import sys
from openai import AsyncOpenAI   #type: ignore
from agents import set_default_openai_client, function_tool  #type: ignore
from dotenv import load_dotenv    #type: ignore
import subprocess 

try:
    from tavily import TavilyClient #type: ignore
except ModuleNotFoundError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "tavily-python"])
    from tavily import TavilyClient #type: ignore

load_dotenv(override=True)

groq = AsyncOpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)

set_default_openai_client(groq)

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@function_tool
def tavily_search(query: str) -> str:
    """Search the web using Tavily and return summarized results"""
    result = tavily_client.search(query=query, max_results=5)

    summaries = []
    for r in result.get("results", []):
        summaries.append(r.get("content", ""))

    return "\n\n".join(summaries)
