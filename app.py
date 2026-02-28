"""
STYLE SENSE — GenAI-Powered Fashion Recommendation System
ML-powered backend using scikit-learn for recommendations,
content-based filtering, and style analysis.
"""

from flask import Flask, render_template, jsonify, request
from models import FashionCatalog
from models.recommender import style_recommender

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/recommend", methods=["POST"])
def recommend():
    data = request.get_json() or {}
    occasion = data.get("occasion", "casual")
    style = data.get("style", "classic")
    season = data.get("season", "spring")
    budget = data.get("budget")

    result = style_recommender.get_outfit_recommendations(
        occasion, style, season, budget
    )
    return jsonify(result)


@app.route("/api/trending")
def trending():
    return jsonify(
        {
            "success": True,
            "trends": FashionCatalog.TRENDING_LOOKS,
        }
    )


@app.route("/api/color-palette", methods=["POST"])
def color_palette():
    data = request.get_json() or {}
    palette_type = data.get("type", "warm")
    custom_color = data.get("color")

    result = style_recommender.get_color_palette(palette_type, custom_color)
    return jsonify(result)


@app.route("/api/style-quiz", methods=["POST"])
def style_quiz():
    data = request.get_json() or {}
    answers = data.get("answers", {})

    result = style_recommender.analyze_style(answers)
    return jsonify(result)


@app.route("/api/items")
def get_items():
    category = request.args.get("category")
    if category:
        items = FashionCatalog.get_items_by_category(category)
    else:
        items = FashionCatalog.get_all_items()

    return jsonify(
        {
            "success": True,
            "items": [
                {
                    "id": item.id,
                    "name": item.name,
                    "category": item.category,
                    "colors": item.colors,
                    "price": item.price,
                    "emoji": item.emoji,
                }
                for item in items
            ],
        }
    )


@app.route("/api/similar/<item_id>")
def get_similar(item_id):
    from models.recommender import style_recommender

    similar = style_recommender.content_recommender.get_similar_items(item_id, n=5)

    return jsonify(
        {
            "success": True,
            "similar": [
                {
                    "id": item.id,
                    "name": item.name,
                    "category": item.category,
                    "colors": item.colors,
                    "price": item.price,
                    "emoji": item.emoji,
                    "similarity": round(score * 100, 1),
                }
                for item, score in similar
            ],
        }
    )


if __name__ == "__main__":
    print("Loading ML models...")
    print("- Content-based recommender initialized")
    print("- Style analyzer ready")
    print("- Color analyzer ready")
    print("")
    print("Starting STYLE SENSE ML Server on http://localhost:5000")
    app.run(debug=True, port=5000)
