from pathlib import Path

LINE = (
    "Mix 1c flour, 1c buttermilk, ½ tsp baking soda, 1 egg, 1 tbsp sugar, "
    "¼ tsp salt & 1 tbsp browned butter; keep lumpy; rest 10 min; 350°F pan: "
    "¼-cup rounds; flip when bubbles stay open; cook 1 min more."
)


def write_entry(path: str | Path) -> None:
    """Write the recipe to a file, creating its parent directories as needed."""
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE and "\r" not in LINE
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry("output/entry.txt")
