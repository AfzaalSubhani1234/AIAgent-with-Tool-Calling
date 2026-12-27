import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools.calculator import calculator
from tools.weather import get_weather
from agent.tool_schema import calculator_tool, weather_tool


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
        "tools": [calculator_tool, weather_tool]
    }
)


# Check Gemini's decision
function_calls = response.function_calls

if function_calls:

    function_responses = []

    for function_call in function_calls:

        print("\nGemini selected tool:", function_call.name)

        if function_call.name == "calculator":

            arguments = function_call.args

            # Execute Python calculator
            result = calculator(**arguments)

            print("Calculator Result:", result)

            function_responses.append(
                types.Part.from_function_response(
                    name="calculator",
                    response={
                        "result": result
                    }
                )
            )

        elif function_call.name == "get_weather":

            arguments = function_call.args

            # Execute Python weather function
            result = get_weather(**arguments)

            print("Weather Result:", result)

            function_responses.append(
                types.Part.from_function_response(
                    name="get_weather",
                    response=result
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
                "tools": [calculator_tool, weather_tool]
            }
        )

        print("\nAI:", final_response.text)

else:

    print("\nGemini selected: DIRECT AI RESPONSE")
    print("AI:", response.text)
