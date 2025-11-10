"""
SHA-256 (Secure Hash Algorithm 256-bit) - Standalone Demo
Demonstrates cryptographic hashing for data integrity and verification
"""

import hashlib
import base64

def print_header(title):
    """Print formatted section header"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def sha256_hash(text, show_details=True):
    """
    Generate SHA-256 hash of input text
    
    Args:
        text (str): Text to hash
        show_details (bool): Whether to show detailed output
        
    Returns:
        dict: Hash values in different formats
    """
    # Create hash object
    hash_object = hashlib.sha256(text.encode('utf-8'))
    
    # Get hash in different formats
    hash_hex = hash_object.hexdigest()
    hash_bytes = hash_object.digest()
    hash_b64 = base64.b64encode(hash_bytes).decode('utf-8')
    
    if show_details:
        print(f"Input:           {text}")
        print(f"Input Length:    {len(text)} characters")
        print(f"Hash (Hex):      {hash_hex}")
        print(f"Hash (Base64):   {hash_b64}")
        print(f"Hash Length:     {len(hash_hex)} hex characters (256 bits)")
    
    return {
        'input': text,
        'hex': hash_hex,
        'base64': hash_b64,
        'bytes': hash_bytes
    }

def main():
    print_header("🔍 SHA-256 HASH FUNCTION DEMONSTRATION")
    
    # Example 1: Basic hashing
    print("\n📌 Example 1: Basic Hashing")
    print("-" * 60)
    
    result1 = sha256_hash("Hello, World!", show_details=True)
    
    # Example 2: Small change, completely different hash
    print("\n" + "=" * 60)
    print("\n📌 Example 2: Avalanche Effect (Small Change = Big Difference)")
    print("-" * 60)
    print("Even a tiny change produces a completely different hash!\n")
    
    text2a = "Hello, World!"
    text2b = "Hello, World."  # Changed ! to .
    
    print("Text 1:")
    result2a = sha256_hash(text2a, show_details=True)
    
    print("\nText 2 (changed '!' to '.'):")
    result2b = sha256_hash(text2b, show_details=True)
    
    print(f"\n🔍 Hashes are completely different: {result2a['hex'] != result2b['hex']}")
    
    # Example 3: Empty string
    print("\n" + "=" * 60)
    print("\n📌 Example 3: Hashing Empty String")
    print("-" * 60)
    
    result3 = sha256_hash("", show_details=True)
    
    # Example 4: Long text
    print("\n" + "=" * 60)
    print("\n📌 Example 4: Hashing Long Text")
    print("-" * 60)
    
    long_text = "This is a much longer text that demonstrates SHA-256's ability to hash variable-length inputs into a fixed 256-bit output. No matter how long the input is, the output is always 256 bits!"
    result4 = sha256_hash(long_text, show_details=True)
    
    # Example 5: Same input = Same hash (Deterministic)
    print("\n" + "=" * 60)
    print("\n📌 Example 5: Deterministic Property")
    print("-" * 60)
    print("Same input always produces the same hash\n")
    
    text5 = "Cryptography"
    
    print("Hash 1:")
    result5a = sha256_hash(text5, show_details=False)
    print(f"   {result5a['hex']}")
    
    print("\nHash 2 (same input):")
    result5b = sha256_hash(text5, show_details=False)
    print(f"   {result5b['hex']}")
    
    print("\nHash 3 (same input):")
    result5c = sha256_hash(text5, show_details=False)
    print(f"   {result5c['hex']}")
    
    print(f"\n✅ All three hashes are identical: {result5a['hex'] == result5b['hex'] == result5c['hex']}")
    
    # Example 6: Password hashing (common use case)
    print("\n" + "=" * 60)
    print("\n📌 Example 6: Password Verification Simulation")
    print("-" * 60)
    
    stored_password = "SecureP@ssw0rd"
    stored_hash = sha256_hash(stored_password, show_details=False)['hex']
    
    print(f"Stored Password Hash: {stored_hash[:32]}...")
    
    # User attempts login
    print("\n🔐 Login Attempt 1 (Correct Password):")
    attempt1 = "SecureP@ssw0rd"
    attempt1_hash = sha256_hash(attempt1, show_details=False)['hex']
    match1 = (stored_hash == attempt1_hash)
    print(f"   Password: {attempt1}")
    print(f"   Hash matches: {match1}")
    print(f"   ✅ Access GRANTED" if match1 else "   ❌ Access DENIED")
    
    print("\n🔐 Login Attempt 2 (Wrong Password):")
    attempt2 = "SecureP@ssw0rd1"  # Added '1' at the end
    attempt2_hash = sha256_hash(attempt2, show_details=False)['hex']
    match2 = (stored_hash == attempt2_hash)
    print(f"   Password: {attempt2}")
    print(f"   Hash matches: {match2}")
    print(f"   ✅ Access GRANTED" if match2 else "   ❌ Access DENIED")
    
    # Example 7: File integrity verification
    print("\n" + "=" * 60)
    print("\n📌 Example 7: File Integrity Verification")
    print("-" * 60)
    
    file_content = "This is the original file content that we want to verify hasn't been tampered with."
    original_hash = sha256_hash(file_content, show_details=False)['hex']
    
    print(f"Original File Hash: {original_hash}")
    
    print("\n✅ Verification Check 1 (Unmodified):")
    check1_content = file_content
    check1_hash = sha256_hash(check1_content, show_details=False)['hex']
    print(f"   Hash: {check1_hash}")
    print(f"   Match: {original_hash == check1_hash}")
    print(f"   Result: File is AUTHENTIC" if original_hash == check1_hash else "   Result: File TAMPERED")
    
    print("\n❌ Verification Check 2 (Modified):")
    check2_content = file_content + " [MODIFIED]"
    check2_hash = sha256_hash(check2_content, show_details=False)['hex']
    print(f"   Hash: {check2_hash}")
    print(f"   Match: {original_hash == check2_hash}")
    print(f"   Result: File is AUTHENTIC" if original_hash == check2_hash else "   Result: File TAMPERED")
    
    # Properties and characteristics
    print_header("🔬 SHA-256 PROPERTIES")
    print("""
