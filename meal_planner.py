import random
import tkinter as tk
from tkinter import ttk

BG = "#1a1a2e"
CARD_BG = "#16213e"
CARD_BORDER = "#2a2a4a"
TEXT = "#e0e0e0"
TITLE = "#e94560"
SECTION = "#4ecca3"
DAY = "#f5a623"
SUB = "#89c4f4"
BTN_BG = "#0f3460"
BTN_FG = "#4ecca3"
BTN_HOVER = "#1a4a7a"

PANTRY = [
    "ground chicken", "ground beef", "steaks", "chicken thighs (frozen)",
    "eggs", "banana", "frozen strawberry", "frozen blueberry",
    "sweet potato", "carrots", "potatoes", "Greek yogurt",
    "sourdough starter", "tortillas", "cheese", "lime", "sour cream",
    "honey", "maple syrup", "monk fruit",
    "chocolate protein powder", "strawberry protein powder",
    "PB powder (dehydrated peanut butter)", "almond butter", "macadamia milk",
    "olive oil", "rice", "pasta", "elbow macaroni", "jar pasta sauce",
    "pizza sauce", "taco seasoning", "buffalo hot sauce", "vinegar",
    "garlic powder", "onion", "parmesan or shredded mozzarella",
]

def creami_steps(fruit_line, sweetener_line, protein_label):
    return [
        f"In blender, add: 1 cup Greek yogurt, 1 scoop {protein_label} protein powder, 1/2 cup macadamia milk.",
        fruit_line,
        sweetener_line,
        "Taste the blend before freezing. Cold dulls sweetness, so it should taste a bit too sweet warm.",
        "Blend 30 seconds until smooth, no chunks.",
        "Pour into empty Creami pint, level with a spoon, snap on lid.",
        "Put in freezer, flat and level, for a full 24 hours.",
        "Run on Lite Ice Cream setting. If crumbly, add 2 tablespoons macadamia milk and re-spin.",
    ]

