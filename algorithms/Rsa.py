from cryptography.hazmat.primitives.asymmetric import rsa

class Rsa:
    def __init__(self, key):
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
        )

        self.public_key = self.private_key.public_key()

        print(self.private_key, self.public_key)



