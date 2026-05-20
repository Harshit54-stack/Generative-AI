from langchain_community.chat_models import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

llm = ChatOllama(model="llama3.1:8b")

chat_history=[
    SystemMessage(content='You are a good AI assistant')
]
while True:
    user_input=input('You :')
    chat_history.append(HumanMessage(content=user_input))
    if user_input=='exit':
        break
    result=llm.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print('Ai :',result.content)

    print(chat_history)
