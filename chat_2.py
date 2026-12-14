import json
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client()

system_prompt = """
You are an AI assistant who is expert in breaking down complex problems and then resolve the user query.

For the given user input, analyse the input break down the problem step by step.
Atleast think 5-6 steps on how to solve the problem before solving it down.

The steps are you get a userinput, you analyze, you think, you again think for several times and then return an output with explanation and then finally you validate the output as well before giving final result.

Follow these steps in sequence that is "analyse", "think", "output", "validate" and finally "result".

Rules:
1. Follow the Strict JSON output as the schema as per Output schema.
2. Always perform on step at a time and wait for next input.
3. Carefully analyse the user query.

Output Format:
{{ "step": "string", "content": "string" }}

Example:
Input: What is 2 + 2.
Output: {{ step: "analyze", content: "Alright! the user is interested in maths query and he is asking a basic arithmetic operation" }}
Output: {{ step: "think", content: "To perform the addition i must go from left to right and add all the operands" }}
Output: {{ step: "output", content: "4"}}
Output: {{ step: "validate", content: "seems like 4 is correct answer for 2 + 2" }}
Output: {{ step: "result", content: "2 + 2 = 4 and that is calculated by adding all numbers" }}

"""

messages = [
    {
        "role": "user",
        "parts": [{"text": "give me table of 10"}]
    },
    {
        "role": "model",
        "parts": [{"text": json.dumps({
            "step": "analyze",
            "content": "The user is asking for a multiplication table of 10."
        })}]
    },
    {
        "role": "user",
        "parts": [{"text": "Continue to the next step."}]
    },
    {
        "role": "model",
        "parts": [{"text": json.dumps({
            "step": "think",
            "content": "To generate the multiplication table of 10, I need to multiply 10 by integers from 1 to 10 sequentially."
        })}]
    },
    {
        "role": "user",
        "parts": [{"text": "Continue to the next step."}]
    },
    {
        "role": "model",
        "parts": [{"text": json.dumps({
            "step": "output",
            "content": "10 x 1 = 10, 10 x 2 = 20, 10 x 3 = 30, 10 x 4 = 40, 10 x 5 = 50, 10 x 6 = 60, 10 x 7 = 70, 10 x 8 = 80, 10 x 9 = 90, 10 x 10 = 100"
        })}]
    },
    {
        "role": "user",
        "parts": [{"text": "Continue to the next step."}]
    },
    {
        "role": "model",
        "parts": [{"text": json.dumps({
            "step": "validate",
            "content": "The generated products (10, 20, 30, 40, 50, 60, 70, 80, 90, 100) are correct for multiplying 10 by numbers 1 through 10."
        })}]
    },
    {
        "role": "user",
        "parts": [{"text": "Continue to the next step."}]
    },
    {
        "role": "model",
        "parts": [{"text": json.dumps({
            "step": "result",
            "content": "Here is the table of 10: 10x1=10, 10x2=20, 10x3=30, 10x4=40, 10x5=50, 10x6=60, 10x7=70, 10x8=80, 10x9=90, 10x10=100"
        })}]
    },
    {
        "role": "user",
        "parts": [{"text": "Continue to the next step."}]
    },
]

result = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages,
    config=genai.types.GenerateContentConfig(
        system_instruction=system_prompt,
        response_mime_type="application/json",
    )
)

print(result.text)