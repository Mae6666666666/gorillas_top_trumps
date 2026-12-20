import os
import csv
import pymysql
from flask import Flask, jsonify, request, render_template
from random import randint

app = Flask(__name__)


IMAGES = {
    "2-D": "2D.png",
    "Murdoc": "murdoc.png",
    "Noodle": "noodle.png",
    "Russel": "russel.png",
    "Cyborg Noodle": "cyborg_noodle.png",
    "Boogieman": "boogieman.png",
    "Del": "del.png",
    "Ace": "ace.png",
    "Paula Cracker": "paula_cracker.png",
    "Pazuzu": "pazuzu.png",
    "Superfast Jellyfish": "superfast_jellyfish.png",
}


def get_db():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "db"),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )



def init_db():
    with get_db() as conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS gorillaz (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                image VARCHAR(255) NOT NULL,
                power INT NOT NULL,
                intelligence INT NOT NULL,
                chaos INT NOT NULL,
                influence INT NOT NULL,
                coolness INT NOT NULL,
                weirdness INT NOT NULL
            )
        """)

        cur.execute("SELECT COUNT(*) AS n FROM gorillaz")
        count = cur.fetchone()["n"]

    if count >= 11:
        print(f"gorillaz table already has {count} rows, skipping load")
        return

    print("loading gorillaz from CSV...")
    add_all_gorillaz()



def make_card(id, row):
    card = {
        "id": id,
        "name": row["Character"],
        "image": IMAGES[row["Character"]],
        "power": int(row["Power"]),
        "intelligence": int(row["Intelligence"]),
        "chaos": int(row["Chaos"]),
        "influence": int(row["Influence"]),
        "coolness": int(row["Coolness"]),
        "weirdness": int(row["Weirdness"]),
    }

    return card


def add_all_gorillaz():
    csv_path = os.path.join(os.path.dirname(__file__), "static", "gorillaz_top_trumps.csv")

    with open(csv_path, newline="") as f:
        rows = list(csv.DictReader(f))

    with get_db() as conn, conn.cursor() as cur:
        for id, row in enumerate(rows, start=1):
            card = make_card(id, row)
            cur.execute(
                """
                INSERT IGNORE INTO gorillaz
                    (id, name, image, power, intelligence, chaos, influence, coolness, weirdness)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (card["id"], card["name"], card["image"], card["power"], card["intelligence"],
                 card["chaos"], card["influence"], card["coolness"], card["weirdness"]),
            )
            print(f"added {card['name']}")

@app.route("/")
def homepage():
    return render_template("homepage.html")

@app.route("/random_character", methods=["GET"])
def generate_random_character():
    number = randint(1, 11)

    with get_db() as conn, conn.cursor() as cur:
        cur.execute(
            "SELECT * FROM gorillaz WHERE id = %s", (number,)
        )
        return jsonify(cur.fetchall())



if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)