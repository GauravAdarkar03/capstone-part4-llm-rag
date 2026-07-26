from extraction.prompt import build_prompt

prompt = build_prompt(
    ticket_id=1,
    ticket_text="Docker container exits immediately after deployment with exit code 137."
)

print(prompt)