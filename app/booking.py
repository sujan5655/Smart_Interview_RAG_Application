
import os
import json

from dotenv import load_dotenv
from groq import Groq

from app.memory import client as redis_client
from app.models import Booking

load_dotenv()

groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def handle_booking(message, session_id, db):

    key = "booking:" + session_id

    saved_data = redis_client.get(key)

    if saved_data:
        booking_data = json.loads(saved_data)
    else:
        booking_data = {}

    # Start booking
    if not booking_data and "book" in message.lower():

        booking_data = {"status": "collecting"}

        redis_client.set(key, json.dumps(booking_data), ex=3600)

        return "Sure! Let's book your interview. What is your full name?"

    # No booking in progress
    if not booking_data:
        return None

    # Cancel booking
    if message.lower().strip() in ["cancel", "no", "cancel booking"]:

        redis_client.delete(key)

        return "Your interview booking has been cancelled."

    # Handle confirmation BEFORE extracting new information
    if booking_data.get("status") == "confirm":

        if message.lower().strip() in ["yes", "confirm", "yes please"]:

            booking = Booking(
                name=booking_data["name"],
                email=booking_data["email"],
                date=booking_data["date"],
                time=booking_data["time"]
            )

            db.add(booking)
            db.commit()
            db.refresh(booking)

            redis_client.delete(key)

            return "Your interview has been booked successfully!"

        return "Please reply Yes to confirm or No to cancel."

    # Extract information using LLM
    prompt = f"""
Extract interview booking details from the message.

Current information:
{json.dumps(booking_data)}

User message:
{message}

Return JSON only:
{{
    "name": null,
    "email": null,
    "date": null,
    "time": null
}}

Rules:
- Extract only information provided by the user.
- Do not invent missing details.
- Keep existing information.
"""

    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"},
        temperature=0
    )

    extracted = json.loads(
        response.choices[0].message.content
    )

    # Update booking information
    for field in ["name", "email", "date", "time"]:

        if extracted.get(field):
            booking_data[field] = extracted[field]

    # Check missing details
    if not booking_data.get("name"):
        question = "What is your full name?"

    elif not booking_data.get("email"):
        question = "What is your email address?"

    elif not booking_data.get("date"):
        question = "What date would you prefer for the interview?"

    elif not booking_data.get("time"):
        question = "What time would you prefer?"

    else:

        booking_data["status"] = "confirm"

        redis_client.set(
            key,
            json.dumps(booking_data),
            ex=3600
        )

        return (
            f"Please confirm your booking:\n"
            f"Name: {booking_data['name']}\n"
            f"Email: {booking_data['email']}\n"
            f"Date: {booking_data['date']}\n"
            f"Time: {booking_data['time']}\n\n"
            "Reply Yes to confirm or No to cancel."
        )

    redis_client.set(
        key,
        json.dumps(booking_data),
        ex=3600
    )

    return question
