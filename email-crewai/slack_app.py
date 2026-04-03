from slack_bolt import App
import os
from crewai import Crew
from tasks import create_tasks
import threading
from dotenv import load_dotenv

# ✅ Load environment variables
load_dotenv()

app = App(
    token=os.getenv("SLACK_BOT_TOKEN"),
    signing_secret=os.getenv("SLACK_SIGNING_SECRET")
)

# 🔥 STEP 1: Open Modal when /email is triggered
@app.command("/email")
def open_modal(ack, body, client, logger):
    ack()  # ✅ Acknowledge immediately (must be within 3 seconds)

    try:
        # ✅ Open modal directly — NOT inside a thread (trigger_id expires in 3s)
        client.views_open(
            trigger_id=body["trigger_id"],
            view={
                "type": "modal",
                "callback_id": "email_form",
                "title": {"type": "plain_text", "text": "Create Email"},
                "submit": {"type": "plain_text", "text": "Submit"},
                "blocks": [
                    {
                        "type": "input",
                        "block_id": "topic",
                        "label": {"type": "plain_text", "text": "📌 Email Topic"},
                        "element": {
                            "type": "plain_text_input",
                            "action_id": "value",
                            "placeholder": {"type": "plain_text", "text": "e.g. Meeting Reminder"}
                        }
                    },
                    {
                        "type": "input",
                        "block_id": "sender",
                        "label": {"type": "plain_text", "text": "👤 Your Name"},
                        "element": {
                            "type": "plain_text_input",
                            "action_id": "value"
                        }
                    },
                    {
                        "type": "input",
                        "block_id": "receiver",
                        "label": {"type": "plain_text", "text": "👥 Receiver Name"},
                        "element": {
                            "type": "plain_text_input",
                            "action_id": "value"
                        }
                    },
                    {
                        "type": "input",
                        "block_id": "purpose",
                        "label": {"type": "plain_text", "text": "📝 Purpose"},
                        "element": {
                            "type": "plain_text_input",
                            "action_id": "value",
                            "multiline": True
                        }
                    },
                    {
                        "type": "input",
                        "block_id": "tone",
                        "label": {"type": "plain_text", "text": "🎯 Tone"},
                        "element": {
                            "type": "static_select",
                            "action_id": "value",
                            "options": [
                                {"text": {"type": "plain_text", "text": "Formal"}, "value": "formal"},
                                {"text": {"type": "plain_text", "text": "Casual"}, "value": "casual"},
                                {"text": {"type": "plain_text", "text": "Friendly"}, "value": "friendly"}
                            ]
                        }
                    },
                    {
                        "type": "input",
                        "block_id": "emails",
                        "label": {"type": "plain_text", "text": "📧 Recipients"},
                        "element": {
                            "type": "plain_text_input",
                            "action_id": "value",
                            "placeholder": {"type": "plain_text", "text": "comma separated emails"}
                        }
                    }
                ]
            }
        )
    except Exception as e:
        logger.error(f"Modal open error: {e}")


# 🔥 STEP 2: Handle form submission
@app.view("email_form")
def handle_submission(ack, body, client, logger):
    ack()  # ✅ Acknowledge immediately

    try:
        values = body["view"]["state"]["values"]

        topic = values["topic"]["value"]["value"]
        sender_name = values["sender"]["value"]["value"]
        receiver_name = values["receiver"]["value"]["value"]
        purpose = values["purpose"]["value"]["value"]
        tone = values["tone"]["value"]["selected_option"]["value"]  # ✅ dropdown extraction
        recipients = [e.strip() for e in values["emails"]["value"]["value"].split(",")]

        user_id = body["user"]["id"]

        # ✅ Validation
        if not topic or not sender_name or not recipients:
            client.chat_postMessage(
                channel=user_id,
                text="❌ Please fill all required fields (Topic, Name, Recipients)"
            )
            return

        # 🔥 Background thread for slow CrewAI processing
        def process():
            try:
                client.chat_postMessage(
                    channel=user_id,
                    text="⏳ Generating your email..."
                )

                tasks = create_tasks(topic, sender_name, receiver_name, purpose, tone, recipients)

                crew = Crew(agents=[], tasks=tasks)
                crew.kickoff()

                client.chat_postMessage(
                    channel=user_id,
                    text=f"✅ Draft created successfully!\n📧 Recipients: {', '.join(recipients)}"
                )

            except Exception as e:
                logger.error(f"CrewAI error: {e}")
                client.chat_postMessage(
                    channel=user_id,
                    text=f"❌ Error generating email: {str(e)}"
                )

        threading.Thread(target=process).start()

    except Exception as e:
        logger.error(f"Submission error: {e}")


# 🚀 Start app
if __name__ == "__main__":
    app.start(port=3000)