from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph,START,END
from langchain.messages import HumanMessage,SystemMessage,AIMessage
from langgraph.graph.message import BaseMessage,add_messages
from typing import TypedDict,Annotated
# from langgraph.checkpoint.sqlite import SqliteSaver
# import sqlite3
from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv
from tools import fetch_history,fetch_history2,fetch_teacher,books,attandance,marks

load_dotenv()

class llm_cls(TypedDict):
    messages:Annotated[list[BaseMessage],add_messages]

llm = ChatOpenAI()

rag_agent = create_agent(model =llm,tools=[fetch_history,fetch_history2])
teacher_agent = create_agent(model =llm,tools=[fetch_teacher])
student_agent = create_agent(model =llm,tools=[books,attandance,marks])
gen_agent = create_agent(model =llm)

@tool("teacher_agent", description="This will work when any teacher asked any querrry and he/she gave her teacher id ")
def call_teacher_agent(query: str):
    result = teacher_agent.invoke({"messages": [{"role": "user", "content": query}]})
    return result["messages"][-1].content

@tool("rag_agent", description="This tool will be call when the user want to know history of cuh/Central university of haryana")
def call_rag_agent(query: str):
    result = rag_agent.invoke({"messages": [{"role": "user", "content": query}]})
    return result["messages"][-1].content

@tool("student_agent", description="This will call if student gave his name or student id roll no and want to know about marks,attandance and book isssued")
def call_student_agent(query: str):
    result = student_agent.invoke({"messages": [{"role": "user", "content": query}]})
    return result["messages"][-1].content

@tool("gen_agent", description="This agent will be called if user have simple querry related to the normal querry which is general not required specific database")
def call_gen_agent(query: str):
    result = gen_agent.invoke({"messages": [{"role": "user", "content": query}]})
    return result["messages"][-1].content

main_agent = create_agent(model=llm,
            tools=[call_teacher_agent,call_rag_agent,call_student_agent,call_gen_agent],
                system_prompt=(
        "You coordinate specialized sub-agents. "
        "Available agents:\n"
        "- teacher_agent: call when teacher know anything by giving his/her id\n"
        "- student_agent: this will call when student want to know his attandance marks and issued booke \n"
        "- rag_agent: This will call when user want to know about the history of cuh \n"
        "- general_agent: This will call when user querry is general \n"
        "Use the task tool to delegate work."
    ),)

while(True):
    user_input = input("Enter Querry : ")
    if user_input == "exit":
        break 
    else:
        res = main_agent.invoke({"messages": [{"role": "user", "content": user_input}]})
        print("Ai : ",res['messages'][-1].content)