import os
import json
from flask import Flask, render_template, request, jsonify
from anthropic import Anthropic

app = Flask(__name__)
client = Anthropic()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate_flashcards():
    data = request.get_json()
    text = data.get("text", "").strip()
    num_cards = int(data.get("num_cards", 10))

    if not text:
        return jsonify({"error": "Please paste some text to generate flashcards from."}), 400

    if len(text) < 50:
        return jsonify({"error": "Text is too short. Paste at least a paragraph of study material."}), 400

    prompt = f"""You are a study assistant. Read the following text and create {num_cards} flashcards that capture the most important concepts, definitions, and facts.

TEXT:
{text}

Return ONLY a valid JSON object with this exact structure — no preamble, no markdown, no explanation:
{{
  "topic": "Brief topic name (3-5 words)",
  "cards": [
    {{
      "front": "A clear, concise question or term",
      "back": "A clear, accurate answer or definition",
      "hint": "A one-sentence memory hint or mnemonic (optional but helpful)"
    }}
  ]
}}

Rules:
- Questions on the front should be specific and testable
- Answers on the back should be concise (1-3 sentences max)
- Cover a range of concepts from the text, not just the first section
- Avoid yes/no questions — prefer "what", "why", "how", "explain" style
- Do not include any text outside the JSON object"""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = message.content[0].text.strip()

    # Strip markdown code fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    result = json.loads(raw)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