KEY PROPERTIES:
1. DETERMINISTIC: Same input always produces same output
2. FAST COMPUTATION: Quick to compute hash for any input
3. AVALANCHE EFFECT: Small input change = completely different hash
4. ONE-WAY: Cannot reverse hash to get original input (preimage resistance)
5. COLLISION RESISTANT: Nearly impossible to find two inputs with same hash
6. FIXED OUTPUT: Always produces 256-bit (64 hex character) output

SECURITY CHARACTERISTICS:
- Part of SHA-2 family (SHA-224, SHA-256, SHA-384, SHA-512)
- Designed by NSA, published by NIST in 2001
- Widely used and considered secure (as of 2024)
- No known practical attacks against full SHA-256
- Used in Bitcoin and many blockchain systems
    """)
    
    # Real-world applications
    print_header("🌍 REAL-WORLD APPLICATIONS")
    print("""
1. PASSWORD STORAGE: Store hashed passwords instead of plaintext
   (Use with salt and key derivation functions like PBKDF2, bcrypt, or Argon2)

2. FILE INTEGRITY: Verify files haven't been modified
   - Software downloads (checksum verification)
   - Digital forensics
   - Backup verification

3. DIGITAL SIGNATURES: Hash data before signing with private key
   - Document signing
   - Software code signing
   - Certificate authorities

4. BLOCKCHAIN: Bitcoin uses SHA-256 for proof-of-work
   - Mining
   - Transaction verification
   - Block linking

5. DATA DEDUPLICATION: Identify duplicate data
   - Cloud storage
   - Backup systems
   - Content-addressable storage

6. HMAC (Hash-based Message Authentication Code):
   - API authentication
   - Message integrity
   - JWT tokens

7. MERKLE TREES: Efficient data verification structures
   - Git version control
   - Distributed systems
   - Certificate transparency
    """)
    
    # Important notes
    print_header("⚠️  IMPORTANT NOTES")
    print("""
1. SHA-256 alone is NOT suitable for password hashing!
   Use specialized functions: bcrypt, scrypt, or Argon2

2. For password storage, ALWAYS use:
   - Unique salt for each password
   - Key derivation functions (KDFs)
   - Multiple iterations to slow down attacks

3. Hashing is NOT encryption!
   - Hashing is one-way (cannot be reversed)
   - Encryption is two-way (can be decrypted)

4. Rainbow table attacks:
   - Precomputed tables of hash values
   - Defeated by using salts

5. For maximum security:
   - Use SHA-256 or stronger (SHA-384, SHA-512)
   - Avoid deprecated algorithms (MD5, SHA-1)
   - Consider SHA-3 for new applications
    """)
    
    print_header("✅ DEMONSTRATION COMPLETE")

if __name__ == "__main__":
    main()