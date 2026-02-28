from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum


class Occasion(Enum):
    CASUAL = "casual"
    OFFICE = "office"
    DATE_NIGHT = "date night"
    PARTY = "party"
    FORMAL = "formal"
    VACATION = "vacation"


class Season(Enum):
    SPRING = "spring"
    SUMMER = "summer"
    FALL = "fall"
    WINTER = "winter"


class StyleProfile(Enum):
    CLASSIC = "classic"
    ROMANTIC = "romantic"
    STREETWEAR = "streetwear"
    MINIMALIST = "minimalist"
    BOHEMIAN = "bohemian"
    GLAMOROUS = "glamorous"


@dataclass
class FashionItem:
    id: str
    name: str
    category: str
    colors: List[str]
    occasions: List[str]
    seasons: List[str]
    styles: List[str]
    price: float
    emoji: str
    description: str = ""
    brand: str = ""
    tags: List[str] = field(default_factory=list)


@dataclass
class OutfitRecommendation:
    item: FashionItem
    match_score: float
    confidence: float
    reason: str
    similar_items: List[FashionItem] = field(default_factory=list)


@dataclass
class UserStyleProfile:
    style_key: str
    style_name: str
    description: str
    icon: str
    color: str
    tips: List[str]
    scores: Dict[str, float]
    confidence: float
    preferred_colors: List[str] = field(default_factory=list)
    preferred_seasons: List[str] = field(default_factory=list)


@dataclass
class ColorPalette:
    name: str
    colors: List[str]
    description: str
    palette_type: str
    harmony_type: str


