import asyncio
from bedrock_agentcore.identity.auth import requires_access_token, requires_api_key
from strands import Agent, tool
from strands_tools import calculator 
import argparse
import json
from strands.models.litellm import LiteLLMModel
import os
from bedrock_agentcore.runtime import BedrockAgentCoreApp

app = BedrockAgentCoreApp()

# Create a custom tool 
@tool
def weather():
    """ Get weather """ # Dummy implementation
    return "sunny"

# Global agent variable
agent = None

@app.entrypoint
@requires_api_key(provider_name="openai-apikey-provider1")
async def strands_agent_open_ai(payload, *, api_key: str):
    """
    Invoke the agent with a payload
    """
    global agent
    
    print(f"Entrypoint called with API key: {'*' * len(api_key) if api_key else 'None'}")
    
    # Set API key in environment
    os.environ["OPENAI_API_KEY"] = api_key
    
    # Initialize agent if needed
    if agent is None:
        print("Initializing agent...")
        model = "openai/gpt-3.5-turbo"
        litellm_model = LiteLLMModel(
            model_id=model, params={"max_tokens": 4096, "temperature": 0.7}
        )
        
        agent = Agent(
            model=litellm_model,
            tools=[calculator, weather],
            system_prompt="You're a helpful assistant. You can do simple math calculation, and tell the weather."
        )
        print("Agent initialized")
    
    user_input = payload.get("prompt")
    print(f"User input: {user_input}")
    
    response = agent(user_input)
    return response.message['content'][0]['text']

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    app.run(port=args.port)