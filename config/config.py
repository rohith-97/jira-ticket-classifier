# config.py
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# =============================================
# JIRA CONFIGURATION
# =============================================
JIRA_SERVER = os.getenv('JIRA_SERVER')
JIRA_USERNAME = os.getenv('JIRA_USERNAME')
JIRA_API_TOKEN = os.getenv('JIRA_API_TOKEN')

# =============================================
# AI CONFIGURATION
# =============================================
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')
HUGGINGFACEHUB_API_TOKEN = os.getenv('HUGGINGFACEHUB_API_TOKEN')

# Default AI model to use
AI_MODEL = os.getenv('AI_MODEL', 'gpt-3.5-turbo')

# =============================================
# PROJECT SETTINGS
# =============================================
DEFAULT_JQL = os.getenv('DEFAULT_JQL', 'created >= -30d')
BATCH_SIZE = int(os.getenv('BATCH_SIZE', '50'))
MAX_ISSUES = int(os.getenv('MAX_ISSUES', '1000'))

# =============================================
# VALIDATION
# =============================================
def validate_config():
    """Validate that required configuration is present"""
    errors = []
    
    # Check JIRA configuration
    if not JIRA_SERVER:
        errors.append("JIRA_SERVER is not set in .env file")
    if not JIRA_USERNAME:
        errors.append("JIRA_USERNAME is not set in .env file")
    if not JIRA_API_TOKEN:
        errors.append("JIRA_API_TOKEN is not set in .env file")
    
    # Check at least one AI provider is configured
    ai_providers = [OPENAI_API_KEY, ANTHROPIC_API_KEY, HUGGINGFACEHUB_API_TOKEN]
    if not any(ai_providers):
        errors.append("No AI provider configured. Set at least one of: OPENAI_API_KEY, ANTHROPIC_API_KEY, or HUGGINGFACEHUB_API_TOKEN")
    
    # Check if configured AI model matches the provider
    if AI_MODEL.startswith('gpt') and not OPENAI_API_KEY:
        errors.append(f"AI_MODEL is set to {AI_MODEL} but OPENAI_API_KEY is not configured")
    elif AI_MODEL.startswith('claude') and not ANTHROPIC_API_KEY:
        errors.append(f"AI_MODEL is set to {AI_MODEL} but ANTHROPIC_API_KEY is not configured")
    
    return errors

def get_available_models():
    """Get list of available AI models based on configured API keys"""
    models = []
    
    if OPENAI_API_KEY:
        models.extend([
            'gpt-3.5-turbo',
            'gpt-3.5-turbo-16k', 
            'gpt-4',
            'gpt-4-turbo-preview'
        ])
    
    if ANTHROPIC_API_KEY:
        models.extend([
            'claude-3-opus-20240229',
            'claude-3-sonnet-20240229',
            'claude-3-haiku-20240307',
            'claude-2.1'
        ])
    
    if HUGGINGFACEHUB_API_TOKEN:
        models.extend([
            'mistralai/Mistral-7B-Instruct-v0.2',
            'google/flan-t5-xxl',
            'microsoft/DialoGPT-large'
        ])
    
    return models

def print_config_summary():
    """Print a summary of the current configuration"""
    print("🔧 Configuration Summary")
    print("=" * 40)
    
    # JIRA config
    print(f"📋 JIRA Server: {JIRA_SERVER}")
    print(f"👤 JIRA Username: {JIRA_USERNAME}")
    print(f"🔑 JIRA API Token: {'✅ Set' if JIRA_API_TOKEN else '❌ Missing'}")
    
    # AI config
    print(f"🤖 AI Model: {AI_MODEL}")
    print(f"🔑 OpenAI Key: {'✅ Set' if OPENAI_API_KEY else '❌ Missing'}")
    print(f"🔑 Anthropic Key: {'✅ Set' if ANTHROPIC_API_KEY else '❌ Missing'}")
    print(f"🔑 HuggingFace Key: {'✅ Set' if HUGGINGFACEHUB_API_TOKEN else '❌ Missing'}")
    
    # Project settings
    print(f"📊 Default JQL: {DEFAULT_JQL}")
    print(f"📦 Batch Size: {BATCH_SIZE}")
    print(f"🎯 Max Issues: {MAX_ISSUES}")
    
    # Available models
    available_models = get_available_models()
    print(f"🚀 Available Models: {', '.join(available_models)}")
    
    # Validation
    errors = validate_config()
    if errors:
        print("\n❌ Configuration Errors:")
        for error in errors:
            print(f"   - {error}")
    else:
        print("\n✅ Configuration is valid!")

# Auto-validate on import
if __name__ == "__main__":
    print_config_summary()