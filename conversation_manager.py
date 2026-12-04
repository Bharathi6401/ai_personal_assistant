
def create_conversation(system_prompt):
    messages=[{"role":"system","content":system_prompt}]
    return messages



def add_user_message(messages, user_input):
        messages.append({"role":"user","content":user_input})

def add_assistant_message(messages, assistant_response):
     messages.append({"role":"assistant","content":assistant_response})

def get_conversation_history(messages):
    return messages