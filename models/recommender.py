import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler
from typing import List, Dict, Tuple, Optional
import colorsys
import random

from models import FashionCatalog, FashionItem, UserStyleProfile, OutfitRecommendation


class ColorAnalyzer:
    HEX_TO_NAMES = {
        "#FF6B6B": "coral",
        "#FFA07A": "salmon",
        "#FFD93D": "gold",
        "#F4845F": "peach",
        "#C73E1D": "rust",
        "#4ECDC4": "teal",
        "#45B7D1": "sky",
        "#96CEB4": "sage",
        "#6C5CE7": "purple",
        "#A8E6CF": "mint",
        "#D4A574": "tan",
        "#8B7355": "brown",
        "#6B8E23": "olive",
        "#CD853F": "peru",
        "#BC8F8F": "rose",
        "#9B59B6": "violet",
        "#2980B9": "azure",
        "#16A085": "emerald",
        "#C0392B": "crimson",
        "#F39C12": "amber",
        "#FFB3BA": "pink",
        "#BAFFC9": "mint",
        "#BAE1FF": "lavender",
        "#E8BAFF": "lilac",
        "#FFFFBA": "cream",
        "#2C3E50": "charcoal",
        "#596275": "slate",
        "#8395A7": "silver",
        "#C8D6E5": "fog",
        "#F5F6FA": "white",
    }

    WARM_COLORS = [
        "coral",
        "salmon",
        "gold",
        "peach",
        "rust",
        "amber",
        "tan",
        "peru",
        "cream",
    ]
    COOL_COLORS = [
        "teal",
        "sky",
        "sage",
        "purple",
        "mint",
        "violet",
        "azure",
        "emerald",
        "lavender",
    ]
    NEUTRAL_COLORS = ["charcoal", "slate", "silver", "fog", "white", "brown", "olive"]

    @staticmethod
    def hex_to_hsv(hex_color: str) -> Tuple[float, float, float]:
        hex_color = hex_color.lstrip("#")
        r, g, b = (
            int(hex_color[0:2], 16) / 255,
            int(hex_color[2:4], 16) / 255,
            int(hex_color[4:6], 16) / 255,
        )
        return colorsys.rgb_to_hsv(r, g, b)

    @staticmethod
    def get_color_temperature(hex_color: str) -> str:
        h, s, v = ColorAnalyzer.hex_to_hsv(hex_color)
        if s < 0.15:
            return "neutral"
        if 0 <= h < 0.17 or h >= 0.83:
            return "warm"
        return "cool"

    @staticmethod
    def generate_complementary(hex_color: str) -> List[str]:
        h, s, v = ColorAnalyzer.hex_to_hsv(hex_color)
        colors = [hex_color]
        comp_h = (h + 0.5) % 1.0
        r, g, b = colorsys.hsv_to_rgb(comp_h, s, v)
        colors.append(f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}")
        for offset in [0.083, -0.083, 0.333]:
            new_h = (h + offset) % 1.0
            r, g, b = colorsys.hsv_to_rgb(new_h, s, v)
            colors.append(f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}")
        return colors

    @staticmethod
    def generate_triadic(hex_color: str) -> List[str]:
        h, s, v = ColorAnalyzer.hex_to_hsv(hex_color)
        colors = [hex_color]
        for offset in [0.333, 0.667]:
            new_h = (h + offset) % 1.0
            r, g, b = colorsys.hsv_to_rgb(new_h, s, v)
            colors.append(f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}")
        return colors

    @staticmethod
    def generate_analogous(hex_color: str) -> List[str]:
        h, s, v = ColorAnalyzer.hex_to_hsv(hex_color)
        colors = []
        for offset in [-0.083, 0, 0.083]:
            new_h = (h + offset) % 1.0
            r, g, b = colorsys.hsv_to_rgb(new_h, s, v)
            colors.append(f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}")
        return colors

    @staticmethod
    def calculate_color_similarity(color1: str, color2: str) -> float:
        h1, s1, v1 = ColorAnalyzer.hex_to_hsv(color1)
        h2, s2, v2 = ColorAnalyzer.hex_to_hsv(color2)
        h_diff = min(abs(h1 - h2), 1 - abs(h1 - h2))
        s_diff = abs(s1 - s2)
        v_diff = abs(v1 - v2)
        return 1 - (h_diff * 0.5 + s_diff * 0.3 + v_diff * 0.2)


