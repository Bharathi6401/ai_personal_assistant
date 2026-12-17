
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage, HumanMessage
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY")
)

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


tools = [multiply_numbers,add_numbers,subtract_numbers]
llm_with_tools = llm.bind_tools(tools)

user_message = "Use the add_numbers tool to add 10 and 20. Then use the multiply_numbers tool to multiply 30 and 5."

response = llm_with_tools.invoke(user_message)
print("Tool calls:", response.tool_calls)

messages = [
    HumanMessage(content=user_message),
    response
]
tool_map = {
    "multiply_numbers": multiply_numbers,
    "add_numbers": add_numbers,
    "subtract_numbers": subtract_numbers
}
while True:
    response = llm_with_tools.invoke(messages)
    messages.append(response)
    if not response.tool_calls:
        break

    for tool_call in response.tool_calls:
        tool_name=tool_call["name"]
        selected_tool=tool_map.get(tool_name)
        if selected_tool:
            result = selected_tool.invoke(tool_call["args"])
            print("Tool result:", result)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                )
            )

print("Final Answer:", response.content)
