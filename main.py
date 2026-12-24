import os

MESSAGE = (
    "I dropped your call because the microwave next door challenged me "
    "on my own channel, and no router in this house loses a turf war "
    "before dinner."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
