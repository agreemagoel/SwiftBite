"""
SwiftBite - Food Delivery App (Enhanced)
Built with Python Tkinter (in-memory data)
Run: python3 swiftbite.py

Changes from original:
  - New user: agreemagoel@gmail.com / abc
  - 5 additional restaurants (Mexican, Thai, Chinese, Mediterranean, Korean)
  - Full payment flow: method selection, promo code, confirmation screen
  - Order tracking with per-order detail view
  - Minor code quality improvements (closures, helpers)
"""

import tkinter as tk
from tkinter import ttk, messagebox
import time
import random

# ─────────────────────────────────────────────
#  COLOUR PALETTE  (unchanged)
# ─────────────────────────────────────────────
C = {
    "orange":   "#FF6B35",
    "orange_l": "#FFE0D1",
    "dark":     "#1A1A1A",
    "white":    "#FFFFFF",
    "bg":       "#F5F5F0",
    "card":     "#FFFFFF",
    "grey":     "#888888",
    "grey_l":   "#F0F0F0",
    "green":    "#3B6D11",
    "green_l":  "#EAF3DE",
    "amber":    "#854F0B",
    "amber_l":  "#FAEEDA",
    "red":      "#A32D2D",
    "red_l":    "#FCEBEB",
    "border":   "#E8E8E8",
    "purple":   "#6B35C8",
    "purple_l": "#EDE0FF",
    "teal":     "#0B6B5B",
    "teal_l":   "#D0F0EB",
}

# ─────────────────────────────────────────────
#  IN-MEMORY DATA
# ─────────────────────────────────────────────
RESTAURANTS = [
    # ── Original 6 ──────────────────────────
    {
        "id": 1, "name": "Burger Barn", "emoji": "🍔",
        "tags": "American • Burgers • Fast Food",
        "rating": 4.8, "time": "20-30 min", "price_range": "$",
        "cuisine": "American", "badge": "POPULAR",
        "menu": {
            "Burgers": [
                {"name": "Classic Beef Burger",   "desc": "Juicy beef patty, lettuce, tomato",       "price": 12.99},
                {"name": "BBQ Bacon Burger",      "desc": "Smoky BBQ sauce, crispy bacon",           "price": 14.99},
                {"name": "Mushroom Swiss Burger", "desc": "Sautéed mushrooms, Swiss cheese",         "price": 13.99},
                {"name": "Veggie Delight",        "desc": "Plant-based patty, avocado",              "price": 11.99},
                {"name": "Double Smash Burger",   "desc": "Two smashed patties, special sauce",      "price": 16.99},
            ],
            "Sides": [
                {"name": "Crispy Fries",     "desc": "Golden, perfectly salted",         "price": 4.99},
                {"name": "Onion Rings",      "desc": "Beer-battered rings",              "price": 5.49},
                {"name": "Coleslaw Cup",     "desc": "Creamy house-made coleslaw",       "price": 3.49},
                {"name": "Sweet Potato Fries","desc": "Crispy, lightly spiced",          "price": 5.49},
            ],
            "Drinks": [
                {"name": "Classic Coke",    "desc": "330 ml, ice cold",                 "price": 2.49},
                {"name": "Milkshake",       "desc": "Vanilla, chocolate or strawberry", "price": 5.99},
                {"name": "Lemonade",        "desc": "Freshly squeezed, chilled",        "price": 3.49},
            ],
        },
    },
    {
        "id": 2, "name": "Pizza Palace", "emoji": "🍕",
        "tags": "Italian • Pizza • Pasta",
        "rating": 4.7, "time": "25-40 min", "price_range": "$$",
        "cuisine": "Italian", "badge": "",
        "menu": {
            "Pizzas": [
                {"name": "Margherita",        "desc": "Classic tomato, fresh mozzarella",    "price": 13.99},
                {"name": "Pepperoni Feast",   "desc": "Double pepperoni, mozzarella",        "price": 16.99},
                {"name": "BBQ Chicken",       "desc": "Grilled chicken, BBQ sauce",          "price": 15.99},
                {"name": "Four Cheese",       "desc": "Mozzarella, cheddar, gouda, parmesan","price": 16.49},
                {"name": "Truffle Mushroom",  "desc": "Truffle oil, wild mushrooms, arugula","price": 18.99},
            ],
            "Pasta": [
                {"name": "Spaghetti Bolognese",  "desc": "Rich meat sauce, parmesan",       "price": 12.99},
                {"name": "Fettuccine Alfredo",   "desc": "Creamy white sauce",              "price": 13.99},
                {"name": "Penne Arrabbiata",     "desc": "Spicy tomato sauce, capers",      "price": 11.99},
                {"name": "Lasagne",              "desc": "Beef & béchamel, oven-baked",     "price": 14.99},
            ],
            "Sides": [
                {"name": "Garlic Bread",      "desc": "Crispy, buttery, fresh herbs",        "price": 4.49},
                {"name": "Caesar Salad",      "desc": "Romaine, croutons, parmesan dressing","price": 6.99},
            ],
        },
    },
    {
        "id": 3, "name": "Sushi World", "emoji": "🍣",
        "tags": "Japanese • Sushi • Asian",
        "rating": 4.9, "time": "30-45 min", "price_range": "$$$",
        "cuisine": "Japanese", "badge": "TOP RATED",
        "menu": {
            "Rolls": [
                {"name": "Salmon Roll",   "desc": "Fresh salmon, cucumber, avocado",    "price": 14.99},
                {"name": "Dragon Roll",   "desc": "Shrimp tempura, eel sauce",          "price": 17.99},
                {"name": "Tuna Crunch",   "desc": "Spicy tuna, crispy topping",         "price": 16.99},
                {"name": "Rainbow Roll",  "desc": "California base, assorted fish top", "price": 18.99},
                {"name": "Veggie Roll",   "desc": "Cucumber, avocado, pickled radish",  "price": 11.99},
            ],
            "Nigiri & Sashimi": [
                {"name": "Salmon Sashimi (6 pc)", "desc": "Premium Atlantic salmon",    "price": 15.99},
                {"name": "Tuna Nigiri (2 pc)",    "desc": "Hand-pressed, wasabi",       "price": 7.99},
            ],
            "Extras": [
                {"name": "Miso Soup",  "desc": "Traditional dashi broth",     "price": 3.99},
                {"name": "Edamame",   "desc": "Steamed, lightly salted",      "price": 4.99},
                {"name": "Gyoza (6)", "desc": "Pan-fried pork dumplings",     "price": 8.99},
            ],
        },
    },
    {
        "id": 4, "name": "Spice Garden", "emoji": "🍛",
        "tags": "Indian • Curry • Biryani",
        "rating": 4.6, "time": "35-50 min", "price_range": "$$",
        "cuisine": "Indian", "badge": "",
        "menu": {
            "Mains": [
                {"name": "Chicken Biryani",   "desc": "Aromatic basmati, tender chicken",      "price": 15.99},
                {"name": "Butter Chicken",    "desc": "Creamy tomato gravy",                   "price": 14.99},
                {"name": "Dal Makhani",       "desc": "Black lentils, cream, spices",          "price": 12.99},
                {"name": "Paneer Tikka Masala","desc": "Cottage cheese in spiced tomato gravy","price": 13.99},
                {"name": "Lamb Rogan Josh",   "desc": "Slow-cooked lamb, Kashmiri spices",     "price": 17.99},
            ],
            "Breads": [
                {"name": "Garlic Naan",     "desc": "Soft, buttery, freshly baked",    "price": 3.99},
                {"name": "Tandoori Roti",   "desc": "Whole wheat, char-grilled",       "price": 2.99},
                {"name": "Paratha",         "desc": "Flaky whole-wheat flatbread",     "price": 3.49},
            ],
            "Starters": [
                {"name": "Chicken Tikka (6 pc)", "desc": "Tandoor-grilled, mint chutney","price": 11.99},
                {"name": "Samosa (2 pc)",        "desc": "Crispy pastry, spiced potato", "price": 4.99},
            ],
        },
    },
    {
        "id": 5, "name": "GreenBowl", "emoji": "🥗",
        "tags": "Healthy • Salads • Wraps",
        "rating": 4.5, "time": "15-25 min", "price_range": "$",
        "cuisine": "American", "badge": "FAST",
        "menu": {
            "Bowls": [
                {"name": "Quinoa Power Bowl",     "desc": "Quinoa, roasted veggies, tahini",      "price": 13.99},
                {"name": "Chicken Caesar Salad",  "desc": "Grilled chicken, romaine, parmesan",   "price": 12.99},
                {"name": "Acai Energy Bowl",      "desc": "Acai, banana, granola, honey",         "price": 11.99},
                {"name": "Buddha Bowl",           "desc": "Sweet potato, chickpeas, green tahini","price": 12.49},
            ],
            "Wraps": [
                {"name": "Falafel Wrap",          "desc": "Crispy falafel, hummus, veggies",      "price": 10.99},
                {"name": "Grilled Chicken Wrap",  "desc": "Herb-marinated chicken",               "price": 11.99},
                {"name": "Avocado Veggie Wrap",   "desc": "Avocado, sprouts, sundried tomato",    "price": 10.49},
            ],
            "Smoothies": [
                {"name": "Green Detox",     "desc": "Spinach, apple, ginger, lemon",   "price": 6.49},
                {"name": "Berry Blast",     "desc": "Blueberry, strawberry, almond milk","price": 6.49},
            ],
        },
    },
    {
        "id": 6, "name": "Sweet Tooth", "emoji": "🍰",
        "tags": "Desserts • Cakes • Ice Cream",
        "rating": 4.7, "time": "20-30 min", "price_range": "$",
        "cuisine": "American", "badge": "",
        "menu": {
            "Cakes": [
                {"name": "Chocolate Lava Cake",  "desc": "Warm, gooey, with ice cream",           "price": 8.99},
                {"name": "NY Cheesecake",        "desc": "Classic creamy cheesecake",             "price": 7.99},
                {"name": "Red Velvet Slice",     "desc": "Cream cheese frosting, moist sponge",   "price": 7.49},
                {"name": "Tiramisu",             "desc": "Italian espresso dessert, mascarpone",  "price": 8.49},
            ],
            "Frozen": [
                {"name": "Gelato Cup",      "desc": "3 scoops, your choice of flavors",     "price": 6.99},
                {"name": "Sundae",          "desc": "Ice cream, hot fudge, whipped cream",   "price": 7.49},
                {"name": "Mango Sorbet",    "desc": "Dairy-free, tropical refreshment",      "price": 5.99},
            ],
            "Hot Drinks": [
                {"name": "Hot Chocolate",  "desc": "Rich, creamy, topped with marshmallows", "price": 4.49},
                {"name": "Chai Latte",     "desc": "Spiced tea, steamed oat milk",           "price": 4.49},
            ],
        },
    },

    # ── 5 New Restaurants ────────────────────
    {
        "id": 7, "name": "Taco Town", "emoji": "🌮",
        "tags": "Mexican • Tacos • Burritos",
        "rating": 4.6, "time": "20-35 min", "price_range": "$",
        "cuisine": "Mexican", "badge": "NEW",
        "menu": {
            "Tacos": [
                {"name": "Carne Asada Taco",     "desc": "Grilled beef, salsa fresca, cilantro",   "price": 4.99},
                {"name": "Al Pastor Taco",       "desc": "Marinated pork, pineapple, onion",       "price": 4.99},
                {"name": "Shrimp Taco",          "desc": "Grilled shrimp, chipotle mayo, cabbage", "price": 5.49},
                {"name": "Veggie Black Bean",    "desc": "Black beans, guac, corn, pico de gallo", "price": 4.49},
            ],
            "Burritos": [
                {"name": "Chicken Burrito",      "desc": "Grilled chicken, rice, beans, sour cream","price": 11.99},
                {"name": "Steak Burrito",        "desc": "Carne asada, cheese, guacamole",          "price": 13.99},
                {"name": "Veggie Burrito",       "desc": "Roasted veggies, beans, salsa verde",     "price": 10.99},
            ],
            "Sides & Dips": [
                {"name": "Guacamole & Chips",   "desc": "Freshly made guacamole, tortilla chips", "price": 6.99},
                {"name": "Nachos Supreme",      "desc": "Cheese, jalapeño, beans, sour cream",    "price": 8.99},
                {"name": "Mexican Rice",        "desc": "Tomato-spiced basmati rice",             "price": 3.99},
            ],
            "Drinks": [
                {"name": "Horchata",            "desc": "Sweet rice milk, cinnamon",              "price": 3.49},
                {"name": "Fresh Lime Agua Fresca","desc": "House-made lime water, mint",          "price": 2.99},
            ],
        },
    },
    {
        "id": 8, "name": "Thai Garden", "emoji": "🍜",
        "tags": "Thai • Noodles • Curries",
        "rating": 4.7, "time": "30-45 min", "price_range": "$$",
        "cuisine": "Thai", "badge": "",
        "menu": {
            "Curries": [
                {"name": "Green Curry",          "desc": "Coconut milk, Thai basil, bamboo shoots","price": 14.99},
                {"name": "Red Curry",            "desc": "Red chilli, coconut, bell peppers",       "price": 14.99},
                {"name": "Massaman Curry",       "desc": "Mild, peanut, potato, tender beef",       "price": 16.99},
                {"name": "Panang Curry",         "desc": "Thick, peanut-rich, kaffir lime",         "price": 15.99},
            ],
            "Noodles & Rice": [
                {"name": "Pad Thai",             "desc": "Stir-fried rice noodles, egg, tamarind",  "price": 13.99},
                {"name": "Pad See Ew",           "desc": "Wide rice noodles, egg, Chinese broccoli","price": 13.49},
                {"name": "Jasmine Fried Rice",   "desc": "Wok-tossed, egg, vegetables, soy",       "price": 12.49},
            ],
            "Starters": [
                {"name": "Spring Rolls (4 pc)",  "desc": "Crispy, sweet chilli dipping sauce",      "price": 6.99},
                {"name": "Tom Yum Soup",         "desc": "Spicy lemongrass prawn soup",             "price": 8.99},
                {"name": "Satay Chicken (6 pc)", "desc": "Grilled skewers, peanut sauce",           "price": 9.99},
            ],
            "Desserts": [
                {"name": "Mango Sticky Rice",    "desc": "Sweet glutinous rice, fresh mango",       "price": 6.99},
                {"name": "Thai Iced Tea",        "desc": "Spiced black tea, condensed milk",        "price": 3.99},
            ],
        },
    },
    {
        "id": 9, "name": "Dragon Wok", "emoji": "🥡",
        "tags": "Chinese • Dim Sum • Stir Fry",
        "rating": 4.5, "time": "25-40 min", "price_range": "$$",
        "cuisine": "Chinese", "badge": "",
        "menu": {
            "Dim Sum": [
                {"name": "Har Gow (4 pc)",        "desc": "Shrimp dumplings, delicate wrapper",   "price": 7.99},
                {"name": "Siu Mai (4 pc)",        "desc": "Pork & shrimp open-top dumplings",     "price": 7.99},
                {"name": "Char Siu Bao (3 pc)",   "desc": "Fluffy BBQ pork buns",                "price": 6.99},
                {"name": "Turnip Cake",           "desc": "Pan-fried, savoury daikon cake",       "price": 5.99},
            ],
            "Mains": [
                {"name": "Kung Pao Chicken",      "desc": "Wok-tossed, peanuts, dried chilli",    "price": 14.99},
                {"name": "Beef in Black Bean",    "desc": "Tender beef, black bean sauce",        "price": 15.99},
                {"name": "Sweet & Sour Pork",     "desc": "Classic Cantonese, pineapple",         "price": 14.49},
                {"name": "Mapo Tofu",             "desc": "Silken tofu, spicy bean paste",        "price": 12.99},
            ],
            "Rice & Noodles": [
                {"name": "Yang Chow Fried Rice",  "desc": "Egg, prawns, char siu, wok-fried",    "price": 11.99},
                {"name": "Lo Mein",               "desc": "Soft egg noodles, vegetables, soy",   "price": 11.49},
                {"name": "Chow Mein",             "desc": "Crispy noodles, bean sprouts, oyster","price": 12.49},
            ],
            "Soups": [
                {"name": "Hot & Sour Soup",       "desc": "Tofu, mushroom, egg ribbons",          "price": 5.99},
                {"name": "Wonton Soup",           "desc": "Pork wontons in clear broth",          "price": 6.49},
            ],
        },
    },
    {
        "id": 10, "name": "Meze House", "emoji": "🫙",
        "tags": "Mediterranean • Greek • Lebanese",
        "rating": 4.8, "time": "25-40 min", "price_range": "$$",
        "cuisine": "Mediterranean", "badge": "TOP RATED",
        "menu": {
            "Mezze & Starters": [
                {"name": "Hummus Plate",          "desc": "House hummus, warm pita, olive oil",    "price": 7.99},
                {"name": "Baba Ganoush",          "desc": "Smoky aubergine dip, pomegranate",     "price": 7.49},
                {"name": "Falafel (6 pc)",        "desc": "Crispy herb falafel, tzatziki",         "price": 8.99},
                {"name": "Spanakopita",           "desc": "Spinach & feta filo pastry",            "price": 6.99},
            ],
            "Mains": [
                {"name": "Chicken Shawarma Plate","desc": "Spit-roasted chicken, rice, salad",    "price": 15.99},
                {"name": "Lamb Kofta",           "desc": "Spiced lamb skewers, tzatziki, pita",   "price": 16.99},
                {"name": "Moussaka",             "desc": "Baked eggplant, spiced meat, béchamel", "price": 14.99},
                {"name": "Grilled Sea Bass",     "desc": "Whole fish, lemon, capers, herbs",      "price": 19.99},
            ],
            "Wraps & Sandwiches": [
                {"name": "Shawarma Wrap",        "desc": "Chicken, garlic sauce, pickles, pita",  "price": 11.99},
                {"name": "Falafel Wrap",         "desc": "Falafel, hummus, salad, pita",          "price": 10.99},
            ],
            "Desserts": [
                {"name": "Baklava (3 pc)",       "desc": "Honey-soaked filo, pistachios",         "price": 6.99},
                {"name": "Kunafa",               "desc": "Shredded pastry, sweet cheese, rose water","price": 7.49},
            ],
        },
    },
    {
        "id": 11, "name": "Seoul Bites", "emoji": "🍱",
        "tags": "Korean • BBQ • Bibimbap",
        "rating": 4.7, "time": "30-45 min", "price_range": "$$",
        "cuisine": "Korean", "badge": "NEW",
        "menu": {
            "Rice & Bowls": [
                {"name": "Bibimbap",              "desc": "Mixed rice, veggies, egg, gochujang",   "price": 13.99},
                {"name": "Kimchi Fried Rice",     "desc": "Wok-fried, kimchi, pork, fried egg",   "price": 12.99},
                {"name": "Japchae",               "desc": "Glass noodles, beef, spinach, sesame",  "price": 13.49},
            ],
            "Korean BBQ": [
                {"name": "Bulgogi Beef",          "desc": "Marinated thin-sliced beef, sesame",    "price": 17.99},
                {"name": "Dakgalbi Chicken",      "desc": "Spicy stir-fried chicken, rice cake",   "price": 15.99},
                {"name": "Samgyeopsal (Pork Belly)","desc": "Thick-cut pork belly, dipping sauces","price": 18.99},
            ],
            "Soups & Stews": [
                {"name": "Doenjang Jjigae",       "desc": "Fermented soybean paste stew, tofu",   "price": 11.99},
                {"name": "Sundubu Jjigae",        "desc": "Spicy soft tofu stew, egg",             "price": 12.49},
                {"name": "Tteokbokki",            "desc": "Spicy rice cakes, fish cake, ramen",    "price": 10.99},
            ],
            "Sides": [
                {"name": "Kimchi",                "desc": "Traditional fermented cabbage",          "price": 3.49},
                {"name": "Japchae Side",          "desc": "Small portion glass noodles",           "price": 4.99},
                {"name": "Korean Fried Chicken (6)","desc": "Double-fried, yangnyeom glaze",       "price": 12.99},
            ],
        },
    },
]

