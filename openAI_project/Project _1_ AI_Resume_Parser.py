# Data Needed
'''
1.Name 
2.Email
3.Phone number
4.Education---> degree,institute,year of graduation
4.Skills--->job matching skills,Filtering candidates based on skills
5.Experience---> job title,company name,duration,job description
6.Projects---> project title,description,technologies used
7.Certifications---> certification name,issuing organization,issue date
'''
tools = [
    {
        "type": "function",
        "function": {
            "name": "extract_resume",
            "description": "Extract structured information from resume text",
            "parameters": {
                "type": "object",
                "properties": {
                    
                    "name": {
                        "type": "string",
                        "description": "Full name of the candidate"
                    },
                    
                    "email": {
                        "type": "string",
                        "description": "Email address"
                    },
                    
                    "phone": {
                        "type": "string",
                        "description": "Phone number"
                    },
                    
                    "skills": {
                        "type": "array",
                        "items": {
                            "type": "string"
                        },
                        "description": "List of skills"
                    },
                    
                    "education": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "degree": {"type": "string"},
                                "field": {"type": "string"},
                                "institution": {"type": "string"},
                                "year": {"type": "string"}
                            }
                        }
                    },
                    
                    "experience": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "role": {"type": "string"},
                                "company": {"type": "string"},
                                "duration": {"type": "string"}
                            }
                        }
                    },
                    
                    "projects": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "name": {"type": "string"},
                                "description": {"type": "string"},
                                "technologies": {
                                    "type": "array",
                                    "items": {"type": "string"}
                                }
                            }
                        }
                    }
                },
                
                "required": ["name", "email", "skills"]
            }
        }
    }
]

# from openai import OpenAI
# import json
# client=OpenAI(api_key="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")

# resume_text = """
# John Doe
# Email: john@example.com
# Phone: 123456789
# Skills: Python, Machine Learning
# Worked at Google as Data Scientist for 2 years
# """
# response=client.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=[
#         {"role":"system", "content":"Extract structured resume data. Do not make assumptions."},
#         {"role":"user", "content": resume_text}
#     ],
#     tools=tools,
# )
# if response.choices[0].message.tool_calls:   #check if tool was called
#     tool_call=response.choices[0].message.tool_calls[0]  #get the first tool call
#     arguments=json.loads(tool_call.function.arguments)  #parse the arguments as JSON
#     print("Extracted Resume Data:")
#     print(arguments)
# else:
#     print("No structured data extracted.")
 


# For multiple resumes, you can loop through a list of resume texts and call the API for each one, storing the results in a list or database for further processing.
from openai import OpenAI
import json
import os
import time

client = OpenAI(api_key=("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"))

# Sample multiple resumes
resumes = [
    """
    John Doe
    Email: john@example.com
    Phone: 123456789
    Skills: Python, Machine Learning
    Worked at Google as Data Scientist for 2 years
    """,
    
    """
    Jane Smith
    Email: jane@example.com
    Skills: Java, Spring Boot
    Worked at Amazon as Backend Developer for 3 years
    """
]

results = []

for resume_text in resumes:
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": """
                    Extract structured resume data.
                    Only extract explicitly mentioned information.
                    If something is missing, return null.
                    """
                },
                {
                    "role": "user",
                    "content": resume_text
                }
            ],
            tools=tools
        )

        if response.choices[0].finish_reason == "tool_calls":
            tool_call = response.choices[0].message.tool_calls[0]
            data = json.loads(tool_call.function.arguments)

            results.append(data)

        else:
            print("No structured output for one resume")

    except Exception as e:
        print("Error processing resume:", str(e))

    time.sleep(1)  # avoid rate limits

# Save to file
with open("parsed_resumes.json", "w") as f:
    json.dump(results, f, indent=4)

print("✅ Data saved to parsed_resumes.json")