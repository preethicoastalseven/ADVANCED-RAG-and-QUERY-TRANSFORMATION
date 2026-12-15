from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, BaseMessage, ToolMessage
import requests

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

@tool
def get_weather(city:str)->str:
    """Takes a city name and gives the weather"""
    url = f'https://wttr.in/{city}?format=3'
    res = requests.get(url=url)
    return res.content

@tool
def Write_file(name:str, data:str)->None:
    """Creates a new file with name and writes data into it"""
    with open(name,'w') as f:
        f.write(data)

tools =[get_weather,Write_file]

tool = {t.name:t for t in tools}
llm_with_tools = llm.bind_tools(tools)
messages=[SystemMessage(content= "You are a polite and helpful assistant you can create and write files")]
messages.append(HumanMessage(content="Create a new file called tictactoe.py and write the tictacte game code"))
while True:
    res = llm_with_tools.invoke(messages)
    messages.append(res)
    for _ in range(3):
        if res.tool_calls:
            for call in res.tool_calls:
                print("Calling", call["name"], call["args"])
                messages.append(tool[call["name"]].invoke(call))
                res = llm_with_tools.invoke(messages)
        else:
            break
    print(res.content)
    messages.append(HumanMessage(content=input('>>> ')))