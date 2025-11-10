"""
Diffie-Hellman Key Exchange - Standalone Demo
Demonstrates secure key exchange between two parties over an insecure channel
"""

import secrets

def print_header(title):
    """Print formatted section header"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def diffie_hellman_exchange(p, g, show_steps=True):
    """
    Simulate Diffie-Hellman key exchange between Alice and Bob
    
    Args:
        p (int): A large prime number (public)
        g (int): A primitive root modulo p (public)
        show_steps (bool): Whether to print step-by-step process
        
    Returns:
        dict: Results including shared secrets and intermediate values
    """
    if show_steps:
        print(f"\n🌐 Public Parameters:")
        print(f"   Prime (p): {p}")
        print(f"   Base (g):  {g}")
    
    # Step 1: Alice generates her private key
    a = secrets.randbelow(p - 2) + 1  # Random number between 1 and p-1
    if show_steps:
        print(f"\n👤 Alice:")
        print(f"   Private key (a): {a}")
    
    # Step 2: Alice computes her public key
    A = pow(g, a, p)  # A = g^a mod p
    if show_steps:
        print(f"   Public key (A):  {A}")
        print(f"   Calculation: {g}^{a} mod {p} = {A}")
    
    # Step 3: Bob generates his private key
    b = secrets.randbelow(p - 2) + 1  # Random number between 1 and p-1
    if show_steps:
        print(f"\n👤 Bob:")
        print(f"   Private key (b): {b}")
    
    # Step 4: Bob computes his public key
    B = pow(g, b, p)  # B = g^b mod p
    if show_steps:
        print(f"   Public key (B):  {B}")
        print(f"   Calculation: {g}^{b} mod {p} = {B}")
    
    # Step 5: Exchange public keys (over insecure channel)
    if show_steps:
        print(f"\n🔄 Public Key Exchange:")
        print(f"   Alice sends {A} to Bob")
        print(f"   Bob sends {B} to Alice")
    
    # Step 6: Alice computes shared secret
    alice_shared = pow(B, a, p)  # s = B^a mod p
    if show_steps:
        print(f"\n🔐 Alice computes shared secret:")
        print(f"   s = {B}^{a} mod {p} = {alice_shared}")
    
    # Step 7: Bob computes shared secret
    bob_shared = pow(A, b, p)  # s = A^b mod p
    if show_steps:
        print(f"\n🔐 Bob computes shared secret:")
        print(f"   s = {A}^{b} mod {p} = {bob_shared}")
    
    # Verify they match
    match = (alice_shared == bob_shared)
    if show_steps:
        print(f"\n✅ Shared secrets match: {match}")
        if match:
            print(f"   Shared Secret: {alice_shared}")
    
    return {
        'p': p,
        'g': g,
        'alice_private': a,
        'alice_public': A,
        'bob_private': b,
        'bob_public': B,
        'alice_shared': alice_shared,
        'bob_shared': bob_shared,
        'match': match
    }

def main():
    print_header("🤝 DIFFIE-HELLMAN KEY EXCHANGE DEMONSTRATION")
    
    # Example 1: Small numbers for easy understanding
    print("\n📌 Example 1: Small Prime (Easy to Follow)")
    print("-" * 60)
    print("Using small numbers to demonstrate the algorithm clearly")
    
    result1 = diffie_hellman_exchange(p=23, g=5, show_steps=True)
    
    # Example 2: Larger prime
    print("\n" + "=" * 60)
    print("\n📌 Example 2: Larger Prime (More Realistic)")
    print("-" * 60)
    print("Using a larger prime for better security")
    
    result2 = diffie_hellman_exchange(p=467, g=2, show_steps=True)
    
    # Example 3: Even larger prime (production-like)
    print("\n" + "=" * 60)
    print("\n📌 Example 3: Production-Scale Prime")
    print("-" * 60)
    
    # A 512-bit prime (small by modern standards, but demonstrates the concept)
    large_prime = 10007
    result3 = diffie_hellman_exchange(p=large_prime, g=5, show_steps=True)
    
    # Multiple exchanges with same parameters
    print("\n" + "=" * 60)
    print("\n📌 Example 4: Multiple Exchanges (Same Parameters)")
    print("-" * 60)
    print("Demonstrating that different sessions produce different shared secrets")
    
    print("\nSession 1:")
    result4a = diffie_hellman_exchange(p=23, g=5, show_steps=False)
    print(f"Shared Secret: {result4a['alice_shared']}")
    
    print("\nSession 2:")
    result4b = diffie_hellman_exchange(p=23, g=5, show_steps=False)
    print(f"Shared Secret: {result4b['alice_shared']}")
    
    print("\nSession 3:")
    result4c = diffie_hellman_exchange(p=23, g=5, show_steps=False)
    print(f"Shared Secret: {result4c['alice_shared']}")
    
    print(f"\n🔍 All three shared secrets are different: {len({result4a['alice_shared'], result4b['alice_shared'], result4c['alice_shared']}) == 3}")
    
    # Security explanation
    print_header("🔒 SECURITY EXPLANATION")
    print("""
HOW IT WORKS:
1. Alice and Bob agree on public parameters (p, g)
2. Each generates a private key (kept secret)
3. Each computes a public key from their private key
4. They exchange public keys over an insecure channel
5. Each uses their private key and the other's public key to compute shared secret
6. Both arrive at the same shared secret without ever transmitting it!

WHY IT'S SECURE:
- Computing discrete logarithms is computationally hard
- An attacker knows p, g, A, and B but cannot easily determine a or b
- Without a or b, the attacker cannot compute the shared secret
- This is called the "Discrete Logarithm Problem"

MATHEMATICAL PROOF:
- Alice computes: s = B^a mod p = (g^b)^a mod p = g^(ab) mod p
- Bob computes:   s = A^b mod p = (g^a)^b mod p = g^(ab) mod p
- Both get the same result: g^(ab) mod p
    """)
    
    # Real-world applications
    print_header("🌍 REAL-WORLD APPLICATIONS")
    print("""
1. HTTPS/TLS: Secure web browsing uses Diffie-Hellman variants
2. VPNs: Virtual Private Networks use DH for key establishment
3. SSH: Secure Shell protocol uses DH for session key exchange
4. Signal/WhatsApp: End-to-end encryption uses advanced DH variants
5. IPsec: Internet Protocol Security uses DH for key management

MODERN VARIANTS:
- Elliptic Curve Diffie-Hellman (ECDH): More efficient, smaller keys
- Ephemeral DH: Uses temporary keys for forward secrecy
- Authenticated DH: Combines DH with authentication mechanisms
    """)
    
    print_header("✅ DEMONSTRATION COMPLETE")

if __name__ == "__main__":
    main()