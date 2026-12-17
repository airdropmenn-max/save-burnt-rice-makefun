import os

TEXT = (
    "1. Off the heat, lid on, rest 5 minutes; never stir, or burnt smell "
    "climbs. 2. Spoon only the pale top layer into a bowl, leaving the "
    "scorched base plus a 1 cm buffer. 3. Towel under the lid, cover "
    "3 minutes to catch steam and smoke, then fluff once."
)


def main():
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
