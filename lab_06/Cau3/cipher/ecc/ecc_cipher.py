import ecdsa
import os

KEY_DIR = "cipher/ecc/keys"

class ECCCipher:
    def __init__(self):
        os.makedirs(KEY_DIR, exist_ok=True)

    def generate_keys(self):
        sk = ecdsa.SigningKey.generate(curve=ecdsa.SECP256k1)
        vk = sk.get_verifying_key()

        with open(f"{KEY_DIR}/privateKey.pem", "wb") as f:
            f.write(sk.to_pem())

        with open(f"{KEY_DIR}/publicKey.pem", "wb") as f:
            f.write(vk.to_pem())

    def load_keys(self):
        with open(f"{KEY_DIR}/privateKey.pem", "rb") as f:
            sk = ecdsa.SigningKey.from_pem(f.read())

        with open(f"{KEY_DIR}/publicKey.pem", "rb") as f:
            vk = ecdsa.VerifyingKey.from_pem(f.read())

        return sk, vk

    def sign(self, message):
        sk, vk = self.load_keys()
        signature = sk.sign(message.encode("utf-8"))
        return signature.hex()

    def verify(self, message, signature_hex):
        sk, vk = self.load_keys()

        try:
            signature = bytes.fromhex(signature_hex)
            return vk.verify(signature, message.encode("utf-8"))
        except:
            return False