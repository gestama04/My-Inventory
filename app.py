import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor
import google.generativeai as genai
import cloudinary
import cloudinary.uploader
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configurações
cloudinary.config( 
  cloud_name = os.getenv('CLOUDINARY_CLOUD_NAME'), 
  api_key = os.getenv('CLOUDINARY_API_KEY'), 
  api_secret = os.getenv('CLOUDINARY_API_SECRET') 
)
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

def get_db_connection():
    try:
        return psycopg2.connect(os.getenv('DATABASE_URL'))
    except Exception as e:
        print(f"Erro na BD: {e}")
        return None

# --- ROTAS ---

@app.route('/analyze-image', methods=['POST'])
def analyze_image():
    if 'image' not in request.files:
        return jsonify({"error": "No image"}), 400
    
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        prompt = "Analise esta imagem. Responda APENAS: Nome do produto: [nome] | Categoria: [categoria] | Quantidade: [num]"
        img = Image.open(request.files['image'])
        response = model.generate_content([prompt, img])
        return jsonify(response.text)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/inventory', methods=['GET'])
def get_inventory():
    user_id = request.args.get('user_id', 1) # Default 1 para teste
    conn = get_db_connection()
    if not conn: return jsonify([]), 500
    
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM inventory ORDER BY created_at DESC")
    items = cur.fetchall()
    
    # Calcular estatísticas simples para não quebrar o frontend
    stats = {
        "totalItems": sum(i['quantity'] for i in items if i['quantity']),
        "totalCategories": len(set(i['category'] for i in items)),
        "lowStockItems": sum(1 for i in items if i['quantity'] is not None and i['quantity'] < 5),
        "outOfStockItems": sum(1 for i in items if i['quantity'] == 0),
        "items": items
    }
    
    cur.close()
    conn.close()
    return jsonify(stats)

@app.route('/inventory', methods=['POST'])
def add_item():
    data = request.form
    file = request.files.get('photo')
    photo_url = None
    
    if file:
        try:
            upload_result = cloudinary.uploader.upload(file)
            photo_url = upload_result['secure_url']
        except Exception as e:
            print(f"Erro Cloudinary: {e}")

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO inventory (user_id, name, category, quantity, photo_url)
            VALUES (1, %s, %s, %s, %s)
            RETURNING id;
        """, (data['name'], data['category'], data['quantity'], photo_url))
        conn.commit()
        return jsonify({"success": True}), 201
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        cur.close()
        conn.close()

@app.route('/inventory/<int:id>', methods=['DELETE'])
def delete_item(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM inventory WHERE id = %s", (id,))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"success": True})

@app.route('/inventory/<int:id>', methods=['PUT'])
def update_item(id):
    data = request.json
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE inventory SET name=%s, category=%s, quantity=%s 
        WHERE id=%s
    """, (data['name'], data['category'], data['quantity'], id))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"success": True})

if __name__ == '__main__':
    # OUVIR EM TODOS OS IPs (Para o telemóvel conseguir conectar)
    app.run(host='0.0.0.0', port=5000, debug=True)