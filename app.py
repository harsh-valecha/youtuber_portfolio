from flask import Flask, render_template

app = Flask(__name__)

USER_DATA = {
    "name": "Alex Creator",
    "channel": "AlexTech & Life",
    "bio": "Exploring the intersection of technology, minimalism, and digital creativity. Sharing my journey one frame at a time.",
    "socials": {
        "youtube": "@AlexTechLife",
        "twitter": "@AlexTechLife",
        "instagram": "@AlexTechLife",
        "github": "alextechlife"
    },
    "videos": [
        {"title": "Wildlife Wonders", "id": "fhh73z3kHxk", "description": "A breathtaking look at wildlife in 4K HDR."},
        {"title": "Serene Landscapes", "id": "aqz-K-6SgS8", "description": "Relaxing views of the most peaceful places on Earth."},
        {"title": "Mountain Majesty", "id": "L_uT97B8O_Y", "description": "Exploring the highest peaks and deepest valleys."},
        {"title": "Deep Sea Exploration", "id": "C_Yp_P_p_p", "description": "A journey into the mysterious depths of the ocean."},
    ]
}

@app.route('/')
def index():
    return render_template('index.html', user=USER_DATA)

if __name__ == '__main__':
    app.run(debug=True, port=8080)
