# email_sender.py
import base64
from email.mime.text import MIMEText
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

# SCOPES = ['https://www.googleapis.com/auth/gmail.compose']
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

def create_draft(subject, body, recipients):
    creds = None

    # Load token
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # 🔥 FIX: refresh token if expired
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())

    # If no valid creds → login
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', SCOPES
        )
        creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('gmail', 'v1', credentials=creds)

    message = MIMEText(body)
    message['to'] = ", ".join(recipients)
    message['subject'] = subject

    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()

    draft = {
        'message': {
            'raw': raw
        }
    }

    # 🔥 DEBUG PRINT
    result = service.users().drafts().create(
        userId='me',
        body=draft
    ).execute()

    print("✅ DRAFT CREATED RESPONSE:", result)

    return f"Draft created with ID: {result['id']}"



# ================= NEW AUTO-REPLY FUNCTIONS =================

def get_gmail_service():
    creds = None

    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', SCOPES
        )
        creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    return build('gmail', 'v1', credentials=creds)


def get_unread_messages(service):
    results = service.users().messages().list(
        userId='me',
        q="is:unread",
        maxResults=5
    ).execute()

    return results.get('messages', [])


def get_message_detail(service, msg_id):
    message = service.users().messages().get(
        userId='me',
        id=msg_id
    ).execute()

    headers = message['payload']['headers']

    subject = next(h['value'] for h in headers if h['name'] == 'Subject')
    sender = next(h['value'] for h in headers if h['name'] == 'From')

    return {
        "id": msg_id,
        "threadId": message['threadId'],
        "subject": subject,
        "from": sender,
        "snippet": message['snippet']
    }


def mark_as_read(service, msg_id):
    service.users().messages().modify(
        userId='me',
        id=msg_id,
        body={'removeLabelIds': ['UNREAD']}
    ).execute()


def create_reply_draft(service, thread_id, to_email, subject, body):
    message = MIMEText(body)

    message['to'] = to_email
    message['subject'] = "Re: " + subject

    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()

    draft = {
        "message": {
            "raw": raw,
            "threadId": thread_id  # 🔥 THIS LINKS REPLY TO THREAD
        }
    }

    result = service.users().drafts().create(
        userId='me',
        body=draft
    ).execute()

    print("✅ Reply draft created:", result["id"])