from strands import Agent
from strands.models.ollama import OllamaModel
#from strands.prompts import SystemPrompt
from strands_tools import http_request

#system_prompt = "You are a helpful assistant, answer as concisely as possible and use tools whenever needed ,make API calls with free api which doesnot need api key."
# by default strands uses AWSbedrock model as the agent
agent=Agent(tools=[http_request])

user_input=input("you:")

response = agent(user_input)

print("agent:", response)
