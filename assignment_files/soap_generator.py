import json
import subprocess

with open("transcript.txt", "r", encoding="utf-8") as f:
    transcript = f.read()

prompt = f"""
Convert the following medical transcript into a structured SOAP note.

Rules:
- Separate clearly into S, O, A, and P.
- Do not mix subjective information into Objective section.
- Output strictly in JSON format.

Transcript:
{transcript}
"""

result = subprocess.run(
    ["ollama", "generate", "llama3"],
    input=prompt,
    text=True,
    capture_output=True
)

output = result.stdout

print(output)

with open("soap_note.json", "w", encoding="utf-8") as f:
    f.write(output)

print("SOAP note generated successfully!")