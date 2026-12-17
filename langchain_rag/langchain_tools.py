from langchain.tools import tool
@tool
def multiply_numbers(a : int,b: int)-> int :
    """ multiply 2 integers and return  """
    return a * b
    
print(multiply_numbers.invoke({"a": 10, "b": 20}))