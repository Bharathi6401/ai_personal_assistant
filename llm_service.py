import os
from dotenv import load_dotenv
from openai import OpenAI, APITimeoutError,RateLimitError
import time

load_dotenv()
client=OpenAI(api_key=os.getenv("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1",max_retries=0)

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
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                timeout=20.0
            )

            result = response.choices[0].message.content
            usage = response.usage
            total_cost = calculate_api_cost(
                usage.prompt_tokens,
                usage.completion_tokens
                )

            prompt_tokens = usage.prompt_tokens
            completion_tokens = usage.completion_tokens
            total_tokens = usage.total_tokens

            total_prompt_tokens += prompt_tokens
            total_completion_tokens += completion_tokens
            total_tokens_used += total_tokens
            total_cost_used += total_cost
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Completion tokens: {completion_tokens}")
            print(f"Total tokens: {total_tokens}")
            print(f"Cumulative prompt tokens: {total_prompt_tokens}")
            print(f"Cumulative completion tokens: {total_completion_tokens}")
            print(f"Cumulative total tokens: {total_tokens_used}")
            print("Estimated cost: $", total_cost)
            print(f"Cumulative API cost: ${total_cost_used:.8f}")
            result = response.choices[0].message.content
            return result
        

        except APITimeoutError:
            print(f"Attempt {attempt + 1} failed: Request timed out.")

            if attempt < 2:
                time.sleep(2)
        except RateLimitError:
                print(f"Attempt {attempt + 1} failed: Rate limit reached.")
                if attempt < 2:
                    time.sleep(5)

        except Exception as e:
            print(f"Attempt {attempt + 1} failed: API Error: {e}")

            if attempt < 2:
                time.sleep(2)

    print("All retry attempts failed.")
    return None