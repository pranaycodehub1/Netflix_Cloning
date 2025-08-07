from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

# Sample data for movies and TV shows
media_items = {
    "Trending Now": [
        {"title": "Avengers", "image": "/trending/AVENGERS.jpeg"},
        {"title": "Captain America", "image": "/trending/CAPTAIN AMERICA.jpeg"},
        {"title": "Hit", "image": "/trending/HIT.jpeg"},
        {"title": "Kalki", "image": "/trending/KALKI.jpeg"},
        {"title": "Kuberaa", "image": "/trending/KUBERAA.jpeg"},
        {"title": "Major", "image": "/trending/MAJOR.jpeg"},
        {"title": "Openheimer", "image": "/trending/OPENHEIMER.jpeg"},
    ],
    "New Releases": [
        {"title": "Chhaava", "image": "/new_release/CHHAAVA.jpg"},
        {"title": "Court", "image": "/new_release/COURT.jpeg"},
        {"title": "Dragon", "image": "/new_release/DRAGON.jpg"},
        {"title": "Jack", "image": "/new_release/JACK.jpeg"},
        {"title": "Kingdom", "image": "/new_release/KINGDOM.jpeg"},
        {"title": "Officer", "image": "/new_release/OFFICER.jpeg"},
        {"title": "Test", "image": "/new_release/TEST.jpeg"},
    ],
    "TV Shows": [
        {"title": "1899", "image": "/tv_shows/1899.jpeg"},
        {"title": "Dark", "image": "/tv_shows/DARK.jpeg"},
        {"title": "Fool Me Once", "image": "/tv_shows/FOOL ME ONCE.jpeg"},
        {"title": "Mandala Murders", "image": "/tv_shows/MANDALA MURDERS.jpeg"},
        {"title": "Money Heist", "image": "/tv_shows/MONEY HEIST.jpeg"},
        {"title": "Squid Game", "image": "/tv_shows/SQUID GAME.jpeg"},
        {"title": "You", "image": "/tv_shows/YOU.jpeg"},
    ],
}

@app.route('/')
def home():
    home_media = {
        "Trending Now": media_items["Trending Now"],
        "New Releases": media_items["New Releases"]
    }
    return render_template('index.html', media=home_media, title="Home")

@app.route('/tv_shows_route')
def tv_shows_route():
    tv_media = {
        "TV Shows": media_items["TV Shows"]
    }
    return render_template('index.html', media=tv_media, title="TV Shows")

@app.route('/movies')
def movies():
    movies_media = {
        "Trending Now": media_items["Trending Now"],
        "New Releases": media_items["New Releases"]
    }
    return render_template('index.html', media=movies_media, title="Movies")

@app.route('/trending/<path:filename>')
def trending_files(filename):
    return send_from_directory('Trending', filename)

@app.route('/new_release/<path:filename>')
def new_release_files(filename):
    return send_from_directory('New Release', filename)

@app.route('/tv_shows/<path:filename>')
def tv_shows_files(filename):
    return send_from_directory('TV Shows', filename)

@app.route('/home_images/<path:filename>')
def home_images_files(filename):
    return send_from_directory('Home', filename)

if __name__ == '__main__':
    app.run(debug=True)