class StyleAnalyzer:
    STYLE_KEYWORDS = {
        "classic": [
            "tailored",
            "timeless",
            "structured",
            "polished",
            "elegant",
            "crisp",
            "fitted",
        ],
        "romantic": [
            "flowing",
            "soft",
            "delicate",
            "feminine",
            "floral",
            "pastel",
            "lace",
        ],
        "streetwear": [
            "edgy",
            "bold",
            "graphic",
            "oversized",
            "sneakers",
            "statement",
            "urban",
        ],
        "minimalist": [
            "clean",
            "neutral",
            "simple",
            "architectural",
            "monochrome",
            "intentional",
        ],
        "bohemian": [
            "eclectic",
            "pattern",
            "layered",
            "vintage",
            "artisan",
            "earthy",
            "mixed",
        ],
        "glamorous": [
            "sparkle",
            "bold",
            "sequin",
            "jewel",
            "metallic",
            "dramatic",
            "luxe",
        ],
    }

    @staticmethod
    def analyze_style_preference(
        answers: Dict[str, str],
    ) -> Tuple[str, Dict[str, float], float]:
        style_scores = {style: 0.0 for style in StyleAnalyzer.STYLE_KEYWORDS.keys()}

        style_mapping = {
            "q1": {"a": "classic", "b": "streetwear", "c": "romantic", "d": "bohemian"},
            "q2": {
                "a": "minimalist",
                "b": "glamorous",
                "c": "romantic",
                "d": "streetwear",
            },
            "q3": {
                "a": "classic",
                "b": "bohemian",
                "c": "glamorous",
                "d": "minimalist",
            },
            "q4": {
                "a": "romantic",
                "b": "streetwear",
                "c": "classic",
                "d": "glamorous",
            },
            "q5": {
                "a": "minimalist",
                "b": "bohemian",
                "c": "glamorous",
                "d": "classic",
            },
        }

        for question, answer in answers.items():
            if question in style_mapping and answer in style_mapping[question]:
                matched_style = style_mapping[question][answer]
                style_scores[matched_style] += 1.0

        total = len(answers) if answers else 1
        style_scores = {k: (v / total) * 100 for k, v in style_scores.items()}

        dominant_style = max(style_scores, key=style_scores.get)
        confidence = style_scores[dominant_style]

        return dominant_style, style_scores, confidence


