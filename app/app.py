from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Charger les variables d'environnement depuis le fichier .env (pour test local)
load_dotenv()

app = Flask(__name__)
CORS(app)  # Permet les requêtes depuis le navigateur

# Configuration de l'API key depuis les variables d'environnement
api_key = os.environ.get('GOOGLE_API_KEY')

if not api_key:
    raise ValueError("GOOGLE_API_KEY n'est pas définie dans les variables d'environnement")

genai.configure(api_key=api_key)

# Initialisation du modèle
# Vous pouvez changer le modèle ici si nécessaire
model = genai.GenerativeModel('gemini-2.5-flash-lite')

@app.route('/')
def index():
    """Page d'accueil avec l'interface de chat"""
    return send_file('chat.html')

@app.route('/health', methods=['GET'])
def health():
    """Endpoint de vérification de santé"""
    return jsonify({"status": "ok"}), 200

@app.route('/generate', methods=['POST'])
def generate():
    """
    Endpoint pour générer du texte avec Gemini
    Body JSON attendu: {"prompt": "votre question"}
    """
    try:
        data = request.get_json()

        if not data or 'prompt' not in data:
            return jsonify({"error": "Le champ 'prompt' est requis"}), 400

        prompt = data['prompt']

        # Génération de la réponse
        response = model.generate_content(prompt)

        return jsonify({
            "prompt": prompt,
            "response": response.text
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
