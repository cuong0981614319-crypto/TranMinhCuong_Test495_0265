from flask import Flask, request, jsonify 
# Sửa dòng này để trỏ đúng vào file transposition_cipher.py bên trong thư mục transposition
from transposition.transposition_cipher import transpositioncipher

app = Flask(__name__)
transposition_cipher = transpositioncipher()

@app.route('/api/transposition/encrypt', methods=['POST'])
def transposition_encrypt():
    data = request.get_json()
    plain_text = data.get('plain_text')
    # Thêm kiểm tra lỗi nếu thiếu data
    if not plain_text or 'key' not in data:
        return jsonify({'error': 'Missing plain_text or key'}), 400
        
    key = int(data.get('key'))
    encrypted_text = transposition_cipher.encrypt(plain_text, key)
    return jsonify({'encrypted_text': encrypted_text})

@app.route('/api/transposition/decrypt', methods=['POST'])
def transposition_decrypt():
    data = request.get_json()
    cipher_text = data.get('cipher_text')
    if not cipher_text or 'key' not in data:
        return jsonify({'error': 'Missing cipher_text or key'}), 400
        
    key = int(data.get('key'))
    decrypted_text = transposition_cipher.decrypt(cipher_text, key)
    return jsonify({'decrypted_text': decrypted_text})

if __name__ == "__main__":
    # Chạy debug=True rất tốt để bạn thấy lỗi trực tiếp khi code
    app.run(host="0.0.0.0", port=5000, debug=True)