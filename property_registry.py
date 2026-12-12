from property import Property
from transaction import Transaction


class PropertyRegistry:

    def __init__(self, blockchain):
        self.blockchain = blockchain
        self.properties = {}

    # -----------------------------------------------------
    # Register Property
    # -----------------------------------------------------

    def register_property(
            self,
            property_id,
            title,
            address,
            city,
            area,
            owner,
            wallet
    ):

        if property_id in self.properties:
            return False, "Property already exists."

        property_obj = Property(
            property_id=property_id,
            title=title,
            address=address,
            city=city,
            area=area,
            owner=owner
        )

        self.properties[property_id] = property_obj

        transaction = Transaction(
            property_id=property_id,
            property_address=address,
            seller="LAND_REGISTRY",
            buyer=owner,
            transaction_type="REGISTER"
        )

        transaction.sign_transaction(wallet)

        success, message = self.blockchain.add_transaction(
            transaction,
            wallet.get_public_key()
        )

        return success, message

    # -----------------------------------------------------
    # Transfer Property
    # -----------------------------------------------------

    def transfer_property(
            self,
            property_id,
            seller,
            buyer,
            wallet
    ):

        if property_id not in self.properties:
            return False, "Property not found."

        property_obj = self.properties[property_id]

        if property_obj.owner != seller:
            return False, "Only the current owner can transfer the property."

        property_obj.transfer(buyer)

        transaction = Transaction(
            property_id=property_id,
            property_address=property_obj.address,
            seller=seller,
            buyer=buyer,
            transaction_type="TRANSFER"
        )

        transaction.sign_transaction(wallet)

        success, message = self.blockchain.add_transaction(
            transaction,
            wallet.get_public_key()
        )

        return success, message

    # -----------------------------------------------------
    # Get Property
    # -----------------------------------------------------

    def get_property(self, property_id):

        property_obj = self.properties.get(property_id)

        if property_obj is None:
            return None

        return property_obj.to_dict()

    # -----------------------------------------------------
    # Get All Properties
    # -----------------------------------------------------

    def get_all_properties(self):

        return [
            property_obj.to_dict()
            for property_obj in self.properties.values()
        ]

    # -----------------------------------------------------
    # Property History
    # -----------------------------------------------------

    def get_history(self, property_id):

        property_obj = self.properties.get(property_id)

        if property_obj is None:
            return None

        return property_obj.history