# Meal Planner

A single-file Python/Tkinter desktop app that generates weekly lunch and dinner plans from your own meal pool. Easy, high-protein meals with detailed step-by-step instructions and one-click regenerate on any slot.

## Features

- **Week Plan tab**: generates a 5/7/14/30 day plan with one lunch and one dinner per day.
- **Quick Pick tab**: one-click "Generate Lunch" / "Generate Dinner" for a single meal.
- **Regenerate** any single slot or the whole week.
- **Show/Hide Steps** per meal, plus Expand/Collapse All.
- **Dark theme**, scrollable, mousewheel support.
- **Stdlib only**: no pip install, no virtualenv. Runs on any Python 3 with Tkinter.
- **One file**: just `meal_planner.py`. No database, no JSON, no config files.

## Run it

```bash
python3 meal_planner.py
```

On Linux Mint / Ubuntu / Debian you may need Tkinter installed:

```bash
sudo apt install python3-tk
```

## Customize it for yourself (the point of this repo)

The meal pool is two Python lists at the top of `meal_planner.py`:

- `LUNCH_OPTIONS`
- `DINNER_OPTIONS`

Each meal is a dict:

```python
{
    "name": "Sheet Pan Chicken Thighs",
    "ingredients": ["chicken thighs", "carrots", "potatoes", "olive oil", "salt", "garlic powder"],
    "steps": [
        "Preheat oven to 400F. Line a sheet pan with foil.",
        "Halve 3 potatoes, chop 2 carrots into 1 inch chunks. Dump on pan.",
        "Drizzle 1 tablespoon olive oil and sprinkle 1/2 teaspoon salt on veggies. Toss with hands.",
        "Lay 4 chicken thighs skin side up on top of the veggies.",
        "Sprinkle 1 teaspoon salt and 1 teaspoon garlic powder over the thighs.",
        "Roast 40 minutes. Don't flip. Done when thighs hit 165F on a meat thermometer.",
        "Serve straight off the pan."
    ],
    "tags": ["chicken thigh"],
}
```

Replace the contents of `LUNCH_OPTIONS` and `DINNER_OPTIONS` with your own meals and the app just works.

## Generate your own meal list with ChatGPT

Copy this prompt, fill in the three `{{ ... }}` placeholders, paste the output into `meal_planner.py` replacing the existing `LUNCH_OPTIONS` and `DINNER_OPTIONS` lists.

```
You are generating meal data for a Python desktop meal planner app.

Output TWO Python lists named LUNCH_OPTIONS and DINNER_OPTIONS, following the exact schema below. Output only Python code in a single code block. No prose, no comments outside the code block.

SCHEMA per meal (a dict):
{
    "name": "<short descriptive name>",
    "ingredients": ["<ingredient 1>", "<ingredient 2>", ...],
    "steps": ["<step 1>", "<step 2>", ...],
    "tags": ["<tag1>", "<tag2>"]
}

REQUIREMENTS:
- 8 to 12 meals per list.
- Every step must be a SHORT single sentence with explicit detail:
  - Exact quantities: "1 pound ground beef", "1/2 cup Greek yogurt", "1 teaspoon salt", not "some" or "a bit".
  - Specific cook methods, temperatures, and times: "Roast at 400F for 25 minutes".
  - Specific ingredients: "shredded cheddar", not just "cheese".
  - Never assume prior steps did something. State everything needed.
- 3 to 7 steps per meal.
- NO em dashes anywhere. Use commas, periods, or colons.
- Use ASCII only. No unicode arrows, bullets, or fractions. Write 1/2, not the single-character one-half symbol.
- Strings must be safe Python string literals (escape quotes if needed, or use double quotes and avoid raw double quotes inside).
- Tags are short lowercase strings used for optional filtering (examples: "pasta", "bowl", "tacos", "one pan", "leftovers").

MY PANTRY (only use ingredients from here or very common staples like salt, pepper, oil, water, flour, sugar):
{{PASTE YOUR PANTRY HERE, comma separated}}

MY CONSTRAINTS (dietary needs, equipment, time limits):
{{PASTE YOUR CONSTRAINTS HERE. Example: high protein, no microwave, air fryer and oven only, 20 minute max prep, small portions}}

MY PREFERENCES (flavors, cuisines, what I hate):
{{PASTE YOUR PREFERENCES HERE. Example: Mexican and Italian flavors, hate mushrooms, love cheese}}

Now output LUNCH_OPTIONS = [...] and DINNER_OPTIONS = [...].
```

### Example filled-in prompt

```
MY PANTRY: ground chicken, ground beef, eggs, Greek yogurt, tortillas, shredded cheddar, sweet potato, carrots, lime, banana, frozen berries, macadamia milk, chocolate and strawberry protein powder, honey

MY CONSTRAINTS: high protein, no microwave, air fryer/oven/pan only, prefer under 20 minutes active cooking, small portions

MY PREFERENCES: Mexican and Italian flavors, love cheese, hate mushrooms and bell peppers, no raw onion
```

Paste the resulting Python into `meal_planner.py` in place of the existing two lists. Done.

## Tweak the look

Colors are constants at the top of the file:

```python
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
```

Swap to any palette you like, no other changes needed.

## License

MIT. See [LICENSE](LICENSE).
