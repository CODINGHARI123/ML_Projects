"""
Crop information database with growing conditions, descriptions, and visual data.
"""

CROP_INFO = {
    "rice": {
        "emoji": "🌾",
        "scientific_name": "Oryza sativa",
        "family": "Poaceae",
        "season": "Kharif (Jun–Nov)",
        "water_requirement": "Very High (1200–2000 mm)",
        "temperature_range": "20–35°C",
        "soil_type": "Clayey, loamy (waterlogged)",
        "ph_range": "5.5–7.0",
        "nitrogen": "80–120 kg/ha",
        "phosphorus": "40–60 kg/ha",
        "potassium": "40–60 kg/ha",
        "description": (
            "Rice is one of the world's most important staple crops, feeding more than half "
            "of the global population. It thrives in warm, humid climates and requires "
            "abundant water, typically grown in flooded paddy fields."
        ),
        "uses": "Staple food, rice flour, rice bran oil, biofuel",
        "color_start": "#F5DEB3",
        "color_end": "#DAA520",
        "text_color": "#5D4037",
    },
    "maize": {
        "emoji": "🌽",
        "scientific_name": "Zea mays",
        "family": "Poaceae",
        "season": "Kharif & Rabi",
        "water_requirement": "Medium (500–800 mm)",
        "temperature_range": "18–32°C",
        "soil_type": "Well-drained loamy",
        "ph_range": "5.8–7.0",
        "nitrogen": "120–180 kg/ha",
        "phosphorus": "60–80 kg/ha",
        "potassium": "40–60 kg/ha",
        "description": (
            "Maize (corn) is a versatile cereal crop used for food, animal feed, and industrial "
            "purposes. It is one of the highest-yielding grains and adaptable to various "
            "climatic conditions worldwide."
        ),
        "uses": "Food, animal feed, popcorn, starch, biofuel, sweeteners",
        "color_start": "#FFD700",
        "color_end": "#FFA500",
        "text_color": "#5D4037",
    },
    "chickpea": {
        "emoji": "🫘",
        "scientific_name": "Cicer arietinum",
        "family": "Fabaceae",
        "season": "Rabi (Oct–Mar)",
        "water_requirement": "Low (300–500 mm)",
        "temperature_range": "10–29°C",
        "soil_type": "Sandy loam to clay loam",
        "ph_range": "6.0–8.0",
        "nitrogen": "20–40 kg/ha",
        "phosphorus": "40–60 kg/ha",
        "potassium": "20–40 kg/ha",
        "description": (
            "Chickpeas are a protein-rich legume crop popular across South Asia, the Middle East, "
            "and the Mediterranean. They fix atmospheric nitrogen, improving soil fertility "
            "and reducing the need for chemical fertilizers."
        ),
        "uses": "Dal, hummus, flour (besan), snacks, animal feed",
        "color_start": "#DEB887",
        "color_end": "#CD853F",
        "text_color": "#3E2723",
    },
    "kidneybeans": {
        "emoji": "🫘",
        "scientific_name": "Phaseolus vulgaris",
        "family": "Fabaceae",
        "season": "Kharif (Jun–Oct)",
        "water_requirement": "Medium (300–600 mm)",
        "temperature_range": "16–24°C",
        "soil_type": "Sandy loam to clay loam",
        "ph_range": "6.0–7.5",
        "nitrogen": "20–40 kg/ha",
        "phosphorus": "60–80 kg/ha",
        "potassium": "40–60 kg/ha",
        "description": (
            "Kidney beans are a common legume crop rich in protein, fiber, and essential minerals. "
            "They are widely consumed globally and play a key role in vegetarian diets as "
            "an excellent source of plant-based protein."
        ),
        "uses": "Rajma curry, soups, salads, protein supplements",
        "color_start": "#C62828",
        "color_end": "#8B0000",
        "text_color": "#FFCDD2",
    },
    "pigeonpeas": {
        "emoji": "🫘",
        "scientific_name": "Cajanus cajan",
        "family": "Fabaceae",
        "season": "Kharif (Jun–Nov)",
        "water_requirement": "Low–Medium (600–1000 mm)",
        "temperature_range": "18–30°C",
        "soil_type": "Sandy loam, well-drained",
        "ph_range": "5.5–7.0",
        "nitrogen": "20–40 kg/ha",
        "phosphorus": "40–60 kg/ha",
        "potassium": "20–40 kg/ha",
        "description": (
            "Pigeon peas (Tur/Arhar) are drought-tolerant legumes widely grown in tropical regions. "
            "They fix atmospheric nitrogen and are a major source of plant protein in India "
            "and sub-Saharan Africa."
        ),
        "uses": "Dal (toor dal), soups, animal feed",
        "color_start": "#8D6E63",
        "color_end": "#6D4C41",
        "text_color": "#FBE9E7",
    },
    "mothbeans": {
        "emoji": "🫘",
        "scientific_name": "Vigna aconitifolia",
        "family": "Fabaceae",
        "season": "Kharif (Jun–Sep)",
        "water_requirement": "Very Low (200–350 mm)",
        "temperature_range": "24–38°C",
        "soil_type": "Sandy loam, drought-resistant",
        "ph_range": "7.0–8.0",
        "nitrogen": "15–30 kg/ha",
        "phosphorus": "20–40 kg/ha",
        "potassium": "15–30 kg/ha",
        "description": (
            "Moth beans are an extremely drought-tolerant legume crop native to India. They thrive "
            "in arid and semi-arid conditions where other crops fail, making them vital for "
            "food security in dryland regions."
        ),
        "uses": "Dal, sprouts, flour, animal feed",
        "color_start": "#D7CCC8",
        "color_end": "#A1887F",
        "text_color": "#3E2723",
    },
    "mungbean": {
        "emoji": "🌿",
        "scientific_name": "Vigna radiata",
        "family": "Fabaceae",
        "season": "Kharif & Zaid",
        "water_requirement": "Low (300–500 mm)",
        "temperature_range": "25–35°C",
        "soil_type": "Loamy, well-drained",
        "ph_range": "6.0–7.5",
        "nitrogen": "15–30 kg/ha",
        "phosphorus": "40–60 kg/ha",
        "potassium": "20–40 kg/ha",
        "description": (
            "Mung beans (green gram) are fast-growing, nutrient-rich legumes widely grown across "
            "Asia. They mature quickly (60–90 days) and are highly valued for their sprouts, "
            "dal, and noodle production."
        ),
        "uses": "Dal, sprouts (bean sprouts), noodles, flour",
        "color_start": "#66BB6A",
        "color_end": "#2E7D32",
        "text_color": "#E8F5E9",
    },
    "blackgram": {
        "emoji": "🫘",
        "scientific_name": "Vigna mungo",
        "family": "Fabaceae",
        "season": "Kharif & Rabi",
        "water_requirement": "Low–Medium (300–500 mm)",
        "temperature_range": "25–35°C",
        "soil_type": "Sandy loam to heavy clay",
        "ph_range": "5.5–7.0",
        "nitrogen": "20–30 kg/ha",
        "phosphorus": "40–60 kg/ha",
        "potassium": "20–40 kg/ha",
        "description": (
            "Black gram (urad dal) is a highly nutritious legume rich in protein and minerals. "
            "It is a key ingredient in many traditional South Indian dishes like idli and dosa, "
            "and is prized for its high protein content."
        ),
        "uses": "Urad dal, idli/dosa batter, papad, desserts",
        "color_start": "#424242",
        "color_end": "#212121",
        "text_color": "#F5F5F5",
    },
    "lentil": {
        "emoji": "🫘",
        "scientific_name": "Lens culinaris",
        "family": "Fabaceae",
        "season": "Rabi (Oct–Mar)",
        "water_requirement": "Low (300–400 mm)",
        "temperature_range": "15–25°C",
        "soil_type": "Sandy loam to clay loam",
        "ph_range": "6.0–8.0",
        "nitrogen": "15–30 kg/ha",
        "phosphorus": "40–60 kg/ha",
        "potassium": "20–40 kg/ha",
        "description": (
            "Lentils are one of the oldest cultivated legumes, grown for over 8,000 years. "
            "They are a nutritional powerhouse packed with protein, fiber, and iron, "
            "making them essential in vegetarian and vegan diets globally."
        ),
        "uses": "Dal, soups, salads, flour, animal feed",
        "color_start": "#BCAAA4",
        "color_end": "#795548",
        "text_color": "#3E2723",
    },
    "pomegranate": {
        "emoji": "🍎",
        "scientific_name": "Punica granatum",
        "family": "Lythraceae",
        "season": "Year-round (subtropical)",
        "water_requirement": "Medium (500–800 mm)",
        "temperature_range": "18–38°C",
        "soil_type": "Deep loamy, slightly alkaline",
        "ph_range": "5.5–7.5",
        "nitrogen": "50–80 kg/ha",
        "phosphorus": "30–60 kg/ha",
        "potassium": "50–100 kg/ha",
        "description": (
            "Pomegranate is a drought-tolerant fruit crop prized for its jewel-like seeds "
            "bursting with antioxidants. Rich in vitamin C, potassium, and polyphenols, "
            "it has been cultivated for thousands of years across Asia and the Mediterranean."
        ),
        "uses": "Fresh fruit, juice, wine, cosmetics, traditional medicine",
        "color_start": "#E91E63",
        "color_end": "#880E4F",
        "text_color": "#FCE4EC",
    },
    "banana": {
        "emoji": "🍌",
        "scientific_name": "Musa spp.",
        "family": "Musaceae",
        "season": "Year-round (tropical)",
        "water_requirement": "High (1200–2200 mm)",
        "temperature_range": "26–30°C",
        "soil_type": "Rich loamy, well-drained",
        "ph_range": "6.0–7.5",
        "nitrogen": "200–300 kg/ha",
        "phosphorus": "40–80 kg/ha",
        "potassium": "200–400 kg/ha",
        "description": (
            "Banana is the world's most popular fruit, grown in more than 150 countries. "
            "It is a rapid-growing tropical crop that provides instant energy and is rich "
            "in potassium, vitamin B6, and dietary fiber."
        ),
        "uses": "Fresh fruit, chips, flour, banana bread, animal feed",
        "color_start": "#FFE135",
        "color_end": "#FFA000",
        "text_color": "#5D4037",
    },
    "mango": {
        "emoji": "🥭",
        "scientific_name": "Mangifera indica",
        "family": "Anacardiaceae",
        "season": "Summer (Mar–Jul)",
        "water_requirement": "Medium–High (750–2500 mm)",
        "temperature_range": "24–30°C",
        "soil_type": "Deep, well-drained alluvial",
        "ph_range": "5.5–7.5",
        "nitrogen": "100–200 kg/ha",
        "phosphorus": "50–100 kg/ha",
        "potassium": "100–200 kg/ha",
        "description": (
            "Mango is called the 'King of Fruits' and India is the world's largest producer. "
            "It thrives in tropical and subtropical climates and is celebrated for its "
            "unique sweet flavor, fragrance, and high nutritional value."
        ),
        "uses": "Fresh fruit, juice, pickles (aam ka achar), dried mango, ice cream",
        "color_start": "#FF9800",
        "color_end": "#E65100",
        "text_color": "#FFF8E1",
    },
    "grapes": {
        "emoji": "🍇",
        "scientific_name": "Vitis vinifera",
        "family": "Vitaceae",
        "season": "Winter–Spring (Nov–May)",
        "water_requirement": "Medium (500–800 mm)",
        "temperature_range": "15–30°C",
        "soil_type": "Well-drained sandy loam",
        "ph_range": "6.0–7.5",
        "nitrogen": "40–80 kg/ha",
        "phosphorus": "30–60 kg/ha",
        "potassium": "80–150 kg/ha",
        "description": (
            "Grapes have been cultivated for over 8,000 years and are one of the world's "
            "most economically important fruit crops. They grow on woody vines and are "
            "essential for wine production, fresh consumption, and raisin production."
        ),
        "uses": "Fresh fruit, wine, juice, raisins, jam, vinegar",
        "color_start": "#9C27B0",
        "color_end": "#4A148C",
        "text_color": "#F3E5F5",
    },
    "watermelon": {
        "emoji": "🍉",
        "scientific_name": "Citrullus lanatus",
        "family": "Cucurbitaceae",
        "season": "Summer (Mar–Jun)",
        "water_requirement": "Medium (400–600 mm)",
        "temperature_range": "22–35°C",
        "soil_type": "Sandy loam, well-drained",
        "ph_range": "6.0–7.0",
        "nitrogen": "80–120 kg/ha",
        "phosphorus": "40–80 kg/ha",
        "potassium": "60–100 kg/ha",
        "description": (
            "Watermelon is a warm-season crop containing 92% water, making it highly refreshing "
            "in hot weather. It is rich in lycopene, vitamin A, and vitamin C. "
            "China produces nearly 70% of the world's watermelons."
        ),
        "uses": "Fresh fruit, juice, pickled rind, seeds (snack)",
        "color_start": "#4CAF50",
        "color_end": "#1B5E20",
        "text_color": "#F1F8E9",
    },
    "muskmelon": {
        "emoji": "🍈",
        "scientific_name": "Cucumis melo",
        "family": "Cucurbitaceae",
        "season": "Summer (Mar–Jun)",
        "water_requirement": "Medium (400–600 mm)",
        "temperature_range": "24–35°C",
        "soil_type": "Sandy loam, well-drained",
        "ph_range": "6.0–7.0",
        "nitrogen": "60–100 kg/ha",
        "phosphorus": "40–60 kg/ha",
        "potassium": "60–80 kg/ha",
        "description": (
            "Muskmelon (cantaloupe) is a sweet, fragrant warm-season fruit rich in vitamin A "
            "and vitamin C. It has high water content (90%), making it excellent for "
            "hydration during summer months."
        ),
        "uses": "Fresh fruit, juice, fruit salads, smoothies",
        "color_start": "#FFCC80",
        "color_end": "#FF8F00",
        "text_color": "#5D4037",
    },
    "apple": {
        "emoji": "🍎",
        "scientific_name": "Malus domestica",
        "family": "Rosaceae",
        "season": "Autumn (Aug–Nov)",
        "water_requirement": "Medium (800–1200 mm)",
        "temperature_range": "10–22°C",
        "soil_type": "Deep, well-drained loamy",
        "ph_range": "5.5–6.5",
        "nitrogen": "60–100 kg/ha",
        "phosphorus": "40–60 kg/ha",
        "potassium": "60–100 kg/ha",
        "description": (
            "Apple is one of the most widely cultivated tree fruits in the world, requiring "
            "cool winters for proper dormancy. Rich in fiber, vitamin C, and antioxidants, "
            "apples are celebrated for their health benefits ('An apple a day...')."
        ),
        "uses": "Fresh fruit, juice, cider, vinegar, jam, pies",
        "color_start": "#EF5350",
        "color_end": "#B71C1C",
        "text_color": "#FFEBEE",
    },
    "orange": {
        "emoji": "🍊",
        "scientific_name": "Citrus sinensis",
        "family": "Rutaceae",
        "season": "Winter (Nov–Mar)",
        "water_requirement": "Medium (750–1200 mm)",
        "temperature_range": "15–35°C",
        "soil_type": "Deep, well-drained sandy loam",
        "ph_range": "6.0–7.5",
        "nitrogen": "80–120 kg/ha",
        "phosphorus": "30–60 kg/ha",
        "potassium": "60–100 kg/ha",
        "description": (
            "Orange is the most produced citrus fruit in the world. It is an excellent "
            "source of vitamin C, fiber, and flavonoids. Orange juice is one of the "
            "most popular beverages globally."
        ),
        "uses": "Fresh fruit, juice, zest (cooking), marmalade, essential oil",
        "color_start": "#FF9800",
        "color_end": "#E65100",
        "text_color": "#FFF8E1",
    },
    "papaya": {
        "emoji": "🍑",
        "scientific_name": "Carica papaya",
        "family": "Caricaceae",
        "season": "Year-round (tropical)",
        "water_requirement": "Medium (1000–1500 mm)",
        "temperature_range": "22–32°C",
        "soil_type": "Sandy loam, well-drained",
        "ph_range": "6.0–6.5",
        "nitrogen": "100–200 kg/ha",
        "phosphorus": "50–100 kg/ha",
        "potassium": "150–300 kg/ha",
        "description": (
            "Papaya is a fast-growing tropical fruit tree that bears fruit within 6–12 months. "
            "It is rich in vitamins A and C, folate, and the enzyme papain, which aids "
            "digestion. It is called the 'fruit of the angels' by Christopher Columbus."
        ),
        "uses": "Fresh fruit, juice, papain enzyme, cosmetics, tenderizing meat",
        "color_start": "#FFAB40",
        "color_end": "#E65100",
        "text_color": "#FFF8E1",
    },
    "coconut": {
        "emoji": "🥥",
        "scientific_name": "Cocos nucifera",
        "family": "Arecaceae",
        "season": "Year-round (tropical)",
        "water_requirement": "High (1500–2500 mm)",
        "temperature_range": "27–33°C",
        "soil_type": "Sandy loam, coastal soils",
        "ph_range": "5.5–8.0",
        "nitrogen": "50–100 kg/ha",
        "phosphorus": "20–40 kg/ha",
        "potassium": "150–300 kg/ha",
        "description": (
            "Coconut is known as the 'Tree of Life' in tropical regions, providing food, "
            "oil, fiber, and timber. Every part of the coconut palm is useful. "
            "It thrives in coastal, humid tropical climates."
        ),
        "uses": "Coconut oil, milk, water, desiccated coconut, coir fiber, wood",
        "color_start": "#8D6E63",
        "color_end": "#3E2723",
        "text_color": "#EFEBE9",
    },
    "cotton": {
        "emoji": "🌸",
        "scientific_name": "Gossypium hirsutum",
        "family": "Malvaceae",
        "season": "Kharif (Jun–Nov)",
        "water_requirement": "Medium (500–750 mm)",
        "temperature_range": "21–30°C",
        "soil_type": "Black cotton soil (Vertisol)",
        "ph_range": "5.5–8.0",
        "nitrogen": "80–120 kg/ha",
        "phosphorus": "40–60 kg/ha",
        "potassium": "40–80 kg/ha",
        "description": (
            "Cotton is the world's most important natural fiber crop, used in the textile industry. "
            "India is the second-largest producer of cotton globally. It requires warm weather "
            "with moderate rainfall and is sensitive to frost."
        ),
        "uses": "Textile fiber, cottonseed oil, cattle feed, paper",
        "color_start": "#ECEFF1",
        "color_end": "#90A4AE",
        "text_color": "#263238",
    },
    "jute": {
        "emoji": "🌿",
        "scientific_name": "Corchorus olitorius",
        "family": "Malvaceae",
        "season": "Kharif (Mar–Jun)",
        "water_requirement": "High (1200–1500 mm)",
        "temperature_range": "24–38°C",
        "soil_type": "Alluvial, well-drained",
        "ph_range": "6.0–7.5",
        "nitrogen": "60–80 kg/ha",
        "phosphorus": "20–40 kg/ha",
        "potassium": "20–40 kg/ha",
        "description": (
            "Jute is a long, soft, shiny vegetable fiber used to make burlap, hessian, "
            "and other coarse fabrics. India and Bangladesh produce ~90% of the world's jute. "
            "It is biodegradable and a sustainable alternative to synthetic fibers."
        ),
        "uses": "Sacking, burlap, rope, carpet, geotextiles, eco-packaging",
        "color_start": "#8BC34A",
        "color_end": "#33691E",
        "text_color": "#F1F8E9",
    },
    "coffee": {
        "emoji": "☕",
        "scientific_name": "Coffea arabica",
        "family": "Rubiaceae",
        "season": "Year-round (perennial)",
        "water_requirement": "Medium–High (1000–2000 mm)",
        "temperature_range": "15–28°C",
        "soil_type": "Volcanic, well-drained loam",
        "ph_range": "5.5–6.5",
        "nitrogen": "60–100 kg/ha",
        "phosphorus": "30–60 kg/ha",
        "potassium": "60–120 kg/ha",
        "description": (
            "Coffee is the world's second most traded commodity after oil. It requires a specific "
            "climate called the 'Coffee Belt' between the tropics of Cancer and Capricorn. "
            "India produces Arabica and Robusta varieties in the Western Ghats."
        ),
        "uses": "Coffee beverages, coffee extract, cosmetics, biofuel",
        "color_start": "#6D4C41",
        "color_end": "#3E2723",
        "text_color": "#EFEBE9",
    },
}

