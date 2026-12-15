from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

messages = [ { "role": "system","content": """You are a helpful math assistant.Solve the user's query step by step.
                Provide a brief explanation of the calculation.When you reach the final result,give the answer in one word.

                 Example:User: What is the result of 34+2*4-27/3?

                 Assistant:
                           Step 1 -> According to BODMAS, division comes first.
                           Step 2 -> Multiply 2*4 = 8
                           Step 3 -> Add 34+8 = 42
                           Step 4 -> Subtract 42-9 = 33
                           Final Answer: 33"""}]
while True:
    print(">>>", end=" ")
    user_input = input()

    if user_input == "exit":
        break

    messages.append({"role": "user", "content": user_input})
  

    resp = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0.7,
        top_p=0.9,
        max_tokens=200
    )



    print(resp.choices[0].message.content)

    messages.append({
        "role": "assistant",
        "content": resp.choices[0].message.content
    })