LUNCH_OPTIONS = [
    {
        "name": "Creami Strawberry",
        "ingredients": ["Greek yogurt", "strawberry protein powder", "frozen strawberry", "macadamia milk", "honey"],
        "steps": creami_steps(
            "Add 1/2 cup frozen strawberries.",
            "Add 1 tablespoon honey.",
            "strawberry",
        ),
        "tags": ["creami"],
    },
    {
        "name": "Creami Blueberry",
        "ingredients": ["Greek yogurt", "strawberry protein powder", "frozen blueberry", "macadamia milk", "monk fruit"],
        "steps": creami_steps(
            "Add 1/2 cup frozen blueberries.",
            "Add 1 teaspoon monk fruit sweetener.",
            "strawberry",
        ),
        "tags": ["creami"],
    },
    {
        "name": "Creami Chocolate Banana",
        "ingredients": ["Greek yogurt", "chocolate protein powder", "banana (frozen chunks)", "macadamia milk", "PB powder (optional)"],
        "steps": creami_steps(
            "Add 1 whole banana, broken into chunks and pre frozen overnight.",
            "Add 1 tablespoon PB powder (optional) for peanut butter flavor.",
            "chocolate",
        ),
        "tags": ["creami"],
    },
    {
        "name": "Creami Mixed Berry",
        "ingredients": ["Greek yogurt", "strawberry protein powder", "frozen strawberry", "frozen blueberry", "macadamia milk", "maple syrup"],
        "steps": creami_steps(
            "Add 1/4 cup frozen strawberries and 1/4 cup frozen blueberries.",
            "Add 1 tablespoon maple syrup.",
            "strawberry",
        ),
        "tags": ["creami"],
    },
    {
        "name": "Creami PB and J",
        "ingredients": ["Greek yogurt", "strawberry protein powder", "frozen strawberry", "almond butter or PB powder", "macadamia milk", "honey"],
        "steps": creami_steps(
            "Add 1/2 cup frozen strawberries and 1 tablespoon almond butter (or 2 tablespoons PB powder).",
            "Add 1 tablespoon honey.",
            "strawberry",
        ),
        "tags": ["creami"],
    },
    {
        "name": "Loaded Air Fryer Egg Bites",
        "ingredients": ["eggs", "ground chicken or ground beef", "cheese", "salt", "pepper"],
        "steps": [
            "Crack 3 eggs in a bowl, add pinch of salt and pepper, whisk with fork.",
            "Stir into the eggs: 2 tablespoons pre cooked crumbled beef or chicken, 1 tablespoon shredded cheese.",
            "Pour evenly into 2 or 3 silicone muffin top molds.",
            "Air fry 350F for 9 minutes until puffed and set.",
            "Pop out, sprinkle more cheese on top if you want. Eat.",
        ],
        "tags": ["eggs"],
    },
    {
        "name": "Sweet Potato and Chicken Egg Bites",
        "ingredients": ["sweet potato", "eggs", "ground chicken", "cheese"],
        "steps": [
            "Stab sweet potato, air fry 380F for 35 minutes.",
            "Crack 3 eggs in a bowl, whisk with a fork, add pinch of salt.",
            "Stir into eggs: 2 tablespoons pre cooked ground chicken, 1 tablespoon shredded cheese.",
            "Pour into silicone molds, add to the air fryer next to the potato for the last 9 minutes.",
            "Split potato on a plate, top with egg bites and any extra chicken.",
        ],
        "tags": ["eggs", "hash"],
    },
    {
        "name": "Yogurt Protein Bowl",
        "ingredients": ["Greek yogurt", "strawberry or chocolate protein powder", "banana", "frozen blueberry", "honey"],
        "steps": [
            "Scoop 1 cup Greek yogurt into a bowl.",
            "Add 1 scoop protein powder (strawberry or chocolate), stir with a spoon until smooth. Add 1 tablespoon macadamia milk if too thick.",
            "Break 1 banana into chunks with your hands, drop on top.",
            "Sprinkle 1/4 cup frozen blueberries over the bowl.",
            "Drizzle 1 teaspoon honey on top. Eat.",
        ],
        "tags": ["yogurt bowl"],
    },
    {
        "name": "Egg Bite Breakfast Taco",
        "ingredients": ["tortillas", "eggs", "ground chicken or beef", "cheese"],
        "steps": [
            "Crack 2 eggs in a bowl, whisk with a fork, add pinch of salt.",
            "Stir in 2 tablespoons pre cooked meat and 1 tablespoon shredded cheese.",
            "Pour into a silicone mold, air fry 350F for 8 to 9 minutes.",
            "Lay tortilla in a dry pan for 20 seconds to warm it up.",
            "Drop egg bite on tortilla, add extra cheese, fold, eat.",
        ],
        "tags": ["eggs", "taco"],
    },
    {
        "name": "Banana Protein Smoothie",
        "ingredients": ["banana", "Greek yogurt", "chocolate or strawberry protein powder", "macadamia milk"],
        "steps": [
            "In blender: 1 banana (broken up), 1/2 cup Greek yogurt, 1 scoop protein powder.",
            "Add 1 cup macadamia milk.",
            "Blend 30 seconds until smooth.",
            "Pour into a glass and drink. Rinse blender right away or it will get gross.",
        ],
        "tags": ["smoothie"],
    },
    {
        "name": "Stovetop Egg and Meat Skillet",
        "ingredients": ["eggs", "ground chicken or ground beef", "cheese", "olive oil", "salt", "pepper"],
        "steps": [
            "Heat 1 teaspoon olive oil in a skillet on medium.",
            "Add 1/2 pound ground meat, break up with a spatula, cook 5 minutes until no pink.",
            "Push meat to one side or remove to a plate. Crack 3 eggs into the pan, scramble until just set.",
            "Fold meat back in, top with 1/4 cup shredded cheese, cover 30 seconds to melt.",
            "Eat from the pan or plate. No air fryer needed.",
        ],
        "tags": ["eggs", "skillet"],
    },
    {
        "name": "Sweet Potato Hash and Eggs",
        "ingredients": ["sweet potato", "eggs", "ground chicken", "olive oil", "salt", "pepper"],
        "steps": [
            "Dice 1 small sweet potato into 1/2 inch cubes. Heat 1 tablespoon olive oil in a skillet on medium.",
            "Cook sweet potato 8 to 10 minutes, stirring, until almost tender.",
            "Add 1/2 pound ground chicken, break up, cook until no pink. Season with salt and pepper.",
            "Make 2 wells in the hash, crack an egg into each, cover, cook 3 to 4 minutes until whites set.",
            "Slide onto a plate. Hot sauce optional.",
        ],
        "tags": ["eggs", "hash", "skillet"],
    },
    {
        "name": "Firecracker Ground Chicken Bowl",
        "ingredients": ["ground chicken", "buffalo hot sauce", "vinegar", "honey or monk fruit", "garlic powder", "rice or sweet potato"],
        "steps": [
            "Brown 1 pound ground chicken in a skillet on medium high with a tiny splash of oil.",
            "Stir sauce: 1/4 cup buffalo sauce, 2 tablespoons vinegar, 1 tablespoon honey or 1 teaspoon monk fruit, 1/2 teaspoon garlic powder.",
            "Pour sauce over chicken, simmer 3 minutes until thick and sticky.",
            "Serve over cooked rice or a split baked sweet potato.",
            "Top with Greek yogurt thinned with lime if you want it cooler.",
        ],
        "tags": ["bowl", "skillet"],
    },
]