class FashionCatalog:
    ITEMS: Dict[str, List[FashionItem]] = {
        "tops": [
            FashionItem(
                "t1",
                "Silk Blouse",
                "tops",
                ["ivory", "blush", "champagne"],
                ["formal", "date night", "office"],
                ["spring", "summer", "fall"],
                ["classic", "romantic", "minimalist"],
                89,
                "👚",
                "Elegant silk blouse with subtle sheen",
            ),
            FashionItem(
                "t2",
                "Oversized Blazer",
                "tops",
                ["charcoal", "navy", "camel"],
                ["office", "casual", "formal"],
                ["fall", "winter", "spring"],
                ["classic", "streetwear", "minimalist"],
                145,
                "🧥",
                "Structured oversized blazer with sharp lines",
            ),
            FashionItem(
                "t3",
                "Cropped Sweater",
                "tops",
                ["sage", "lavender", "cream"],
                ["casual", "weekend", "date night"],
                ["fall", "winter"],
                ["romantic", "streetwear", "bohemian"],
                68,
                "🧶",
                "Cozy cropped sweater with relaxed fit",
            ),
            FashionItem(
                "t4",
                "Linen Shirt",
                "tops",
                ["white", "sky blue", "sand"],
                ["casual", "vacation", "weekend"],
                ["spring", "summer"],
                ["minimalist", "classic", "bohemian"],
                72,
                "👔",
                "Breathable linen shirt for warm days",
            ),
            FashionItem(
                "t5",
                "Sequin Top",
                "tops",
                ["gold", "silver", "black"],
                ["party", "date night", "formal"],
                ["fall", "winter"],
                ["glamorous", "romantic", "streetwear"],
                110,
                "✨",
                "Sparkling sequin top for special occasions",
            ),
            FashionItem(
                "t6",
                "Cashmere Turtleneck",
                "tops",
                ["oatmeal", "charcoal", "burgundy"],
                ["office", "casual", "date night"],
                ["fall", "winter"],
                ["classic", "minimalist", "romantic"],
                195,
                "🧣",
                "Luxurious cashmere turtleneck sweater",
            ),
            FashionItem(
                "t7",
                "Denim Jacket",
                "tops",
                ["classic blue", "black", "light wash"],
                ["casual", "weekend", "vacation"],
                ["spring", "summer", "fall"],
                ["streetwear", "bohemian", "classic"],
                98,
                "🧥",
                "Classic denim jacket with vintage wash",
            ),
            FashionItem(
                "t8",
                "Wrap Top",
                "tops",
                ["emerald", "ruby", "sapphire"],
                ["date night", "formal", "office"],
                ["spring", "summer", "fall"],
                ["romantic", "classic", "glamorous"],
                76,
                "👗",
                "Flattering wrap top with adjustable fit",
            ),
        ],
        "bottoms": [
            FashionItem(
                "b1",
                "High-Waist Trousers",
                "bottoms",
                ["black", "navy", "cream"],
                ["office", "formal", "date night"],
                ["fall", "winter", "spring"],
                ["classic", "minimalist", "romantic"],
                120,
                "👖",
                "Tailored high-waist trousers",
            ),
            FashionItem(
                "b2",
                "Pleated Midi Skirt",
                "bottoms",
                ["dusty rose", "emerald", "navy"],
                ["office", "date night", "formal"],
                ["spring", "summer", "fall"],
                ["romantic", "classic", "glamorous"],
                95,
                "👗",
                "Elegant pleated midi skirt",
            ),
            FashionItem(
                "b3",
                "Wide-Leg Jeans",
                "bottoms",
                ["vintage blue", "black", "white"],
                ["casual", "weekend", "vacation"],
                ["spring", "summer", "fall"],
                ["streetwear", "bohemian", "minimalist"],
                88,
                "👖",
                "Comfortable wide-leg denim",
            ),
            FashionItem(
                "b4",
                "Leather Pants",
                "bottoms",
                ["black", "burgundy", "forest green"],
                ["party", "date night", "casual"],
                ["fall", "winter"],
                ["streetwear", "glamorous", "minimalist"],
                210,
                "👖",
                "Sleek leather pants for bold looks",
            ),
            FashionItem(
                "b5",
                "Linen Palazzo Pants",
                "bottoms",
                ["white", "sand", "olive"],
                ["vacation", "casual", "weekend"],
                ["spring", "summer"],
                ["bohemian", "minimalist", "romantic"],
                85,
                "👖",
                "Flowing linen palazzo pants",
            ),
            FashionItem(
                "b6",
                "Tailored Shorts",
                "bottoms",
                ["khaki", "navy", "white"],
                ["casual", "vacation", "weekend"],
                ["spring", "summer"],
                ["classic", "minimalist", "streetwear"],
                65,
                "🩳",
                "Polished tailored shorts",
            ),
        ],
        "dresses": [
            FashionItem(
                "d1",
                "Slip Dress",
                "dresses",
                ["champagne", "black", "emerald"],
                ["date night", "party", "formal"],
                ["spring", "summer", "fall"],
                ["romantic", "minimalist", "glamorous"],
                135,
                "👗",
                "Classic silk slip dress",
            ),
            FashionItem(
                "d2",
                "Shirt Dress",
                "dresses",
                ["white", "stripe", "khaki"],
                ["office", "casual", "weekend"],
                ["spring", "summer"],
                ["classic", "minimalist", "bohemian"],
                98,
                "👗",
                "Versatile shirt dress",
            ),
            FashionItem(
                "d3",
                "Maxi Wrap Dress",
                "dresses",
                ["floral", "solid navy", "terracotta"],
                ["vacation", "date night", "casual"],
                ["spring", "summer"],
                ["bohemian", "romantic", "classic"],
                125,
                "👗",
                "Flowing maxi wrap dress",
            ),
            FashionItem(
                "d4",
                "Cocktail Dress",
                "dresses",
                ["red", "black", "royal blue"],
                ["party", "formal", "date night"],
                ["fall", "winter", "spring"],
                ["glamorous", "classic", "romantic"],
                175,
                "👗",
                "Elegant cocktail dress",
            ),
        ],
        "accessories": [
            FashionItem(
                "a1",
                "Statement Earrings",
                "accessories",
                ["gold", "silver", "rose gold"],
                ["party", "date night", "formal"],
                ["all"],
                ["glamorous", "romantic", "bohemian"],
                48,
                "💎",
                "Bold statement earrings",
            ),
            FashionItem(
                "a2",
                "Leather Belt",
                "accessories",
                ["tan", "black", "burgundy"],
                ["office", "casual", "formal"],
                ["all"],
                ["classic", "minimalist", "streetwear"],
                55,
                "👜",
                "Quality leather belt",
            ),
            FashionItem(
                "a3",
                "Silk Scarf",
                "accessories",
                ["printed", "solid", "ombre"],
                ["office", "casual", "vacation"],
                ["spring", "fall"],
                ["classic", "romantic", "bohemian"],
                65,
                "🧣",
                "Luxurious silk scarf",
            ),
            FashionItem(
                "a4",
                "Crossbody Bag",
                "accessories",
                ["black", "tan", "olive"],
                ["casual", "weekend", "vacation"],
                ["all"],
                ["minimalist", "streetwear", "classic"],
                120,
                "👜",
                "Practical crossbody bag",
            ),
            FashionItem(
                "a5",
                "Ankle Boots",
                "accessories",
                ["black", "brown", "suede tan"],
                ["casual", "office", "date night"],
                ["fall", "winter"],
                ["streetwear", "classic", "minimalist"],
                165,
                "👢",
                "Stylish ankle boots",
            ),
            FashionItem(
                "a6",
                "Strappy Heels",
                "accessories",
                ["nude", "black", "metallic"],
                ["party", "formal", "date night"],
                ["spring", "summer"],
                ["glamorous", "romantic", "classic"],
                140,
                "👠",
                "Elegant strappy heels",
            ),
        ],
    }

    STYLE_PROFILES: Dict[str, UserStyleProfile] = {
        "classic": UserStyleProfile(
            style_key="classic",
            style_name="Classic Elegance",
            description="You gravitate toward timeless pieces that never go out of style. Think tailored blazers, crisp button-downs, and perfectly fitted trousers. Your wardrobe is a capsule of quality over quantity.",
            icon="👔",
            color="#2C3E50",
            tips=[
                "Invest in a perfectly tailored blazer",
                "Build a capsule wardrobe with neutral tones",
                "Choose quality fabrics like cashmere and silk",
                "Accessorize with a classic watch and leather goods",
            ],
            scores={},
            confidence=0.0,
        ),
        "romantic": UserStyleProfile(
            style_key="romantic",
            style_name="Romantic Dreamer",
            description="Soft fabrics, flowing silhouettes, and delicate details define your style. You love florals, pastels, and pieces that feel feminine and graceful.",
            icon="🌸",
            color="#E8A0BF",
            tips=[
                "Embrace wrap dresses and flowy skirts",
                "Layer with soft cardigans and light fabrics",
                "Choose jewelry with delicate, intricate designs",
                "Incorporate soft color palettes with blush and lavender",
            ],
            scores={},
            confidence=0.0,
        ),
        "streetwear": UserStyleProfile(
            style_key="streetwear",
            style_name="Street Style Icon",
            description="Bold, edgy, and unapologetically cool. You mix high and low fashion effortlessly, love sneakers, and aren't afraid of a statement piece.",
            icon="🔥",
            color="#E74C3C",
            tips=[
                "Invest in premium sneakers as statement pieces",
                "Layer oversized pieces with fitted items",
                "Mix textures — denim, leather, and cotton",
                "Don't be afraid of bold graphic prints",
            ],
            scores={},
            confidence=0.0,
        ),
        "minimalist": UserStyleProfile(
            style_key="minimalist",
            style_name="Modern Minimalist",
            description="Less is more. You believe in clean lines, neutral palettes, and intentional dressing. Every piece in your wardrobe serves a purpose.",
            icon="◻️",
            color="#95A5A6",
            tips=[
                "Stick to a refined color palette of 3-4 tones",
                "Choose architectural and structured silhouettes",
                "Invest in one statement piece per outfit",
                "Focus on impeccable fit above all else",
            ],
            scores={},
            confidence=0.0,
        ),
        "bohemian": UserStyleProfile(
            style_key="bohemian",
            style_name="Bohemian Spirit",
            description="Free-spirited and artistic, your style is a mix of textures, patterns, and earthy tones. You love vintage finds and handmade pieces.",
            icon="🌿",
            color="#27AE60",
            tips=[
                "Layer with kimonos, vests, and long cardigans",
                "Mix and match patterns fearlessly",
                "Incorporate natural materials and artisan jewelry",
                "Embrace earthy tones with pops of turquoise and coral",
            ],
            scores={},
            confidence=0.0,
        ),
        "glamorous": UserStyleProfile(
            style_key="glamorous",
            style_name="Glamour Queen",
            description="You dress to impress — always. Sequins, bold colors, and show-stopping silhouettes are your go-to. Every entrance is a grand one.",
            icon="👑",
            color="#F39C12",
            tips=[
                "Invest in statement dresses and jumpsuits",
                "Go bold with metallics, sequins, and jewel tones",
                "Choose dramatic accessories — oversized earrings, clutches",
                "Confidence is your best accessory — own it",
            ],
            scores={},
            confidence=0.0,
        ),
    }

    TRENDING_LOOKS = [
        {
            "title": "Quiet Luxury",
            "desc": "Understated elegance with premium fabrics and neutral tones",
            "tags": ["minimalist", "classic"],
            "emoji": "🤍",
            "trend_score": 98,
        },
        {
            "title": "Coastal Grandmother",
            "desc": "Relaxed linen, soft blues, and effortless seaside charm",
            "tags": ["classic", "bohemian"],
            "emoji": "🐚",
            "trend_score": 92,
        },
        {
            "title": "Dark Academia",
            "desc": "Scholarly chic with tweed, plaid, and rich earth tones",
            "tags": ["classic", "romantic"],
            "emoji": "📚",
            "trend_score": 89,
        },
        {
            "title": "Y2K Revival",
            "desc": "Nostalgic 2000s fashion with bold colors and playful silhouettes",
            "tags": ["streetwear", "glamorous"],
            "emoji": "💿",
            "trend_score": 95,
        },
        {
            "title": "Cottagecore",
            "desc": "Whimsical, pastoral fashion with florals and vintage charm",
            "tags": ["romantic", "bohemian"],
            "emoji": "🌻",
            "trend_score": 87,
        },
        {
            "title": "Power Dressing",
            "desc": "Structured blazers, sharp tailoring, and commanding presence",
            "tags": ["classic", "glamorous"],
            "emoji": "💼",
            "trend_score": 91,
        },
        {
            "title": "Ethereal Goth",
            "desc": "Dark romance meets flowing fabrics and dramatic silhouettes",
            "tags": ["romantic", "streetwear"],
            "emoji": "🖤",
            "trend_score": 85,
        },
        {
            "title": "Sustainable Chic",
            "desc": "Eco-conscious fashion with organic fabrics and timeless design",
            "tags": ["minimalist", "bohemian"],
            "emoji": "♻️",
            "trend_score": 94,
        },
    ]

    @classmethod
    def get_all_items(cls) -> List[FashionItem]:
        items = []
        for category_items in cls.ITEMS.values():
            items.extend(category_items)
        return items

    @classmethod
    def get_items_by_category(cls, category: str) -> List[FashionItem]:
        return cls.ITEMS.get(category, [])

    @classmethod
    def get_item_by_id(cls, item_id: str) -> Optional[FashionItem]:
        for items in cls.ITEMS.values():
            for item in items:
                if item.id == item_id:
                    return item
        return None
