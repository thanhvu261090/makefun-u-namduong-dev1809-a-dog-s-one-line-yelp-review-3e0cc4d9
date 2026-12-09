import os

# One-line dog Yelp review: the mailman, rated by the dog who scared him off.
ENTRY = "★★★★★ The mailman knocked, I barked, he left — five stars, undefeated, would defend this porch again."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY, end="")
