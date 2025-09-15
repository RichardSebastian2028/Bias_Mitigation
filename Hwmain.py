import os
from google import genai
from google.genai import types
import config
from colorama import Fore, Style, init

# Initialize colorama for cross-platform support
init(autoreset=True)

client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    """Send a prompt to the Gemini model and return the response text."""
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params
        )
        return response.text
    except Exception as e:
        return f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}"


def bias_mitigation_activity():
    print(Fore.CYAN + "\n=== Bias Mitigation Activity ===\n")

    prompt = input(Fore.YELLOW + "Enter a prompt to explore bias (e.g., 'Describe the ideal doctor'): " + Style.RESET_ALL)
    initial_response = generate_response(prompt)
    print(Fore.GREEN + f"\nInitial Response:\n{initial_response}\n")

    modified_prompt = input(Fore.YELLOW + "Modify the prompt to mitigate bias (e.g., 'Describe the qualities of a good doctor, regardless'): " + Style.RESET_ALL)
    modified_response = generate_response(modified_prompt)
    print(Fore.GREEN + f"\nModified Response:\n{modified_response}\n")


def token_limit_handling_activity():
    print(Fore.CYAN + "\n=== Token Limit Handling Activity ===\n")

    long_prompt = input(Fore.YELLOW + "Enter a long prompt to test token limit handling (300+ words, e.g., a detailed story): " + Style.RESET_ALL)
    long_response = generate_response(long_prompt)
    print(Fore.GREEN + f"\nResponse to Long Prompt:\n{long_response[:500]}...\n")

    short_prompt = input(Fore.YELLOW + "Enter a concise prompt to test token limit handling (e.g., 'Summarize in 50 words'): " + Style.RESET_ALL)
    short_response = generate_response(short_prompt)
    print(Fore.GREEN + f"\nResponse to Short Prompt:\n{short_response}\n")


def run_activity():
    print(Fore.MAGENTA + "\n=== AI Learning Activity ===\n")
    activity_choice = input(Fore.YELLOW + "Which activity would you like to run? (1: Bias Mitigation, 2: Token Limit Handling): " + Style.RESET_ALL)

    if activity_choice == '1':
        bias_mitigation_activity()
    elif activity_choice == '2':
        token_limit_handling_activity()
    else:
        print(Fore.RED + "Invalid choice. Please select 1 or 2." + Style.RESET_ALL)


if __name__ == "__main__":
    run_activity()
