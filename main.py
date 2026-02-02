"""
Main entry point for the Email Automation Agent.
"""

import sys
import json
from email_agent import create_email_agent
from tools import send_email, schedule_email


def print_banner():
    """Print a welcome banner."""
    print("\n" + "="*60)
    print("🤖 EMAIL AUTOMATION AGENT")
    print("Powered by Google ADK & Gemini 2.5 Flash")
    print("="*60 + "\n")


def main():
    """Main function to run the email automation agent."""
    print_banner()
    
    # Get user's persona preference
    print("Choose your email persona:")
    print("1. Professional (default)")
    print("2. Casual")
    print("3. Formal")
    
    persona_choice = input("\nEnter choice (1-3) or press Enter for default: ").strip()
    
    persona_map = {
        "1": "professional",
        "2": "casual",
        "3": "formal",
        "": "professional"
    }
    
    persona = persona_map.get(persona_choice, "professional")
    
    try:
        # Initialize the agent
        print(f"\n🔧 Initializing agent with '{persona}' persona...")
        agent = create_email_agent(persona=persona)
        print("✅ Agent initialized successfully!\n")
        
        # Interactive loop
        print("You can now interact with the agent. Type 'quit' or 'exit' to stop.\n")
        print("Examples:")
        print("  - 'Draft an email to boss@company.com about the project'")
        print("  - 'Send an email to user@gmail.com saying Hello World'")
        print("  - 'Schedule an email to user@gmail.com in 30 seconds saying Testing'\n")
        
        while True:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye! Thanks for using Email Automation Agent.\n")
                break
            
            if not user_input:
                continue
            
            # Analyze intent first
            print("\n🤔 Thinking...", end="", flush=True)
            try:
                parsed_data = agent.parse_intent(user_input)
                intent = parsed_data.get("intent", "draft")
                # Debug print to help user see what's happening
                print(f" [Intent: {intent.upper()}]")
            except Exception:
                intent = "draft"
                parsed_data = {}

            # Keyword fallback: If LLM missed the "send" intent but user explicitly used "send" or "schedule"
            if intent == "draft":
                lower_input = user_input.lower()
                if "send" in lower_input or "mail" in lower_input or "automation" in lower_input or "auto" in lower_input:
                    print(" [Keyword Override: Detect SEND]")
                    intent = "send"
                    # Try to extract details blindly if json failed
                    parsed_data = {"recipient": None, "subject": None, "body": None} 
                elif "schedule" in lower_input or "timer" in lower_input:
                    print(" [Keyword Override: Detect SCHEDULE]")
                    intent = "schedule"
                    parsed_data = {"recipient": None, "subject": None, "body": None}

            if intent in ["send", "schedule"]:
                recipient = parsed_data.get("recipient")
                subject = parsed_data.get("subject")
                body = parsed_data.get("body")
                
                # If content is missing, ask the agent to draft it first based on the input
                if not body or not subject:
                    print("\n🤖 Generating content first...")
                    draft = agent.compose_email(user_input)
                    print(draft)
                    
                    # Use the generated draft as the body
                    body = draft
                    
                    # Simple subject extraction or default
                    if not subject:
                        # Try to find "Subject:" line in draft
                        import re
                        subject_match = re.search(r"Subject:\s*(.*)", draft, re.IGNORECASE)
                        if subject_match:
                            subject = subject_match.group(1).strip()
                        else:
                            subject = "Automated Email from Agent"
                    
                    print("\n✅ content generated automatically. Proceeding to confirmation...")
                    # Do NOT continue; proceed to send logic below

                if intent == "send":
                    print(f"\n🚀 Ready to send to: {recipient}")
                    print(f"Subject: {subject}")
                    print(f"Body: {body}\n")
                    confirm = input("Confirm send? (y/n): ").strip().lower()
                    if confirm == 'y':
                        send_email(recipient, subject, body)
                    else:
                        print("Cancelled.")
                        
                elif intent == "schedule":
                    delay = parsed_data.get("delay_seconds", 0)
                    print(f"\n⏰ Ready to schedule for {recipient} in {delay} seconds")
                    print(f"Subject: {subject}")
                    confirm = input("Confirm schedule? (y/n): ").strip().lower()
                    if confirm == 'y':
                        schedule_email(recipient, subject, body, delay)
                    else:
                        print("Cancelled.")
            else:
                # Default "draft" behavior
                print("\n🤖 Agent: ", end="", flush=True)
                response = agent.compose_email(user_input)
                print(response)
            
            print("\n" + "-"*60 + "\n")
    
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease ensure you have:")
        print("1. Created a .env file (copy from .env.example)")
        print("2. Added your GEMINI_API_KEY to the .env file\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
