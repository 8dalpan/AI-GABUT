from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

MEMORY_FILE = "memory.json"
KNOWLEDGE_FILE = "knowledge.json"

# load memory
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {}

# save memory
def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f)

# load knowledge
def load_knowledge():
    if os.path.exists(KNOWLEDGE_FILE):
        with open(KNOWLEDGE_FILE, "r") as f:
            return json.load(f)
    return {}

# save knowledge
def save_knowledge(data):
    with open(KNOWLEDGE_FILE, "w") as f:
        json.dump(data, f)

memory = load_memory()
knowledge = load_knowledge()

# personality anime
def personality(text, name):

    prefix = "Nala: "

    if name:
        prefix = f"Nala: {name}-chan, "

    return prefix + text

# main response
def get_reply(user):

    user_lower = user.lower()

    # simpan nama
    if "nama saya" in user_lower:
        name = user_lower.replace("nama saya", "").strip()
        memory["name"] = name
        save_memory(memory)
        return personality(f"Senang bertemu denganmu, {name}-chan!", name), "happy"

    # tanya nama user
    if "nama saya siapa" in user_lower:
        if "name" in memory:
            return personality(f"Namamu adalah {memory['name']}-chan.", memory["name"]), "happy"
        else:
            return personality("Aku belum tahu namamu.", None), "sad"

    # dari knowledge
    if user_lower in knowledge:
        return personality(knowledge[user_lower], memory.get("name")), "idle"

    # belajar otomatis
    reply = personality("Aku belum tahu jawabannya... ajari aku dengan format:\najari: pertanyaan = jawaban", memory.get("name"))

    return reply, "sad"

# belajar
def learn(text):

    if "ajari:" in text.lower():

        try:
            content = text.lower().replace("ajari:", "").strip()

            q, a = content.split("=")

            knowledge[q.strip()] = a.strip()

            save_knowledge(knowledge)

            return "Terima kasih~ sekarang aku sudah belajar!", "happy"

        except:
            return "Format salah. contoh: ajari: halo = hai juga", "sad"

    return None, None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    user = request.json["message"]

    learn_reply, emotion = learn(user)

    if learn_reply:
        return jsonify({
            "reply": learn_reply,
            "emotion": emotion
        })

    reply, emotion = get_reply(user)

    return jsonify({
        "reply": reply,
        "emotion": emotion
    })

app.run(debug=True)
