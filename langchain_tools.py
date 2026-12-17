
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


tools = [
    multiply_numbers,
    add_numbers,
    subtract_numbers
]


# ---------------------------------
# 1. Manual Tool Calling
# ---------------------------------

llm_with_tools = llm.bind_tools(tools)

user_message = (
    "Use the add_numbers tool to add 10 and 20. "
    "Then use the multiply_numbers tool to multiply 30 and 5."
)

messages = [HumanMessage(content=user_message)]

tool_map = {
    "multiply_numbers": multiply_numbers,
    "add_numbers": add_numbers,
    "subtract_numbers": subtract_numbers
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
        "You are a helpful calculator assistant. "
        "Use the available tools for mathematical calculations."
    ),
    checkpointer=checkpointer
)
config = {
    "configurable": {
        "thread_id": "conversation_1"
    }
}
#  result = agent.invoke({
#     "messages": [
#         {
#             "role": "user",
#             "content": "Add 25 and 15, then multiply the result by 3."
#         }
#     ]
# })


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