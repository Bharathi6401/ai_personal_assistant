from openai import OpenAI,APITimeoutError,RateLimitError
from dotenv import load_dotenv
import time 
import os
import json

load_dotenv()
client=OpenAI(api_key=os.getenv("GROQ_API_KEY"),base_url="https://api.groq.com/openai/v1",max_retries=0)
MODEL="openai/gpt-oss-20b"
total_prompt_tokens = 0
total_completion_tokens = 0
total_tokens_used = 0
total_cost_used = 0

INPUT_PRICE = 0.17
OUTPUT_PRICE = 0.36

def calculate_api_cost(input_tokens, output_tokens):
    input_cost = (input_tokens / 1_000_000) * INPUT_PRICE
    output_cost = (output_tokens / 1_000_000) * OUTPUT_PRICE

    return input_cost + output_cost
def get_llm_response(messages):
    global total_prompt_tokens, total_completion_tokens, total_tokens_used, total_cost_used
    for attempt in range(3):
        try:
            response=client.chat.completions.create(
                model=MODEL,
                messages=messages,
                timeout=20.0
            )
            result=response.choices[0].message.content
            usage=response.usage
            total_cost=calculate_api_cost(usage.prompt_tokens,usage.completion_tokens)

            prompt_tokens = usage.prompt_tokens
            completion_tokens = usage.completion_tokens
            total_tokens = usage.total_tokens
            total_prompt_tokens += prompt_tokens
            total_completion_tokens += completion_tokens
            total_tokens_used += total_tokens
            total_cost_used += total_cost
            print("Cumulative prompt tokens:", total_prompt_tokens)
            print("Cumulative completion tokens:", total_completion_tokens)
            print("Cumulative total tokens:", total_tokens_used)
            print("Estimated cost: $", total_cost)
            print(f"Cumulative API cost: ${total_cost_used:.8f}")
            return result
        except APITimeoutError:
            print(f"attempt{attempt + 1}failed:Request time out")
            if attempt < 2:
                time.sleep(2)
        except RateLimitError:
            print(f"attempt {attempt + 1}failed: Rate limit reached")
            if attempt < 2:
                time.sleep(5)
        except Exception as e:
            print(f"attempt {attempt + 1}failed: API Error: {e}")

            if attempt < 2:
                time.sleep(2)
    print("All retey attempts failed")
    return None

messages1 = [
    {"role": "user", "content": "Explain Python lists in 2 sentences."}
]

messages2 = [
    {"role": "user", "content": "Explain Python dictionaries in 3 sentences."}
]

print("\n--- API CALL 1 ---")
print(get_llm_response(messages1))

print("\n--- API CALL 2 ---")
print(get_llm_response(messages2))
def extract_user_details(user_input):
    for attempt in range(3):
        try:
            messages = [
                {
                    "role": "system",
                    "content": """
                    Extract the user's name and interests.
                    Return the result as valid JSON only.
                    The JSON must contain:
                    - name: string
                    - interests: list of strings
                    """
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ]

            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                response_format={"type": "json_object"},
                timeout=20.0
            )

            result = response.choices[0].message.content

            # Parse JSON
            try:
                data = json.loads(result)
            except json.JSONDecodeError:
                print("Invalid JSON format.")
                return None

            # Validate dictionary
            if not isinstance(data, dict):
                print("Invalid response format.")
                return None

            # Validate name
            if not isinstance(data.get("name"), str):
                print("Invalid name.")
                return None

            # Validate interests list
            interests = data.get("interests")

            if not isinstance(interests, list):
                print("Invalid interests format.")
                return None

            # Validate every interest
            if not all(isinstance(item, str) for item in interests):
                print("Invalid interests. All interests must be strings.")
                return None

            print("JSON validation successful.")
            return data

        except APITimeoutError:
            print(f"Attempt {attempt + 1}: Request timed out.")
            if attempt < 2:
                time.sleep(2)

        except RateLimitError:
            print(f"Attempt {attempt + 1}: Rate limit reached.")
            if attempt < 2:
                time.sleep(5)

        except Exception as e:
            print(f"Attempt {attempt + 1}: API error: {e}")
            if attempt < 2:
                time.sleep(2)

    print("All retry attempts failed.")
    return None

# def extract_user_details(user_input):
#     try:
#         messages = [
#         {
#             "role": "system",
#             "content": """
#             Extract the user's name and interests.
#             Return the result as valid JSON only.
#             The JSON must contain:
#             - name: string
#             - interests: list of strings
#             """
#         },
#         {
#             "role": "user",
#             "content": user_input
#         }]
#         response=client.chat.completions.create(model=MODEL,messages=messages,response_format={"type":"json_object"})
#         result=response.choices[0].message.content
  
#         data=json.loads(result)
#         if not isinstance(data.get("interests"), list):
#             print("Invalid interests format")
#             return None
#         if  all(isinstance(item, str) for item in data["interests"]):
#             print("All interests are strings")
#             return data
#         else:
#             print("Invalid interests")
#         if not isinstance(data, dict):
#             print("Invalid response format.")
#             return None
#         if not isinstance(data.get("name"), str):
#             print("Invalid name")
#             return None

#     except json.JSONDecodeError:
#         print("Invalid JSON format")
#         return None



result1 = extract_user_details(
    "I am Jaya and I am interested in Python, LangChain and FastAPI."
)
result2=extract_user_details("I am Jaya and I am interested in FastAPI.")

print(result1)
print(type(result1))

print(result2)
print(type(result2))