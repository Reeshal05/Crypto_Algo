🔐 Cryptography Demonstration Web Application
A comprehensive Flask-based web application demonstrating three fundamental cryptographic algorithms: DES (Data Encryption Standard), Diffie-Hellman Key Exchange, and SHA-256 Hash Function.

📋 Project Overview
This project provides both a web interface and standalone Python scripts to explore cryptographic concepts:

DES Encryption/Decryption: Symmetric encryption algorithm for confidentiality
Diffie-Hellman Key Exchange: Secure key sharing protocol over insecure channels
SHA-256 Hashing: Cryptographic hash function for data integrity
🗂️ Project Structure
crypto-demo/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── REPORT.md             # Detailed technical report
│
├── templates/
│   └── index.html        # Frontend user interface
│
├── des_demo.py           # Standalone DES demonstration
├── dh_demo.py            # Standalone Diffie-Hellman demonstration
└── sha256_demo.py        # Standalone SHA-256 demonstration
🚀 Installation & Setup
Prerequisites
Python 3.8 or higher
pip (Python package installer)
Step 1: Clone or Download the Project
bash
# If using git
git clone <repository-url>
cd crypto-demo

# Or simply extract the zip file and navigate to the directory
Step 2: Create Virtual Environment (Recommended)
bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
Step 3: Install Dependencies
bash
pip install -r requirements.txt
This will install:

Flask (web framework)
pycryptodome (cryptography library)
🎮 Running the Application
Web Application
Start the Flask server:

bash
python app.py
Then open your browser and navigate to:

http://127.0.0.1:5000
You should see the cryptography demonstration interface with three sections:

DES Encryption - Encrypt and decrypt messages
Diffie-Hellman - Simulate secure key exchange
SHA-256 Hash - Generate cryptographic hashes
Standalone Demo Scripts
Each algorithm has a standalone demonstration script:

DES Demo
bash
python des_demo.py
Shows multiple examples of DES encryption/decryption with detailed output.

Diffie-Hellman Demo
bash
python dh_demo.py
Demonstrates key exchange protocol with step-by-step calculations.

SHA-256 Demo
bash
python sha256_demo.py
Illustrates hash generation, avalanche effect, and practical applications.

🔌 API Endpoints
The Flask application provides the following REST API endpoints:

DES Encryption
Endpoint: /api/des/encrypt
Method: POST
Body:
json
  {
    "key": "mykey123",
    "plaintext": "Hello, World!"
  }
Response:
json
  {
    "success": true,
    "ciphertext": "base64-encoded-ciphertext",
    "key_used": "mykey123",
    "original_length": 13
  }
DES Decryption
Endpoint: /api/des/decrypt
Method: POST
Body:
json
  {
    "key": "mykey123",
    "ciphertext": "base64-encoded-ciphertext"
  }
Response:
json
  {
    "success": true,
    "plaintext": "Hello, World!",
    "key_used": "mykey123"
  }
Diffie-Hellman Simulation
Endpoint: /api/dh/simulate
Method: POST
Body:
json
  {
    "prime": 23,
    "base": 5
  }
Response:
json
  {
    "success": true,
    "parameters": {"prime_p": 23, "base_g": 5},
    "alice": {
      "private_key": 6,
      "public_key": 8,
      "shared_secret": 2
    },
    "bob": {
      "private_key": 15,
      "public_key": 19,
      "shared_secret": 2
    },
    "shared_secret_match": true
  }
SHA-256 Hash
Endpoint: /api/sha256
Method: POST
Body:
json
  {
    "text": "Hello, World!"
  }
Response:
json
  {
    "success": true,
    "original_text": "Hello, World!",
    "hash_hex": "dffd6021bb2bd5b0af676290809ec3a53191dd81c7f70a4b28688a362182986f",
    "hash_base64": "3/1gIbsr1bCvZ2KQgJ7DpTGR3YHH9wpLKGiKNiGCmG8=",
    "hash_length": 64,
    "algorithm": "SHA-256"
  }
🧪 Testing the API with cURL
DES Encryption
bash
curl -X POST http://127.0.0.1:5000/api/des/encrypt \
  -H "Content-Type: application/json" \
  -d '{"key":"mykey123","plaintext":"Hello, World!"}'
Diffie-Hellman
bash
curl -X POST http://127.0.0.1:5000/api/dh/simulate \
  -H "Content-Type: application/json" \
  -d '{"prime":23,"base":5}'
SHA-256
bash
curl -X POST http://127.0.0.1:5000/api/sha256 \
  -H "Content-Type: application/json" \
  -d '{"text":"Hello, World!"}'
📚 Usage Examples
Web Interface Usage
DES Encryption:
Enter an 8-character key (e.g., "mykey123")
Enter your plaintext message
Click "Encrypt" to see the ciphertext
Click "Decrypt" to recover the original message
Diffie-Hellman:
Enter a prime number (e.g., 23)
Enter a base value (e.g., 5)
Click "Simulate Key Exchange"
View how Alice and Bob establish a shared secret
SHA-256:
Enter any text
Click "Generate Hash"
See the 256-bit hash in hexadecimal and base64 formats
⚠️ Security Notes
IMPORTANT: This is an educational demonstration project. Please note:

DES is deprecated and should NOT be used in production. Use AES instead.
ECB mode (used here for simplicity) is not secure for real applications. Use CBC, GCM, or CTR modes.
Small primes in Diffie-Hellman examples are for demonstration only. Use 2048+ bit primes in production.
SHA-256 alone is not suitable for password hashing. Use bcrypt, scrypt, or Argon2.
This application uses HTTP, not HTTPS. Never transmit sensitive data over HTTP.
🐛 Troubleshooting
Port Already in Use
If port 5000 is already in use, modify app.py:

python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001 or any available port
Import Errors
Make sure you've activated your virtual environment and installed all dependencies:

bash
pip install -r requirements.txt
Browser Can't Connect
Ensure the Flask server is running and check the console output for the correct URL.

📖 Additional Resources
See REPORT.md for detailed technical explanations
Run standalone demos for interactive learning
Read code comments for implementation details
📄 License
This project is created for educational purposes. Feel free to use and modify for learning.

👨‍💻 Development
To contribute or extend this project:

Fork the repository
Create a feature branch
Make your changes
Test thoroughly
Submit a pull request
🙏 Acknowledgments
Flask framework by Armin Ronacher
PyCryptodome library by Helder Eijs
Cryptographic algorithms by their respective inventors and standardization bodies
Happy Learning! 🎓🔐

