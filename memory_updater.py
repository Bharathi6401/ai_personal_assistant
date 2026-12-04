from memory_manager import load_memory, save_memory, add_interest, remove_interest, update_goal

def confirm_memory_update(action, value):
    confirmation=input("Do yo want to update?(yes/no):")
    allowed_actions = ["add_interest", "remove_interest", "update_goal"]
    if action not in allowed_actions:
        return 
    if confirmation.strip().lower()!="yes":
        print("memory update cancelled")
        return

    memory = load_memory()

    if action == "add_interest":
        add_interest(memory,  value)

    elif action == "update_goal":
        update_goal(memory,value)

    elif action == "remove_interest":
        remove_interest(memory,value)
        
    print("Memory updated successfully!")

if __name__ == "__main__":
    confirm_memory_update("add_interest", "LangChain")