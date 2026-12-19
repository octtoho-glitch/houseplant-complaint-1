import os

# The plant keeps its dignity; the cactus delivers the verdict.
# Draft note: seven days names the neglect without a long complaint.
# A cactus is the one neighbour built to survive a dry week.
# Condolences imply the houseplant is already being mourned.
# The sender stays polite, which makes the guilt land harder.
# Just is the small word that makes the message feel freshly sent.
# One image carries the whole week of being forgotten.
TEXT = "Seven days without water, and the cactus just sent me its condolences."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