class ContentBasedRecommender:
    def __init__(self):
        self.items = FashionCatalog.get_all_items()
        self.vectorizer = TfidfVectorizer(
            stop_words="english", ngram_range=(1, 2), max_features=500
        )
        self.item_vectors = None
        self._build_feature_matrix()

    def _build_feature_matrix(self):
        item_texts = []
        for item in self.items:
            features = [
                item.name,
                item.description,
                item.category,
                " ".join(item.colors),
                " ".join(item.occasions),
                " ".join(item.seasons),
                " ".join(item.styles),
                " ".join(item.tags),
            ]
            item_texts.append(" ".join(features))

        self.item_vectors = self.vectorizer.fit_transform(item_texts)

    def get_similar_items(
        self, item_id: str, n: int = 5
    ) -> List[Tuple[FashionItem, float]]:
        item = FashionCatalog.get_item_by_id(item_id)
        if not item:
            return []

        features = [
            item.name,
            item.description,
            item.category,
            " ".join(item.colors),
            " ".join(item.occasions),
            " ".join(item.seasons),
            " ".join(item.styles),
        ]
        query_vector = self.vectorizer.transform([" ".join(features)])

        similarities = cosine_similarity(query_vector, self.item_vectors)[0]

        item_indices = np.argsort(similarities)[::-1]
        results = []
        for idx in item_indices:
            if self.items[idx].id != item_id:
                results.append((self.items[idx], float(similarities[idx])))
                if len(results) >= n:
                    break

        return results

    def recommend_by_preferences(
        self, occasion: str, style: str, season: str, top_k: int = 10
    ) -> List[OutfitRecommendation]:
        preferences = f"{occasion} {style} {season}"
        query_vector = self.vectorizer.transform([preferences])

        similarities = cosine_similarity(query_vector, self.item_vectors)[0]

        scored_items = []
        for i, item in enumerate(self.items):
            score = similarities[i]

            occasion_bonus = (
                1.2 if occasion.lower() in [o.lower() for o in item.occasions] else 1.0
            )
            style_bonus = (
                1.3 if style.lower() in [s.lower() for s in item.styles] else 1.0
            )
            season_bonus = (
                1.1
                if season.lower() in [s.lower() for s in item.seasons]
                or "all" in item.seasons
                else 1.0
            )

            final_score = score * occasion_bonus * style_bonus * season_bonus

            scored_items.append((item, final_score, score))

        scored_items.sort(key=lambda x: x[1], reverse=True)

        recommendations = []
        for item, final_score, base_score in scored_items[:top_k]:
            confidence = min(base_score * 100, 100)
            reason = self._generate_reason(item, occasion, style, season)
            similar = self.get_similar_items(item.id, n=3)

            rec = OutfitRecommendation(
                item=item,
                match_score=min(final_score * 100, 100),
                confidence=confidence,
                reason=reason,
                similar_items=[s[0] for s in similar],
            )
            recommendations.append(rec)

        return recommendations

    def _generate_reason(
        self, item: FashionItem, occasion: str, style: str, season: str
    ) -> str:
        reasons = []
        if occasion.lower() in [o.lower() for o in item.occasions]:
            reasons.append(f"Perfect for {occasion}")
        if style.lower() in [s.lower() for s in item.styles]:
            reasons.append(f"matches your {style} aesthetic")
        if season.lower() in [s.lower() for s in item.seasons]:
            reasons.append(f"ideal for {season}")

        if not reasons:
            return "A versatile piece that works beautifully in many settings."

        return ". ".join(reasons) + "."


class OutfitGenerator:
    def __init__(self, recommender: ContentBasedRecommender):
        self.recommender = recommender

    def generate_complete_outfit(
        self, occasion: str, style: str, season: str, budget: Optional[float] = None
    ) -> Dict:
        recommendations = self.recommender.recommend_by_preferences(
            occasion, style, season, top_k=20
        )

        outfit = {
            "top": None,
            "bottom": None,
            "dress": None,
            "accessory": None,
            "total_price": 0,
        }

        category_preference = self._determine_category_preference(occasion, style)

        for rec in recommendations:
            item = rec.item

            if budget and item.price > budget:
                continue

            if (
                category_preference == "dress"
                and item.category == "dresses"
                and not outfit["dress"]
            ):
                outfit["dress"] = self._serialize_recommendation(rec)
                outfit["total_price"] += item.price
            elif category_preference == " separates":
                if item.category == "tops" and not outfit["top"]:
                    outfit["top"] = self._serialize_recommendation(rec)
                    outfit["total_price"] += item.price
                elif item.category == "bottoms" and not outfit["bottom"]:
                    outfit["bottom"] = self._serialize_recommendation(rec)
                    outfit["total_price"] += item.price
            elif item.category == "accessories" and not outfit["accessory"]:
                outfit["accessory"] = self._serialize_recommendation(rec)
                outfit["total_price"] += item.price

        if outfit["top"] and not outfit["bottom"]:
            for rec in recommendations:
                if rec.item.category == "bottoms" and rec.item.price <= (budget or 200):
                    outfit["bottom"] = self._serialize_recommendation(rec)
                    outfit["total_price"] += rec.item.price
                    break

        if outfit["bottom"] and not outfit["top"]:
            for rec in recommendations:
                if rec.item.category == "tops" and rec.item.price <= (budget or 200):
                    outfit["top"] = self._serialize_recommendation(rec)
                    outfit["total_price"] += rec.item.price
                    break

        return outfit

    def _determine_category_preference(self, occasion: str, style: str) -> str:
        formal_occasions = ["formal", "date night", "party", "office"]
        casual_styles = ["streetwear", "bohemian", "minimalist"]

        if occasion.lower() in formal_occasions:
            return "dress" if random.random() > 0.5 else " separates"
        if style.lower() in casual_styles:
            return " separates"
        return " separates" if random.random() > 0.3 else "dress"

    def _serialize_recommendation(self, rec: OutfitRecommendation) -> Dict:
        return {
            "id": rec.item.id,
            "name": rec.item.name,
            "category": rec.item.category,
            "colors": rec.item.colors,
            "price": rec.item.price,
            "emoji": rec.item.emoji,
            "match_score": round(rec.match_score, 1),
            "confidence": round(rec.confidence, 1),
            "reason": rec.reason,
        }


