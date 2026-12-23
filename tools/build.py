"""Builds the files you upload to ChatGPT from the folders people read on GitHub.

    python tools/build.py

Writes knowledge/jobs.md (all 12 jobs) and knowledge/run-this-post.md (the method and the 5 kinds of post),
so a Project needs only 4 files. Edit the files in jobs/ and run-this-post/, never the two built files.
Also checks every file for em dashes, ColdIQ mentions, broken links between files, and the size limits of a custom GPT."""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
read = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read().strip()
NOTE = "<!-- Built by tools/build.py from the {} folder. Edit those files, not this one. -->\n\n"

def write(path, text):
    open(os.path.join(ROOT, path), "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n")

jobs = sorted(glob.glob(os.path.join(ROOT, "jobs", "[0-9][0-9]-*.md")))
write("knowledge/jobs.md", NOTE.format("jobs") + "# The 12 jobs\n\nWhen I name a job by number or name, follow it exactly.\n\n"
      + "\n\n---\n\n".join(read(os.path.relpath(j, ROOT)).replace("\n## ", "\n### ").replace("# Job", "## Job", 1) for j in jobs))
kinds = sorted(glob.glob(os.path.join(ROOT, "run-this-post", "0[1-5]-*.md")))
write("knowledge/run-this-post.md", NOTE.format("run-this-post") + read("run-this-post/run-this-post.md") + "\n\n---\n\n"
      + "\n\n---\n\n".join(re.sub(r"^# Run this post: ", "## Run this post: ", read(os.path.relpath(k, ROOT)).replace("\n## ", "\n### ")) for k in kinds))

problems = []
files = [f for f in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)]
for f in files:
    t = open(f, encoding="utf-8").read(); name = os.path.relpath(f, ROOT)
    if "\u2014" in t: problems.append(f"{name}: em dash")
    if re.search(r"coldiq", t, re.I): problems.append(f"{name}: mentions ColdIQ")
    for link in re.findall(r"\]\(([^)#]+\.md)\)", t):
        if not link.startswith("http") and not os.path.exists(os.path.join(os.path.dirname(f), link)):
            problems.append(f"{name}: broken link {link}")
instr = read("setup/project-instructions.md").split("---", 1)[1]
if len(instr) > 8000: problems.append(f"project instructions are {len(instr)} characters; custom GPTs allow 8,000")
print(f"built knowledge/jobs.md ({len(jobs)} jobs) and knowledge/run-this-post.md ({len(kinds)} kinds); instructions {len(instr)} characters")
print("\n".join(problems) if problems else "checks passed")
sys.exit(1 if problems else 0)
