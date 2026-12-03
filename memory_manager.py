import json 
def load_memory():
    try:
        with open("data/memory.json","r") as file:
            loaded_memory=json.load(file)
    except FileNotFoundError:
        loaded_memory={'name': '', 'goal': '', 'interests': []}
        with open("data/memory.json","w") as file:
            json.dump(loaded_memory,file,indent=4)
    return loaded_memory

def save_memory(memory):
    with open("data/memory.json","w") as file:
       json.dump(memory,file,indent=4)
   

def add_interest(memory,interest):
    if interest not in memory["interests"]:
        memory["interests"].append(interest)
    save_memory(memory)

def remove_interest(memory, interest):
    if interest in memory["interests"]:
        memory["interests"].remove(interest)
    save_memory(memory)

def update_goal(memory, new_goal):
    memory["goal"]=new_goal
    save_memory(memory)

def update_name(memory, new_name):
    memory["name"]=new_name
    save_memory(memory)