from flask import Flask, request, jsonify
from src.account_registry import AccountRegistry
from src.personal_acc import PersonalAccount

app = Flask(__name__)
registry = AccountRegistry()


@app.route("/api/accounts", methods=["POST"])
def create_account():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    required = {"name", "surname", "pesel"}
    if not required.issubset(data):
        return jsonify({"error": "Missing fields"}), 400

    account = PersonalAccount(
        data["name"],
        data["surname"],
        data["pesel"]
    )

    registry.add_account(account)
    return jsonify({"message": "Account created"}), 201


@app.route("/api/accounts", methods=["GET"])
def get_all_accounts():
    accounts = registry.get_all_accounts()
    data = [
        {
            "name": acc.first_name,
            "surname": acc.last_name,
            "pesel": acc.pesel,
            "balance": acc.balance
        } for acc in accounts
    ]
    return jsonify(data), 200


@app.route("/api/accounts/count", methods=["GET"])
def get_account_count():
    return jsonify({"count": registry.get_account_count()}), 200


@app.route("/api/accounts/<pesel>", methods=["GET"])
def get_account_by_pesel(pesel):
    account = registry.get_account_by_pesel(pesel)
    if not account:
        return jsonify({"error": "Account not found"}), 404

    return jsonify({
        "name": account.first_name,
        "surname": account.last_name,
        "pesel": account.pesel,
        "balance": account.balance
    }), 200


@app.route("/api/accounts/<pesel>", methods=["PATCH"])
def update_account(pesel):
    account = registry.get_account_by_pesel(pesel)
    if not account:
        return jsonify({"error": "Account not found"}), 404

    data = request.get_json()

    if "name" in data:
        account.first_name = data["name"]
    if "surname" in data:
        account.last_name = data["surname"]

    return jsonify({"message": "Account updated"}), 200


@app.route("/api/accounts/<pesel>", methods=["DELETE"])
def delete_account(pesel):
    account = registry.get_account_by_pesel(pesel)
    if not account:
        return jsonify({"error": "Account not found"}), 404

    registry.accounts.remove(account)
    return jsonify({"message": "Account deleted"}), 200
