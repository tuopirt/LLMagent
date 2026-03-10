# libraries
from langchain.agents import create_agent





# set ups
agent = create_agent(
    model="claude-sonnet-4-6",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)

short_mem = []
long_mem = []




# Planer



# Tools
# example tools function as placeholder test
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"


# Core
def main():
    
    while True:
        #user_input = input("\nEnter input: ")
       
        #test input
        user_input = "what is the weather in sf"

        agent.invoke(
            {"messages": [{"role": "user", "content": {user_input} }]}
        )


if __name__ == "__main__":
    main()


