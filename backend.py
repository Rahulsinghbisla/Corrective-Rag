from  langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph,START,END
from langchain.messages import HumanMessage,SystemMessage
from langgraph.graph.message import BaseMessage,add_messages
from typing import TypedDict,Annotated
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

class GraphState(TypedDict):
    messages : Annotated[list[BaseMessage],add_messages]

conn = sqlite3.connect("chatbot.db",check_same_thread=False)
checkpointer = SqliteSaver(conn=conn)

def chat_node(state:GraphState):
    mess = state['messages']
    prompt =  f"""You are a chat Agent and gave the user querry that user ask you 
        gave the reply polite and humble 
        User querry is \n {mess}"""
    
    response = model.invoke(prompt)
    return {"messages":[response.content]}

graph = StateGraph(GraphState)

graph.add_node("chat_node",chat_node)

graph.add_edge(START,"chat_node")
graph.add_edge("chat_node",END)

chatbot=graph.compile(checkpointer=checkpointer)
# config={'configurable':{'thread_id':1}}
# res = chatbot.invoke({"messages":"Capital of India"},config={'configurable':{'thread_id':1}})['messages'][-1].content
# state=chatbot.get_state(config = config).values.get('messages')
# print(state[0].content)

def retrieve_all_thread():
    li = set()
    for checkpoint in checkpointer.list(None):
        li.add(checkpoint.config['configurable']['thread_id'])
    return list(li)