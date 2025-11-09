import os
from jira import JIRA
from typing import List, Dict, Any
import pandas as pd
from tqdm import tqdm
from config.config import JIRA_SERVER, JIRA_USERNAME, JIRA_API_TOKEN

class JiraClient:
    def __init__(self):
        self.client = JIRA(
            server=JIRA_SERVER,
            basic_auth=(JIRA_USERNAME, JIRA_API_TOKEN)
        )
    
    def get_issues(self, jql: str, max_results: int = 100) -> List[Dict[str, Any]]:
        """Fetch issues from JIRA with pagination"""
        issues = []
        start_at = 0
        batch_size = 50
        
        with tqdm(total=max_results, desc="Fetching JIRA issues") as pbar:
            while len(issues) < max_results:
                batch = self.client.search_issues(
                    jql,
                    startAt=start_at,
                    maxResults=min(batch_size, max_results - len(issues)),
                    fields="summary,description,comment,issuetype,status,assignee,created,updated"
                )
                
                if not batch:
                    break
                
                for issue in batch:
                    issues.append(self._parse_issue(issue))
                
                start_at += len(batch)
                pbar.update(len(batch))
                
                if len(batch) < batch_size:
                    break
        
        return issues
    
    def _parse_issue(self, issue) -> Dict[str, Any]:
        """Parse JIRA issue into structured data"""
        return {
            'key': issue.key,
            'summary': issue.fields.summary,
            'description': getattr(issue.fields, 'description', '') or '',
            'comments': self._extract_comments(issue),
            'issue_type': issue.fields.issuetype.name,
            'status': issue.fields.status.name,
            'assignee': getattr(issue.fields.assignee, 'displayName', 'Unassigned') if issue.fields.assignee else 'Unassigned',
            'created': issue.fields.created,
            'updated': issue.fields.updated,
            'url': f"{JIRA_SERVER}/browse/{issue.key}"
        }
    
    def _extract_comments(self, issue) -> str:
        """Extract and combine all comments"""
        if not hasattr(issue.fields, 'comment') or not issue.fields.comment.comments:
            return ""
        
        return "\n".join([
            f"{comment.author.displayName}: {comment.body}"
            for comment in issue.fields.comment.comments
        ])