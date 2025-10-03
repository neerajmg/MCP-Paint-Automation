"""
Gmail MCP Server - Provides tools for sending emails via Gmail API
"""

from fastmcp import FastMCP
import base64
from email.mime.text import MIMEText
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import os.path
import pickle

# Initialize FastMCP server
mcp = FastMCP("Gmail Automation")

# Gmail API scopes for sending emails and reading profile
SCOPES = ['https://www.googleapis.com/auth/gmail.compose']

def get_gmail_service():
    """
    Authenticate and return Gmail API service.
    Uses OAuth2 to get user credentials.
    """
    creds = None
    
    # Token file stores user's access and refresh tokens
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    
    # If no valid credentials, let user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # This requires credentials.json from Google Cloud Console
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save credentials for next run
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    
    return build('gmail', 'v1', credentials=creds)

@mcp.tool()
def send_email(to: str, subject: str, body: str) -> str:
    """
    Send an email using Gmail API.
    
    Args:
        to: Recipient email address
        subject: Email subject line
        body: Email body text
    
    Returns:
        Success or error message
    """
    try:
        service = get_gmail_service()
        
        # Create email message
        message = MIMEText(body)
        message['to'] = to
        message['subject'] = subject
        
        # Encode message
        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
        
        # Send email
        result = service.users().messages().send(
            userId='me',
            body={'raw': raw_message}
        ).execute()
        
        return f"✅ Email sent successfully! Message ID: {result['id']}\nTo: {to}\nSubject: {subject}"
        
    except Exception as e:
        return f"❌ Error sending email: {str(e)}"

@mcp.tool()
def get_my_email() -> str:
    """
    Get the authenticated user's email address.
    
    Returns:
        The user's Gmail address
    """
    try:
        service = get_gmail_service()
        profile = service.users().getProfile(userId='me').execute()
        return f"Authenticated email: {profile['emailAddress']}"
    except Exception as e:
        return f"❌ Error getting email: {str(e)}"

if __name__ == "__main__":
    # Run the MCP server
    mcp.run()
