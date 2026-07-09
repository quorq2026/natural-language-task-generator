from jira import JIRA
import os
from typing import List, Dict

class JiraService:
    def __init__(self):
        self.jira_url = os.getenv('JIRA_URL')
        self.jira_username = os.getenv('JIRA_USERNAME')
        self.jira_api_token = os.getenv('JIRA_API_TOKEN')
        self.project_key = os.getenv('JIRA_PROJECT_KEY')
        
        self.client = JIRA(
            server=self.jira_url,
            basic_auth=(self.jira_username, self.jira_api_token)
        )
    
    def get_users(self) -> List[Dict]:
        """Get list of available users in Jira project"""
        try:
            assignees = self.client.search_assignable_users_for_projects(
                query='',
                projectKeys=self.project_key
            )
            return [{
                'username': user.name,
                'display_name': user.displayName,
                'email': user.emailAddress
            } for user in assignees]
        except Exception as e:
            print(f"Error fetching users: {str(e)}")
            return []
    
    def get_projects(self) -> List[Dict]:
        """Get list of available projects"""
        try:
            projects = self.client.projects()
            return [{
                'key': project.key,
                'name': project.name
            } for project in projects]
        except Exception as e:
            print(f"Error fetching projects: {str(e)}")
            return []
    
    def create_issue(self, title: str, description: str, priority: str = 'Medium', 
                     issue_type: str = 'Task', assignee: str = None) -> Dict:
        """Create a new issue in Jira"""
        try:
            issue_dict = {
                'project': {'key': self.project_key},
                'summary': title,
                'description': description,
                'issuetype': {'name': issue_type},
                'priority': {'name': priority.capitalize()}
            }
            
            if assignee:
                issue_dict['assignee'] = {'name': assignee}
            
            issue = self.client.create_issue(fields=issue_dict)
            
            return {
                'key': issue.key,
                'id': issue.id,
                'url': f"{self.jira_url}/browse/{issue.key}"
            }
        except Exception as e:
            print(f"Error creating issue: {str(e)}")
            raise
    
    def assign_issue(self, issue_key: str, assignee: str) -> Dict:
        """Assign an issue to a user"""
        try:
            issue = self.client.issue(issue_key)
            issue.update(assignee={'name': assignee})
            return {'success': True, 'message': f'Issue {issue_key} assigned to {assignee}'}
        except Exception as e:
            print(f"Error assigning issue: {str(e)}")
            raise
    
    def add_label(self, issue_key: str, labels: List[str]) -> Dict:
        """Add labels to an issue"""
        try:
            issue = self.client.issue(issue_key)
            issue.update(labels=labels)
            return {'success': True, 'message': f'Labels added to {issue_key}'}
        except Exception as e:
            print(f"Error adding labels: {str(e)}")
            raise
