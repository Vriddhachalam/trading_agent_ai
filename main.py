#!/usr/bin/env python3
"""
Conversational Trade Agent with Trader Personality

A CLI chat interface to interact with an AI trader whose personality
is derived from their trading history.
"""
import sys
from config import GEMINI_API_KEY, TRADES_FILE
from persona import PersonaAnalyzer
from agent import GeminiAgent


def print_banner():
    """Print welcome banner."""
    print("\n" + "=" * 60)
    print("  🪙 CONVERSATIONAL TRADE AGENT 🪙")
    print("  Chat with an AI trader personality")
    print("=" * 60)


def print_help():
    """Print available commands."""
    print("\nCommands:")
    print("  /profile  - Show the trader's profile")
    print("  /help     - Show this help message")
    print("  /quit     - Exit the chat")
    print()


def main():
    """Main entry point."""
    # Check for API key
    if not GEMINI_API_KEY:
        print("Error: GEMINI_API_KEY not set.")
        print("Create a .env file with: GEMINI_API_KEY=your_api_key")
        sys.exit(1)
    
    print_banner()
    print("\nLoading trader profile...")
    
    # Analyze trades and generate persona
    try:
        analyzer = PersonaAnalyzer(TRADES_FILE)
        profile = analyzer.analyze()
    except FileNotFoundError:
        print(f"Error: Trades file not found at {TRADES_FILE}")
        sys.exit(1)
    except Exception as e:
        print(f"Error loading trades: {e}")
        sys.exit(1)
    
    # Initialize the Gemini agent
    print("Initializing AI agent...")
    agent = GeminiAgent(GEMINI_API_KEY)
    agent.set_persona(profile)
    
    # Print profile summary
    print("\n" + "-" * 40)
    print("TRADER LOADED:")
    print(f"  Style: {profile.style}")
    print(f"  Risk: {profile.risk_appetite}")
    print(f"  Holding: {profile.holding_period}")
    print(f"  Win Rate: {profile.win_rate:.1%}")
    print(f"  Tokens: {', '.join(profile.typical_tokens[:3])}")
    print("-" * 40)
    
    print_help()
    print("Start chatting with the trader!\n")
    
    # Main chat loop
    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye! Happy trading! 📈")
            break
        
        if not user_input:
            continue
        
        # Handle commands
        if user_input.lower() in ['/quit', '/exit', 'quit', 'exit']:
            print("\nGoodbye! Happy trading! 📈")
            break
        
        if user_input.lower() in ['/profile', 'profile']:
            print("\n" + agent.get_profile_summary())
            continue
        
        if user_input.lower() in ['/help', 'help']:
            print_help()
            continue
        
        # Send to agent and get response
        print("\nTrader: ", end="", flush=True)
        response = agent.send_message(user_input)
        print(response)
        print()


if __name__ == "__main__":
    main()
