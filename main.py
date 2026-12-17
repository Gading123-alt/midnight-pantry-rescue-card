import os

CARD = """SARDINE-LEMON AGLIO E OLIO — 15 MIN, SERVES 1
Silky, fiery, crunchy — from tins and crumbs.
NEED: 100g spaghetti; 90g tinned sardines in oil, drained;
30ml olive oil incl. tin oil; 2 garlic cloves, sliced;
1/2 tsp chilli flakes; 30g stale breadcrumbs; zest+juice
of 1/2 lemon; 10g parsley (or 1 tsp dried); salt, pepper.
1. Boil pasta in 1L water+10g salt, 1 min shy of packet time.
2. Toast crumbs in 10ml oil 3 min till deep gold, rustling
dry; tip out, wipe pan.
3. Warm 20ml oil, garlic, chilli on low 2 min: pale gold,
sweet, never brown. Add sardines in chunks.
4. Drag pasta in +120ml pasta water; toss hard 90 sec till
glossy, clinging, no puddle. Off heat: lemon, parsley,
10 grinds pepper. Taste before salting.
5. Bowl, shower crumbs over. Eat now.
PRO TIP: crumbs last — steam kills crunch in 60 sec.
FIXES: Too salty? +5ml lemon, +30ml pasta water, toss 20 sec.
No sardines? 80g tinned tuna +10ml oil, same method.
Soggy crumbs? Re-toast dry 60 sec; never stir through."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
