import requests
from googletrans import Translator

translator = Translator()


def ask_ai(hebrew_text):
    """מתרגמת לאנגלית, שואלת את ה-AI ומחזירה עברית"""
    url = "http://localhost:11434/api/generate"

    # תרגום לאנגלית
    en_text = translator.translate(hebrew_text, src='he', dest='en').text

    # פנייה ל-Ollama
    data = {"model": "llama3", "prompt": en_text, "stream": False}
    response = requests.post(url, json=data, timeout=10)

    en_answer = response.json().get('response', '')
    # תרגום חזרה לעברית
    he_answer = translator.translate(en_answer, src='en', dest='he').text
    return he_answer


daASDA

