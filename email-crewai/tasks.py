# tasks.py
from crewai import Task
from agents import content_agent, formatter_agent, sender_agent
from email_sender import create_draft

# ✅ ADD HERE (outside function)
def draft_callback(output, recipients):
    text = str(output)

    lines = text.split("\n")

    subject = "AI Generated Email"
    body_lines = []

    for line in lines:
        if "Subject:" in line:
            subject = line.replace("Subject:", "").strip()
        elif not any(x in line.lower() for x in ["draft", "confirmation", "recipients", "status"]):
            body_lines.append(line)

    clean_body = "\n".join(body_lines)

    return create_draft(
        subject=subject,
        body=clean_body,
        recipients=recipients
    )

def create_tasks(topic, sender_name, receiver_name, purpose, tone, recipients):

    generate_content = Task(
        description=f"""
        Write a {tone} email.

        Details:
        - Topic: {topic}
        - Sender Name: {sender_name}
        - Receiver Name: {receiver_name}
        - Purpose: {purpose}

        Instructions:
        - Include a clear subject line
        - Start with proper greeting (Dear {receiver_name})
        - Keep it professional
        - End with sender name ({sender_name})
        """,
        agent=content_agent,
        expected_output="Subject and email body"
    )

    format_email = Task(
        description="Format the email with subject and body clearly",
        agent=formatter_agent,
        expected_output="Formatted email"
    )

    send_email = Task(
        description=f"Save the email as draft for {recipients}",
        agent=sender_agent,
        expected_output="Draft created confirmation",

        callback=lambda output: draft_callback(output, recipients)
    )

    return [generate_content, format_email, send_email]