"""Write the Perfect Iced Matcha Latte in Grams entry."""

from pathlib import Path

ENTRY = (
    "Iced Matcha Latte for a 400ml glass: Sift 4g ceremonial matcha, "
    "add 60g water at 75°C, and whisk in a W for 20 seconds until fine "
    "foam covers the surface. Stir 12g simple syrup into 150g cold "
    "milk—it dissolves cold, unlike honey—pour over 120g ice, then "
    "slowly layer the matcha over the ice. Tip: 1:15 matcha to water; "
    "hotter than 80°C turns ceremonial matcha bitter."
)


def check_gate(text: str) -> None:
    """Fail fast if the recipe would miss the gate or its own arithmetic."""
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry must be 1-500 characters, got {len(text)}")
    for phrase in ("4g ceremonial matcha", "60g water at 75°C",
                   "12g simple syrup", "150g cold milk", "120g ice",
                   "whisk in a W", "layer the matcha", "1:15"):
        if phrase not in text:
            raise ValueError(f"entry is missing required detail: {phrase}")
    # Ratio arithmetic must add up: 4g matcha to 60g water is 1:15,
    # and the whole drink is 4+60+12+150+120 = 346g, fitting a 400ml glass.
    if 60 / 4 != 15:
        raise ValueError("matcha:water ratio is not 1:15")
    if 4 + 60 + 12 + 150 + 120 != 346:
        raise ValueError("ingredient grams do not total 346g")


def main() -> None:
    check_gate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
