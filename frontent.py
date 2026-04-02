import streamlit as st
from langchain.messages import HumanMessage,AIMessage
from backend import chatbot,retrieve_all_thread
import uuid
from streamlit_mic_recorder import mic_recorder

st.title("ChatBot")
with st.sidebar.title("LangGraph ChatBot"):
    st.title("LangGraph")

def generate_thread():
    return uuid.uuid4()

def reset_chat():
    thread_id = generate_thread()
    st.session_state['thread_id'] = thread_id
    add_thread(st.session_state['thread_id'])
    st.session_state.chat_history = []

def add_thread(thread_id):
    if thread_id not in st.session_state['thread_history']:
        st.session_state['thread_history'].append(thread_id)

def load_conversation(thread_id):
    st.session_state.thread_id = thread_id
    message = chatbot.get_state(config = {'configurable':{'thread_id':thread_id}}).values.get('messages',[])
    return message

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "thread_history" not in st.session_state:
    st.session_state.thread_history = retrieve_all_thread()

if "thread_id" not in st.session_state:
    st.session_state.thread_id = generate_thread()
 
add_thread(st.session_state['thread_id'])

if st.sidebar.button("New Chat"):
    reset_chat()

st.sidebar.header("My Conversation : ")

for thread_id in st.session_state.thread_history:
    message =  load_conversation(thread_id)
    if len(message) == 0:
        var = "New Thread"
    else:
        var = message[0].content[:20] + "........"
    if st.sidebar.button(var,key=thread_id):
        st.session_state.thread_id = thread_id 
        message =  load_conversation(thread_id)
        temp_messages=[]
        if message is not []:
            for msg in message:
                if isinstance(msg, HumanMessage):
                    role='user'
                else:
                    role='assistant'
                temp_messages.append({'role': role, 'content': msg.content})

        st.session_state['chat_history'] = temp_messages


for message in st.session_state.chat_history:
    with st.chat_message(message['role']):
        st.markdown(message['content'])



user_querry = st.chat_input("Enter your message.....")

config = {"configurable":{"thread_id":st.session_state.thread_id}}

if user_querry:
        with st.chat_message("user"):
            st.markdown(user_querry)
        st.session_state.chat_history.append({'role':'user','content':user_querry})
        
        # answer = chatbot.invoke({"messages":[HumanMessage(content=user_querry)]},config=config)['messages'][-1].content
        with st.chat_message("assistant"):
            ai_mess = st.write_stream(
                message_chunk.content for message_chunk,metadata in chatbot.stream(
                    {"messages":[HumanMessage(content=user_querry)]},
                    config = config,
                    stream_mode="messages",
                )
            )
            # st.text(answer)
        st.session_state.chat_history.append({'role':'assistant','content':ai_mess})

# with c2:
#         audio = mic_recorder(
#         start_prompt="🎙️",
#         stop_prompt="⏹️",
#         just_once=True,
#         key="mic"
#     )