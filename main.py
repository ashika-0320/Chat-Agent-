from langchain_core.messages import HumanMessage
from langchain_community.chat_models import ChatOllama
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
import os

load_dotenv()

def main(): 
   model = ChatOllama(
        model="tinyllama", 
        temperature=0.7,
        base_url="http://localhost:11434"
   )


   
   tools = []
   agent_executor = create_react_agent(model,tools)

   print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
   print("You can ask me to perform calculations or chat with me.")

   while True:
        user_input = input("\nYou: ").strip()

        if user_input == "quit":
            break

        print("\nAssistant:", end="")
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end="") 
        
        print()

if __name__ == "__main__":
    main()