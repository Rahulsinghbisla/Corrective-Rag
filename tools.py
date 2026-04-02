from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm =  ChatOpenAI()

def fetch_history(querry:str):
    """If user want to know about the cuh established date and time then it will call """
    return "cuh is established today"

def fetch_history2(querry:str):
    """if user want to know when the cuh admin block established then it will call"""
    return "cuh admin is established 20th feb 2022"

def fetch_teacher(querry:str,id:int):
    """if any teacher asked about somwthing by giving his/her id then call it and stores the id given by him/her as integer"""
    teacher_id = id
    return f"Teacher id is {teacher_id}"

def books(querry:str,id:int):
    """if any students wants to know his/her books issued then it will triger and gave the result """
    teacher_id = id
    return f"Student book issued id is {teacher_id}"

def attandance(querry:str,id:int):
    """if any student want too know his/her attandance then it will trigger"""
    teacher_id = id
    return f"student attandance id is {teacher_id}"

def marks(querry:str,id:int):
    """if any student want to know his marks then it will trigger"""
    teacher_id = id
    return f"student marks id is {teacher_id}"