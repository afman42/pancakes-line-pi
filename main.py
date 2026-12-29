from pathlib import Path

LINE = (
    "Stir 1 cup flour, ½ tsp baking soda, 1 cup buttermilk, 1 egg and 1 tbsp "
    "brown butter until lumpy; rest 10 min, cook on medium heat, flip when "
    "bubbles stay open and cook 1 min more."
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