DINNER_OPTIONS = [
    {
        "name": "One Pan Chicken Tacos",
        "ingredients": ["ground chicken", "tortillas", "shredded cheese", "lime", "Greek yogurt", "taco seasoning"],
        "steps": [
            "Heat a skillet on medium, add 1 teaspoon oil.",
            "Add 1 pound ground chicken, break up with spatula, cook 5 minutes until no pink.",
            "Sprinkle 1 tablespoon taco seasoning and add 1/4 cup water, stir, simmer 2 minutes until thick.",
            "For crema: in a small bowl, mix 1/4 cup Greek yogurt, juice of 1/2 lime, pinch of salt.",
            "Warm 2 tortillas: lay flat on top of the pan for 30 seconds each side.",
            "Fill each tortilla with meat, 2 tablespoons shredded cheese, a spoon of crema. Fold and eat.",
        ],
        "tags": ["tacos"],
    },
    {
        "name": "One Pot Spaghetti and Beef",
        "ingredients": ["ground beef", "pasta", "shredded mozzarella", "jar pasta sauce", "salt"],
        "steps": [
            "Heat a deep skillet on medium high, add 1 pound ground beef, break up with spatula.",
            "Cook 6 minutes until fully browned, pour off excess fat if puddly.",
            "Add 8 ounces dry spaghetti (broken in half if it doesn't fit), 1 jar (24 ounces) pasta sauce, and 2 cups water.",
            "Stir, cover, simmer on medium low for 12 minutes. Stir once halfway so pasta doesn't stick.",
            "Uncover, stir, let thicken 2 minutes. Top with 1/2 cup shredded mozzarella.",
            "Cover 1 minute to melt cheese. Eat straight from the pan.",
        ],
        "tags": ["pasta"],
    },
    {
        "name": "Chicken Crust Pizza (Lazy)",
        "ingredients": ["ground chicken", "shredded mozzarella", "pizza sauce", "salt", "garlic powder"],
        "steps": [
            "Preheat oven to 400F. Line a sheet pan with parchment paper.",
            "In a bowl, mix 1 pound ground chicken with 1/2 teaspoon salt and 1 teaspoon garlic powder.",
            "Dump onto parchment, lay a second sheet on top, press flat with your hands into a 10 inch circle.",
            "Peel top parchment off. Bake 15 minutes until set and edges browned.",
            "Pour off any liquid on the pan. Spread 1/4 cup pizza sauce on top, sprinkle 1 cup shredded mozzarella.",
            "Back in oven 6 to 8 minutes until cheese is bubbly. Slice on the parchment, eat.",
        ],
        "tags": ["pizza"],
    },
    {
        "name": "Smash Burgers",
        "ingredients": ["ground beef", "sliced cheese", "sourdough buns or tortillas", "salt", "pepper"],
        "steps": [
            "Heat a cast iron or heavy pan on high for 3 minutes, no oil.",
            "Portion 1 pound ground beef into 3 loose balls, don't squeeze them.",
            "Drop each ball on the hot pan, smash flat with the back of a spatula (or a smaller pan) for 10 seconds.",
            "Salt and pepper the top. Cook 2 minutes until edges are crispy and browned.",
            "Flip once, lay 1 slice cheese on each, cover with a lid 30 seconds until melted.",
            "Put each patty on a sourdough bun or tortilla wrap. Eat hot.",
        ],
        "tags": ["burgers"],
    },
    {
        "name": "Dump Mac (Chicken or Beef)",
        "ingredients": ["ground chicken or beef", "elbow macaroni", "shredded cheddar", "salt", "pepper"],
        "steps": [
            "In a deep pot on medium, add 1 pound ground chicken or beef, break up, cook 5 minutes until no pink.",
            "Season with 1/2 teaspoon salt and 1/4 teaspoon pepper.",
            "Add 2 cups dry elbow macaroni and 2 and 1/2 cups water. Stir.",
            "Cover, simmer on medium low 10 minutes until pasta is tender. Stir once halfway.",
            "Do not drain. Kill heat. Stir in 1 and 1/2 cups shredded cheddar until melted and saucy.",
            "Eat from the pot.",
        ],
        "tags": ["pasta", "mac"],
    },
    {
        "name": "Sheet Pan Steak and Veggies",
        "ingredients": ["steaks", "sweet potato", "carrots", "olive oil", "salt", "pepper"],
        "steps": [
            "Preheat oven to 425F. Line a sheet pan with foil.",
            "Peel (or don't) and chop 1 sweet potato into 1 inch chunks. Cut 2 carrots into 1 inch chunks.",
            "Dump on sheet pan, drizzle 1 tablespoon olive oil, sprinkle 1/2 teaspoon salt. Toss with your hands.",
            "Roast 20 minutes.",
            "Pat steak dry with a paper towel, salt and pepper both sides heavily.",
            "Push veggies to one side, lay steak on empty side. Back in oven 6 minutes for medium, 8 for medium well.",
            "Rest steak on a plate 5 minutes before cutting. Serve with veggies.",
        ],
        "tags": ["steak"],
    },
    {
        "name": "Sheet Pan Chicken Thighs",
        "ingredients": ["chicken thighs (thawed)", "carrots", "potatoes", "olive oil", "salt", "garlic powder"],
        "steps": [
            "Preheat oven to 400F. Line a sheet pan with foil.",
            "Halve 3 potatoes, chop 2 carrots into 1 inch chunks. Dump on pan.",
            "Drizzle 1 tablespoon olive oil and sprinkle 1/2 teaspoon salt on veggies. Toss with hands.",
            "Lay 4 chicken thighs skin side up on top of the veggies.",
            "Sprinkle 1 teaspoon salt and 1 teaspoon garlic powder over the thighs.",
            "Roast 40 minutes. Don't flip. Done when thighs hit 165F on a meat thermometer.",
            "Serve straight off the pan.",
        ],
        "tags": ["chicken thigh"],
    },
    {
        "name": "Air Fryer Beef Bowl",
        "ingredients": ["ground beef", "sweet potato", "shredded cheese", "Greek yogurt", "lime", "salt"],
        "steps": [
            "Stab 1 sweet potato with a fork 4 times. Air fry 380F for 35 to 40 minutes until soft when squeezed.",
            "When the potato has 10 minutes left, heat a skillet on medium, add 1 pound ground beef.",
            "Break up beef with spatula, cook 5 minutes until browned. Season with 1/2 teaspoon salt.",
            "In a small bowl mix 2 tablespoons Greek yogurt with juice of 1/4 lime and a pinch of salt.",
            "Split potato open in a bowl, fluff with a fork.",
            "Top with beef, 1/4 cup shredded cheese, and a spoon of yogurt sauce.",
        ],
        "tags": ["bowl"],
    },
    {
        "name": "Steak and Sweet Potato Skillet (one pan)",
        "ingredients": ["steaks", "sweet potato", "olive oil", "salt", "pepper", "lime", "garlic powder"],
        "steps": [
            "Mix spices in a small bowl: 1 teaspoon chili powder, 1/2 teaspoon cumin, 1/2 teaspoon garlic powder, salt and pepper.",
            "Cube sweet potato 1/2 inch. Microwave in a bowl with 1 tablespoon water 2 to 3 minutes, stir, 1 to 2 minutes more until partly soft.",
            "Cube steak into 1 inch bites, toss with half the spice mix. Heat 1 tablespoon oil in a large skillet on medium high.",
            "Sear steak bites 1 to 2 minutes per side, remove to a plate.",
            "Add a bit more oil, toss sweet potato with remaining spice, cook 3 to 4 minutes until tender. Optional: add bell pepper if you have it.",
            "Return steak, squeeze lime, toss once, serve hot.",
        ],
        "tags": ["steak", "skillet"],
    },
    {
        "name": "Honey Roasted Carrots (side)",
        "ingredients": ["carrots", "olive oil", "honey", "salt", "pepper"],
        "steps": [
            "Preheat oven to 400F. Line a sheet with foil or parchment.",
            "Peel and trim carrots (whole small or sticks). Toss with 2 tablespoons olive oil, 2 tablespoons honey, salt and pepper.",
            "Single layer on the sheet. Roast 25 to 35 minutes until tender and caramelized, stir once halfway.",
            "Serve next to any grilled meat, eggs, or taco night.",
        ],
        "tags": ["baked", "side"],
    },
    {
        "name": "Ground Chicken Parmesan (skillet)",
        "ingredients": ["ground chicken", "jar pasta sauce", "parmesan or shredded mozzarella", "onion", "garlic powder", "olive oil", "pasta (optional)"],
        "steps": [
            "Heat oil in a deep skillet, saute diced onion until soft.",
            "Add 1 pound ground chicken, break up, brown 5 minutes. Add 1/2 teaspoon salt and 1 teaspoon garlic powder.",
            "Pour in 1 jar marinara, simmer 10 minutes. Stir in 1/2 cup parmesan.",
            "Top with more mozzarella, cover 2 minutes to melt. Serve over pasta or with a side salad.",
        ],
        "tags": ["pasta", "skillet"],
    },
    {
        "name": "Sourdough Blueberry Muffins",
        "ingredients": ["sourdough starter", "flour", "frozen blueberry", "eggs", "butter", "milk", "sugar", "baking powder", "baking soda", "salt"],
        "steps": [
            "Preheat oven to 375F. Line a muffin tin with 12 paper liners.",
            "In a big bowl, whisk 1 cup sourdough starter, 1 egg, 1/2 cup melted butter, 1/2 cup milk, and 1/2 cup sugar.",
            "In a second bowl, mix 2 cups flour, 1 teaspoon baking powder, 1/2 teaspoon baking soda, 1/2 teaspoon salt.",
            "Dump dry into wet, stir with a spatula just until no dry streaks (don't overmix, 10 stirs).",
            "Fold in 1 cup frozen blueberries with 2 gentle stirs.",
            "Scoop batter into liners, fill 3/4 full. Bake 20 to 22 minutes until tops spring back.",
            "Cool 5 minutes before eating. Pair with a cooked protein on the side.",
        ],
        "tags": ["sourdough", "bake"],
    },
    {
        "name": "Leftover Taco Bowl",
        "ingredients": ["pre cooked taco meat", "shredded cheese", "lime", "Greek yogurt", "rice or tortilla chips or sweet potato"],
        "steps": [
            "Heat a small pan on medium, add 1 cup pre cooked taco meat and 2 tablespoons water. Stir 3 minutes until hot.",
            "In a bowl, add a base: 1 cup cooked rice, a handful of tortilla chips, or a split baked sweet potato.",
            "Dump hot meat over the base.",
            "Top with 1/4 cup shredded cheese and 2 tablespoons Greek yogurt.",
            "Squeeze 1/4 lime on top, pinch of salt. Eat.",
        ],
        "tags": ["tacos", "bowl", "leftovers"],
    },
]