class StyleRecommender:
    def __init__(self):
        self.style_analyzer = StyleAnalyzer()
        self.content_recommender = ContentBasedRecommender()
        self.outfit_generator = OutfitGenerator(self.content_recommender)

    def analyze_style(self, answers: Dict[str, str]) -> Dict:
        dominant_style, scores, confidence = (
            self.style_analyzer.analyze_style_preference(answers)
        )

        profile = FashionCatalog.STYLE_PROFILES.get(dominant_style)
        if not profile:
            return {"success": False, "error": "Style profile not found"}

        return {
            "success": True,
            "style_key": dominant_style,
            "profile": {
                "style_key": profile.style_key,
                "style_name": profile.style_name,
                "description": profile.description,
                "icon": profile.icon,
                "color": profile.color,
                "tips": profile.tips,
            },
            "scores": scores,
            "confidence": round(confidence, 1),
        }

    def get_outfit_recommendations(
        self, occasion: str, style: str, season: str, budget: Optional[float] = None
    ) -> Dict:
        outfit = self.outfit_generator.generate_complete_outfit(
            occasion, style, season, budget
        )

        individual_recs = self.content_recommender.recommend_by_preferences(
            occasion, style, season, top_k=8
        )

        return {
            "success": True,
            "occasion": occasion,
            "style": style,
            "season": season,
            "outfit": outfit,
            "recommendations": [
                {
                    "category": rec.item.category,
                    "item": rec.item.name,
                    "colors": rec.item.colors,
                    "price": rec.item.price,
                    "emoji": rec.item.emoji,
                    "match_score": round(rec.match_score, 1),
                    "reason": rec.reason,
                }
                for rec in individual_recs
            ],
            "ai_note": f"ML-curated outfit combining {style} aesthetics with {occasion} appropriateness for {season}.",
        }

    def get_color_palette(
        self, palette_type: Optional[str] = None, custom_color: Optional[str] = None
    ) -> Dict:
        if custom_color:
            colors = ColorAnalyzer.generate_complementary(custom_color)
            return {
                "success": True,
                "name": "Custom Palette",
                "colors": colors,
                "description": f"Complementary palette generated from {custom_color}",
                "harmony": "complementary",
            }

        palettes = {
            "warm": {
                "name": "Warm Sunset",
                "colors": ["#FF6B6B", "#FFA07A", "#FFD93D", "#F4845F", "#C73E1D"],
                "description": "Rich, warm tones that evoke confidence and energy",
            },
            "cool": {
                "name": "Ocean Breeze",
                "colors": ["#4ECDC4", "#45B7D1", "#96CEB4", "#6C5CE7", "#A8E6CF"],
                "description": "Cool, calming hues for a sophisticated and serene look",
            },
            "earth": {
                "name": "Earthy Harvest",
                "colors": ["#D4A574", "#8B7355", "#6B8E23", "#CD853F", "#BC8F8F"],
                "description": "Natural, grounded tones inspired by the earth",
            },
            "jewel": {
                "name": "Jewel Tones",
                "colors": ["#9B59B6", "#2980B9", "#16A085", "#C0392B", "#F39C12"],
                "description": "Deep, saturated colors that radiate luxury and opulence",
            },
            "pastel": {
                "name": "Pastel Dream",
                "colors": ["#FFB3BA", "#BAFFC9", "#BAE1FF", "#E8BAFF", "#FFFFBA"],
                "description": "Soft, delicate colors for a gentle and feminine aesthetic",
            },
            "monochrome": {
                "name": "Monochrome Edge",
                "colors": ["#2C3E50", "#596275", "#8395A7", "#C8D6E5", "#F5F6FA"],
                "description": "Sophisticated grayscale palette for a modern, chic look",
            },
        }

        palette = palettes.get(palette_type or "warm", palettes["warm"])
        return {"success": True, **palette}


style_recommender = StyleRecommender()