# Valid promo codes
PROMO_CODES = {
    "SWIFT10":  0.10,   # 10 % off
    "FIRST50":  0.50,   # 50 % off (first order)
    "AGRA20":   0.20,   # 20 % off
    "STUDENT15":0.15,   # 15 % student discount
}

USERS = {
    "prisha@email.com":      {"password": "1234",  "name": "Prisha",       "phone": "+91 98765 43210"},
    "demo@swiftbite.com":    {"password": "demo",  "name": "Demo User",    "phone": "+91 90000 00000"},
    "agreemagoel@gmail.com": {"password": "abc",   "name": "Agree Magoel", "phone": "+91 99999 12345"},
}

PAYMENT_METHODS = [
    {"key": "upi",    "icon": "📱", "label": "UPI / Google Pay",    "sub": "Pay via any UPI app"},
    {"key": "card",   "icon": "💳", "label": "Credit / Debit Card", "sub": "Visa, MasterCard, RuPay"},
    {"key": "wallet", "icon": "👛", "label": "Wallet",              "sub": "SwiftBite Wallet balance"},
    {"key": "cod",    "icon": "💵", "label": "Cash on Delivery",    "sub": "Pay when your order arrives"},
]

# Runtime state
cart             = {}    # {item_name: {"price": float, "qty": int, "emoji": str}}
orders           = []    # list of dicts
current_user     = None
fav_restaurants  = set()
selected_payment = PAYMENT_METHODS[0]   # default: UPI


# ─────────────────────────────────────────────
#  HELPER WIDGETS  (unchanged API, small tweaks)
# ─────────────────────────────────────────────
def scrollable_frame(parent):
    outer  = tk.Frame(parent, bg=C["bg"])
    canvas = tk.Canvas(outer, bg=C["bg"], highlightthickness=0)
    scrollbar = ttk.Scrollbar(outer, orient="vertical", command=canvas.yview)
    inner = tk.Frame(canvas, bg=C["bg"])
    inner_id = canvas.create_window((0, 0), window=inner, anchor="nw")

    def _on_inner_configure(e):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def _on_canvas_configure(e):
        canvas.itemconfig(inner_id, width=e.width)

    def _on_mousewheel(e):
        canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")

    inner.bind("<Configure>", _on_inner_configure)
    canvas.bind("<Configure>", _on_canvas_configure)
    canvas.bind_all("<MouseWheel>", _on_mousewheel)
    canvas.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    return outer, inner


