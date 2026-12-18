
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage, HumanMessage
from langchain.agents import create_agent
from dotenv import load_dotenv
import os
from langgraph.checkpoint.memory import InMemorySaver

checkpointer = InMemorySaver()

load_dotenv()

# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY")
)


# Define calculator tools
@tool
def multiply_numbers(a: int, b: int) -> int:
    """Multiply two integers and return the result."""
    return a * b


@tool
def add_numbers(a: int, b: int) -> int:
    """Add two integers and return the result."""
    return a + b


@tool
def subtract_numbers(a: int, b: int) -> int:
    """Subtract the second integer from the first integer."""
    return a - b

@tool
def divide_numbers(a: float, b: float) -> str:
    """Divide the first number by the second number."""

    try:
        result = a / b
        return str(result)

    except ZeroDivisionError:
        return "Error: Cannot divide by zero."

tools = [
    multiply_numbers,
    add_numbers,
    subtract_numbers,
    divide_numbers
]


# ---------------------------------
# 1. Manual Tool Calling
# ---------------------------------

llm_with_tools = llm.bind_tools(tools)

user_message = (
    "You must use the divide_numbers tool to divide 10 by 0. "
    "Do not calculate the answer yourself."
)

messages = [HumanMessage(content=user_message)]

tool_map = {
    "multiply_numbers": multiply_numbers,
    "add_numbers": add_numbers,
    "subtract_numbers": subtract_numbers,
    "divide_numbers":divide_numbers
}

print("\n--- Manual Tool Calling ---")

while True:
    response = llm_with_tools.invoke(messages)
    messages.append(response)

    if not response.tool_calls:
        break

    for tool_call in response.tool_calls:
        tool_name = tool_call["name"]
        selected_tool = tool_map.get(tool_name)

        if selected_tool is None:
            print("Unknown tool:", tool_name)
            continue

        result = selected_tool.invoke(tool_call["args"])
        print("Tool result:", result)

        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            )
        )

print("Final Answer:", response.content)


# ---------------------------------
# 2. LangChain Agent
# ---------------------------------

print("\n--- LangChain Agent ---")

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
       """You are a helpful calculator assistant.

1. Always use the available tools for mathematical calculations.
2. Never calculate results yourself when a suitable tool is available.
3. If a tool returns an error message, explain that error clearly to the user.
4. Never invent a result when a tool operation fails."""
    ),
    checkpointer=checkpointer
)
config = {
    "configurable": {
        "thread_id": "conversation_1"
    }
}
result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Use the divide_numbers tool to divide 10 by 0."
        },
    ]
},config=config)

print(result)
# Inspect complete agent message history
# print("\n--- Agent Message History ---")

# for message in result["messages"]:
#     print("\n", type(message).__name__, ":", message.content)

# # Print final answer
# print("\nFinal Agent Answer:")
# print(result["messages"][-1].content)
# First conversation
response1 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "Add 20 and 30."}
        ]
    },
    config=config
)

print("First response:", response1["messages"][-1].content)


# Second conversation
response2 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "Multiply that result by 5."}
        ]
    },
    config=config
)

print("Second response:", response2["messages"][-1].content)
# Second independent conversation
config2 = {
    "configurable": {
        "thread_id": "conversation_2"
    }
}

response3 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "What was my previous calculation result?"}
        ]
    },
    config=config2
)

print("Third response:", response3["messages"][-1].content)