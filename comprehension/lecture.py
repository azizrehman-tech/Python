#comprehension through list
# menu=[
#     "masala chai",
#     "Iced leman tea",
#     "ginger chai",
#     "masala coffee",
#     "Iced quetta chai"
# ]
# iced_tea=[tea for tea in menu]
# print(iced_tea)
#comprehension through set
# favourite_chai=[
#     "masala chai",
#     "ginger chai",
#     "green chai",
#     "masala chai",
#     "green chai"
# ]
# unique_chai={ chai for chai in favourite_chai }
# print(unique_chai)

# recipes={
#     "masala chai":["cardamon","cloves","peppar"],
#     "ginger chai":["ginger","black peppar","cloves"],
#     "green chai":["green tea","ginger","peppar"],
#     "masala coffee":["cardamon","sugar","milk"]
# }
# unique_chai={spice for ingredient in recipes.values() for spice in ingredient if len(spice)<8}
# print(unique_chai)

# comprehension through dictionary
# tea_prices_inr={
#     "masala chai":50,
#     "ginger chai":100,
#     "green chai":350,
# }
# tea_prices_usd={tea:price/80 for tea,price in tea_prices_inr.items() }
# print(tea_prices_usd)

# #Generator 
# daily_sales = [5, 10, 12, 7, 3, 8, 9, 15]

# total_cups = sum(sale for sale in daily_sales if sale > 5)

# print(total_cups)
# from openai import OpenAI
# client=OpenAI(api_key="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")
# response=client.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=[
#         {"role":"user","content":"What is artificial inellignece"}
#     ]
#     max_completion_tokens=5
# )
# print(response.choices[0].message.content)
# import os
# from openai import OpenAI
# client=OpenAI(api_key=os)
# messages=[
#     {"role":"system","content":"Acts as a user review generator either positive or negative based on the user input"},
# ]
# while True:
#     user_input=input("Enter your review type (positive/negative) or 'exit' to quit: ")
#     if user_input.lower() == 'exit':
#         break
#     messages.append({"role":"user","content":f"{user_input} review for a product."})
#     response=client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=messages,
#         max_completion_tokens=100
#     )
#     assistant_reply=response.choices[0].message.content
#     print(f"Generated Review: {assistant_reply}")
#     messages.append({"role":"assistant","content":assistant_reply})

# from openai import OpenAI
# import json

# MODEL = "gpt-4o-mini"
# client = OpenAI()
# def classify_sentiment(review: str, retries: int = 1):

#     messages = [
#         {
#             "role": "system",
#             "content": (
#                 "You are a sentiment classification engine.\n"
#                 "Return ONLY valid JSON in this exact format:\n"
#                 '{"sentiment": "Positive | Negative | Neutral"}\n'
#                 "Do not include explanations.\n"
#                 "Do not include extra text.\n"
#                 "If input is invalid, return:\n"
#                 '{"sentiment": "Neutral"}'
#             )
#         },
#         {
#             "role": "user",
#             "content": review
#         }
#     ]

#     for attempt in range(retries + 1):

#         response = client.chat.completions.create(
#             model=MODEL,
#             messages=messages,
#             temperature=0.2,
#             max_completion_tokens=20
#         )

#         output = response.choices[0].message.content.strip()

#         # Validation Layer
#         try:
#             parsed = json.loads(output)

#             if (
#                 isinstance(parsed, dict)
#                 and "sentiment" in parsed
#                 and parsed["sentiment"] in ["Positive", "Negative", "Neutral"]
#             ):
#                 return parsed

#         except json.JSONDecodeError:
#             pass

#         # Retry Logic
#         if attempt < retries:
#             messages.insert(1, {
#                 "role": "system",
#                 "content": "Reminder: Return ONLY valid JSON."
#             })

#     raise ValueError("Model failed to return valid JSON.")

# if __name__ == "__main__":
#     review_text = input("Enter review: ")
#     result = classify_sentiment(review_text)
#     print(result)

from openai import APIConnectionError, OpenAI, RateLimitError, AuthenticationError
client = OpenAI(api_key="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")  # Ensure your API key is set in the environment variable

try:
    response = client.chat.completions.create( model="gpt-4o-mini",
        messages=[{"role": "user", "content": "how I become more productive? explain in five points."}],)
    print(response.choices[0].message.content)
    
except AuthenticationError:
    print("Invalid API key. Check your credentials.")

except RateLimitError:
    print("Too many requests. Please wait and try again.")

except APIConnectionError:
    print("Network issue. Check your internet.")

except Exception as e:
    print("Unexpected error:", str(e))