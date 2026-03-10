from core.orchestrator import Orchestrator

def main():

    orchestrator = Orchestrator()

    print("🤖 Multi-Agent System (type 'quit' to exit)")

    while True:

        task = input("\nYou: ")

        if task.lower() == "quit":
            break

        result = orchestrator.run(task)

        print("\nAgent:", result)


if __name__ == "__main__":
    main()