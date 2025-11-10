"""
DES (Data Encryption Standard) - Standalone Demo
Demonstrates symmetric encryption and decryption using DES algorithm
"""

from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import base64

def print_header(title):
    """Print formatted section header"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def des_encrypt(key, plaintext):
    """
    Encrypt plaintext using DES algorithm
    
    Args:
        key (str): 8-character encryption key
        plaintext (str): Text to encrypt
        
    Returns:
        bytes: Encrypted ciphertext
    """
    # Create DES cipher object in ECB mode
    cipher = DES.new(key.encode('utf-8'), DES.MODE_ECB)
    
    # Pad plaintext to multiple of 8 bytes (DES block size)
    padded_plaintext = pad(plaintext.encode('utf-8'), DES.block_size)
    
    # Encrypt the padded plaintext
    ciphertext = cipher.encrypt(padded_plaintext)
    
    return ciphertext

def des_decrypt(key, ciphertext):
    """
    Decrypt ciphertext using DES algorithm
    
    Args:
        key (str): 8-character decryption key (same as encryption key)
        ciphertext (bytes): Encrypted data
        
    Returns:
        str: Decrypted plaintext
    """
    # Create DES cipher object in ECB mode
    cipher = DES.new(key.encode('utf-8'), DES.MODE_ECB)
    
    # Decrypt the ciphertext
    padded_plaintext = cipher.decrypt(ciphertext)
    
    # Remove padding
    plaintext = unpad(padded_plaintext, DES.block_size).decode('utf-8')
    
    return plaintext

def main():
    print_header("🔐 DES ENCRYPTION DEMONSTRATION")
    
    # Example 1: Basic encryption/decryption
    print("\n📌 Example 1: Basic Encryption/Decryption")
    print("-" * 60)
    
    key1 = "secret12"  # Must be 8 characters
    plaintext1 = "Hello, World!"
    
    print(f"Key:       {key1}")
    print(f"Plaintext: {plaintext1}")
    
    # Encrypt
    ciphertext1 = des_encrypt(key1, plaintext1)
    ciphertext1_b64 = base64.b64encode(ciphertext1).decode('utf-8')
    
    print(f"Ciphertext (Base64): {ciphertext1_b64}")
    print(f"Ciphertext (Hex):    {ciphertext1.hex()}")
    
    # Decrypt
    decrypted1 = des_decrypt(key1, ciphertext1)
    print(f"Decrypted: {decrypted1}")
    print(f"✅ Match: {plaintext1 == decrypted1}")
    
    # Example 2: Longer message
    print("\n📌 Example 2: Longer Message Encryption")
    print("-" * 60)
    
    key2 = "mykey123"
    plaintext2 = "This is a longer message that demonstrates DES encryption with automatic padding!"
    
    print(f"Key:       {key2}")
    print(f"Plaintext: {plaintext2}")
    print(f"Length:    {len(plaintext2)} characters")
    
    # Encrypt
    ciphertext2 = des_encrypt(key2, plaintext2)
    ciphertext2_b64 = base64.b64encode(ciphertext2).decode('utf-8')
    
    print(f"Ciphertext (Base64): {ciphertext2_b64}")
    print(f"Ciphertext Length:   {len(ciphertext2)} bytes")
    
    # Decrypt
    decrypted2 = des_decrypt(key2, ciphertext2)
    print(f"Decrypted: {decrypted2}")
    print(f"✅ Match: {plaintext2 == decrypted2}")
    
    # Example 3: Different keys produce different ciphertexts
    print("\n📌 Example 3: Different Keys, Different Ciphertexts")
    print("-" * 60)
    
    plaintext3 = "Same message"
    key3a = "keykey11"
    key3b = "keykey22"
    
    print(f"Plaintext: {plaintext3}")
    print(f"Key A:     {key3a}")
    print(f"Key B:     {key3b}")
    
    ciphertext3a = des_encrypt(key3a, plaintext3)
    ciphertext3b = des_encrypt(key3b, plaintext3)
    
    print(f"Ciphertext A: {base64.b64encode(ciphertext3a).decode('utf-8')}")
    print(f"Ciphertext B: {base64.b64encode(ciphertext3b).decode('utf-8')}")
    print(f"🔍 Ciphertexts are different: {ciphertext3a != ciphertext3b}")
    
    # Security Notes
    print_header("⚠️  IMPORTANT SECURITY NOTES")
    print("""
1. DES is DEPRECATED and should NOT be used in production systems
2. DES has a key size of only 56 bits (weak by modern standards)
3. Use AES (Advanced Encryption Standard) instead for real applications
4. This demo uses ECB mode for simplicity, but CBC/GCM modes are more secure
5. Always use strong, random keys and proper key management
    """)
    
    print_header("✅ DEMONSTRATION COMPLETE")

if __name__ == "__main__":
    main()