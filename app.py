from flask import Flask, render_template, request

app = Flask(__name__)

music_db = {
    "happy": {
        "hindi": ["Gallan Goodiyan", "Badtameez Dil", "Kar Gayi Chull"],
        "english": ["Happy - Pharrell Williams", "Uptown Funk", "Shake It Off"]
    },
    "sad": {
        "hindi": ["Channa Mereya", "Agar Tum Saath Ho", "Tadap Tadap"],
        "english": ["Someone Like You", "Fix You", "Let Her Go"]
    },
    "chill": {
        "hindi": ["Kasoor", "Iktara", "Sham"],
        "english": ["Ocean Eyes", "Lovely", "Let Me Down Slowly"]
    },
    "energetic": {
        "hindi": ["Zinda", "Malhari", "Apna Time Aayega"],
        "english": ["Believer", "Stronger", "Eye of the Tiger"]
    },
    "romantic": {
        "hindi": ["Raabta", "Tum Hi Ho", "Kesariya"],
        "english": ["Perfect - Ed Sheeran", "All of Me", "Love Me Like You Do"]
    },
    "focus": {
        "hindi": ["Instrumental Flute", "Lo-fi Beats Hindi", "Soft Piano"],
        "english": ["Lo-fi Beats", "Weightless", "Deep Focus Playlist"]
    },
    "party": {
        "hindi": ["Kala Chashma", "Abhi Toh Party Shuru Hui Hai", "Nashe Si Chadh Gayi"],
        "english": ["Party Rock Anthem", "Blinding Lights", "Titanium"]
    }
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    mood = request.form['mood']
    language = request.form['language']

    songs = music_db[mood][language]

    return render_template('index.html', songs=songs, mood=mood)

if __name__ == '__main__':
    app.run(debug=True)