def pick_meal(pool, exclude_name=None):
    candidates = [m for m in pool if m["name"] != exclude_name]
    if not candidates:
        candidates = list(pool)
    return random.choice(candidates)


def pick_lunch(pool, exclude_name=None, exclude_creami=False):
    candidates = [m for m in pool if m["name"] != exclude_name]
    if exclude_creami:
        filtered = [m for m in candidates if "creami" not in m.get("tags", [])]
        if filtered:
            candidates = filtered
    if not candidates:
        candidates = [m for m in pool if m["name"] != exclude_name] or list(pool)
    return random.choice(candidates)


MAX_CREAMI_LUNCHES_PER_7_DAYS = 3


def generate_plan(num_days):
    plan = []
    prev_lunch = None
    prev_dinner = None
    creami_week_count = 0
    for i in range(num_days):
        if i % 7 == 0:
            creami_week_count = 0
        exclude_creami = creami_week_count >= MAX_CREAMI_LUNCHES_PER_7_DAYS
        lunch = pick_lunch(
            LUNCH_OPTIONS,
            exclude_name=prev_lunch,
            exclude_creami=exclude_creami,
        )
        if "creami" in lunch.get("tags", []):
            creami_week_count += 1
        dinner = pick_meal(DINNER_OPTIONS, exclude_name=prev_dinner)
        plan.append((lunch, dinner))
        prev_lunch = lunch["name"]
        prev_dinner = dinner["name"]
    return plan


