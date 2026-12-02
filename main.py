import os

LINE = "I missed standup because my neighbour's parrot shouted 'meeting cancelled' through the wall and I believed it until 9:40."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
