# from dotenv import load_dotenv
# from groq import Groq
# load_dotenv() 
# client = Groq()
# messages=[
#           {"role":"system","content":"You are impatient python tutor. Answer in 3 lines."},
                    
#      ]
# while True:
#     print('>>>', end='')   
#     user_input = input()
#     messages.append({"role":"user","content":user_input})
#     resp = client.chat.completions.create()
#     model="openai/gpt-oss-120b",
#     messages=messages,   
#     temperature=0.7,
#     top_p=0.9,
#     max_tokens=200,
# messages.append({"role":"assistant","content":resp.choices[0].message.content})
# print(resp.choices[0].message.content)       

from dotenv import load_dotenv
from groq import Groq

load_dotenv()      # loads GROQ_API_KEY from .env
client = Groq()

resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "You are a patient Python tutor. Answer in 3 lines."},
        {"role": "user", "content": "What is a Python list?"},
    ],
    temperature=0.7,
    top_p=0.9,
    max_tokens=200,
)
print(resp.choices[0].message.content)
    