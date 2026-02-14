from flask import Flask, request, render_template, session, redirect, url_for
import google.generativeai as genai
import os
import base64
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
from datetime import datetime

# === Flask Setup ===
app = Flask(__name__)
# In production, use an environment variable for the secret key
app.secret_key = os.getenv("FLASK_SECRET_KEY", "super_secret_key_change_me")

# Load environment variables
load_dotenv()

# === Gemini Setup ===
gemini_api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=gemini_api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

# Allowed extensions check
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    image_data_uri = None  # We use this to show the image in HTML
    mode = 'nutrition'

    if request.method == 'POST':
        file = request.files.get('image')
        mode = request.form.get('mode', 'nutrition')

        if file and allowed_file(file.filename):
            # 1. Read the file into memory instead of saving to disk
            file_bytes = file.read()
            
            # 2. Convert to Base64 so we can display it in the browser
            encoded_image = base64.b64encode(file_bytes).decode('utf-8')
            image_data_uri = f"data:{file.content_type};base64,{encoded_image}"

            # 3. Prepare Gemini Prompt
            prompt = (
                "Analyze the nutritional label in the image. Provide a summary of calorie count, macronutrients "
                "like fats, proteins, carbs, and note if there are any concerning ingredients for common dietary needs."
            ) if mode == 'nutrition' else (
                "Analyze the ingredients list in the image. Identify any allergens, additives, or processed ingredients. "
                "Highlight anything relevant for vegan, keto, or gluten-free diets."
            )

            try:
                # 4. Send the binary data directly to Gemini
                response = model.generate_content([
                    {"mime_type": file.content_type, "data": file_bytes},
                    prompt
                ])
                result = response.text
            except Exception as e:
                result = f"Oops! Something went wrong: {str(e)}"

            # 5. Store in session (Note: we don't store the huge base64 string here)
            session.setdefault('history', []).append({
                "filename": secure_filename(file.filename),
                "mode": mode,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "result": result[:300] + "..." if result and len(result) > 300 else result
            })

    return render_template('index.html', 
                           result=result, 
                           image_path=image_data_uri, # Pass the Base64 string here
                           mode=mode, 
                           history=session.get('history', []))

# ... rest of your error handlers (404, 500) stay the same ...

# Vercel needs the 'app' object, but we keep this for local testing
if __name__ == '__main__':
    app.run(debug=True)