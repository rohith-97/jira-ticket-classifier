import os

# JIRA Configuration
JIRA_SERVER = os.getenv('JIRA_SERVER', 'https://your-company.atlassian.net')
JIRA_USERNAME = os.getenv('JIRA_USERNAME', 'your-email@company.com')
JIRA_API_TOKEN = os.getenv('JIRA_API_TOKEN', 'your-api-token')

# LLM Configuration - Using FREE API instead of local Ollama
LLM_API_URL = os.getenv('LLM_API_URL', 'https://api.openai.com/v1/chat/completions')
LLM_API_KEY = os.getenv('LLM_API_KEY', 'your-free-api-key')

# Classification Configuration
JQL_QUERY = os.getenv('JQL_QUERY', 'created >= -30d')
MAX_TICKETS = int(os.getenv('MAX_TICKETS', '50'))