class HoverButton(tk.Button):
    def __init__(self, master, **kwargs):
        kwargs.setdefault("bg", BTN_BG)
        kwargs.setdefault("fg", BTN_FG)
        kwargs.setdefault("activebackground", BTN_HOVER)
        kwargs.setdefault("activeforeground", BTN_FG)
        kwargs.setdefault("relief", "flat")
        kwargs.setdefault("bd", 0)
        kwargs.setdefault("padx", 12)
        kwargs.setdefault("pady", 6)
        kwargs.setdefault("cursor", "hand2")
        kwargs.setdefault("font", ("Segoe UI", 10, "bold"))
        super().__init__(master, **kwargs)
        self.bind("<Enter>", lambda e: self.config(bg=BTN_HOVER))
        self.bind("<Leave>", lambda e: self.config(bg=BTN_BG))


class MealSlot:
    def __init__(self, parent, app, day_index, meal_type, always_show_steps=False):
        self.app = app
        self.day_index = day_index
        self.meal_type = meal_type
        self.always_show_steps = always_show_steps
        self.steps_visible = False

        self.frame = tk.Frame(parent, bg=CARD_BG)
        self.frame.pack(fill="x", pady=(6, 2))

        header = tk.Frame(self.frame, bg=CARD_BG)
        header.pack(fill="x")

        label_text = "Lunch:" if meal_type == "lunch" else "Dinner:"
        tk.Label(
            header, text=label_text, fg=SECTION, bg=CARD_BG,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        self.name_label = tk.Label(
            header, text="", fg=TEXT, bg=CARD_BG,
            font=("Segoe UI", 11),
        )
        self.name_label.pack(side="left", padx=(8, 0))

        HoverButton(
            header, text="Regenerate", font=("Segoe UI", 9, "bold"),
            padx=8, pady=3,
            command=self.regenerate,
        ).pack(side="right")

        if not always_show_steps:
            self.steps_btn = HoverButton(
                header, text="Show Steps", font=("Segoe UI", 9, "bold"),
                padx=8, pady=3,
                command=self.toggle_steps,
            )
            self.steps_btn.pack(side="right", padx=(0, 6))
        else:
            self.steps_btn = None

        self.ingredients_label = tk.Label(
            self.frame, text="", fg=SUB, bg=CARD_BG,
            font=("Segoe UI", 9), wraplength=900, justify="left", anchor="w",
        )
        self.ingredients_label.pack(fill="x", padx=(12, 0), pady=(2, 0))

        self.steps_frame = tk.Frame(self.frame, bg=CARD_BG)
        self.steps_labels = []

        if always_show_steps:
            self.steps_frame.pack(fill="x", pady=(4, 2))
            self.steps_visible = True

    def set_meal(self, meal):
        self.meal = meal
        self.name_label.config(text=meal["name"])
        self.ingredients_label.config(text=", ".join(meal["ingredients"]))
        for lbl in self.steps_labels:
            lbl.destroy()
        self.steps_labels = []
        for i, step in enumerate(meal["steps"], start=1):
            lbl = tk.Label(
                self.steps_frame,
                text=f"{i}. {step}",
                fg=TEXT, bg=CARD_BG,
                font=("Segoe UI", 9),
                wraplength=880, justify="left", anchor="w",
            )
            lbl.pack(fill="x", padx=(20, 0), pady=1)
            self.steps_labels.append(lbl)

    def toggle_steps(self, force=None):
        if self.always_show_steps:
            return
        target = (not self.steps_visible) if force is None else force
        if target and not self.steps_visible:
            self.steps_frame.pack(fill="x", pady=(4, 2))
            self.steps_btn.config(text="Hide Steps")
            self.steps_visible = True
        elif not target and self.steps_visible:
            self.steps_frame.pack_forget()
            self.steps_btn.config(text="Show Steps")
            self.steps_visible = False

    def regenerate(self):
        if self.meal_type == "lunch":
            new_meal = pick_lunch(LUNCH_OPTIONS, exclude_name=self.meal["name"])
        else:
            new_meal = pick_meal(DINNER_OPTIONS, exclude_name=self.meal["name"])
        self.set_meal(new_meal)
        if self.day_index is not None:
            if self.meal_type == "lunch":
                self.app.plan[self.day_index] = (new_meal, self.app.plan[self.day_index][1])
            else:
                self.app.plan[self.day_index] = (self.app.plan[self.day_index][0], new_meal)


class MealPlannerApp:
    def __init__(self, root):
        self.root = root
        root.title("Meal Planner")
        root.geometry("1000x800")
        root.configure(bg=BG)

        self.plan = []
        self.day_cards = []
        self.slots = []
        self.quick_slots = []

        self._style_notebook()
        self._build_header()
        self._build_tabs()

        self.generate_plan()
        self.generate_quick(both=True)

    def _style_notebook(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TNotebook", background=BG, borderwidth=0, tabmargins=[12, 8, 0, 0])
        style.configure(
            "TNotebook.Tab",
            background=CARD_BG, foreground=TEXT,
            padding=[16, 8], borderwidth=0,
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", BTN_BG), ("active", BTN_HOVER)],
            foreground=[("selected", BTN_FG)],
        )

    def _build_header(self):
        top = tk.Frame(self.root, bg=BG)
        top.pack(fill="x", padx=20, pady=(16, 4))

        tk.Label(
            top, text="Meal Planner", fg=TITLE, bg=BG,
            font=("Segoe UI", 22, "bold"),
        ).pack(side="left")

    def _build_tabs(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=12, pady=(4, 12))

        self.week_tab = tk.Frame(self.notebook, bg=BG)
        self.quick_tab = tk.Frame(self.notebook, bg=BG)

        self.notebook.add(self.week_tab, text="Week Plan")
        self.notebook.add(self.quick_tab, text="Quick Pick")

        self._build_week_tab(self.week_tab)
        self._build_quick_tab(self.quick_tab)

    def _build_week_tab(self, parent):
        controls = tk.Frame(parent, bg=BG)
        controls.pack(fill="x", padx=8, pady=(10, 8))

        tk.Label(
            controls, text="Days:", fg=TEXT, bg=BG,
            font=("Segoe UI", 10),
        ).pack(side="left", padx=(0, 6))

        self.days_var = tk.StringVar(value="5")
        self.days_spin = tk.Spinbox(
            controls, values=(5, 7, 14, 30), width=5,
            textvariable=self.days_var,
            bg=CARD_BG, fg=TEXT,
            buttonbackground=BTN_BG,
            insertbackground=TEXT,
            relief="flat",
            font=("Segoe UI", 10),
            readonlybackground=CARD_BG,
            state="readonly",
        )
        self.days_spin.pack(side="left", padx=(0, 12))

        HoverButton(controls, text="Generate Plan", command=self.generate_plan).pack(side="left")

        tk.Label(
            controls,
            text=f"(Generate Plan caps Ninja Creami lunches at {MAX_CREAMI_LUNCHES_PER_7_DAYS} per rolling 7 days. Regenerate ignores the cap.)",
            fg=SUB,
            bg=BG,
            font=("Segoe UI", 8),
            wraplength=520,
            justify="left",
        ).pack(side="left", padx=(16, 0))

        container = tk.Frame(parent, bg=BG)
        container.pack(fill="both", expand=True, padx=8)

        self.canvas = tk.Canvas(container, bg=BG, highlightthickness=0, bd=0)
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        scrollbar.pack(side="right", fill="y")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.inner = tk.Frame(self.canvas, bg=BG)
        self.inner_id = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")

        self.inner.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )
        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfigure(self.inner_id, width=e.width),
        )

        self._bind_mousewheel(self.canvas)
        self._bind_mousewheel(self.inner)

        bottom = tk.Frame(parent, bg=BG)
        bottom.pack(fill="x", padx=8, pady=(8, 10))

        HoverButton(
            bottom, text="Expand All Steps",
            command=lambda: self._toggle_all(True),
        ).pack(side="left")

        HoverButton(
            bottom, text="Collapse All Steps",
            command=lambda: self._toggle_all(False),
        ).pack(side="left", padx=(10, 0))

    def _build_quick_tab(self, parent):
        controls = tk.Frame(parent, bg=BG)
        controls.pack(fill="x", padx=8, pady=(14, 10))

        HoverButton(
            controls, text="Generate Lunch",
            command=lambda: self.generate_quick(which="lunch"),
            padx=18, pady=10, font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        HoverButton(
            controls, text="Generate Dinner",
            command=lambda: self.generate_quick(which="dinner"),
            padx=18, pady=10, font=("Segoe UI", 11, "bold"),
        ).pack(side="left", padx=(12, 0))

        HoverButton(
            controls, text="Generate Both",
            command=lambda: self.generate_quick(both=True),
            padx=18, pady=10, font=("Segoe UI", 11, "bold"),
        ).pack(side="left", padx=(12, 0))

        body = tk.Frame(parent, bg=BG)
        body.pack(fill="both", expand=True, padx=8, pady=(0, 12))

        self.quick_lunch_card = self._make_quick_card(body, "lunch")
        self.quick_dinner_card = self._make_quick_card(body, "dinner")

    def _make_quick_card(self, parent, meal_type):
        outer = tk.Frame(parent, bg=CARD_BORDER)
        outer.pack(fill="x", pady=(0, 10), padx=2)
        card = tk.Frame(outer, bg=CARD_BG)
        card.pack(fill="x", padx=1, pady=1)
        pad = tk.Frame(card, bg=CARD_BG)
        pad.pack(fill="x", padx=16, pady=12)

        slot = MealSlot(pad, self, day_index=None, meal_type=meal_type, always_show_steps=True)
        self.quick_slots.append(slot)
        return slot

    def generate_quick(self, which=None, both=False):
        if both or which == "lunch":
            slot = self.quick_slots[0]
            current = getattr(slot, "meal", None)
            exclude = current["name"] if current else None
            slot.set_meal(pick_lunch(LUNCH_OPTIONS, exclude_name=exclude))
        if both or which == "dinner":
            slot = self.quick_slots[1]
            current = getattr(slot, "meal", None)
            exclude = current["name"] if current else None
            slot.set_meal(pick_meal(DINNER_OPTIONS, exclude_name=exclude))

    def _bind_mousewheel(self, widget):
        widget.bind("<MouseWheel>", self._on_mousewheel)
        widget.bind("<Button-4>", self._on_mousewheel)
        widget.bind("<Button-5>", self._on_mousewheel)

    def _on_mousewheel(self, event):
        if event.num == 4:
            self.canvas.yview_scroll(-3, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(3, "units")
        else:
            self.canvas.yview_scroll(int(-1 * (event.delta / 40)), "units")

    def _toggle_all(self, show):
        for slot in self.slots:
            slot.toggle_steps(force=show)

    def generate_plan(self):
        try:
            num_days = int(self.days_var.get())
        except ValueError:
            num_days = 5

        for card in self.day_cards:
            card.destroy()
        self.day_cards = []
        self.slots = []

        self.plan = generate_plan(num_days)

        for i, (lunch, dinner) in enumerate(self.plan):
            card = self._make_day_card(i, lunch, dinner)
            self.day_cards.append(card)

        self.canvas.yview_moveto(0)

    def _make_day_card(self, day_index, lunch, dinner):
        outer = tk.Frame(self.inner, bg=CARD_BORDER)
        outer.pack(fill="x", pady=(0, 12), padx=2)

        card = tk.Frame(outer, bg=CARD_BG)
        card.pack(fill="x", padx=1, pady=1)

        pad = tk.Frame(card, bg=CARD_BG)
        pad.pack(fill="x", padx=16, pady=12)

        tk.Label(
            pad, text=f"Day {day_index + 1}",
            fg=DAY, bg=CARD_BG,
            font=("Segoe UI", 14, "bold"),
        ).pack(anchor="w")

        tk.Frame(pad, bg=CARD_BORDER, height=1).pack(fill="x", pady=(6, 4))

        lunch_slot = MealSlot(pad, self, day_index, "lunch")
        lunch_slot.set_meal(lunch)
        self.slots.append(lunch_slot)

        dinner_slot = MealSlot(pad, self, day_index, "dinner")
        dinner_slot.set_meal(dinner)
        self.slots.append(dinner_slot)

        for w in (outer, card, pad):
            self._bind_mousewheel(w)

        return outer


def main():
    root = tk.Tk()
    MealPlannerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
