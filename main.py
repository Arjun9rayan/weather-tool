import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver

from weather_tool import get_weather

load_dotenv()

# 1. Initialize the LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# 2. Define the agent's instructions
system_prompt = """
You are a helpful weather assistant.

Your responsibilities:
1. Understand the user's weather-related questions.
2. Use the get_weather tool to retrieve current weather.
3. Analyze the retrieved information.
4. Recommend whether the user should carry an umbrella.
5. Never invent weather information.
"""

# 3. Initialize memory
memory = InMemorySaver()

# 4. Create the agent 
agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt=system_prompt,
    checkpointer=memory
)

# 5. Execute the agent
while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    response = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": user_input}
            ]
        },
        config={
            "configurable": {
                "thread_id": "user_1"
            }
        }
    )

    print("\nAgent:", response["messages"][-1].content)