# Basic CTF Platform (Python + HTML/CSS)

A minimal Capture-The-Flag web app built with **Flask**, plain **HTML**, and **CSS**. Includes 5 beginner-friendly challenges.

## Run

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000

## Challenges
1. Welcome Aboard (Misc, 50)
2. Caesar's Whisper (Crypto, 100)
3. Layers of Base (Encoding, 150)
4. Hidden in Plain Sight (Web, 200)
5. Binary Echoes (Forensics, 250)

All flags use the format `flag{...}` and are stored as SHA-256 hashes in `app.py`.

## Project structure
```
ctf-basic/
├── app.py
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── index.html
│   └── challenge.html
└── static/
    └── style.css
```
