from flask import (
    Flask, jsonify, request, render_template, redirect, session
)
from blockchain import Blockchain
from auth import AuthService
from property_registry import PropertyRegistry
from wallet import Wallet
from functools import wraps

app = Flask(__name__)

app.secret_key = "propertychain-secret-key"

# =====================================================
# Initialisation
# =====================================================

blockchain = Blockchain()
auth_service = AuthService()
property_registry = PropertyRegistry(blockchain)


# ==========================================
# Login Required Decorator
# ==========================================

def login_required(f):

    @wraps(f)
    def decorated(*args, **kwargs):

        if "user" not in session:
            return redirect("/login")

        return f(*args, **kwargs)

    return decorated

# =====================================================
# HOME
# =====================================================

@app.route("/")
@login_required
def home():

    if "user" not in session:

        return render_template(
            "welcome.html"
        )

    total_transactions = sum(
        len(block.transactions)
        for block in blockchain.chain
    )

    return render_template(

        "index.html",

        total_properties=len(
            property_registry.get_all_properties()
        ),

        total_users=len(
            auth_service.get_all_users()
        ),

        total_blocks=len(
            blockchain.chain
        ),

        total_transactions=total_transactions
    )

# =====================================================
# AUTHENTICATION
# =====================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "GET":

        return render_template("register.html")

    result = auth_service.register(

        request.form["full_name"],

        request.form["email"],

        request.form["password"],

        request.form["role"]

    )

    if result["success"]:

        return redirect("/login")

    return render_template(

        "register.html",

        error=result["message"]

    )

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "GET":

        return render_template("login.html")

    result = auth_service.login(

        request.form["email"],

        request.form["password"]

    )

    if result["success"]:

        session["user"] = result["user"]

        return redirect("/")

    return render_template(

        "login.html",

        error=result["message"]

    )

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


@app.route("/users", methods=["GET"])
def users():

    return jsonify(
        auth_service.get_all_users()
    )


# =====================================================
# REGISTER PROPERTY
# =====================================================

@app.route("/register-property", methods=["GET", "POST"])
@login_required
def register_property():

    if request.method == "GET":
        return render_template("register_property.html")

    wallet = Wallet()

    success, message = property_registry.register_property(

        property_id=request.form["property_id"],

        title=request.form["title"],

        address=request.form["address"],

        city=request.form["city"],

        area=request.form["area"],

        owner=request.form["owner"],

        wallet=wallet

    )

    if success:
        blockchain.mine()
        return redirect("/properties")

    return render_template(
        "register_property.html",
        error=message
    )

# =====================================================
# TRANSFER PROPERTY
# =====================================================

@app.route("/transfer-property", methods=["GET", "POST"])
@login_required
def transfer_property():

    if request.method == "GET":

        return render_template(
            "transfer_property.html"
        )

    wallet = Wallet()

    success, message = property_registry.transfer_property(

        property_id=request.form["property_id"],

        seller=request.form["seller"],

        buyer=request.form["buyer"],

        wallet=wallet

    )

    if success:

        blockchain.mine()

        return redirect("/properties")

    return render_template(
        "transfer_property.html",
        error=message
    )

# =====================================================
# GET PROPERTY
# =====================================================

@app.route("/property/<property_id>")
@login_required
def property_details(property_id):

    property_data = property_registry.get_property(property_id)

    if property_data is None:

        return "Property not found", 404

    return render_template(

        "property_details.html",

        property=property_data

    )


# =====================================================
# GET ALL PROPERTIES
# =====================================================

@app.route("/properties")
@login_required
def properties():

    return render_template(

        "properties.html",

        properties=property_registry.get_all_properties()

    )

# =====================================================
# PROPERTY HISTORY
# =====================================================

@app.route("/history/<property_id>", methods=["GET"])
@login_required
def history(property_id):

    history = property_registry.get_history(property_id)

    if history is None:

        return jsonify({

            "success": False,

            "message": "Property not found."

        }), 404

    return jsonify(history)


# =====================================================
# BLOCKCHAIN
# =====================================================

@app.route("/blockchain")
@login_required
def blockchain_explorer():

    return render_template(

        "blockchain.html",

        blockchain=blockchain.chain

    )


@app.route("/validate", methods=["GET"])
@login_required
def validate():

    return jsonify({

        "valid": blockchain.check_chain_validity()

    })



# =====================================================

if __name__ == "__main__":

    app.run(debug=True)