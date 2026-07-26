import os
import json
import time
import pandas as pd

from dotenv import load_dotenv
from google import genai

from extraction.prompt import build_prompt

# ----------------------------------------------------
# Load API Key
# ----------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env")

client = genai.Client(api_key=API_KEY)

# ----------------------------------------------------
# File Paths
# ----------------------------------------------------

INPUT_FILE = "extraction/data/support_tickets.csv"
OUTPUT_FILE = "extraction/outputs/extracted_results.json"

os.makedirs("extraction/outputs", exist_ok=True)

def run_extraction():
    
    df = pd.read_csv(INPUT_FILE)

    if os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "r") as f:
            results = json.load(f)
    else:
        results = []

    processed_ids = {
        item["ticket_id"]
        for item in results
        if "error" not in item
    }

    print("=" * 60)
    print("Extracting Support Tickets...")
    print("=" * 60)

    for _, row in df.iterrows():

        ticket_id = int(row["ticket_id"])
        ticket_text = row["ticket_text"]

        if ticket_id in processed_ids:
            print(f"✓ Ticket {ticket_id} (already processed)")
            continue

        prompt = build_prompt(ticket_id, ticket_text)
        response_text = ""

        try:
            print("Using model: gemini-3.5-flash")
            print("Ticket:", ticket_id)

            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt,
                config={
                    "response_mime_type": "application/json"
                }
            )

            response_text = response.text.strip()

            if response_text.startswith("```"):
                response_text = (
                    response_text.replace("```json", "")
                    .replace("```", "")
                    .strip()
                )

            extracted = json.loads(response_text)

            results.append(extracted)

            print(f"✓ Ticket {ticket_id}")

        except Exception as e:

            print(f"✗ Ticket {ticket_id}")
            print(e)

            results.append(
                {
                    "ticket_id": ticket_id,
                    "error": str(e),
                    "raw_response": response_text,
                }
            )

        time.sleep(2)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(results, f, indent=4)

    print("\nDone.")
    print("Saved:", OUTPUT_FILE)