import os
import unicodedata
from flask import Flask, render_template_string, request, make_response
from google import genai

app = Flask(__name__)

# 🌟 RÍ I DÁJÚ PÉ O FI API KEY RẸ GIDI SÍHÌN-ÍN TÁ O BÁ TI PASTE RẸ SÍ GITHUB
MY_GEMINI_API_KEY = "AIzaSyDSbclR9_wpcj5hZ7K_p3YJL6FNBr7-0W8"

def yo_ami_kuro(text):
    if not text:
        return ""
    normalized = unicodedata.normalize('NFD', text)
    result = "".join([c for c in normalized if unicodedata.category(c) != 'Mn'])
    return result.encode('ascii', 'ignore').decode('ascii')

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Al-Majeed AI Portal</title>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #f4f4f9; color: #333; }
        .container { max-width: 550px; background: white; padding: 25px; border-radius: 12px; box-shadow: 0px 4px 15px rgba(0,0,0,0.1); margin: auto; }
        h2 { text-align: center; color: #075E54; margin-bottom: 20px; }
        label { font-weight: bold; font-size: 14px; color: #555; }
        input, textarea { width: 100%; padding: 12px; margin: 8px 0 20px 0; border: 1px solid #ccc; border-radius: 6px; box-sizing: border-box; font-size: 15px; }
        input:focus, textarea:focus { border-color: #25D366; outline: none; box-shadow: 0 0 5px rgba(37, 211, 102, 0.3); }
        button { background-color: #25D366; color: white; padding: 14px; border: none; width: 100%; border-radius: 6px; font-size: 16px; cursor: pointer; font-weight: bold; transition: background 0.3s; }
        button:hover { background-color: #128C7E; }
        .result { background: #e7f3fe; padding: 20px; margin-top: 25px; border-radius: 8px; white-space: pre-wrap; word-wrap: break-word; border-left: 6px solid #2196F3; font-size: 15px; line-height: 1.6; }
        .footer { text-align: center; margin-top: 30px; font-size: 12px; color: #777; }
    </style>
</head>
<body>
    <div class="container">
        <h2>🚀 Al-Majeed AI Content Portal</h2>
        <form method="POST">
            <label>Oruko Oja Re (Product Name):</label>
            <input type="text" name="oja" placeholder="E.g., Aluminium Sliding Window" required>
            
            <label>Alaye Nipa Re (Description):</label>
            <textarea name="alaye" placeholder="So nǹkan kekere nipa ise tabi oja naa..." rows="3" required></textarea>
            
            <label>Iye Owo (Price in ₦):</label>
            <input type="text" name="owo" placeholder="E.g., 50,000" required>
            
            <label>Nomba Fono (WhatsApp/Call):</label>
            <input type="text" name="fono" placeholder="E.g., 08068146756" required>
            
            <button type="submit">GENERATE MARKETING COPY 🔥</button>
        </form>
        
        {% if abajade %}
        <div class="result">
            <h3 style="margin-top:0; color:#2196F3;">🎯 Abajade Latoro AI:</h3>
            <p>{{ abajade }}</p>
        </div>
        {% endif %}
    </div>
    <div class="footer">Powered by Al-Majeed Aluminium & CO &copy; 2026</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    abajade = None
    if request.method == "POST":
        oja_raw = request.form.get("oja")
        alaye_raw = request.form.get("alaye")
        owo = request.form.get("owo")
        fono = request.form.get("fono")
        
        # Yo ami-ori kuro fun igba die fun Python API
        oja_clean = yo_ami_kuro(oja_raw)
        alaye_clean = yo_ami_kuro(alaye_raw)
        
        client = genai.Client(api_key=MY_GEMINI_API_KEY)
        
        system_instruction = (
            "You are an expert Nigerian social media copywriter and salesman. Your style is engaging, "
            "persuasive, energetic, and relatable. You mix standard Yoruba, contemporary urban Yoruba slangs, "
            "and clear English beautifully. Use highly relevant emojis to capture attention."
        )
        
        prompt = f"""
        Write a very catchy marketing copy for this product:
        - Product Name: {oja_clean}
        - Description: {alaye_clean}
        - Price: N{owo}
        - Contact (WhatsApp/Call): {fono}
        
        Generate the final output in three distinct sections:
        1. [WHATSAPP STATUS SHORT]: Short, high-energy status captions with a hook.
        2. [FACEBOOK/INSTAGRAM POST]: A mid-length engaging story-telling or problem-solving caption.
        3. [CALL TO ACTION]: Clean contact section with the price and phone number.
        
        CRITICAL: Write the final captions in a beautiful mix of urban Yoruba (WITH PROPER ACCENTS AND TONE MARKS like E, O, S, a, o with dots and accents) and clear English with emojis, just as requested in your system instruction.
        """
        
        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash', 
                contents=prompt,
                config={
                    "system_instruction": system_instruction,
                    "temperature": 0.85
                }
            )
            abajade = response.text
        except Exception as e:
            abajade = f"Error with AI: {e}"
            
    rendered = render_template_string(HTML_PAGE, abajade=abajade)
    response = make_response(rendered)
    response.headers['Content-Type'] = 'text/html; charset=utf-8'
    return response

# 🌟 APÁ TUNTUN FÚN INTERNET SERVER (RENDER HOSTING)
if __name__ == "__main__":
    # Render ma n pese PORT lati environment re funra re, ti ko ba si, o ma lo 5000
    port = int(os.environ.get("PORT", 5000))
    # host="0.0.0.0" ma si ilekun sile fun gbogbo aye lati wo website yi lati ita
    app.run(host="0.0.0.0", port=port)
