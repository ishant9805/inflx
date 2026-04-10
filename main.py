from app.graph.builder import build_graph
from app.graph.state import AgentState

graph = build_graph()


def main():
    state: AgentState = {
        "user_input": "",
        "intent": "",
        "name": None,
        "email": None,
        "platform": None,
        "stage": "normal",
        "response": "",
    }

    print("Agent ready. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            break

        state = graph.invoke({**state, "user_input": user_input})
        print(f"Agent: {state['response']}\n")


if __name__ == "__main__":
    main()
