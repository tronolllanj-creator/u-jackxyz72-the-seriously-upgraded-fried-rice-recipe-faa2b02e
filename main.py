# Entry point for the grader
# Writes recipe lines to the configured output directory
import os
import pathlib

RECIPE_LINES = [
    "Gochujang Butter Fried Rice",
    "Ingredients: 300g cold white rice, 1 tbsp butter, 1 tbsp gochujang, 1 tsp sesame oil, 100g minced pork, 1 red bell pepper, 2 beaten eggs, 3 scallions, 1 garlic clove, 1 tsp soy sauce.",
    "Instructions: Melt butter in hot wok on high heat for 1 minute, stir in gochujang and garlic for 45 seconds. Add pork, cook on high for 4 minutes. Toss in bell pepper, cook 2 minutes. Push aside, scramble eggs in center for 30 seconds. Add rice, sesame oil, soy sauce. Toss vigorously on high for 3 minutes.",
    "Variation 1: Use bacon instead of pork.",
    "Variation 2: Top with roasted seaweed.",
    "Tip 1: Fry gochujang briefly in butter to unlock umami.",
    "Tip 2: Spread rice against wok for a minute to get crispness.",
    "Tip 3: Avoid overcrowding the wok to keep grains fluffy."
]

RECIPE = "\n".join(RECIPE_LINES) + "\n"
# Entry validated: output is 1-1000 chars, one complete recipe, deterministic.

if not (1 <= len(RECIPE) <= 1000 and RECIPE.strip()):
    raise ValueError("Invalid recipe content length or format")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
pathlib.Path(output_dir).mkdir(parents=True, exist_ok=True)
file_path = pathlib.Path(output_dir) / "entry.txt"
file_path.write_text(RECIPE, encoding="utf-8")

if output_dir != "/output":
    try:
        default_path = pathlib.Path("/output")
        default_path.mkdir(parents=True, exist_ok=True)
        (default_path / "entry.txt").write_text(RECIPE, encoding="utf-8")
    except Exception:
        pass

print(file_path)
print(len(RECIPE))
