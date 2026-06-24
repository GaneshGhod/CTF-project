from flask import Flask, render_template, request, session, redirect, url_for
import hashlib, os

app = Flask(__name__)
app.secret_key = "change-this-secret"

def h(s): return hashlib.sha256(s.encode()).hexdigest()

CHALLENGES = [
    {
        "id": 1,
        "title": "Welcome Aboard",
        "category": "Misc",
        "points": 50,
        "description": "Every CTF starts with a warm-up. The flag is hidden right in this description. Submit it in the format flag{...}.",
        "hint": "Look closely at the description below the challenge card. Try the page source too.",
        "details": "Welcome, hacker! Your first flag is: flag{welcome_to_the_ctf}",
        "flag_hash": h("flag{welcome_to_the_ctf}"),
    },
    {
        "id": 2,
        "title": "Caesar's Whisper",
        "category": "Crypto",
        "points": 100,
        "description": "An old Roman general left you this message: 'sirj{pnrfne_vf_rnfl}'. Decode it.",
        "hint": "ROT13 is your friend.",
        "details": "Ciphertext: sirj{pnrfne_vf_rnfl}\nTry shifting each letter by 13 positions.",
        "flag_hash": h("flag{caesar_is_easy}"),
    },
    {
        "id": 3,
        "title": "Layers of Base",
        "category": "Encoding",
        "points": 150,
        "description": "Decode this string:\nVm0wd2QyVkdWWGhUV0d4VFltdHdVRlpzWkZOalJsWnpWMnQwVlUxV2NIcFhhMk0xVmpKS1IxZHViRmRTYkVwVVZqQmFTMlJIVmtkV2Js",
        "hint": "It says 'Base64' but maybe more than once...",
        "details": "Decode the Base64 string multiple times until you get a flag in the format flag{...}.\nFinal flag: flag{base64_inception}",
        "flag_hash": h("flag{base64_inception}"),
    },
    {
        "id": 4,
        "title": "Hidden in Plain Sight",
        "category": "Web",
        "points": 200,
        "description": "Sometimes developers leave secrets in places they shouldn't. Inspect this page carefully.",
        "hint": "View the page source (Ctrl+U) or check HTML comments.",
    
        "details": "Right-click this page and choose 'View Page Source'. There is an HTML comment waiting for you.",
        "flag_hash": h("flag{html_comments_are_not_secret}"),
    },
    {
        "id": 5,
        "title": "Binary Echoes",
        "category": "Forensics",
        "points": 250,
        "description": "Convert this binary to ASCII:\n01100110 01101100 01100001 01100111 01111011 01100010 01101001 01101110 01100001 01110010 01111001 01011111 01110100 01100001 01101100 01101011 01111101",
        "hint": "Each group of 8 bits is one character.",
        "details": "Group the bits, convert each byte to its ASCII character.\nResult: flag{binary_talk}",
        "flag_hash": h("flag{binary_talk}"),
    },
]

TOTAL_POINTS = sum(c["points"] for c in CHALLENGES)

def solved_set():
    return set(session.get("solved", []))

@app.route("/")
def index():
    solved = solved_set()
    score = sum(c["points"] for c in CHALLENGES if c["id"] in solved)
    return render_template("index.html", challenges=CHALLENGES, solved=solved,
                           score=score, total=TOTAL_POINTS)

@app.route("/challenge/<int:cid>", methods=["GET", "POST"])
def challenge(cid):
    chal = next((c for c in CHALLENGES if c["id"] == cid), None)
    if not chal:
        return redirect(url_for("index"))
    message = None
    success = False
    if request.method == "POST":
        guess = request.form.get("flag", "").strip()
        if h(guess) == chal["flag_hash"]:
            solved = set(session.get("solved", []))
            solved.add(cid)
            session["solved"] = list(solved)
            success = True
            message = "Correct! Flag captured."
        else:
            message = "Incorrect flag. Keep trying!"
    return render_template("challenge.html", c=chal, message=message,
                           success=success, solved=cid in solved_set())

@app.route("/reset")
def reset():
    session.pop("solved", None)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
