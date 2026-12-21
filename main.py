import os

ENTRY = """Good Girl-inspired EDP 50g, 18%: 9.0g concentrate + 41.0g perfumer's alcohol.
Weigh (g/% of concentrate, 0.01g scale): tuberose abs. 1.80/20 bright floral; jasmine sambac abs. 1.35/15 creamy; coffee abs. 1.35/15 dark; cacao abs. .90/10 dry; sweet almond oil .90/10 nutty, never bitter almond; tonka bean abs. 1.35/15 warm; vanilla abs. 1.35/15 sweet. Check 9.0+41.0=50.0g.
Warm coffee/cacao/tonka/vanilla 40C bath 10min till pourable, no flame. Stir almond in, tuberose/jasmine last; add alcohol, cap, shake 30s.
Macerate dark 4wk, shake daily wk1 then weekly. Chill overnight, coffee-filter to dark spray bottle, rest 48h. Coffee-floral, tonka-vanilla drydown, 6-8h.
Safety cap: each oil under supplier IFRA Cat.4 limit in 50g (max g=50xlimit%); if over, cut to max, top up alcohol to 50.0g. Patch-test 1 drop inner elbow 24h; skip if red/itchy; never undiluted.
Fix wk4: too sharp/coffee-led +.20g vanilla +.10g tonka, rest 1wk. Too flat/sweet +.20g tuberose +.10g coffee, rest 1wk.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
