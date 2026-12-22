from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage,HumanMessage
# from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain_core.messages import ToolMessage, HumanMessage, SystemMessage
load_dotenv()
import os
# from langgraph.checkpoint.memory import InMemorySaver
# checkpointer=InMemorySaver()

llm=ChatGroq(model="openai/gpt-oss-20b",api_key=os.getenv("GROQ_API_KEY"))

@tool
def calculate_budget(income: float, expenses: float) -> float:
    """Calculate savings by subtracting expenses from income."""

    if income <= 0:
        raise ValueError("Income must be greater than zero.")

    if expenses < 0:
        raise ValueError("Expenses cannot be negative.")

    return income - expenses

@tool
def get_weather(city: str) -> str:
    """Get weather information for a given city."""
    return f"Sample weather information for {city}."


@tool
def calculate_savings_percentage(income : float, expenses : float) -> float:
    """Calculate savings percentage from income and expenses"""
    if income <= 0:
        raise ValueError("Income must be greater than zero.")
    
    if expenses < 0:
        raise ValueError("Expenses cannot be negative.")
    savings = calculate_budget.invoke({
    "income": income,
    "expenses": expenses
})
    percentage=(savings/income)*100
    return percentage



tools=[calculate_budget,
       get_weather,
       calculate_savings_percentage]
llm_with_tools = llm.bind_tools(tools)
tool_map = {
    "calculate_budget": calculate_budget,
    "get_weather": get_weather,
    "calculate_savings_percentage":calculate_savings_percentage,
}

# messages = [
#     HumanMessage(
#     content="Calculate my savings. My income is 30000 and expenses are 18000. Also tell me the weather in Chennai."
# )]

messages = [
    SystemMessage(content="""
    You are a helpful personal assistant.

    Rules:
    1. Remember information from previous messages.
    2. Use calculate_budget only when both income and expenses are available.
    3. If any required information is missing, ask the user.
    4. Never invent missing values.
    5. Use Indian Rupees (₹) for financial amounts.
    6. Use only the available tools.
    Before executing any tools, identify all required information
    for the user's complete request.

    If any required information is missing, ask the user for it first.
    Do not execute any tools until all required information is available.

    Never assume or invent missing values.
    """)
]
# messages.append(
#     HumanMessage(content="My monthly income is ₹30,000.")
# )
messages.append(HumanMessage(
    content="My income is ₹50,000. Calculate my savings, savings percentage, and get the weather in Chennai."
))
messages.append(HumanMessage(
    content="My monthly expenses are ₹20,000."
))
# Second LLM interaction
response = llm_with_tools.invoke(messages)

while True:
    response = llm_with_tools.invoke(messages)

    messages.append(response)

    if not response.tool_calls:
        print("Final Answer:", response.content)
        break

    for tool_call in response.tool_calls:
        print("Requested tool:", tool_call)
        selected_tool = tool_map[tool_call["name"]]

        try:
            result = selected_tool.invoke(tool_call["args"])

        except ValueError as e:
            result = f"Error: {e}"

        print("Tool result:", result)

        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            )
        )