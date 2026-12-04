from llm_service import get_llm_response


def detect_memory_update(user_input):
    prompt = f"""
    Identify whether the user wants to update their saved personal memory.

    User message: {user_input}

    Return only a valid JSON object with these keys:
    action and value.

    Allowed actions:

    If the user wants to add an interest:
        action = "add_interest"

    If the user wants to remove an interest:
        action = "remove_interest"

    If the user wants to change their goal:
        action = "update_goal"

    If there is no memory update request:
        action = "none"

    For action "none", value should be an empty string.
    The value should contain the specific interest or goal mentioned by the user.
   
    """
    messages = [
    {"role": "user", "content": prompt}]
    response=get_llm_response(messages)
    print(response)
    result = detect_memory_update("I am interested in learning LangChain")
    print(result)
