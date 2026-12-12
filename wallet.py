from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature


class Wallet:

    def __init__(self):
        """
        Génère automatiquement une paire de clés RSA
        lors de la création du portefeuille.
        """
        self.private_key = None
        self.public_key = None
        self.generate_keys()

    def generate_keys(self):
        """
        Génère une clé privée RSA et la clé publique associée.
        """

        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )

        self.public_key = self.private_key.public_key()

    def get_private_key(self):
        """
        Retourne la clé privée au format PEM.
        """

        return self.private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ).decode()

    def get_public_key(self):
        """
        Retourne la clé publique au format PEM.
        """

        return self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ).decode()

    def sign(self, message):
        """
        Signe un message avec la clé privée.
        """

        signature = self.private_key.sign(
            message.encode(),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        return signature.hex()

    @staticmethod
    def verify(message, signature_hex, public_key_pem):
        """
        Vérifie une signature numérique.
        Retourne True si elle est valide.
        """

        public_key = serialization.load_pem_public_key(
            public_key_pem.encode()
        )

        try:

            public_key.verify(
                bytes.fromhex(signature_hex),
                message.encode(),
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )

            return True

        except InvalidSignature:
            return False