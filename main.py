import os 
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key=os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("API key not found")

client=genai.Client(api_key=api_key)

prompt=input("Enter the question is :")

response=client.models.generate_content(
         model='gemini-2.5-flash',
         contents=prompt


)
print(response.text)
