from flask import Flask, request, jsonify, render_template
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import hashlib
import secrets
import base64

app = Flask(__name__)

# ============================================
# DES ENCRYPTION/DECRYPTION ENDPOINTS
# ============================================

@app.route('/api/des/encrypt', methods=['POST'])
def des_encrypt():
    """
    Encrypt plaintext using DES algorithm
    Expected JSON: {"key": "8-char-key", "plaintext": "text to encrypt"}
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No JSON data provided'
            }), 400
        
        key = data.get('key', '')
        plaintext = data.get('plaintext', '')
        
        # Validate inputs
        if not key:
            return jsonify({
                'success': False,
                'error': 'Key is required'
            }), 400
            
        if not plaintext:
            return jsonify({
                'success': False,
                'error': 'Plaintext is required'
            }), 400
        
        # Validate key length (DES requires 8 bytes)
        if len(key) != 8:
            return jsonify({
                'success': False,
                'error': 'Key must be exactly 8 characters long'
            }), 400
        
        # Create DES cipher object
        cipher = DES.new(key.encode('utf-8'), DES.MODE_ECB)
        
        # Pad plaintext to multiple of 8 bytes
        padded_plaintext = pad(plaintext.encode('utf-8'), DES.block_size)
        
        # Encrypt
        ciphertext = cipher.encrypt(padded_plaintext)
        
        # Encode to base64 for JSON transmission
        ciphertext_b64 = base64.b64encode(ciphertext).decode('utf-8')
        
        return jsonify({
            'success': True,
            'ciphertext': ciphertext_b64,
            'key_used': key,
            'original_length': len(plaintext)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/des/decrypt', methods=['POST'])
def des_decrypt():
    """
    Decrypt ciphertext using DES algorithm
    Expected JSON: {"key": "8-char-key", "ciphertext": "base64-encoded-ciphertext"}
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No JSON data provided'
            }), 400
        
        key = data.get('key', '')
        ciphertext_b64 = data.get('ciphertext', '')
        
        # Validate inputs
        if not key:
            return jsonify({
                'success': False,
                'error': 'Key is required'
            }), 400
            
        if not ciphertext_b64:
            return jsonify({
                'success': False,
                'error': 'Ciphertext is required'
            }), 400
        
        # Validate key length
        if len(key) != 8:
            return jsonify({
                'success': False,
                'error': 'Key must be exactly 8 characters long'
            }), 400
        
        # Decode from base64
        ciphertext = base64.b64decode(ciphertext_b64)
        
        # Create DES cipher object
        cipher = DES.new(key.encode('utf-8'), DES.MODE_ECB)
        
        # Decrypt
        padded_plaintext = cipher.decrypt(ciphertext)
        
        # Remove padding
        plaintext = unpad(padded_plaintext, DES.block_size).decode('utf-8')
        
        return jsonify({
            'success': True,
            'plaintext': plaintext,
            'key_used': key
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ============================================
# DIFFIE-HELLMAN KEY EXCHANGE ENDPOINT
# ============================================

@app.route('/api/dh/simulate', methods=['POST'])
def dh_simulate():
    """
    Simulate Diffie-Hellman key exchange between Alice and Bob
    Expected JSON: {"prime": p, "base": g} (optional, uses defaults if not provided)
    """
    try:
        data = request.get_json()
        
        if not data:
            data = {}
        
        # Use provided values or defaults
        # Default prime (a safe prime)
        try:
            p = int(data.get('prime', 23))
            g = int(data.get('base', 5))
        except (ValueError, TypeError):
            return jsonify({
                'success': False,
                'error': 'Prime and base must be valid integers'
            }), 400
        
        # Validate inputs
        if p < 2 or g < 2:
            return jsonify({
                'success': False,
                'error': 'Prime and base must be >= 2'
            }), 400
        
        # Alice's private key (random)
        a = secrets.randbelow(p - 2) + 1
        
        # Bob's private key (random)
        b = secrets.randbelow(p - 2) + 1
        
        # Alice computes public key: A = g^a mod p
        A = pow(g, a, p)
        
        # Bob computes public key: B = g^b mod p
        B = pow(g, b, p)
        
        # Alice computes shared secret: s = B^a mod p
        alice_shared = pow(B, a, p)
        
        # Bob computes shared secret: s = A^b mod p
        bob_shared = pow(A, b, p)
        
        # Verify they match
        keys_match = (alice_shared == bob_shared)
        
        return jsonify({
            'success': True,
            'parameters': {
                'prime_p': p,
                'base_g': g
            },
            'alice': {
                'private_key': a,
                'public_key': A,
                'shared_secret': alice_shared
            },
            'bob': {
                'private_key': b,
                'public_key': B,
                'shared_secret': bob_shared
            },
            'shared_secret_match': keys_match,
            'explanation': 'Alice and Bob successfully exchanged keys and computed the same shared secret!'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ============================================
# SHA-256 HASHING ENDPOINT
# ============================================

@app.route('/api/sha256', methods=['POST'])
def sha256_hash():
    """
    Generate SHA-256 hash of input text
    Expected JSON: {"text": "text to hash"}
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No JSON data provided'
            }), 400
        
        text = data.get('text', '')
        
        if text == '':
            return jsonify({
                'success': False,
                'error': 'Text input is required'
            }), 400
        
        # Generate SHA-256 hash
        hash_object = hashlib.sha256(text.encode('utf-8'))
        hash_hex = hash_object.hexdigest()
        hash_b64 = base64.b64encode(hash_object.digest()).decode('utf-8')
        
        return jsonify({
            'success': True,
            'original_text': text,
            'hash_hex': hash_hex,
            'hash_base64': hash_b64,
            'hash_length': len(hash_hex),
            'algorithm': 'SHA-256'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ============================================
# MAIN ROUTE - SERVE HTML FRONTEND
# ============================================

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')


# ============================================
# ERROR HANDLERS
# ============================================

@app.errorhandler(404)
def not_found(e):
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(e):
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


# ============================================
# RUN APPLICATION
# ============================================

if __name__ == '__main__':
    print("=" * 60)
    print("🔐 CRYPTOGRAPHY DEMO WEB APPLICATION")
    print("=" * 60)
    print("Starting Flask server on http://127.0.0.1:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)