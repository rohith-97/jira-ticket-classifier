from jira import JIRA
import pandas as pd
import requests
import json
import time
import os
from config import *

print("🚀 Starting JIRA Ticket Classifier in Codespaces...")

def classify_ticket_free_api(summary, description, comments):
    """
    Use FREE LLM API instead of local Ollama
    Options: Hugging Face Inference API, OpenRouter, etc.
    """
    
    prompt = f"""
Classify this JIRA ticket into exactly one category: feature, bug, debt, spike, ops, or others.

Ticket Summary: {summary}
Description: {description or 'No description'}
Comments: {comments or 'No comments'}

Respond with ONLY the category name, nothing else.
"""
    
    try:
        # Option 1: Using Hugging Face Free Inference API
        API_URL = "https://api-inference.huggingface.co/models/microsoft/DialoGPT-large"
        headers = {"Authorization": f"Bearer {LLM_API_KEY}"}
        
        response = requests.post(API_URL, headers=headers, json={
            "inputs": prompt,
            "parameters": {"max_length": 50}
        })
        
        if response.status_code == 200:
            result = response.json()
            if isinstance(result, list) and 'generated_text' in result[0]:
                text = result[0]['generated_text']
                # Extract category from response
                for category in ['feature', 'bug', 'debt', 'spike', 'ops', 'others']:
                    if category in text.lower():
                        return category
        return 'others'
        
    except Exception as e:
        print(f"API Error: {e}")
        return 'others'

def main():
    print("🔗 Connecting to JIRA...")
    
    try:
        # Connect to JIRA
        jira = JIRA(
            server=JIRA_SERVER,
            basic_auth=(JIRA_USERNAME, JIRA_API_TOKEN)
        )
        print("✅ JIRA Connected!")
    except Exception as e:
        print(f"❌ JIRA Connection Failed: {e}")
        return
    
    print("📥 Fetching tickets...")
    
    # Get tickets
    tickets = []
    start_at = 0
    
    try:
        while len(tickets) < MAX_TICKETS:
            issues = jira.search_issues(
                JQL_QUERY, 
                startAt=start_at, 
                maxResults=min(50, MAX_TICKETS - len(tickets))
            )
            
            if not issues:
                break
                
            for issue in issues:
                tickets.append({
                    'key': issue.key,
                    'summary': issue.fields.summary,
                    'description': getattr(issue.fields, 'description', '') or '',
                    'comments': '\n'.join([
                        comment.body for comment in getattr(issue.fields, 'comment', [])
                    ]) if hasattr(issue.fields, 'comment') else '',
                    'status': issue.fields.status.name,
                    'created': issue.fields.created
                })
            
            start_at += len(issues)
            print(f"📊 Retrieved {len(tickets)} tickets...")
            
            if len(issues) < 50:
                break
    except Exception as e:
        print(f"❌ Error fetching tickets: {e}")
        return
    
    if not tickets:
        print("❌ No tickets found!")
        return
    
    print(f"🎯 Classifying {len(tickets)} tickets...")
    
    # Classify each ticket
    results = []
    for i, ticket in enumerate(tickets):
        print(f"🔍 Processing {i+1}/{len(tickets)}: {ticket['key']}")
        
        category = classify_ticket_free_api(
            ticket['summary'],
            ticket['description'], 
            ticket['comments']
        )
        
        ticket['ai_category'] = category
        results.append(ticket)
        
        print(f"   ✅ Categorized as: {category}")
        
        # Small delay to avoid rate limits
        time.sleep(2)
    
    # Save results
    df = pd.DataFrame(results)
    df.to_csv('jira_classification_results.csv', index=False)
    
    print("💾 Results saved to jira_classification_results.csv")
    print("\n📈 Classification Summary:")
    print(df['ai_category'].value_counts())
    
    # Show sample of results
    print("\n📋 Sample Results:")
    for i, row in df.head().iterrows():
        print(f"   {row['key']}: {row['ai_category']} - {row['summary'][:60]}...")
    
    print("✅ Done!")

if __name__ == "__main__":
    main()