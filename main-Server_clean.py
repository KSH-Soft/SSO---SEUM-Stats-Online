from flask import Flask, request, jsonify
import json
import os
import time

app = Flask(__name__)

data_file = "records.json"
users_file = "users.json"

records = {}
last_seen = {}
last_updated_level = None
ACTIVE_TIMEOUT = 15 

if os.path.exists(data_file):
    with open(data_file, "r", encoding="utf-8") as f:
        records = json.load(f)
else:
    records = {}

if os.path.exists(users_file):
    with open(users_file, "r") as f:
        users = json.load(f)
else:
    users = []
    
def load_users():
    if os.path.exists(users_file):
        with open(users_file, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []


def save_users(data):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def id_to_name(entry, users):
    entry_id = entry.get("userid") or entry.get("ID")
    if entry_id:
        user = next((u for u in users if u.get("ID") == entry_id), None)
        name = user["Name"] if user else f"USER Inconnu"
        return {
            "Name": name,
            "score": entry.get("score", 0)
        }
    else:
        return {
            "Name": "USER Inconnu",
            "score": entry.get("score", 0)
        }

def get_username(userid):
    try:
        with open("users.json", "r", encoding="utf-8") as f:
            users = json.load(f)
        return users.get(userid, None)
    except Exception as e:
        print("Erreur lors de la lecture de users.json :", e)
        return None

@app.route("/change_username", methods=["POST"])
def change_username():
    try:
        data = request.get_json()
        new_username = data.get("new_username")
        user_id = data.get("user_id")

        if not new_username:
            return "Le username ne peut pas être vide.", 400

        with open("users.json", "r", encoding="utf-8") as f:
            users_data = json.load(f)

        user = next((u for u in users_data if u["ID"] == user_id), None)
        if not user:
            return "Utilisateur non trouvé.", 404

        user["Name"] = new_username

        with open("users.json", "w", encoding="utf-8") as f:
            json.dump(users_data, f, indent=4, ensure_ascii=False)

        return jsonify({"message": "Username modifié avec succès !"})
    except Exception as e:
        return f"Erreur serveur : {e}", 500

@app.route("/NewRecord", methods=["GET"])
def new_record():
    global last_updated_level

    level = request.args.get("level")
    score = request.args.get("score", type=int)
    userid = request.args.get("userid")

    if not all([level, score is not None, userid]):
        return jsonify({"error": "Missing parameters"}), 400

    last_seen[userid] = time.time()

    if level not in records:
        records[level] = []

    user_found = False
    for record in records[level]:
        if record["userid"] == userid:
            user_found = True
            if score < record["score"]:
                record["score"] = score
                last_updated_level = level
                msg = f"Score amélioré pour {userid} sur {level}: {score}"
            else:
                msg = f"Score non amélioré pour {userid} sur {level}: {score}"
            break

    if not user_found:
        records[level].append({"score": score, "userid": userid})
        last_updated_level = level
        msg = f"Nouveau joueur ajouté pour {level}: {userid} ({score})"

    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=4)

    return jsonify({
        "status": "ok",
        "message": msg,
        "records": sorted(records[level], key=lambda x: x["score"])
    })


@app.route("/GetLeaderboard", methods=["GET"])
def get_leaderboard():
    level = request.args.get("level")
    users = load_users()

    if level:
        if level not in records:
            return jsonify({"error": f"Niveau '{level}' introuvable."}), 404
        leaderboard = [id_to_name(e, users) for e in sorted(records[level], key=lambda x: x.get("score", 0))]
        return jsonify({level: leaderboard})

    if not last_updated_level:
        return jsonify({"error": "Aucune mise à jour récente."}), 404
    leaderboard = [id_to_name(e, users) for e in sorted(records[last_updated_level], key=lambda x: x.get("score", 0))]
    return jsonify({last_updated_level: leaderboard})


@app.route("/GetPlayers", methods=["GET"])
def get_players():
    users = load_users()
    now = time.time()
    
    active_players = []
    
    for user_id, last_time in last_seen.items():
        if now - last_time <= ACTIVE_TIMEOUT:
            name = next((u["Name"] for u in users if u["ID"] == user_id), None)
            if name:
                active_players.append(name)
    
    return jsonify({
        "connected_players": active_players,
        "count": len(active_players)
    })

@app.route("/Ping", methods=["GET"])
def ping():
    userid = request.args.get("userid")
    if not userid:
        return jsonify({"error": "Missing userid"}), 400

    last_seen[userid] = time.time()

    try:
        with open("users.json", "r") as f:
            users_list = json.load(f)
    except Exception as e:
        return jsonify({"error": f"Erreur lors de la lecture de users.json : {e}"}), 500

    username = None
    for user in users_list:
        if user.get("ID") == userid:
            username = user.get("Name")
            break

    if username is None:
        username = userid 

    return jsonify({"status": "alive", "username": username})

@app.route("/NewUser", methods=["GET"])
def register_user():
    new_id = request.args.get("NewID")
    name = request.args.get("Name")
    
    if not new_id or not name:
        return "Paramètres manquants.", 400

    if any(user["ID"] == new_id for user in users):
        return jsonify({"message": "Utilisateur déjà enregistré."}), 200

    users.append({"Name": name, "ID": new_id})

    try:
        with open(users_file, "w", encoding="utf-8") as f:
            json.dump(users, f, indent=4, ensure_ascii=False)
    except Exception as e:
        return jsonify({"error": f"Impossible d'écrire le fichier: {e}"}), 500

    return jsonify({"message": "Utilisateur ajouté avec succès.", "Name": name, "ID": new_id}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=1269)
