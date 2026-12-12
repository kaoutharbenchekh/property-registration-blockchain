import json
import hashlib
from datetime import datetime

from wallet import Wallet


class Transaction:

    def __init__(
        self,
        property_id,
        property_address,
        seller,
        buyer,
        transaction_type
    ):

        self.transaction_id = self.generate_transaction_id()

        self.property_id = property_id
        self.property_address = property_address

        self.seller = seller
        self.buyer = buyer

        self.transaction_type = transaction_type

        self.timestamp = datetime.now().isoformat()

        self.signature = None

    def generate_transaction_id(self):
        """
        Génère un identifiant unique pour la transaction.
        """
        return hashlib.sha256(
            str(datetime.now().timestamp()).encode()
        ).hexdigest()

    def to_dict(self):
        """
        Retourne la transaction sous forme de dictionnaire.
        """

        return {
            "transaction_id": self.transaction_id,
            "property_id": self.property_id,
            "property_address": self.property_address,
            "seller": self.seller,
            "buyer": self.buyer,
            "transaction_type": self.transaction_type,
            "timestamp": self.timestamp,
            "signature": self.signature
        }

    def transaction_data(self):
        """
        Données utilisées pour la signature.
        La signature elle-même n'est pas incluse.
        """

        return json.dumps({

            "transaction_id": self.transaction_id,

            "property_id": self.property_id,

            "property_address": self.property_address,

            "seller": self.seller,

            "buyer": self.buyer,

            "transaction_type": self.transaction_type,

            "timestamp": self.timestamp

        }, sort_keys=True)

    def sign_transaction(self, wallet):
        """
        Signe la transaction avec la clé privée.
        """

        self.signature = wallet.sign(
            self.transaction_data()
        )

    def verify_signature(self, public_key):
        """
        Vérifie la signature.
        """

        if self.signature is None:
            return False

        return Wallet.verify(
            self.transaction_data(),
            self.signature,
            public_key
        )