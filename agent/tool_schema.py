from google.genai import types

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
print(calculator_declaration)

calculator_tool = types.Tool(
    function_declarations=[calculator_declaration]
)