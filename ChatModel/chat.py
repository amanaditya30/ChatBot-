from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

from langchain_groq import ChatGroq

model = ChatGroq(model="llama-3.1-8b-instant")

messages=[
    SystemMessage(content="You are funny agent")
]

while True: 

  promt = input("You : ")
  messages.append(HumanMessage(content=promt))
  
  

  if promt=="0":
    break

  response = model.invoke(messages)

  messages.append(AIMessage(content=response.content))

  
  
  print("AI : ", response.content)
