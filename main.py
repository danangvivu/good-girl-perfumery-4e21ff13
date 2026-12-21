import os

ENTRY = """Good Girl-inspired EDP 50g, 18%: 9.0g concentrate + 41.0g perfumer's alcohol.
Weigh (g/%, 0.01g scale): tuberose abs. 1.80/20 bright; jasmine sambac abs. 1.35/15 creamy flower; coffee abs. 1.35/15 dark; cacao abs. .90/10 dry; almond accord .90/10 nutty, alcohol-soluble, not bitter almond; tonka bean abs. 1.35/15 warm; vanilla abs. 1.35/15 sweet. 9.0+41.0=50.0g.
Warm coffee/cacao/tonka/vanilla 40C 10min till pourable, no flame. Stir almond in, tuberose/jasmine last; add alcohol, cap, shake 30s.
Macerate dark 4wk, shake daily wk1, weekly after. Chill overnight, coffee-filter to dark spray bottle, rest 48h. Coffee-floral to tonka-vanilla, 6-8h.
Safety: each oil under supplier IFRA Cat.4 limit in 50g (max g=50xlimit%); if over, cut to max, top up alcohol to 50g. Patch-test 1 drop inner elbow 24h; skip if red/itchy.
Fix wk4, keep 50g: too sharp/coffee-led, swap .30g out for .20g vanilla+.10g tonka, rest 1wk. Too flat/sweet, swap .30g out for .20g tuberose+.10g coffee, rest 1wk.
"""


def main():
    # Guard the kit's 1-1000 char entry limit and the 50g batch maths
    # (9.0g concentrate at 18% + 41.0g alcohol) before writing anything.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert abs(9.0 / 50.0 - 0.18) < 1e-9
    # Concentrate weights named in ENTRY: 1.80+1.35+1.35+.90+.90+1.35+1.35 = 9.0g.
    assert abs(sum([1.80, 1.35, 1.35, 0.90, 0.90, 1.35, 1.35]) - 9.0) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
