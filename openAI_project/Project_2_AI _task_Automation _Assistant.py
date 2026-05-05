# # Project AI Task Automation
# '''
# User:
# “Schedule a meeting tomorrow and send an email to John”
# System:
# Calls schedule_meeting()
# Calls send_email()
# '''
# tools = [
#     {
#         "type": "function",
#         "function": {
#             "name": "schedule_meeting",
#             "description": "Schedule a meeting with given details",
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "date": {
#                         "type": "string",
#                         "description": "Date of the meeting (e.g., 2026-04-05)"
#                     },
#                     "time": {
#                         "type": "string",
#                         "description": "Time of the meeting (e.g., 10:00 AM)"
#                     },
#                     "participants": {
#                         "type": "array",
#                         "items": {
#                             "type": "string"
#                         },
#                         "description": "List of participants"
#                     },
#                     "agenda": {
#                         "type": "string",
#                         "description": "Purpose of the meeting"
#                     }
#                 },
#                 "required": ["date", "time", "participants"]
#             }
#         }
#     },
#     {
#         "type": "function",
#         "function": {
#             "name": "send_email",
#             "description": "Send an email",
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "to": {
#                         "type": "string",
#                         "description": "Recipient email address"
#                     },
#                     "subject": {
#                         "type": "string",
#                         "description": "Email subject"
#                     },
#                     "body": {
#                         "type": "string",
#                         "description": "Email content"
#                     }
#                 },
#                 "required": ["to", "subject", "body"]
#             }
#         }
#     }
# ]

# from openai import OpenAI
# client = OpenAI(api_key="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" \
# "" \
# "")
# response=client.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=[
#         {"role":"system", "content":"You are an assistant that can schedule meetings and send emails based on user requests."},
#         {"role":"user","content":"Schedule a meeting tomorrow at 10 AM with John and send him an email about it."}
#     ],
#     tools=tools,
#     tool_choice="auto"
# )
# import json

# if response.choices[0].message.tool_calls:
#     for tool_call in response.choices[0].message.tool_calls:
#         print(f"Function called: {tool_call.function.name}")
#         print("Arguments:", json.loads(tool_call.function.arguments))
# else:
#     print("No tool was called.")


#Advance Version:
tools = [
    {
        "type": "function",
        "function": {
            "name": "schedule_meeting",
            "description": "Schedule a meeting with specified details",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "description": "Date of the meeting"},
                    "time": {"type": "string", "description": "Time of the meeting"},
                    "participants": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of participants"
                    },
                    "agenda": {"type": "string", "description": "Agenda of the meeting"}
                },
                "required": ["date", "time", "participants"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "send_email",
            "description": "Send an email with specified details",
            "parameters": {
                "type": "object",
                "properties": {
                    "recipient": {"type": "string", "description": "Email address of the recipient"},
                    "subject": {"type": "string", "description": "Subject of the email"},
                    "body": {"type": "string", "description": "Body of the email"}
                },
                "required": ["recipient", "subject", "body"]
            }
        }
    }
]
def schedule_meeting(date, time, participants, agenda=""):
    return {
        "status": "Meeting scheduled",
        "date": date,
        "time": time,
        "participants": participants,
        "agenda": agenda
    }

def send_email(recipient, subject, body):
    return {
        "status": "Email sent",
        "recipient": recipient,
        "subject": subject,
        "body": body
    }


from openai import OpenAI
import json

client = OpenAI(api_key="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")

user_request = input("Enter your request(meeting and email details): ")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"system", "content":"You are an AI assistant that can schedule meetings and send emails based on user requests. Respond by calling the correct functions with structured data."},
        {"role":"user", "content": user_request}
    ],
    tools=tools,
    tool_choice="auto"
)

if response.choices[0].message.tool_calls:
    for tool_call in response.choices[0].message.tool_calls:
        func_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        if func_name == "schedule_meeting":
            result = schedule_meeting(**args)
        elif func_name == "send_email":
            result = send_email(**args)
        
        print(f"Function: {func_name}")
        print(json.dumps(result, indent=4))
else:
    print("No functions were called.")


















































































































































































































































































































