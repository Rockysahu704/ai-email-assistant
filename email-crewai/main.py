#  main.py
from crewai import Crew
from tasks import create_tasks

topic = input("Enter email topic: ")
sender_name = input("Enter your name: ")
receiver_name = input("Enter receiver name: ")
purpose = input("Enter purpose of email: ")
tone = input("Enter tone (formal/casual): ")
recipients_input = input("Enter recipients (comma separated): ")

recipients = [email.strip() for email in recipients_input.split(",")]

tasks = create_tasks(topic, sender_name, receiver_name, purpose, tone, recipients)

crew = Crew(
    agents=[],
    tasks=tasks
)

result = crew.kickoff()
print(result)