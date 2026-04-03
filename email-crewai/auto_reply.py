from email_sender import (
    get_gmail_service,
    get_unread_messages,
    get_message_detail,
    create_reply_draft,
    mark_as_read
)

from crewai import Crew
from tasks import create_tasks
import re


# 🔥 Extract clean email from "Name <email>"
def extract_email(raw):
    match = re.search(r'<(.+?)>', raw)
    return match.group(1) if match else raw


# 🔥 Generate AI reply
def generate_reply(email_text):
    tasks = create_tasks(
        topic="Reply Email",
        sender_name="Rocky",
        receiver_name="User",
        purpose=f"Reply professionally to this email:\n{email_text}",
        tone="formal",
        recipients=[]
    )

    crew = Crew(agents=[], tasks=tasks)

    result = crew.kickoff()

    return str(result)  # ✅ convert CrewOutput → string


# 🔥 Main processor
def process_replies():
    service = get_gmail_service()

    messages = get_unread_messages(service)

    print(f"📥 Found {len(messages)} unread messages")

    for msg in messages:
        try:
            detail = get_message_detail(service, msg['id'])

            print("\n📧 Processing:", detail["subject"])
            print("👤 From:", detail["from"])

            sender_email = extract_email(detail["from"])

            # ❌ Skip your own emails
            if "sahurocky704@gmail.com" in sender_email:
                print("⏭ Skipping own email")
                continue

            # ❌ Skip automated / newsletters
            if any(word in detail["subject"].lower() for word in ["unsubscribe", "newsletter", "no-reply"]):
                print("⏭ Skipping automated email")
                mark_as_read(service, detail["id"])
                continue

            # 🔥 Generate AI reply
            print("🤖 Generating reply...")
            reply_text = generate_reply(detail["snippet"])

            # 🔥 Create reply draft
            print("📝 Creating draft...")
            create_reply_draft(
                service,
                detail["threadId"],
                sender_email,
                detail["subject"],
                reply_text
            )

            # ✅ Mark as read
            mark_as_read(service, detail["id"])

            print("✅ Done")

        except Exception as e:
            print("❌ Error processing email:", str(e))