import os

REVIEW = (
    "Childhood was a great free trial; adulthood is meetings, "
    "moisturizer, and googling 'is this mole normal' \u2014 \u2605\u2605\u2606\u2606\u2606"
)


def main():
    assert 1 <= len(REVIEW) <= 180
    assert len(REVIEW.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
