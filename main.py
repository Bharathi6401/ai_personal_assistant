

from memory_manager import load_memory, save_memory, add_interest,remove_interest, update_goal,update_name
from llm_service import get_llm_response
from conversation_manager import create_conversation, add_user_message,add_assistant_message
from memory_extractor import detect_memory_update
from memory_updater import confirm_memory_update
memory = load_memory()


system_prompt = f"""
User name: {memory["name"]}
Career goal: {memory["goal"]}
Interests: {memory["interests"]}
"""

messages=create_conversation(system_prompt)
# while True:
#       user_input=input("You :",)
#       if user_input.lower() =='exit':
#          break
#       add_user_message(messages, user_input)
#       assistant_response=get_llm_response(messages)
#       print(assistant_response)
#       add_assistant_message(messages, assistant_response)

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    # Step 1: Detect whether the user wants to update memory
    memory_update = detect_memory_update(user_input)

    # Step 2: Handle memory update
    if memory_update is not None:
        action = memory_update["action"]
        value = memory_update["value"]

        if action != "none":
            confirm_memory_update(action, value)

            # Reload updated memory
            memory = load_memory()

            # Refresh system prompt with latest memory
            system_prompt = f"""
            User name: {memory["name"]}
            Career goal: {memory["goal"]}
            Interests: {memory["interests"]}
            """

            messages[0] = {
                "role": "system",
                "content": system_prompt
            }

            continue

    # Step 3: Normal conversation
    add_user_message(messages, user_input)

    assistant_response = get_llm_response(messages)

    if assistant_response is None:
        print("Sorry, something went wrong. Please try again.")
        continue

    print("Assistant:", assistant_response)

    add_assistant_message(messages, assistant_response)






















































































# messages=[{"role":"system","content":system_prompt}]

# while True:
#     user_input=input("You :",)
#     if user_input.lower() =='exit':
#         break
#     messages.append({"role":"user","content":user_input})
#     result=get_llm_response(messages)
#     print(result)
#     messages.append({"role":"assistant","content":result})
#     print("Total messages:", len(messages))


# memory={"name":"jaya","goal":"Become AI engineer","interests":["AI","LLM","FastAPI"]}
# import json
# from memory_manager import load_memory
# result=load_memory()
# print(result)


# def load_memory():
#     print("Loading...")
#     return {"name": "Jaya"}

# memory = load_memory()
# print(memory)

# add_interest(memory, "Python")
# remove_interest(memory,"LLM")
# update_goal(memory,"Become AI engineeer in 2027")
# update_name(memory,"Jaya bharathi")
# memory=load_memory()
# print(memory)





























# with open ("data/memory.json",'w') as file:
#     json.dump(memory,file)

# print("Memory saved successfully!")
# try:
#         with open("data/memory_test.json","r") as file:
#             loaded_memory=json.load(file)
# except FileNotFoundError:
#       loaded_memory= {"name":"","goal":"","interests":[]}
#       with open("data/memory_test.json","w") as file:
#             json.dump(loaded_memory,file, indent=4)
          

# print(loaded_memory)
# json_data = json.dumps(memory)
# print(json_data)

# loaded_data=json.loads(json_data)
# print(loaded_data)
# print(loaded_data["name"])
# print(memory)
# print("User name:",memory["name"])
# print("User Interests:")
# for interest in memory["interests"]:
#       print(interest)

# memory["interests"].append("Django")
# print(memory)
# memory["goal"]="Become AI engineer in 2027"
# print(memory)

# memory["interests"].remove("FastAPI")
# print(memory)

# if "Java" in memory["interests"]:
#       memory["interests"].remove("Java")
# else:
#         print("Java is not in the interests list.")
# print(memory)