def card_frame(parent, pady=6, padx=10, bg=C["card"], relief="flat", bd=0):
    wrap = tk.Frame(parent, bg=C["bg"])
    wrap.pack(fill="x", padx=padx, pady=pady)
    frm = tk.Frame(wrap, bg=bg, relief=relief, bd=bd,
                   highlightbackground=C["border"], highlightthickness=1)
    frm.pack(fill="x")
    return frm


def badge(parent, text, bg=C["orange"], fg=C["white"], font_size=9):
    tk.Label(parent, text=text, bg=bg, fg=fg,
             font=("Helvetica", font_size, "bold"),
             padx=6, pady=2).pack(side="left", padx=(0, 6))


def hr(parent, color=C["border"]):
    tk.Frame(parent, bg=color, height=1).pack(fill="x", padx=10, pady=4)


def section_title(parent, text):
    tk.Label(parent, text=text, bg=C["bg"],
             font=("Helvetica", 13, "bold"), fg=C["dark"]).pack(
        anchor="w", padx=14, pady=(10, 4))


def orange_btn(parent, text, cmd, width=None, font_size=11):
    kw = {"width": width} if width else {}
    return tk.Button(parent, text=text, bg=C["orange"], fg=C["white"],
                     font=("Helvetica", font_size, "bold"),
                     relief="flat", bd=0, cursor="hand2",
                     activebackground="#e55a25", activeforeground=C["white"],
                     padx=16, pady=8, command=cmd, **kw)


def ghost_btn(parent, text, cmd, font_size=10):
    return tk.Button(parent, text=text, bg=C["white"], fg=C["orange"],
                     font=("Helvetica", font_size, "bold"),
                     relief="flat", bd=1, cursor="hand2",
                     highlightbackground=C["orange"], highlightthickness=1,
                     padx=10, pady=4, command=cmd)


# ─────────────────────────────────────────────
#  MAIN APPLICATION
# ─────────────────────────────────────────────
class SwiftBiteApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SwiftBite 🛵")
        self.geometry("420x760")
        self.resizable(False, False)
        self.configure(bg=C["bg"])

        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TScrollbar", background=C["grey_l"],
                        troughcolor=C["grey_l"], borderwidth=0)

        self._pages = {}
        self._build_nav()
        self._build_pages()
        self.show_page("login")

    # ── Navigation bar ────────────────────────
    def _build_nav(self):
        self.nav_bar = tk.Frame(self, bg=C["white"], height=64)
        self.nav_bar.pack_propagate(False)

        self._nav_btns = {}
        items = [
            ("🏠", "Home",    "home"),
            ("🔍", "Search",  "search"),
            ("🛒", "Cart",    "cart"),
            ("📋", "Orders",  "orders"),
            ("👤", "Profile", "profile"),
        ]
        for icon, label, key in items:
            col = tk.Frame(self.nav_bar, bg=C["white"], cursor="hand2")
            col.pack(side="left", expand=True, fill="both")
            ico_lbl = tk.Label(col, text=icon, bg=C["white"], font=("Helvetica", 20))
            ico_lbl.pack(pady=(6, 0))
            lbl_lbl = tk.Label(col, text=label, bg=C["white"],
                                font=("Helvetica", 9), fg=C["grey"])
            lbl_lbl.pack()
            for w in (col, ico_lbl, lbl_lbl):
                w.bind("<Button-1>", lambda e, k=key: self._nav_click(k))
            self._nav_btns[key] = (ico_lbl, lbl_lbl, col)

        self.cart_badge_var = tk.StringVar(value="")
        self.cart_badge_lbl = tk.Label(self.nav_bar, textvariable=self.cart_badge_var,
                                       bg=C["orange"], fg=C["white"],
                                       font=("Helvetica", 8, "bold"),
                                       width=2, relief="flat")

    def _nav_click(self, key):
        if current_user is None:
            messagebox.showinfo("SwiftBite", "Please log in first.")
            return
        self.show_page(key)

    def _set_active_nav(self, key):
        for k, (ico, lbl, col) in self._nav_btns.items():
            color = C["orange"] if k == key else C["grey"]
            ico.config(fg=color)
            lbl.config(fg=color)

    def _update_cart_badge(self):
        total = sum(v["qty"] for v in cart.values())
        self.cart_badge_var.set(str(total) if total else "")

    # ── Page container ────────────────────────
    def _build_pages(self):
        self.page_container = tk.Frame(self, bg=C["bg"])
        builders = {
            "login":      LoginPage,
            "register":   RegisterPage,
            "home":       HomePage,
            "search":     SearchPage,
            "cart":       CartPage,
            "orders":     OrdersPage,
            "profile":    ProfilePage,
            "restaurant": RestaurantPage,
            "tracking":   TrackingPage,
            "payment":    PaymentPage,
            "confirm":    ConfirmPage,
        }
        for name, cls in builders.items():
            page = cls(self.page_container, self)
            page.place(relwidth=1, relheight=1)
            self._pages[name] = page

    def show_page(self, name, **kwargs):
        if name in ("login", "register"):
            self.nav_bar.pack_forget()
            self.page_container.pack(fill="both", expand=True)
        else:
            self.page_container.pack(fill="both", expand=True)
            self.nav_bar.pack(side="bottom", fill="x")

        page = self._pages[name]
        page.tkraise()
        self._set_active_nav(name)
        self._update_cart_badge()
        if hasattr(page, "refresh"):
            page.refresh(**kwargs)


# ─────────────────────────────────────────────
#  LOGIN PAGE
# ─────────────────────────────────────────────
class LoginPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["white"])
        self.app = app
        self._build()

    def _build(self):
        tk.Label(self, text="🛵", font=("Helvetica", 52), bg=C["white"]).pack(pady=(50, 4))
        tk.Label(self, text="SwiftBite", font=("Helvetica", 28, "bold"),
                 fg=C["orange"], bg=C["white"]).pack()
        tk.Label(self, text="Food delivered to your door",
                 font=("Helvetica", 12), fg=C["grey"], bg=C["white"]).pack(pady=(2, 30))

        frm = tk.Frame(self, bg=C["white"], padx=30)
        frm.pack(fill="x")

        tk.Label(frm, text="Email", font=("Helvetica", 11, "bold"),
                 bg=C["white"], fg=C["dark"], anchor="w").pack(fill="x")
        self.email_var = tk.StringVar(value="prisha@email.com")
        tk.Entry(frm, textvariable=self.email_var, font=("Helvetica", 12),
                 bg=C["grey_l"], relief="flat", bd=0).pack(fill="x", ipady=8, pady=(2, 12))

        tk.Label(frm, text="Password", font=("Helvetica", 11, "bold"),
                 bg=C["white"], fg=C["dark"], anchor="w").pack(fill="x")
        self.pw_var = tk.StringVar(value="1234")
        tk.Entry(frm, textvariable=self.pw_var, show="●",
                 font=("Helvetica", 12), bg=C["grey_l"],
                 relief="flat", bd=0).pack(fill="x", ipady=8, pady=(2, 20))

        orange_btn(frm, "Login  →", self._login, font_size=12).pack(fill="x", pady=(0, 10))

        tk.Label(frm, text="Don't have an account?",
                 font=("Helvetica", 10), fg=C["grey"], bg=C["white"]).pack()
        reg = tk.Label(frm, text="Register here", font=("Helvetica", 10, "bold"),
                       fg=C["orange"], bg=C["white"], cursor="hand2")
        reg.pack()
        reg.bind("<Button-1>", lambda e: self.app.show_page("register"))

        tk.Label(self, text="Demo accounts:",
                 font=("Helvetica", 9, "bold"), fg=C["grey"], bg=C["white"]).pack(pady=(20, 0))
        tk.Label(self, text="prisha@email.com / 1234",
                 font=("Helvetica", 9), fg=C["grey"], bg=C["white"]).pack()
        tk.Label(self, text="agreemagoel@gmail.com / abc",
                 font=("Helvetica", 9), fg=C["grey"], bg=C["white"]).pack()

    def _login(self):
        global current_user
        email = self.email_var.get().strip()
        pw    = self.pw_var.get().strip()
        if email in USERS and USERS[email]["password"] == pw:
            current_user = {"email": email, **USERS[email]}
            self.app.show_page("home")
        else:
            messagebox.showerror("Login Failed", "Invalid email or password.")


# ─────────────────────────────────────────────
#  REGISTER PAGE
# ─────────────────────────────────────────────
class RegisterPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["white"])
        self.app = app
        self._build()

    def _build(self):
        tk.Label(self, text="🛵 SwiftBite", font=("Helvetica", 22, "bold"),
                 fg=C["orange"], bg=C["white"]).pack(pady=(40, 4))
        tk.Label(self, text="Create your account",
                 font=("Helvetica", 13), fg=C["grey"], bg=C["white"]).pack(pady=(0, 20))

        frm = tk.Frame(self, bg=C["white"], padx=30)
        frm.pack(fill="x")

        fields = [("Full Name", False), ("Email", False), ("Phone", False), ("Password", True)]
        self._vars = []
        for label, is_pw in fields:
            tk.Label(frm, text=label, font=("Helvetica", 11, "bold"),
                     bg=C["white"], fg=C["dark"], anchor="w").pack(fill="x")
            var = tk.StringVar()
            tk.Entry(frm, textvariable=var, font=("Helvetica", 12),
                     bg=C["grey_l"], relief="flat", bd=0,
                     show="●" if is_pw else "").pack(fill="x", ipady=8, pady=(2, 12))
            self._vars.append(var)

        orange_btn(frm, "Create Account", self._register, font_size=12).pack(fill="x", pady=(4, 10))
        back = tk.Label(frm, text="← Back to Login",
                        font=("Helvetica", 10, "bold"),
                        fg=C["orange"], bg=C["white"], cursor="hand2")
        back.pack()
        back.bind("<Button-1>", lambda e: self.app.show_page("login"))

    def _register(self):
        name, email, phone, pw = [v.get().strip() for v in self._vars]
        if not all([name, email, phone, pw]):
            messagebox.showwarning("SwiftBite", "Please fill in all fields.")
            return
        if email in USERS:
            messagebox.showerror("SwiftBite", "Email already registered.")
            return
        USERS[email] = {"password": pw, "name": name, "phone": phone}
        messagebox.showinfo("SwiftBite", f"Account created! Welcome, {name} 🎉")
        self.app.show_page("login")


