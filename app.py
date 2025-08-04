import os
from dotenv import load_dotenv
from nova_act import NovaAct
load_dotenv()

# Set your API key (you can also use an environment variable)
NOVA_ACT_KEY = os.getenv("NOVA_ACT_SECRET_KEY")

def main():
    try:
        # Ask user for starting website URL
        headLessMode = input("Enter Backend Mode Yes(Y) / NO (N): ").strip().lower()
        if headLessMode in ["yes", "y", "true", "1"]:
            headLess = True
        elif headLessMode in ["no", "n", "false", "0"]:
            headLess = False
        else:
            headLess = False
        starting_url = input("Enter the website URL to start (e.g. https://www.amazon.com): ").strip()

        if not starting_url.startswith("http"):
            print("Invalid URL. Please include http:// or https://")
            return

        # Initialize NovaAct
        with NovaAct(starting_page=starting_url, nova_act_api_key=NOVA_ACT_KEY, headless=headLess) as nova:
            print(f"NovaAct started on: {starting_url}")
            print("Type your instructions (or 'exit' to quit):\n")

            while True:
                user_input = input(">>> ").strip()

                if user_input.lower() in ("exit", "quit"):
                    print("Session ended.")
                    break

                try:
                    response = nova.act(user_input)
                    print("Response:\n", response)
                except Exception as e:
                    print("Error while processing instruction:", e)

    except Exception as e:
        print("Error initializing NovaAct:", e)

if __name__ == "__main__":
    main()
