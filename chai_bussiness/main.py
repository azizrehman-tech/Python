# # import recipes.flavours
# # print(recipes.flavours.ginger_chai())

# from recipes.flavours import ginger_chai,lemon_chai
# print(ginger_chai())
# import recipes.flavours
# print(recipes.flavours.lemon_chai())
# from recipes .flavours import lemon_chai,ginger_chai

# #this is used when importing something from a package and another file in the package

# from openai import OpenAI

# Create client (API key will be read automatically from environment variable)
# client = OpenAI()

# def get_response(system_prompt, user_prompt):
#     try:
#         response = client.chat.completions.create(
#             model="gpt-4o-mini",
#             messages=[
#                 {"role": "system", "content": system_prompt},
#                 {"role": "user", "content": user_prompt}
#             ]
#         )

#         return response.choices[0].message.content

#     except Exception as e:
#         return f"Error: {e}"


# # System prompt defines the AI behavior
# system_prompt = """
# You are a helpful AI tutor.
# Explain topics simply and clearly.
# Use simple examples to illustrate concepts.
# Use a friendly and encouraging tone.
# """


# print("AI Tutor is ready! Type 'exit' to quit.\n")

# while True:

#     user_prompt = input("Ask a question: ")

#     if user_prompt.lower() == "exit":
#         print("Goodbye!")
#         break

#     answer = get_response(system_prompt, user_prompt)

#     print("\nAI Tutor:", answer)
#     print()


from google import genai
import os

# Create client using environment variable
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_response(system_prompt, user_prompt):

    full_prompt = system_prompt + "\n\nUser: " + user_prompt

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=full_prompt
    )

    return response.text


system_prompt = """You are a helpful AI tutor.
Explain topics simply and clearly.
Use simple examples to illustrate concepts.
Use a friendly and encouraging tone.
"""

while True:

    user_prompt = input("Ask a question (or 'exit' to quit): ")

    if user_prompt.lower() == "exit":
        print("Goodbye!")
        break

    answer = get_response(system_prompt, user_prompt)

    print("AI Tutor:", answer)