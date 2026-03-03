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
            length=32,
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

        return salt+nonce+aesgcm.encrypt(nonce,data, None)
    




    def decrypt(self, encrypted_text):
        key = self.convert_key_bits()
        nonce = encrypted_text[:12]
        enc_text = encrypted_text[12:]
        aesgcm = AESGCM(key)
        return aesgcm.decrypt(nonce,enc_text, None)