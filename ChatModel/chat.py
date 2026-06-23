from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

from langchain_groq import ChatGroq

model = ChatGroq(model="llama-3.1-8b-instant")

print("Choose your AI model")
print("Press 1 for Angry Mode")
print("Press 2 forFunny Mode")
print("Press 3 for Sad Mode")

choice = int(input("Enter your choice : "))

if(choice==1):
    messages=[
        SystemMessage(content="You are angry agent")
    ]
elif(choice==2):
    messages=[
        SystemMessage(content="You are funny agent")
    ]
elif(choice==3):
    messages=[
        SystemMessage(content="You are sad agent")
    ]
else:
    messages=[
        SystemMessage(content="You are normal agent")
    ]


while True: 

  promt = input("You : ")
  messages.append(HumanMessage(content=promt))
  
  

  if promt=="0":
    break

  response = model.invoke(messages)

  messages.append(AIMessage(content=response.content))

  
  
  print("AI : ", response.content)
