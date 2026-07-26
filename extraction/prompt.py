"""
prompt.py

Contains the prompt template used to instruct the LLM
to extract structured information from DevOps support tickets.
"""


SYSTEM_PROMPT = """
You are an expert DevOps Support Analyst.

Your task is to extract structured information from a DevOps support ticket.

Return ONLY valid JSON.

Do not include:
- Markdown
- Triple backticks
- Explanations
- Notes
- Extra text

The JSON must contain exactly these fields:

{
    "ticket_id": integer,
    "category": string,
    "priority": string,
    "sentiment": string,
    "summary": string
}

Rules:

1. category must be one of:
- Docker
- Kubernetes
- Terraform
- Jenkins
- AWS
- Networking
- Monitoring
- Security
- GitHub
- Other

2. priority must be one of:
- Low
- Medium
- High

3. sentiment must be one of:
- Positive
- Neutral
- Negative

4. summary should be between 10 and 250 characters.

5. Do not invent information.

6. Use the ticket text only.

Return ONLY JSON.
"""


def build_prompt(ticket_id: int, ticket_text: str) -> str:
    """
    Build the final prompt sent to Gemini.
    """

    return f"""
{SYSTEM_PROMPT}

Ticket ID:
{ticket_id}

Ticket Text:
{ticket_text}
"""