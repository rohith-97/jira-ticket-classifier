#!/usr/bin/env python3
"""
Simple runner for JIRA AI Classifier
Perfect for beginners!
"""
import os
import sys
from dotenv import load_dotenv

def check_environment():
    """Check if all required environment variables are set"""
    load_dotenv()
    
    required = ['JIRA_SERVER', 'JIRA_USERNAME', 'JIRA_API_TOKEN']
    missing = [var for var in required if not os.getenv(var)]
    
    if missing:
        print("❌ Missing required environment variables:")
        for var in missing:
            print(f"   - {var}")
        print("\n💡 Please edit the .env file with your credentials")
        print("   Copy .env.example to .env and fill in your details")
        return False
    
    # Check if at least one AI provider is configured
    ai_providers = ['OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'HUGGINGFACEHUB_API_TOKEN']
    if not any(os.getenv(provider) for provider in ai_providers):
        print("❌ No AI provider configured!")
        print("💡 Please set one of these in your .env file:")
        print("   - OPENAI_API_KEY (recommended for beginners)")
        print("   - ANTHROPIC_API_KEY")
        print("   - HUGGINGFACEHUB_API_TOKEN")
        return False
    
    return True

def show_menu():
    """Show simple menu for beginners"""
    print("\n🎯 JIRA AI Classifier - Simple Menu")
    print("=" * 40)
    print("1. Classify recent tickets (last 30 days)")
    print("2. Classify specific project tickets")
    print("3. Classify with custom JQL query")
    print("4. Show help and examples")
    print("5. Exit")
    
    choice = input("\nEnter your choice (1-5): ").strip()
    return choice

def main():
    if not check_environment():
        sys.exit(1)
    
    while True:
        choice = show_menu()
        
        if choice == '1':
            # Recent tickets
            from main import main as classifier_main
            import sys
            sys.argv = ['main.py', '--max-issues', '50']
            classifier_main()
            
        elif choice == '2':
            # Specific project
            project = input("Enter project key (e.g., PROJ): ").strip()
            from main import main as classifier_main
            import sys
            sys.argv = ['main.py', '--jql', f'project = {project}', '--max-issues', '50']
            classifier_main()
            
        elif choice == '3':
            # Custom JQL
            jql = input("Enter your JQL query: ").strip()
            max_issues = input("Max issues to process (default 50): ").strip() or '50'
            from main import main as classifier_main
            import sys
            sys.argv = ['main.py', '--jql', jql, '--max-issues', max_issues]
            classifier_main()
            
        elif choice == '4':
            show_help()
            
        elif choice == '5':
            print("👋 Goodbye!")
            break
            
        else:
            print("❌ Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")

def show_help():
    """Show help information"""
    print("\n📖 Help & Examples")
    print("=" * 40)
    print("\n💡 Common JQL Examples:")
    print("   - Recent tickets: 'created >= -30d'")
    print("   - Specific project: 'project = PROJ'")
    print("   - Open tickets: 'status NOT IN (Done, Closed)'")
    print("   - Assigned to me: 'assignee = currentUser()'")
    print("\n🔧 Getting API Keys:")
    print("   - JIRA: Profile → Account Settings → Security → API Tokens")
    print("   - OpenAI: https://platform.openai.com/api-keys")
    print("   - Anthropic: https://console.anthropic.com/")
    print("\n🐳 Docker Commands:")
    print("   docker-compose up                    # Run classifier")
    print("   docker-compose run --rm jira-classifier python main.py --jql 'project = ABC'")
    print("   docker-compose down                  # Stop containers")

if __name__ == "__main__":
    main()