"""Writes the Good Girl inspired-by kitchen perfume recipe to /output/entry.txt."""

ENTRY = """Good Girl-inspired kitchen EDP, 30.0g (about 35ml), 15% concentrate.
Concentrate 4.5g: almond accord 0.5g, coffee CO2 extract 0.7g, cacao absolute 0.5g, tuberose absolute 0.6g, jasmine sambac absolute 0.6g, tonka absolute 0.7g, vanilla absolute 0.9g. Carrier: perfumer's alcohol 95%, 25.5g. Total 30.0g.
Method: ventilate, wear gloves. Warm absolutes in warm water 10 min so they pour. Tare a glass beaker on a 0.1g kitchen scale; weigh in order vanilla, tonka, cacao, coffee, tuberose, jasmine sambac, almond last so its top stays fresh. Stir, add alcohol slowly, stir. Bottle in dark glass; label date and ingredients.
Macerate 14 days in a dark cupboard, shaking daily week one, then cure 7 more days untouched. Try on a paper blotter first, never straight on skin.
Safety: flammable; keep from flames and eyes; never on broken skin or undiluted; check each supplier's IFRA leave-on limit. Patch test one spray inside the elbow, wait 24-48 hours, stop if itchy or red. Use within 12 months.
"""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
