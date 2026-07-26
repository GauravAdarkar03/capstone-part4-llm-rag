"""
extractor.py

Reads support tickets from CSV, sends them to Gemini,
and stores the extracted JSON output.
"""

import os
import json
import pandas as pd
import google.generativeai as genai

from dotenv import load_dotenv
from prompt import build_prompt


# -------------------------------------------------
# Load Environment Variables
# -------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file.")

genai.configure(api_key=API_KEY)

# -------------------------------------------------
# Load Gemini Model
# -------------------------------------------------

model = genai.GenerativeModel("gemini-3.5-flash")

# -------------------------------------------------
# Paths
# -------------------------------------------------

INPUT_FILE = "extraction/data/support_tickets.csv"

OUTPUT_FILE = "extraction/outputs/extracted_results.json"

# -------------------------------------------------
# Read CSV
# -------------------------------------------------

df = pd.read_csv(INPUT_FILE)

results = []

print("=" * 60)
print("Extracting information using Gemini...")
print("=" * 60)

# -------------------------------------------------
# Process Each Ticket
# -------------------------------------------------

for _, row in df.iterrows():

    ticket_id = int(row["ticket_id"])
    ticket_text = row["ticket_text"]

    prompt = build_prompt(ticket_id, ticket_text)

    try:

        response = model.generate_content(prompt)

        response_text = response.text.strip()

        # Remove Markdown code fences if present
        response_text = response_text.replace("```json", "")
        response_text = response_text.replace("```", "")
        response_text = response_text.strip()

        extracted_json = json.loads(response_text)

        results.append(extracted_json)

        print(f"✓ Ticket {ticket_id} processed.")

    except Exception as e:

        print(f"✗ Ticket {ticket_id} failed.")
        print(e)

# -------------------------------------------------
# Save Results
# -------------------------------------------------

os.makedirs("extraction/outputs", exist_ok=True)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("\nExtraction Complete!")
print(f"Results saved to: {OUTPUT_FILE}")