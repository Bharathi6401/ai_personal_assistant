memory={"name":"jaya","goal":"Become AI engineer","interests":["AI","LLM","FastAPI"]}
print(memory)
print("User name:",memory["name"])
print("User Interests:")
for interest in memory["interests"]:
      print(interest)

memory["interests"].append("Django")
print(memory)
memory["goal"]="Become AI engineer in 2027"
print(memory)

memory["interests"].remove("FastAPI")
print(memory)

if "Java" in memory["interests"]:
      memory["interests"].remove("Java")
else:
        print("Java is not in the interests list.")
print(memory)