from datetime import datetime


class Property:

    def __init__(
        self,
        property_id,
        title,
        address,
        city,
        area,
        owner
    ):

        self.property_id = property_id

        self.title = title

        self.address = address

        self.city = city

        self.area = area

        self.owner = owner

        self.registration_date = datetime.now().isoformat()

        self.status = "ACTIVE"

        self.history = []

    def transfer(self, new_owner):
        """
        Change le propriétaire de la propriété.
        """

        self.history.append({
            "previous_owner": self.owner,
            "new_owner": new_owner,
            "date": datetime.now().isoformat()
        })

        self.owner = new_owner

    def deactivate(self):
        """
        Désactive une propriété.
        """

        self.status = "INACTIVE"

    def to_dict(self):

        return {

            "property_id": self.property_id,

            "title": self.title,

            "address": self.address,

            "city": self.city,

            "area": self.area,

            "owner": self.owner,

            "registration_date": self.registration_date,

            "status": self.status,

            "history": self.history

        }

    def __str__(self):

        return (
            f"Property("
            f"id='{self.property_id}', "
            f"title='{self.title}', "
            f"owner='{self.owner}')"
        )