# ─────────────────────────────────────────────
#  HOME PAGE
# ─────────────────────────────────────────────
class HomePage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg"])
        self.app = app
        self._cuisine_filter = "All"
        self._sort = "rating"
        self._build()

    def _build(self):
        # Top bar
        top = tk.Frame(self, bg=C["white"], pady=8)
        top.pack(fill="x")
        loc_row = tk.Frame(top, bg=C["white"])
        loc_row.pack(fill="x", padx=14)
        tk.Label(loc_row, text="📍 Deliver to", font=("Helvetica", 9),
                 fg=C["grey"], bg=C["white"]).pack(side="left")
        tk.Label(loc_row, text="🔔", font=("Helvetica", 16),
                 bg=C["white"], cursor="hand2").pack(side="right")
        tk.Label(top, text="123 Main Street, NYC",
                 font=("Helvetica", 13, "bold"), fg=C["dark"],
                 bg=C["white"]).pack(anchor="w", padx=14)

        # Search bar
        s_frm = tk.Frame(top, bg=C["grey_l"])
        s_frm.pack(fill="x", padx=14, pady=(8, 4))
        tk.Label(s_frm, text="🔍", bg=C["grey_l"], font=("Helvetica", 12)).pack(side="left", padx=8)
        self._search_var = tk.StringVar()
        self._search_var.trace_add("write", lambda *_: self._filter_restaurants())
        tk.Entry(s_frm, textvariable=self._search_var, font=("Helvetica", 11),
                 bg=C["grey_l"], relief="flat", bd=0).pack(side="left", fill="x",
                                                            expand=True, ipady=8)

        # Promo banner
        banner = tk.Frame(self, bg=C["orange"])
        banner.pack(fill="x", padx=14, pady=10)
        left = tk.Frame(banner, bg=C["orange"])
        left.pack(side="left", padx=14, pady=14)
        tk.Label(left, text="LIMITED OFFER", font=("Helvetica", 8, "bold"),
                 fg="#FFE0D1", bg=C["orange"]).pack(anchor="w")
        tk.Label(left, text="50% OFF", font=("Helvetica", 22, "bold"),
                 fg=C["white"], bg=C["orange"]).pack(anchor="w")
        tk.Label(left, text="On your first 3 orders",
                 font=("Helvetica", 10), fg="#FFE0D1", bg=C["orange"]).pack(anchor="w", pady=(0, 8))
        orange_btn(left, "Use Code: FIRST50", lambda: None).pack(anchor="w")
        tk.Label(banner, text="🍔", font=("Helvetica", 40), bg=C["orange"]).pack(side="right", padx=20)

        # Categories
        section_title(self, "What's on your mind?")
        cat_outer = tk.Frame(self, bg=C["bg"])
        cat_outer.pack(fill="x", padx=14, pady=(0, 6))
        cats = [("All","🍽️"),("Burger","🍔"),("Pizza","🍕"),("Sushi","🍣"),
                ("Indian","🍛"),("Healthy","🥗"),("Dessert","🧁"),("Tacos","🌮")]
        self._cat_buttons = {}
        for cat, icon in cats:
            col = tk.Frame(cat_outer, bg=C["bg"], cursor="hand2")
            col.pack(side="left", padx=3)
            circ = tk.Label(col, text=icon, font=("Helvetica", 20),
                            bg=C["grey_l"], width=3, relief="flat", padx=4, pady=4)
            circ.pack()
            lbl = tk.Label(col, text=cat, font=("Helvetica", 8), fg=C["grey"], bg=C["bg"])
            lbl.pack()
            for w in (col, circ, lbl):
                w.bind("<Button-1>", lambda e, c=cat: self._set_category(c))
            self._cat_buttons[cat] = circ
        self._active_cat = "All"
        self._cat_buttons["All"].config(bg=C["orange"])

        # Cuisine filter
        cf = tk.Frame(self, bg=C["bg"])
        cf.pack(fill="x", padx=14, pady=4)
        self._cuisine_btns = {}
        for cui in ["All", "American", "Japanese", "Italian", "Indian",
                    "Mexican", "Thai", "Chinese", "Mediterranean", "Korean"]:
            b = tk.Label(cf, text=cui, font=("Helvetica", 9, "bold"),
                         bg=C["grey_l"], fg=C["grey"], padx=8, pady=3,
                         cursor="hand2", relief="flat")
            b.pack(side="left", padx=2)
            b.bind("<Button-1>", lambda e, c=cui: self._set_cuisine(c))
            self._cuisine_btns[cui] = b
        self._cuisine_btns["All"].config(bg=C["orange"], fg=C["white"])

        # Sort bar
        sf = tk.Frame(self, bg=C["bg"])
        sf.pack(fill="x", padx=14, pady=(4, 0))
        self._sort_btns = {}
        sorts = [("⭐ Top Rated","rating"), ("⚡ Fastest","time"), ("💰 Price","price_range")]
        for lbl_text, key in sorts:
            bg = C["dark"] if key == self._sort else C["white"]
            fg = C["white"] if key == self._sort else C["grey"]
            b = tk.Label(sf, text=lbl_text, font=("Helvetica", 10, "bold"),
                         bg=bg, fg=fg, padx=10, pady=4, cursor="hand2", relief="flat")
            b.pack(side="left", padx=3)
            b.bind("<Button-1>", lambda e, k=key: self._set_sort(k))
            self._sort_btns[key] = b

        # Count + list
        self._count_var = tk.StringVar()
        tk.Label(self, textvariable=self._count_var, font=("Helvetica", 13, "bold"),
                 fg=C["dark"], bg=C["bg"]).pack(anchor="w", padx=14, pady=(10, 4))

        scroll_outer, self._rest_inner = scrollable_frame(self)
        scroll_outer.pack(fill="both", expand=True)
        self._filter_restaurants()

    def _set_category(self, cat):
        for k, w in self._cat_buttons.items():
            w.config(bg=C["orange"] if k == cat else C["grey_l"])
        self._active_cat = cat
        self._filter_restaurants()

    def _set_cuisine(self, cui):
        for k, w in self._cuisine_btns.items():
            w.config(bg=(C["orange"], C["white"])[k != cui] if True else None,
                     fg=(C["white"], C["grey"])[k != cui] if True else None)
        # Simpler:
        for k, w in self._cuisine_btns.items():
            if k == cui:
                w.config(bg=C["orange"], fg=C["white"])
            else:
                w.config(bg=C["grey_l"], fg=C["grey"])
        self._cuisine_filter = cui
        self._filter_restaurants()

    def _set_sort(self, key):
        self._sort = key
        for k, w in self._sort_btns.items():
            if k == key:
                w.config(bg=C["dark"], fg=C["white"])
            else:
                w.config(bg=C["white"], fg=C["grey"])
        self._filter_restaurants()

    def _filter_restaurants(self):
        q = self._search_var.get().lower()
        result = []
        for r in RESTAURANTS:
            if self._cuisine_filter != "All" and r["cuisine"] != self._cuisine_filter:
                continue
            if self._active_cat not in ("All", "🍽️"):
                if self._active_cat.lower() not in r["tags"].lower():
                    continue
            if q and q not in r["name"].lower() and q not in r["tags"].lower():
                continue
            result.append(r)

        if self._sort == "rating":
            result.sort(key=lambda x: -x["rating"])
        elif self._sort == "time":
            result.sort(key=lambda x: int(x["time"].split("-")[0]))
        elif self._sort == "price_range":
            result.sort(key=lambda x: len(x["price_range"]))

        self._count_var.set(f"{len(result)} restaurant{'s' if len(result) != 1 else ''} near you")
        self._render_restaurants(result)

    def _render_restaurants(self, rest_list):
        for w in self._rest_inner.winfo_children():
            w.destroy()
        for r in rest_list:
            self._make_card(r)

    def _make_card(self, r):
        frm = card_frame(self._rest_inner, pady=6, padx=12)

        img_row = tk.Frame(frm, bg=C["orange_l"], height=100)
        img_row.pack(fill="x")
        img_row.pack_propagate(False)
        tk.Label(img_row, text=r["emoji"], font=("Helvetica", 46),
                 bg=C["orange_l"]).pack(expand=True)
        if r["badge"]:
            tk.Label(img_row, text=r["badge"],
                     font=("Helvetica", 8, "bold"),
                     bg=C["orange"], fg=C["white"], padx=6, pady=2).place(x=8, y=8)

        fav_text = "❤️" if r["id"] in fav_restaurants else "🤍"
        fav_btn = tk.Label(img_row, text=fav_text, font=("Helvetica", 16),
                           bg=C["white"], cursor="hand2", padx=4, pady=2)
        fav_btn.place(relx=1.0, x=-8, y=8, anchor="ne")
        fav_btn.bind("<Button-1>", lambda e, rid=r["id"], lbl=fav_btn: self._toggle_fav(rid, lbl))

        info = tk.Frame(frm, bg=C["card"], padx=12, pady=10)
        info.pack(fill="x")
        tk.Label(info, text=r["name"], font=("Helvetica", 13, "bold"),
                 fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
        tk.Label(info, text=r["tags"], font=("Helvetica", 10),
                 fg=C["grey"], bg=C["card"], anchor="w").pack(fill="x")

        meta = tk.Frame(info, bg=C["card"])
        meta.pack(fill="x", pady=(4, 0))
        for text in [f"⭐ {r['rating']}", " • ", f"⏱ {r['time']}", " • ", r["price_range"]]:
            tk.Label(meta, text=text, font=("Helvetica", 10),
                     fg=C["dark"] if "⭐" in text else C["grey"],
                     bg=C["card"]).pack(side="left")

        # Bind click to navigate
        for widget in frm.winfo_children():
            try:
                widget.bind("<Button-1>",
                            lambda e, rid=r["id"]: self.app.show_page("restaurant", restaurant_id=rid))
            except Exception:
                pass
        img_row.bind("<Button-1>",
                     lambda e, rid=r["id"]: self.app.show_page("restaurant", restaurant_id=rid))

    def _toggle_fav(self, rid, lbl):
        if rid in fav_restaurants:
            fav_restaurants.discard(rid)
            lbl.config(text="🤍")
        else:
            fav_restaurants.add(rid)
            lbl.config(text="❤️")

    def refresh(self, **kwargs):
        self._filter_restaurants()


# ─────────────────────────────────────────────
#  SEARCH PAGE
# ─────────────────────────────────────────────
class SearchPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg"])
        self.app = app
        self._build()

    def _build(self):
        top = tk.Frame(self, bg=C["white"], pady=10)
        top.pack(fill="x")
        tk.Label(top, text="Search 🔍", font=("Helvetica", 16, "bold"),
                 fg=C["dark"], bg=C["white"]).pack(padx=14, anchor="w")
        s_frm = tk.Frame(top, bg=C["grey_l"])
        s_frm.pack(fill="x", padx=14, pady=(6, 0))
        tk.Label(s_frm, text="🔍", bg=C["grey_l"], font=("Helvetica", 12)).pack(side="left", padx=8)
        self._q = tk.StringVar()
        self._q.trace_add("write", lambda *_: self._search())
        tk.Entry(s_frm, textvariable=self._q, font=("Helvetica", 12),
                 bg=C["grey_l"], relief="flat", bd=0).pack(side="left", fill="x",
                                                            expand=True, ipady=10)

        self._tags_frame = tk.Frame(self, bg=C["bg"])
        self._tags_frame.pack(fill="x", padx=14, pady=8)
        tk.Label(self._tags_frame, text="🔥 Popular", font=("Helvetica", 12, "bold"),
                 fg=C["dark"], bg=C["bg"]).pack(anchor="w", pady=(4, 6))
        row = tk.Frame(self._tags_frame, bg=C["bg"])
        row.pack(fill="x")
        for t in ["🍔 Burger","🍕 Pizza","🍣 Sushi","🍛 Biryani","🌮 Tacos",
                  "🥗 Salad","🍜 Noodles","🥡 Dim Sum","🍰 Cake","🍱 Korean"]:
            lbl = tk.Label(row, text=t, font=("Helvetica", 9),
                           bg=C["grey_l"], fg=C["grey"],
                           padx=8, pady=4, cursor="hand2")
            lbl.pack(side="left", padx=2, pady=3)
            lbl.bind("<Button-1>", lambda e, tag=t: self._set_tag(tag))

        scroll_outer, self._inner = scrollable_frame(self)
        scroll_outer.pack(fill="both", expand=True)

    def _set_tag(self, tag):
        clean = tag.split(" ", 1)[-1] if " " in tag else tag
        self._q.set(clean)

    def _search(self):
        q = self._q.get().lower().strip()
        if q:
            self._tags_frame.pack_forget()
        else:
            self._tags_frame.pack(fill="x", padx=14, pady=8)
        for w in self._inner.winfo_children():
            w.destroy()
        if not q:
            return
        found = [r for r in RESTAURANTS
                 if q in r["name"].lower() or q in r["tags"].lower()
                 or any(q in item["name"].lower()
                        for sec in r["menu"].values() for item in sec)]
        if not found:
            tk.Label(self._inner, text="😕 No results found",
                     font=("Helvetica", 13), fg=C["grey"], bg=C["bg"]).pack(pady=40)
            return
        for r in found:
            frm = card_frame(self._inner, pady=5, padx=12)
            row = tk.Frame(frm, bg=C["card"], padx=12, pady=10)
            row.pack(fill="x")
            tk.Label(row, text=r["emoji"], font=("Helvetica", 28),
                     bg=C["card"]).pack(side="left", padx=(0, 12))
            info = tk.Frame(row, bg=C["card"])
            info.pack(side="left", fill="x", expand=True)
            tk.Label(info, text=r["name"], font=("Helvetica", 13, "bold"),
                     fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
            tk.Label(info, text=r["tags"], font=("Helvetica", 10),
                     fg=C["grey"], bg=C["card"], anchor="w").pack(fill="x")
            tk.Label(info, text=f"⭐ {r['rating']}  ⏱ {r['time']}",
                     font=("Helvetica", 10), fg=C["grey"],
                     bg=C["card"], anchor="w").pack(fill=  "x")
            for w in (frm, row, info):
                w.bind("<Button-1>",
                       lambda e, rid=r["id"]: self.app.show_page("restaurant", restaurant_id=rid))

    def refresh(self, **kwargs):
        self._q.set("")


# ─────────────────────────────────────────────
#  RESTAURANT DETAIL PAGE
# ─────────────────────────────────────────────
class RestaurantPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg"])
        self.app = app
        self._rest = None

    def refresh(self, restaurant_id=None, **kwargs):
        if restaurant_id is None:
            return
        self._rest = next((r for r in RESTAURANTS if r["id"] == restaurant_id), None)
        for w in self.winfo_children():
            w.destroy()
        if self._rest:
            self._build()

    def _build(self):
        r = self._rest
        # Hero
        hero = tk.Frame(self, bg=C["orange_l"], height=150)
        hero.pack(fill="x")
        hero.pack_propagate(False)
        tk.Label(hero, text=r["emoji"], font=("Helvetica", 60), bg=C["orange_l"]).pack(expand=True)
        back = tk.Label(hero, text="← Back", font=("Helvetica", 11, "bold"),
                        fg=C["dark"], bg=C["white"], padx=8, pady=4, cursor="hand2")
        back.place(x=10, y=10)
        back.bind("<Button-1>", lambda e: self.app.show_page("home"))

        # Info strip
        info_strip = tk.Frame(self, bg=C["white"], pady=12, padx=14)
        info_strip.pack(fill="x")
        tk.Label(info_strip, text=r["name"], font=("Helvetica", 18, "bold"),
                 fg=C["dark"], bg=C["white"], anchor="w").pack(fill="x")
        tk.Label(info_strip, text=r["tags"], font=("Helvetica", 11),
                 fg=C["grey"], bg=C["white"], anchor="w").pack(fill="x")
        meta = tk.Frame(info_strip, bg=C["white"])
        meta.pack(fill="x", pady=4)
        for text in [f"⭐ {r['rating']}", f"  ⏱ {r['time']}", "  🚚 Free delivery"]:
            tk.Label(meta, text=text, font=("Helvetica", 11),
                     bg=C["white"],
                     fg=C["dark"] if "⭐" in text else C["grey"]).pack(side="left")

        # Cart mini-bar
        self._cart_lbl_var = tk.StringVar()
        cart_bar = tk.Frame(self, bg=C["orange_l"], pady=6, padx=14)
        cart_bar.pack(fill="x")
        tk.Label(cart_bar, textvariable=self._cart_lbl_var,
                 font=("Helvetica", 10, "bold"),
                 fg=C["orange"], bg=C["orange_l"]).pack(side="left")
        ghost_btn(cart_bar, "View Cart →",
                  lambda: self.app.show_page("cart")).pack(side="right")
        self._update_cart_bar()

        # Menu
        scroll_outer, inner = scrollable_frame(self)
        scroll_outer.pack(fill="both", expand=True)
        for section, items in r["menu"].items():
            tk.Label(inner, text=section.upper(), font=("Helvetica", 11, "bold"),
                     fg=C["dark"], bg=C["bg"], anchor="w").pack(fill="x", padx=14, pady=(12, 4))
            for item in items:
                self._menu_item_card(inner, item)
        tk.Frame(inner, bg=C["bg"], height=20).pack()

    def _update_cart_bar(self):
        total_items = sum(v["qty"] for v in cart.values())
        total_price = sum(v["qty"] * v["price"] for v in cart.values())
        if total_items:
            self._cart_lbl_var.set(
                f"🛒  {total_items} item{'s' if total_items > 1 else ''} — ${total_price:.2f}")
        else:
            self._cart_lbl_var.set("Cart is empty")

    def _menu_item_card(self, parent, item):
        frm = card_frame(parent, pady=4, padx=12)
        row = tk.Frame(frm, bg=C["card"], padx=12, pady=10)
        row.pack(fill="x")

        info = tk.Frame(row, bg=C["card"])
        info.pack(side="left", fill="both", expand=True)
        tk.Label(info, text=item["name"], font=("Helvetica", 12, "bold"),
                 fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
        tk.Label(info, text=item["desc"], font=("Helvetica", 10),
                 fg=C["grey"], bg=C["card"], anchor="w",
                 wraplength=200, justify="left").pack(fill="x")
        tk.Label(info, text=f"${item['price']:.2f}",
                 font=("Helvetica", 11, "bold"), fg=C["orange"],
                 bg=C["card"], anchor="w").pack(fill="x", pady=(4, 0))

        right = tk.Frame(row, bg=C["card"])
        right.pack(side="right")

        key = item["name"]
        qty_var = tk.IntVar(value=cart[key]["qty"] if key in cart else 0)

        def update_qty(delta, k=key, qv=qty_var):
            new = max(0, qv.get() + delta)
            qv.set(new)
            if new == 0:
                cart.pop(k, None)
            else:
                cart[k] = {"price": item["price"], "qty": new, "emoji": self._rest["emoji"]}
            self.app._update_cart_badge()
            self._update_cart_bar()

        tk.Button(right, text="−", font=("Helvetica", 14, "bold"),
                  bg=C["white"], fg=C["orange"], relief="flat", bd=1,
                  highlightbackground=C["orange"], highlightthickness=1,
                  width=2, cursor="hand2",
                  command=lambda: update_qty(-1)).pack(side="left")
        tk.Label(right, textvariable=qty_var, font=("Helvetica", 12, "bold"),
                 fg=C["dark"], bg=C["card"], width=2).pack(side="left")
        tk.Button(right, text="+", font=("Helvetica", 14, "bold"),
                  bg=C["orange"], fg=C["white"], relief="flat", bd=0,
                  width=2, cursor="hand2", activebackground="#e55a25",
                  command=lambda: update_qty(1)).pack(side="left")


# ─────────────────────────────────────────────
#  CART PAGE  (with promo code + payment link)
# ─────────────────────────────────────────────
class CartPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg"])
        self.app = app
        self._promo_discount = 0.0
        self._promo_code     = ""

    def refresh(self, **kwargs):
        for w in self.winfo_children():
            w.destroy()
        self._promo_discount = 0.0
        self._promo_code     = ""
        self._build()

    def _build(self):
        tk.Label(self, text="🛒  My Cart", font=("Helvetica", 16, "bold"),
                 fg=C["dark"], bg=C["bg"]).pack(anchor="w", padx=14, pady=(14, 6))

        if not cart:
            tk.Label(self, text="🛒", font=("Helvetica", 56), bg=C["bg"]).pack(pady=(60, 10))
            tk.Label(self, text="Your cart is empty",
                     font=("Helvetica", 14), fg=C["grey"], bg=C["bg"]).pack()
            orange_btn(self, "Browse Restaurants",
                       lambda: self.app.show_page("home")).pack(pady=20)
            return

        scroll_outer, inner = scrollable_frame(self)
        scroll_outer.pack(fill="both", expand=True)

        # Cart items
        for name, info in list(cart.items()):
            frm = card_frame(inner, pady=5, padx=12)
            row = tk.Frame(frm, bg=C["card"], padx=12, pady=10)
            row.pack(fill="x")
            tk.Label(row, text=info.get("emoji", "🍽️"),
                     font=("Helvetica", 26), bg=C["card"]).pack(side="left", padx=(0, 10))
            mid = tk.Frame(row, bg=C["card"])
            mid.pack(side="left", fill="x", expand=True)
            tk.Label(mid, text=name, font=("Helvetica", 12, "bold"),
                     fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
            tk.Label(mid, text=f"${info['price']:.2f} each",
                     font=("Helvetica", 10), fg=C["grey"],
                     bg=C["card"], anchor="w").pack(fill="x")

            qty_frame = tk.Frame(row, bg=C["card"])
            qty_frame.pack(side="right")
            qty_var = tk.IntVar(value=info["qty"])

            def make_updater(k, qv):
                def _update(delta):
                    new_qty = max(0, qv.get() + delta)
                    qv.set(new_qty)
                    if new_qty == 0:
                        cart.pop(k, None)
                        self.refresh()
                    else:
                        cart[k]["qty"] = new_qty
                    self.app._update_cart_badge()
                    if hasattr(self, "_summary_frm"):
                        self._draw_summary()
                return _update

            upd = make_updater(name, qty_var)
            tk.Button(qty_frame, text="−", font=("Helvetica", 14, "bold"),
                      bg=C["white"], fg=C["orange"], relief="flat",
                      highlightbackground=C["orange"], highlightthickness=1,
                      width=2, cursor="hand2",
                      command=lambda u=upd: u(-1)).pack(side="left")
            tk.Label(qty_frame, textvariable=qty_var,
                     font=("Helvetica", 12, "bold"), fg=C["dark"],
                     bg=C["card"], width=2).pack(side="left")
            tk.Button(qty_frame, text="+", font=("Helvetica", 14, "bold"),
                      bg=C["orange"], fg=C["white"], relief="flat",
                      width=2, cursor="hand2",
                      command=lambda u=upd: u(1)).pack(side="left")

        # Promo code
        promo_frm = card_frame(inner, pady=5, padx=12)
        p_inner = tk.Frame(promo_frm, bg=C["card"], padx=12, pady=10)
        p_inner.pack(fill="x")
        tk.Label(p_inner, text="🎟️  Promo Code", font=("Helvetica", 11, "bold"),
                 fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
        p_row = tk.Frame(p_inner, bg=C["card"])
        p_row.pack(fill="x", pady=(6, 0))
        self._promo_var = tk.StringVar()
        self._promo_entry = tk.Entry(p_row, textvariable=self._promo_var,
                                     font=("Helvetica", 11), bg=C["grey_l"],
                                     relief="flat", bd=0, width=16)
        self._promo_entry.pack(side="left", ipady=6, padx=(0, 8))
        self._promo_entry.insert(0, "Enter code...")
        self._promo_entry.bind("<FocusIn>",
                               lambda e: self._promo_var.set("") if self._promo_var.get() == "Enter code..." else None)
        tk.Button(p_row, text="Apply", bg=C["orange"], fg=C["white"],
                  font=("Helvetica", 10, "bold"), relief="flat", bd=0,
                  padx=12, pady=5, cursor="hand2",
                  command=self._apply_promo).pack(side="left")
        self._promo_msg = tk.Label(p_inner, text="", font=("Helvetica", 9),
                                   bg=C["card"], anchor="w")
        self._promo_msg.pack(fill="x", pady=(4, 0))

        # Summary
        self._summary_frm = tk.Frame(inner, bg=C["bg"])
        self._summary_frm.pack(fill="x", padx=12, pady=8)
        self._draw_summary()

    def _apply_promo(self):
        code = self._promo_var.get().strip().upper()
        if code in PROMO_CODES:
            self._promo_discount = PROMO_CODES[code]
            self._promo_code     = code
            self._promo_msg.config(text=f"✅  {int(self._promo_discount*100)}% discount applied!",
                                   fg=C["green"])
        else:
            self._promo_discount = 0.0
            self._promo_code     = ""
            self._promo_msg.config(text="❌  Invalid promo code", fg=C["red"])
        self._draw_summary()

    def _draw_summary(self):
        for w in self._summary_frm.winfo_children():
            w.destroy()
        frm = self._summary_frm

        sub    = sum(v["qty"] * v["price"] for v in cart.values())
        deliv  = 2.99
        tax    = sub * 0.08
        disc   = sub * self._promo_discount
        total  = sub + deliv + tax - disc

        sum_card = tk.Frame(frm, bg=C["white"],
                            highlightbackground=C["border"], highlightthickness=1)
        sum_card.pack(fill="x", pady=4)
        rows_data = [("Subtotal", f"${sub:.2f}"),
                     ("Delivery fee", f"${deliv:.2f}"),
                     ("Tax (8%)", f"${tax:.2f}")]
        if disc > 0:
            rows_data.append((f"Promo ({self._promo_code})", f"-${disc:.2f}"))
        for label, val in rows_data:
            row = tk.Frame(sum_card, bg=C["white"])
            row.pack(fill="x", padx=14, pady=3)
            fg_val = C["green"] if label.startswith("Promo") else C["grey"]
            tk.Label(row, text=label, font=("Helvetica", 11),
                     fg=C["grey"], bg=C["white"]).pack(side="left")
            tk.Label(row, text=val, font=("Helvetica", 11),
                     fg=fg_val, bg=C["white"]).pack(side="right")

        tk.Frame(sum_card, bg=C["border"], height=1).pack(fill="x", padx=14)
        total_row = tk.Frame(sum_card, bg=C["white"])
        total_row.pack(fill="x", padx=14, pady=6)
        tk.Label(total_row, text="Total", font=("Helvetica", 13, "bold"),
                 fg=C["dark"], bg=C["white"]).pack(side="left")
        tk.Label(total_row, text=f"${total:.2f}", font=("Helvetica", 13, "bold"),
                 fg=C["dark"], bg=C["white"]).pack(side="right")

        # Payment method preview
        pm_card = tk.Frame(frm, bg=C["white"],
                           highlightbackground=C["border"], highlightthickness=1)
        pm_card.pack(fill="x", pady=4)
        pm_row = tk.Frame(pm_card, bg=C["white"])
        pm_row.pack(fill="x", padx=14, pady=10)
        tk.Label(pm_row, text=selected_payment["icon"], font=("Helvetica", 18),
                 bg=C["white"]).pack(side="left", padx=(0, 8))
        pm_info = tk.Frame(pm_row, bg=C["white"])
        pm_info.pack(side="left", fill="x", expand=True)
        tk.Label(pm_info, text=selected_payment["label"],
                 font=("Helvetica", 11, "bold"), fg=C["dark"],
                 bg=C["white"], anchor="w").pack(fill="x")
        tk.Label(pm_info, text=selected_payment["sub"],
                 font=("Helvetica", 10), fg=C["grey"],
                 bg=C["white"], anchor="w").pack(fill="x")
        change_lbl = tk.Label(pm_row, text="Change", font=("Helvetica", 10, "bold"),
                              fg=C["orange"], bg=C["white"], cursor="hand2")
        change_lbl.pack(side="right")
        change_lbl.bind("<Button-1>", lambda e: self.app.show_page("payment"))

        # Delivery address mini-card
        addr_card = tk.Frame(frm, bg=C["white"],
                             highlightbackground=C["border"], highlightthickness=1)
        addr_card.pack(fill="x", pady=4)
        addr_inner = tk.Frame(addr_card, bg=C["white"])
        addr_inner.pack(fill="x", padx=14, pady=10)
        tk.Label(addr_inner, text="📍", font=("Helvetica", 16),
                 bg=C["white"]).pack(side="left", padx=(0, 8))
        addr_info = tk.Frame(addr_inner, bg=C["white"])
        addr_info.pack(side="left", fill="x", expand=True)
        tk.Label(addr_info, text="Delivery Address",
                 font=("Helvetica", 11, "bold"), fg=C["dark"],
                 bg=C["white"], anchor="w").pack(fill="x")
        tk.Label(addr_info, text="123 Main Street, NYC",
                 font=("Helvetica", 10), fg=C["grey"],
                 bg=C["white"], anchor="w").pack(fill="x")

        orange_btn(frm, f"Proceed to Payment  •  ${total:.2f}",
                   lambda t=total: self._proceed_to_payment(t),
                   font_size=12).pack(fill="x", pady=8)

    def _proceed_to_payment(self, total):
        self.app.show_page("payment", total=total,
                           promo_code=self._promo_code,
                           promo_discount=self._promo_discount)


# ─────────────────────────────────────────────
#  PAYMENT PAGE  (new)
# ─────────────────────────────────────────────
class PaymentPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg"])
        self.app   = app
        self._total         = 0.0
        self._promo_code    = ""
        self._promo_discount= 0.0

    def refresh(self, total=0.0, promo_code="", promo_discount=0.0, **kwargs):
        self._total          = total
        self._promo_code     = promo_code
        self._promo_discount = promo_discount
        for w in self.winfo_children():
            w.destroy()
        self._build()

    def _build(self):
        # Header
        header = tk.Frame(self, bg=C["white"], pady=12, padx=14)
        header.pack(fill="x")
        back = tk.Label(header, text="←", font=("Helvetica", 18),
                        fg=C["orange"], bg=C["white"], cursor="hand2")
        back.pack(side="left")
        back.bind("<Button-1>", lambda e: self.app.show_page("cart"))
        tk.Label(header, text="Payment", font=("Helvetica", 16, "bold"),
                 fg=C["dark"], bg=C["white"]).pack(side="left", padx=12)

        scroll_outer, inner = scrollable_frame(self)
        scroll_outer.pack(fill="both", expand=True)

        # Amount summary mini-card
        amt_card = card_frame(inner, pady=6, padx=12)
        amt_inner = tk.Frame(amt_card, bg=C["card"], padx=14, pady=14)
        amt_inner.pack(fill="x")
        tk.Label(amt_inner, text="Amount to Pay", font=("Helvetica", 11),
                 fg=C["grey"], bg=C["card"], anchor="w").pack(fill="x")
        total_text = f"${self._total:.2f}" if self._total > 0 else self._calc_total_str()
        tk.Label(amt_inner, text=total_text, font=("Helvetica", 24, "bold"),
                 fg=C["orange"], bg=C["card"], anchor="w").pack(fill="x")
        if self._promo_code:
            tk.Label(amt_inner, text=f"✅ Promo '{self._promo_code}' applied",
                     font=("Helvetica", 9), fg=C["green"],
                     bg=C["card"], anchor="w").pack(fill="x")

        # Payment methods
        section_title_inner(inner, "Choose Payment Method")
        global selected_payment
        self._pm_frames = {}
        for pm in PAYMENT_METHODS:
            self._make_pm_row(inner, pm)

        # UPI detail input (shown if UPI selected)
        self._upi_frame = card_frame(inner, pady=4, padx=12)
        upi_inner = tk.Frame(self._upi_frame, bg=C["card"], padx=14, pady=12)
        upi_inner.pack(fill="x")
        tk.Label(upi_inner, text="Enter UPI ID", font=("Helvetica", 11, "bold"),
                 fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
        self._upi_var = tk.StringVar()
        tk.Entry(upi_inner, textvariable=self._upi_var,
                 font=("Helvetica", 11), bg=C["grey_l"],
                 relief="flat", bd=0,
                 placeholder="yourname@upi").pack(fill="x", ipady=7, pady=(4, 0))
        self._update_upi_visibility()

        # Card detail input (shown if Card selected)
        self._card_frame = card_frame(inner, pady=4, padx=12)
        card_inner = tk.Frame(self._card_frame, bg=C["card"], padx=14, pady=12)
        card_inner.pack(fill="x")
        tk.Label(card_inner, text="Card Details", font=("Helvetica", 11, "bold"),
                 fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
        self._card_num_var = tk.StringVar()
        tk.Entry(card_inner, textvariable=self._card_num_var,
                 font=("Helvetica", 11), bg=C["grey_l"],
                 relief="flat", bd=0).pack(fill="x", ipady=7, pady=(4, 4))
        self._card_num_var.set("•••• •••• •••• ••••")
        self._card_num_var.trace_add("write", self._format_card_number)
        exp_cvv_row = tk.Frame(card_inner, bg=C["card"])
        exp_cvv_row.pack(fill="x")
        self._exp_var = tk.StringVar()
        tk.Entry(exp_cvv_row, textvariable=self._exp_var,
                 font=("Helvetica", 11), bg=C["grey_l"],
                 relief="flat", bd=0, width=8).pack(side="left", ipady=7, padx=(0, 6))
        self._exp_var.set("MM/YY")
        self._cvv_var = tk.StringVar()
        tk.Entry(exp_cvv_row, textvariable=self._cvv_var, show="●",
                 font=("Helvetica", 11), bg=C["grey_l"],
                 relief="flat", bd=0, width=6).pack(side="left", ipady=7)
        self._cvv_var.set("CVV")
        self._update_card_visibility()

        # Tip selector
        section_title_inner(inner, "Add a Tip 🙏")
        tip_card = card_frame(inner, pady=4, padx=12)
        tip_inner = tk.Frame(tip_card, bg=C["card"], padx=14, pady=12)
        tip_inner.pack(fill="x")
        self._tip_var = tk.IntVar(value=0)
        tip_row = tk.Frame(tip_inner, bg=C["card"])
        tip_row.pack(fill="x")
        for tip_pct in [0, 10, 15, 20, 25]:
            lbl_text = "No Tip" if tip_pct == 0 else f"{tip_pct}%"
            b = tk.Button(tip_row, text=lbl_text, font=("Helvetica", 10, "bold"),
                          bg=C["orange"] if tip_pct == 0 else C["grey_l"],
                          fg=C["white"] if tip_pct == 0 else C["grey"],
                          relief="flat", bd=0, cursor="hand2", padx=8, pady=4,
                          command=lambda p=tip_pct, btn=None: self._set_tip(p))
            b.pack(side="left", padx=3)
            b.config(command=lambda p=tip_pct, w=b: self._set_tip(p, w))
            self._pm_frames[f"tip_{tip_pct}"] = b

        # Place order button
        self._place_btn = orange_btn(inner, self._place_btn_text(),
                                     self._place_order, font_size=12)
        self._place_btn.pack(fill="x", padx=12, pady=10)

        # Secure badge
        tk.Label(inner, text="🔒  Payments are 100% secure & encrypted",
                 font=("Helvetica", 9), fg=C["grey"],
                 bg=C["bg"]).pack(pady=(0, 16))

    def _calc_total_str(self):
        sub   = sum(v["qty"] * v["price"] for v in cart.values())
        disc  = sub * self._promo_discount
        total = sub + 2.99 + sub * 0.08 - disc
        return f"${total:.2f}"

    def _place_btn_text(self):
        txt = self._calc_total_str() if self._total == 0 else f"${self._total:.2f}"
        return f"Place Order  •  {txt}"

    def _make_pm_row(self, parent, pm):
        frm = card_frame(parent, pady=3, padx=12)
        row = tk.Frame(frm, bg=C["card"], padx=14, pady=10)
        row.pack(fill="x")
        is_sel = selected_payment["key"] == pm["key"]
        radio_color = C["orange"] if is_sel else C["grey_l"]
        radio = tk.Label(row, text="●" if is_sel else "○",
                         font=("Helvetica", 16), fg=radio_color,
                         bg=C["card"], cursor="hand2")
        radio.pack(side="left", padx=(0, 10))
        icon = tk.Label(row, text=pm["icon"], font=("Helvetica", 20), bg=C["card"])
        icon.pack(side="left", padx=(0, 10))
        info_frm = tk.Frame(row, bg=C["card"])
        info_frm.pack(side="left", fill="x", expand=True)
        tk.Label(info_frm, text=pm["label"], font=("Helvetica", 12, "bold"),
                 fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
        tk.Label(info_frm, text=pm["sub"], font=("Helvetica", 10),
                 fg=C["grey"], bg=C["card"], anchor="w").pack(fill="x")
        for w in (frm, row, radio, icon, info_frm):
            w.bind("<Button-1>",
                   lambda e, p=pm: self._select_payment(p))
        self._pm_frames[pm["key"]] = (frm, radio)

    def _select_payment(self, pm):
        global selected_payment
        selected_payment = pm
        for w in self.winfo_children():
            w.destroy()
        self._build()

    def _update_upi_visibility(self):
        if selected_payment["key"] == "upi":
            self._upi_frame.pack(fill="x", padx=12, pady=4)
        else:
            self._upi_frame.pack_forget()

    def _update_card_visibility(self):
        if selected_payment["key"] == "card":
            self._card_frame.pack(fill="x", padx=12, pady=4)
        else:
            self._card_frame.pack_forget()

    def _format_card_number(self, *_):
        raw = self._card_num_var.get().replace(" ", "").replace("•", "")
        if raw.isdigit():
            chunks = [raw[i:i+4] for i in range(0, min(len(raw), 16), 4)]
            self._card_num_var.set(" ".join(chunks))

    def _set_tip(self, pct, btn_widget=None):
        self._tip_var.set(pct)
        for key, w in self._pm_frames.items():
            if key.startswith("tip_"):
                tip_val = int(key.split("_")[1])
                w.config(bg=C["orange"] if tip_val == pct else C["grey_l"],
                         fg=C["white"] if tip_val == pct else C["grey"])

    def _place_order(self):
        if not cart:
            messagebox.showwarning("SwiftBite", "Your cart is empty!")
            return

        sub   = sum(v["qty"] * v["price"] for v in cart.values())
        disc  = sub * self._promo_discount
        tip   = sub * (self._tip_var.get() / 100) if hasattr(self, "_tip_var") else 0
        total = sub + 2.99 + sub * 0.08 - disc + tip

        order = {
            "id":       len(orders) + 1,
            "items":    {k: dict(v) for k, v in cart.items()},
            "subtotal": sub,
            "discount": disc,
            "tip":      tip,
            "total":    total,
            "status":   "On the way 🛵",
            "time":     time.strftime("%I:%M %p"),
            "payment":  selected_payment["label"],
            "promo":    self._promo_code,
        }
        orders.insert(0, order)
        cart.clear()
        self.app._update_cart_badge()
        self.app.show_page("confirm", order=order)


# ─────────────────────────────────────────────
#  ORDER CONFIRMATION PAGE  (new)
# ─────────────────────────────────────────────
class ConfirmPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg"])
        self.app = app

    def refresh(self, order=None, **kwargs):
        for w in self.winfo_children():
            w.destroy()
        if order:
            self._build(order)

    def _build(self, order):
        # Big success tick
        tk.Label(self, text="✅", font=("Helvetica", 64), bg=C["bg"]).pack(pady=(50, 6))
        tk.Label(self, text="Order Placed!", font=("Helvetica", 22, "bold"),
                 fg=C["dark"], bg=C["bg"]).pack()
        tk.Label(self, text="Your food is being prepared 🍳",
                 font=("Helvetica", 12), fg=C["grey"], bg=C["bg"]).pack(pady=(4, 20))

        # Order summary card
        frm = card_frame(self, pady=6, padx=20)
        inner = tk.Frame(frm, bg=C["card"], padx=16, pady=14)
        inner.pack(fill="x")
        tk.Label(inner, text=f"Order #{order['id']}", font=("Helvetica", 13, "bold"),
                 fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
        tk.Label(inner, text=order["time"], font=("Helvetica", 10),
                 fg=C["grey"], bg=C["card"], anchor="w").pack(fill="x", pady=(0, 8))

        for name, info in order["items"].items():
            row = tk.Frame(inner, bg=C["card"])
            row.pack(fill="x", pady=2)
            tk.Label(row, text=f"{info['qty']}×  {name}", font=("Helvetica", 11),
                     fg=C["dark"], bg=C["card"], anchor="w").pack(side="left")
            tk.Label(row, text=f"${info['price'] * info['qty']:.2f}",
                     font=("Helvetica", 11), fg=C["grey"],
                     bg=C["card"]).pack(side="right")

        tk.Frame(inner, bg=C["border"], height=1).pack(fill="x", pady=6)
        total_row = tk.Frame(inner, bg=C["card"])
        total_row.pack(fill="x")
        tk.Label(total_row, text="Total Paid", font=("Helvetica", 12, "bold"),
                 fg=C["dark"], bg=C["card"]).pack(side="left")
        tk.Label(total_row, text=f"${order['total']:.2f}",
                 font=("Helvetica", 12, "bold"), fg=C["orange"],
                 bg=C["card"]).pack(side="right")

        pm_row = tk.Frame(inner, bg=C["card"])
        pm_row.pack(fill="x", pady=(4, 0))
        tk.Label(pm_row, text=f"💳  {order['payment']}",
                 font=("Helvetica", 10), fg=C["grey"],
                 bg=C["card"]).pack(side="left")
        if order.get("promo"):
            tk.Label(pm_row, text=f"🎟️ {order['promo']}",
                     font=("Helvetica", 10), fg=C["green"],
                     bg=C["card"]).pack(side="right")

        # ETA
        eta_card = card_frame(self, pady=6, padx=20)
        eta_inner = tk.Frame(eta_card, bg=C["green_l"], padx=16, pady=12)
        eta_inner.pack(fill="x")
        eta_row = tk.Frame(eta_inner, bg=C["green_l"])
        eta_row.pack(fill="x")
        tk.Label(eta_row, text="⏱  Estimated Delivery",
                 font=("Helvetica", 11), fg=C["green"],
                 bg=C["green_l"]).pack(side="left")
        eta = f"{random.randint(25, 45)} minutes"
        tk.Label(eta_row, text=eta, font=("Helvetica", 11, "bold"),
                 fg=C["green"], bg=C["green_l"]).pack(side="right")

        # Buttons
        btn_frm = tk.Frame(self, bg=C["bg"])
        btn_frm.pack(fill="x", padx=20, pady=14)
        orange_btn(btn_frm, "Track Order 🛵",
                   lambda: self.app.show_page("tracking"),
                   font_size=12).pack(fill="x", pady=(0, 8))
        ghost_btn(btn_frm, "Back to Home",
                  lambda: self.app.show_page("home"),
                  font_size=11).pack(fill="x")


# ─────────────────────────────────────────────
#  ORDERS PAGE
# ─────────────────────────────────────────────
class OrdersPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg"])
        self.app = app

    def refresh(self, **kwargs):
        for w in self.winfo_children():
            w.destroy()
        self._build()

    def _build(self):
        tk.Label(self, text="📋  My Orders", font=("Helvetica", 16, "bold"),
                 fg=C["dark"], bg=C["bg"]).pack(anchor="w", padx=14, pady=(14, 6))

        demo_orders = [
            {"id": 99, "items": {"Classic Beef Burger": {"qty": 1, "price": 12.99},
                                 "Crispy Fries":        {"qty": 1, "price": 4.99}},
             "total": 20.97, "status": "Delivered ✓", "time": "Yesterday 7:30 PM",
             "payment": "UPI / Google Pay", "promo": ""},
            {"id": 98, "items": {"Salmon Roll": {"qty": 2, "price": 14.99}},
             "total": 32.97, "status": "Delivered ✓", "time": "3 days ago",
             "payment": "Credit / Debit Card", "promo": "SWIFT10"},
        ]
        all_orders = orders + demo_orders

        if not all_orders:
            tk.Label(self, text="📋", font=("Helvetica", 48), bg=C["bg"]).pack(pady=40)
            tk.Label(self, text="No orders yet",
                     font=("Helvetica", 13), fg=C["grey"], bg=C["bg"]).pack()
            return

        scroll_outer, inner = scrollable_frame(self)
        scroll_outer.pack(fill="both", expand=True)

        for order in all_orders:
            frm = card_frame(inner, pady=5, padx=12)
            body = tk.Frame(frm, bg=C["card"], padx=12, pady=10)
            body.pack(fill="x")

            top_row = tk.Frame(body, bg=C["card"])
            top_row.pack(fill="x")
            item_names = ", ".join(f"{v.get('qty',1)}× {k}"
                                   for k, v in order["items"].items())
            tk.Label(top_row, text=item_names, font=("Helvetica", 11, "bold"),
                     fg=C["dark"], bg=C["card"], anchor="w",
                     wraplength=230, justify="left").pack(side="left", fill="x", expand=True)

            on_way = "On the way" in order["status"]
            sbg = C["amber_l"] if on_way else C["green_l"]
            sfg = C["amber"]   if on_way else C["green"]
            tk.Label(top_row, text=order["status"],
                     font=("Helvetica", 9, "bold"),
                     bg=sbg, fg=sfg, padx=6, pady=3).pack(side="right")

            tk.Label(body, text=order["time"], font=("Helvetica", 9),
                     fg=C["grey"], bg=C["card"], anchor="w").pack(fill="x")

            # Payment method shown
            pm_label = order.get("payment", "")
            if pm_label:
                tk.Label(body, text=f"💳  {pm_label}", font=("Helvetica", 9),
                         fg=C["grey"], bg=C["card"], anchor="w").pack(fill="x")

            bot_row = tk.Frame(body, bg=C["card"])
            bot_row.pack(fill="x", pady=(6, 0))
            tk.Label(bot_row, text=f"${order['total']:.2f}",
                     font=("Helvetica", 13, "bold"), fg=C["dark"],
                     bg=C["card"]).pack(side="left")

            btn_txt = "Track Order" if on_way else "Reorder"
            btn_cmd = (lambda: self.app.show_page("tracking")) if on_way else self._reorder
            ghost_btn(bot_row, btn_txt, btn_cmd).pack(side="right")

    def _reorder(self):
        messagebox.showinfo("SwiftBite", "Items added to cart! 🛒")


# ─────────────────────────────────────────────
#  TRACKING PAGE  (unchanged layout)
# ─────────────────────────────────────────────
class TrackingPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg"])
        self.app = app
        self._anim_pos     = 0
        self._anim_running = False

    def refresh(self, **kwargs):
        for w in self.winfo_children():
            w.destroy()
        self._anim_running = False
        self._build()

    def _build(self):
        back_lbl = tk.Label(self, text="← Back", font=("Helvetica", 11, "bold"),
                            fg=C["orange"], bg=C["bg"], cursor="hand2")
        back_lbl.pack(anchor="w", padx=14, pady=(10, 0))
        back_lbl.bind("<Button-1>", lambda e: self.app.show_page("orders"))

        map_canvas = tk.Canvas(self, bg="#C8E6C9", height=160, highlightthickness=0)
        map_canvas.pack(fill="x", padx=14, pady=8)
        map_canvas.create_text(200, 80, text="🗺️ Live Map", font=("Helvetica", 14), fill="#2E7D32")
        self._rider  = map_canvas.create_text(40, 80, text="🛵", font=("Helvetica", 24))
        self._canvas = map_canvas
        self._anim_running = True
        self._animate_rider()

        status_card = card_frame(self, pady=6, padx=14)
        status_inner = tk.Frame(status_card, bg=C["card"], padx=14, pady=14)
        status_inner.pack(fill="x")
        tk.Label(status_inner, text="On the way! 🚀",
                 font=("Helvetica", 16, "bold"), fg=C["dark"],
                 bg=C["card"], anchor="w").pack(fill="x")
        tk.Label(status_inner, text="Estimated arrival in 12 minutes",
                 font=("Helvetica", 11), fg=C["grey"],
                 bg=C["card"], anchor="w").pack(fill="x", pady=(2, 14))

        steps = [
            ("Order Placed ✓",      "9:30 PM", True),
            ("Order Confirmed ✓",   "9:32 PM", True),
            ("Out for Delivery 🛵", "9:38 PM", True),
            ("Delivered",           "~9:50 PM", False),
        ]
        for label, t, done in steps:
            row = tk.Frame(status_inner, bg=C["card"])
            row.pack(fill="x", pady=2)
            tk.Label(row, text="●", font=("Helvetica", 12),
                     fg=C["orange"] if done else C["grey_l"],
                     bg=C["card"]).pack(side="left", padx=(0, 10))
            tk.Label(row, text=label,
                     font=("Helvetica", 11, "bold" if done else "normal"),
                     fg=C["dark"] if done else C["grey"],
                     bg=C["card"]).pack(side="left")
            tk.Label(row, text=t, font=("Helvetica", 10),
                     fg=C["grey"], bg=C["card"]).pack(side="right")

        partner_card = card_frame(self, pady=6, padx=14)
        p_inner = tk.Frame(partner_card, bg=C["card"], padx=14, pady=12)
        p_inner.pack(fill="x")
        tk.Label(p_inner, text="👨‍🍳", font=("Helvetica", 32), bg=C["card"]).pack(side="left", padx=(0, 10))
        p_info = tk.Frame(p_inner, bg=C["card"])
        p_info.pack(side="left", fill="x", expand=True)
        tk.Label(p_info, text="Rahul Kumar", font=("Helvetica", 13, "bold"),
                 fg=C["dark"], bg=C["card"], anchor="w").pack(fill="x")
        tk.Label(p_info, text="Delivery Partner  ⭐ 4.9",
                 font=("Helvetica", 10), fg=C["grey"],
                 bg=C["card"], anchor="w").pack(fill="x")
        btns = tk.Frame(p_inner, bg=C["card"])
        btns.pack(side="right")
        for icon, tip in [("📞", "Calling Rahul..."), ("💬", "Opening chat...")]:
            b = tk.Label(btns, text=icon, font=("Helvetica", 20),
                         bg=C["grey_l"], padx=6, pady=6, cursor="hand2")
            b.pack(side="left", padx=3)
            b.bind("<Button-1>", lambda e, m=tip: messagebox.showinfo("SwiftBite", m))

    def _animate_rider(self):
        if not self._anim_running:
            return
        try:
            w = self._canvas.winfo_width() or 380
            self._anim_pos = (self._anim_pos + 3) % (w - 40)
            self._canvas.coords(self._rider, 40 + self._anim_pos, 80)
            self.after(50, self._animate_rider)
        except tk.TclError:
            pass


# ─────────────────────────────────────────────
#  PROFILE PAGE  (unchanged layout)
# ─────────────────────────────────────────────
class ProfilePage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg"])
        self.app = app

    def refresh(self, **kwargs):
        for w in self.winfo_children():
            w.destroy()
        self._build()

    def _build(self):
        header = tk.Frame(self, bg=C["white"], pady=16)
        header.pack(fill="x")
        tk.Label(header, text=current_user["name"][0].upper(),
                 font=("Helvetica", 24, "bold"),
                 bg=C["orange"], fg=C["white"], width=3, height=1).pack(side="left", padx=(16, 10))
        info = tk.Frame(header, bg=C["white"])
        info.pack(side="left")
        tk.Label(info, text=current_user["name"],
                 font=("Helvetica", 15, "bold"), fg=C["dark"],
                 bg=C["white"], anchor="w").pack(fill="x")
        tk.Label(info, text=current_user["email"],
                 font=("Helvetica", 10), fg=C["grey"],
                 bg=C["white"], anchor="w").pack(fill="x")
        tk.Label(info, text=current_user.get("phone", ""),
                 font=("Helvetica", 10), fg=C["grey"],
                 bg=C["white"], anchor="w").pack(fill="x")

        hr(self)
        scroll_outer, inner = scrollable_frame(self)
        scroll_outer.pack(fill="both", expand=True)

        menu_items = [
            ("📍", "Saved Addresses",  "#ffe0d1", lambda: messagebox.showinfo("SwiftBite", "Manage your saved addresses here.")),
            ("💳", "Payment Methods",  "#e6f1fb", lambda: self.app.show_page("payment")),
            ("📋", "My Orders",        "#eaf3de", lambda: self.app.show_page("orders")),
            ("❤️", "Favourites",       "#ffe0d1", self._show_favs),
            ("🔔", "Notifications",    "#EEEDFE", lambda: messagebox.showinfo("SwiftBite", "Notification settings.")),
            ("❓", "Help & Support",   "#e6f1fb", lambda: messagebox.showinfo("SwiftBite", "Contact us at support@swiftbite.com")),
        ]
        for icon, label, ibg, cmd in menu_items:
            self._menu_row(inner, icon, label, ibg, cmd)

        hr(inner)
        logout = tk.Label(inner, text="🚪  Log Out",
                          font=("Helvetica", 13, "bold"),
                          fg=C["red"], bg=C["bg"],
                          cursor="hand2", padx=14, pady=10)
        logout.pack(anchor="w", padx=14)
        logout.bind("<Button-1>", self._logout)

    def _menu_row(self, parent, icon, label, ibg, cmd):
        frm = tk.Frame(parent, bg=C["bg"], cursor="hand2")
        frm.pack(fill="x", padx=14, pady=2)
        ico = tk.Label(frm, text=icon, font=("Helvetica", 16), bg=ibg, padx=6, pady=4)
        ico.pack(side="left", padx=(0, 10))
        lbl = tk.Label(frm, text=label, font=("Helvetica", 12), fg=C["dark"], bg=C["bg"])
        lbl.pack(side="left")
        tk.Label(frm, text="›", font=("Helvetica", 16), fg=C["grey"], bg=C["bg"]).pack(side="right")
        for w in (frm, ico, lbl):
            w.bind("<Button-1>", lambda e, c=cmd: c())

    def _show_favs(self):
        if not fav_restaurants:
            messagebox.showinfo("Favourites",
                                "No favourite restaurants yet.\nTap ❤️ on any restaurant to save it!")
            return
        names = [r["name"] for r in RESTAURANTS if r["id"] in fav_restaurants]
        messagebox.showinfo("Your Favourites", "\n".join(f"❤️  {n}" for n in names))

    def _logout(self, event=None):
        global current_user
        if messagebox.askyesno("Log Out", "Are you sure you want to log out?"):
            current_user = None
            cart.clear()
            self.app._update_cart_badge()
            self.app.show_page("login")


# ─────────────────────────────────────────────
#  SMALL UTILITIES
# ─────────────────────────────────────────────
def section_title_inner(parent, text):
    """Section title for use inside scrollable inner frames."""
    tk.Label(parent, text=text, bg=C["bg"],
             font=("Helvetica", 12, "bold"), fg=C["dark"]).pack(
        anchor="w", padx=14, pady=(10, 4))


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    app = SwiftBiteApp()
    app.mainloop()
