import os

MESSAGE = (
    "Sorry I dropped your call - your neighbor's microwave hit my "
    "channel and started talking trash, so I had to go defend the "
    "family honor."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
