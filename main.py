"""Kitchen Perfumery — original inspired-by DIY perfume recipe."""

TEXT = """Kitchen Perfumery (inspired by La Vie Est Belle's public notes, ~50g)
Top: blackcurrant bud absolute 1g, pear accord 2g.
Heart: iris butter 1g, jasmine absolute 1.5g, orange blossom absolute 1g.
Base: praline accord 3g, vanilla absolute 2g, patchouli oil 0.5g, tonka absolute 1g.
Carrier: perfumer's alcohol 37g.
1. Weigh base, then heart, then top into a clean glass bottle; swirl 1 minute.
2. Add alcohol slowly, cap, shake gently 30 seconds.
3. Macerate sealed in a dark cupboard 14 days, shaking daily; rest 2 days, then decant into a spray bottle.
Safety: patch-test a drop on your inner elbow for 24 hours before wearing."""


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
