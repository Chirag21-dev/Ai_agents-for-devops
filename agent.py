from strands import Agent
from strands.models.ollama import OllamaModel
#from strands.prompts import SystemPrompt
from strands_tools import http_request


System_prompt = "You are a helpful assistant, answer as concisely as possible and make API calls when needed."
ollama_model = OllamaModel(
    host="http://localhost:11434",  # Ollama server address
    model_id="llama3"               # Specify which model to use
)
agent=Agent(ollama_model,system_prompt=System_prompt,tools=[http_request])

agent("Hello what is the weather in shimoga?" )

