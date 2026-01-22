from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.server import StudioServerParameter
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
import os
load_dotenv()

# Initialize the MCP client with StudioServerParameter
studio_params = StudioServerParameter(
    model="claude-3-opus-20240229",
    temperature=0.7,
    max_tokens=4096,
    server_url="https://api.anthropic.com/v1",
    api_key=os.getenv("ANTHROPIC_API_KEY")  # Load from environment variable
)

mcp = MultiServerMCPClient(
    server_parameters=[studio_params],
    default_server_index=0
)

# Test the MCP client
print("MCP Client initialized:", mcp)
print("Available servers:", mcp.get_available_servers())










