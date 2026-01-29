from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

api_key = os.environ.get("GOOGLE_API_KEY")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash-lite")
else:
    model = None
    print("Attention: GOOGLE_API_KEY n'est pas défini.")


@app.route("/")
def index():
    """Page d'accueil avec l'interface de chat."""
    return send_file("chat.html")


@app.route("/health", methods=["GET"])
def health():
    """Endpoint de vérification de santé."""
    return jsonify({"status": "ok"}), 200


@app.route("/generate", methods=["POST"])
def generate():
    """
    Endpoint pour générer du texte avec Gemini.

    Body JSON attendu: {"prompt": "votre question"}.
    """
    if not model:
        return jsonify({"error": "Configuration de l'API manquante"}), 500

    try:
        data = request.get_json()

        if not data or "prompt" not in data:
            return jsonify({"error": "Le champ 'prompt' est requis"}), 400

        prompt = data["prompt"]
        response = model.generate_content(prompt)
        return jsonify({"prompt": prompt, "response": response.text}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
