
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools.calculator import calculator
from agent.tool_schema import calculator_tool


# Load environment variables
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env")


# Initialize Gemini
client = genai.Client(api_key=api_key)


# Get user question
prompt = input("Enter your question: ")


# Send question to Gemini
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config={
        "tools": [calculator_tool]
    }
)


# Check Gemini's decision
function_calls = response.function_calls

if function_calls:

    print("\nGemini selected: CALCULATOR TOOL")

    function_responses = []

    for function_call in function_calls:

        if function_call.name == "calculator":

            arguments = function_call.args

            # Execute Python calculator
            result = calculator(**arguments)

            print("Calculator Result:", result)

            # Send result back to Gemini
            function_responses.append(
                types.Part.from_function_response(
                    name="calculator",
                    response={
                        "result": result
                    }
                )
            )

    # Gemini generates final answer
    if function_responses:

        final_response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                prompt,
                response.candidates[0].content,
                types.Content(
                    role="user",
                    parts=function_responses
                )
            ],
            config={
                "tools": [calculator_tool]
            }
        )

        print("\nAI:", final_response.text)

else:

    print("\nGemini selected: DIRECT AI RESPONSE")
    print("AI:", response.text)


