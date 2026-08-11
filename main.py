import requests
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama



@tool('get_weather', description='Get weather data for given city', return_direct=False)
def get_weather(city):
    response = requests.get(
        f"https://wttr.in/{city}",
        params={"format": "j1"},
        timeout=10
    )
    response.raise_for_status()
    return response.json()


llm = ChatOllama(
    model='llama3.2:3b',
    temperature=0.6
)

agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt='You are a helpful weather assistant, who always cracks jokes and is humorous while remaining helpful.'
)

response = agent.invoke({
    'messages': [

        {
            'role': 'user',
            'content': 'What is the current hour in Warsaw?'
        }
    ]
})

print(response['messages'][-1].content)

