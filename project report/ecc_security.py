import os
import base64
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

class ECCManager:
    def __init__(self):
        # The 'Doctor' or the backend holds the primary ECC key pair.
        self.private_key = ec.generate_private_key(ec.SECP256R1())
        self.public_key = self.private_key.public_key()
    
    def encrypt_data(self, data: str) -> dict:
        """
        Encrypts data using ECIES logic. 
        It generates a random ephemeral key for the specific patient record.
        """
        ephemeral_private_key = ec.generate_private_key(ec.SECP256R1())
        ephemeral_public_key = ephemeral_private_key.public_key()
        
        # Derive shared secret using Doctor's public key
        shared_key = ephemeral_private_key.exchange(ec.ECDH(), self.public_key)
        
        derived_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b'ecc-ehealth-encryption'
        ).derive(shared_key)
        
        aesgcm = AESGCM(derived_key)
        nonce = os.urandom(12)
        ciphertext = aesgcm.encrypt(nonce, data.encode('utf-8'), None)
        
        e_pub_bytes = ephemeral_public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        return {
            "ephemeral_public_key": base64.b64encode(e_pub_bytes).decode('utf-8'),
            "nonce": base64.b64encode(nonce).decode('utf-8'),
            "ciphertext": base64.b64encode(ciphertext).decode('utf-8')
        }

    def decrypt_data(self, b64_ephemeral_pub: str, b64_nonce: str, b64_ciphertext: str) -> str:
        """
        Decrypts data using the Doctor's private key and the Patient's ephemeral public key.
        """
        e_pub_bytes = base64.b64decode(b64_ephemeral_pub)
        ephemeral_public_key = serialization.load_pem_public_key(e_pub_bytes)
        
        # Derive shared secret using Doctor's private key
        shared_key = self.private_key.exchange(ec.ECDH(), ephemeral_public_key)
        
        derived_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b'ecc-ehealth-encryption'
        ).derive(shared_key)
        
        nonce = base64.b64decode(b64_nonce)
        ciphertext = base64.b64decode(b64_ciphertext)
        
        aesgcm = AESGCM(derived_key)
        plaintext = aesgcm.decrypt(nonce, ciphertext, None)
        
        return plaintext.decode('utf-8')