# Ideal soil parameter ranges for the prediction form
PARAMETER_INFO = {
    "N": {
        "label": "Nitrogen (N)",
        "unit": "kg/ha",
        "min": 0,
        "max": 140,
        "default": 60,
        "description": "Nitrogen is essential for leaf and stem growth. It promotes lush, green growth.",
        "low_note": "Low N: stunted growth, yellowing leaves",
        "high_note": "High N: excessive foliage, delayed fruiting",
        "icon": "🟢",
    },
    "P": {
        "label": "Phosphorus (P)",
        "unit": "kg/ha",
        "min": 5,
        "max": 145,
        "default": 50,
        "description": "Phosphorus supports root development, flowering, and fruit/seed production.",
        "low_note": "Low P: poor root system, dark leaves",
        "high_note": "High P: can inhibit zinc/iron uptake",
        "icon": "🟡",
    },
    "K": {
        "label": "Potassium (K)",
        "unit": "kg/ha",
        "min": 5,
        "max": 205,
        "default": 48,
        "description": "Potassium strengthens cell walls, improves disease resistance, and aids water regulation.",
        "low_note": "Low K: brown leaf edges, weak stems",
        "high_note": "High K: can limit uptake of other nutrients",
        "icon": "🔵",
    },
    "temperature": {
        "label": "Temperature",
        "unit": "°C",
        "min": 8.0,
        "max": 44.0,
        "default": 25.0,
        "description": "Optimal soil and air temperature for crop growth and metabolic activity.",
        "low_note": "Below optimal: slowed growth, frost damage",
        "high_note": "Above optimal: heat stress, water loss",
        "icon": "🌡️",
    },
    "humidity": {
        "label": "Humidity",
        "unit": "%",
        "min": 14.0,
        "max": 100.0,
        "default": 71.0,
        "description": "Relative humidity affects transpiration, disease susceptibility, and pollination.",
        "low_note": "Low humidity: increased water stress",
        "high_note": "High humidity: fungal disease risk",
        "icon": "💧",
    },
    "ph": {
        "label": "Soil pH",
        "unit": "",
        "min": 3.5,
        "max": 10.0,
        "default": 6.5,
        "description": "Soil pH affects nutrient availability. Most crops prefer slightly acidic to neutral soil.",
        "low_note": "Acidic (<6): limits phosphorus availability",
        "high_note": "Alkaline (>7.5): limits iron, manganese, zinc",
        "icon": "⚗️",
    },
    "rainfall": {
        "label": "Rainfall",
        "unit": "mm",
        "min": 20.0,
        "max": 300.0,
        "default": 103.0,
        "description": "Annual rainfall determines water availability. Affects irrigation planning needs.",
        "low_note": "Low: irrigation-dependent crops",
        "high_note": "High: flood-tolerant crops preferred",
        "icon": "🌧️",
    },
}

# Model performance data (from your notebook results)
MODEL_PERFORMANCE = {
    "Model": [
        "Decision Tree",
        "SVM",
        "KNN",
        "Voting Ensemble",
        "Random Forest",
        "Logistic Regression",
    ],
    "Accuracy": [0.9795, 0.9727, 0.9727, 0.9727, 0.9886, 0.9500],
    "Precision": [0.9800, 0.9730, 0.9730, 0.9730, 0.9890, 0.9510],
    "Recall": [0.9795, 0.9727, 0.9727, 0.9727, 0.9886, 0.9500],
    "F1_Score": [0.9796, 0.9726, 0.9726, 0.9726, 0.9886, 0.9498],
}

CROP_SEASON_MAP = {
    "Kharif": ["rice", "maize", "pigeonpeas", "mothbeans", "mungbean", "blackgram", "cotton", "jute"],
    "Rabi": ["chickpea", "lentil", "blackgram", "pigeonpeas"],
    "Summer/Zaid": ["watermelon", "muskmelon", "mungbean"],
    "Year-round": ["banana", "papaya", "coconut", "coffee"],
    "Autumn": ["apple", "mango", "grapes", "pomegranate", "orange"],
}
