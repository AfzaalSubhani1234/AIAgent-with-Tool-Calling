
from google.genai import types


# Calculator declaration
calculator_declaration = types.FunctionDeclaration(
    name="calculator",
    description="Perform mathematical calculations using two numbers.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "a": {
                "type": "NUMBER",
                "description": "The first number."
            },
            "b": {
                "type": "NUMBER",
                "description": "The second number."
            },
            "operation": {
                "type": "STRING",
                "description": "The operation: add, subtract, multiply, or divide."
            }
        },
        "required": ["a", "b", "operation"]
    }
)


# Calculator tool
calculator_tool = types.Tool(
    function_declarations=[calculator_declaration]
)


# Weather declaration
weather_declaration = types.FunctionDeclaration(
    name="get_weather",
    description="Get current weather information for a given city.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "city": {
                "type": "STRING",
                "description": "The city name, for example Lahore, London or Tokyo."
            }
        },
        "required": ["city"]
    }
)


# Weather tool
weather_tool = types.Tool(
    function_declarations=[weather_declaration]
)

