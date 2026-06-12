import os
from scraper import scrape_website, KB_FILE
from chatbot import load_knowledge_base, get_answer

def main():
    print("Initializing Phoenix Digital Web Chatbot...")
    
    # Check if we need to scrape the website first
    if not os.path.exists(KB_FILE):
        scrape_website()
    else:
        print("Knowledge base already exists. Skipping scrape.")
        print("(To force a re-scrape, delete 'knowledge_base.txt')")

    # Load data into memory
    knowledge_lines = load_knowledge_base()
    if not knowledge_lines:
        print("Error: Knowledge base is empty. Exiting.")
        return

    print("\n" + "="*60)
    print("🤖 Chatbot ready!")
    print("You can ask me questions based on the Phoenix Digital Tech website.")
    print("Example: 'Does the company provide cloud solutions?'")
    print("Type 'exit' or 'quit' to end the session.")
    print("="*60 + "\n")

    # Chat loop
    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.lower().strip() in ('exit', 'quit'):
                print("\nChatbot: Goodbye! Have a great day.")
                break
            
            if not user_input.strip():
                continue

            # Get answer and display
            answer = get_answer(user_input, knowledge_lines)
            print(f"Chatbot: {answer}")
        
        except KeyboardInterrupt:
            # Handle CTRL+C gracefully
            print("\nChatbot: Goodbye!")
            break

if __name__ == "__main__":
    main()