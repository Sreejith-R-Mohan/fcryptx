# Import statements
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import os


class Aes:
    def __init__(self, data, key, bit_len):
        self.data = data
        self.key = key
        self.bit_len = bit_len

    

    # Will generate key based on the master key
    def convert_key_bits(self,salt: bytes):
        kdf = Scrypt(
            salt=salt,
            length=self.bit_len//8, # Generate key based on the bit size(128,192,256)
            n=2**14,
            r=8,
            p=1
        )
        return kdf.derive(self.key.encode())



    #  encryption using salt + nonce
    def encrypt(self):
        salt = os.urandom(16)
        nonce = os.urandom(12)
        key = self.convert_key_bits(salt)

        aesgcm = AESGCM(key)
        
        data = self.data.encode()
        # We are embedding salt + nonce in the string, so that it can be split during decryption
        return salt+nonce+aesgcm.encrypt(nonce,data, None)
    



    # decryption function
    def decrypt(self, encrypted_text):
        # Spliting the bytes using slicing operator
        salt = encrypted_text[:16]
        nonce = encrypted_text[16:28]
        enc_text = encrypted_text[28:]

        key = self.convert_key_bits(salt)

        aesgcm = AESGCM(key)

        return aesgcm.decrypt(nonce, enc_text, None)