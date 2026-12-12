import bcrypt

from database import Database
from wallet import Wallet


class AuthService:

    def __init__(self):

        self.db = Database()

    # -------------------------------------

    def register(

        self,

        full_name,

        email,

        password,

        role

    ):

        user = self.db.fetchone(

            "SELECT * FROM users WHERE email=?",

            (email,)

        )

        if user:

            return {

                "success": False,

                "message": "Email already exists."

            }

        wallet = Wallet()

        hashed = bcrypt.hashpw(

            password.encode(),

            bcrypt.gensalt()

        ).decode()

        self.db.execute(

            """

            INSERT INTO users(

                full_name,

                email,

                password,

                role,

                public_key,

                private_key

            )

            VALUES(?,?,?,?,?,?)

            """,

            (

                full_name,

                email,

                hashed,

                role,

                wallet.get_public_key(),

                wallet.get_private_key()

            )

        )

        return {

            "success": True,

            "message": "Account created successfully."

        }

    # -------------------------------------

    def login(

        self,

        email,

        password

    ):

        user = self.db.fetchone(

            "SELECT * FROM users WHERE email=?",

            (email,)

        )

        if user is None:

            return {

                "success": False,

                "message": "Invalid email or password."

            }

        if not bcrypt.checkpw(

                password.encode(),

                user["password"].encode()

        ):

            return {

                "success": False,

                "message": "Invalid email or password."

            }

        return {

            "success": True,

            "message": "Login successful.",

            "user": {

                "id": user["id"],

                "full_name": user["full_name"],

                "email": user["email"],

                "role": user["role"]

            }

        }

    # -------------------------------------

    def get_user(self, email):

        return self.db.fetchone(

            "SELECT * FROM users WHERE email=?",

            (email,)

        )

    # -------------------------------------

    def get_all_users(self):

        return self.db.fetchall(

            "SELECT * FROM users"

        )