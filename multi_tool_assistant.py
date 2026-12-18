from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage,HumanMessage
# from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()
import os
# from langgraph.checkpoint.memory import InMemorySaver
# checkpointer=InMemorySaver()

llm=ChatGroq(model="openai/gpt-oss-20b",api_key=os.getenv("GROQ_API_KEY"))

@tool
def calculate_budget(income: float, expenses: float) -> float:
    """Calculate savings by subtracting expenses from income."""
    savings = income - expenses
    return savings

@tool
def get_weather(city: str) -> str:
    """Get weather information for a given city."""
    return f"Sample weather information for {city}."

tools=[calculate_budget,
       get_weather]
llm_with_tools = llm.bind_tools(tools)
tool_map = {
    "calculate_budget": calculate_budget,
    "get_weather": get_weather
}

messages = [
    HumanMessage(
    content="Calculate my savings. My income is 30000 and expenses are 18000. Also tell me the weather in Chennai."
)]

response = llm_with_tools.invoke(messages)

while True:
    response = llm_with_tools.invoke(messages)

    messages.append(response)

    if not response.tool_calls:
        print("Final Answer:", response.content)
        break

    for tool_call in response.tool_calls:
        selected_tool = tool_map[tool_call["name"]]

        result = selected_tool.invoke(tool_call["args"])

        print("Tool result:", result)

        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            )
        )