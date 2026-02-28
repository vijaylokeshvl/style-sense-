# STYLE SENSE - GenAI-Powered Fashion Recommendation System

A visually stunning, full-stack fashion recommendation web application with ML-powered recommendations.

## Features

- **AI-Powered Outfit Recommendations** - Get personalized outfit suggestions based on occasion, style, and season
- **Style Profile Quiz** - Discover your unique fashion personality through an interactive quiz
- **Trending Looks** - Browse curated trending fashion trends
- **Color Lab** - Generate harmonious color palettes using color theory
- **ML Engine** - Built with scikit-learn for content-based filtering and recommendation

## Tech Stack

- **Backend**: Flask, Python, scikit-learn, NumPy, Pandas
- **Frontend**: HTML5, CSS3 (glassmorphism), Vanilla JavaScript/TypeScript
- **ML**: TF-IDF vectorization, cosine similarity, content-based filtering

## Getting Started

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py
```

Open http://localhost:5000 in your browser.

## API Endpoints

- `GET /` - Main page
- `POST /api/recommend` - Get outfit recommendations
- `POST /api/style-quiz` - Analyze style profile
- `GET /api/trending` - Get trending looks
- `POST /api/color-palette` - Generate color palettes

## Project Structure

```
.
├── app.py                 # Flask server
├── models/
│   ├── __init__.py        # Data models
│   └── recommender.py     # ML engine
├── templates/
│   └── index.html         # Frontend
├── static/
│   ├── style.css          # Styles
│   └── script.js         # Frontend logic
└── requirements.txt       # Dependencies
```

## License

MIT
