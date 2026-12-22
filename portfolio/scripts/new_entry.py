"""Create an independent Quarto portfolio entry; no HTML editing required."""
from pathlib import Path
import argparse
from datetime import date
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = {"project": "projects", "publication": "publications", "note": "notes"}

def slugify(title: str) -> str:
    plain = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("kind", choices=FOLDERS)
    p.add_argument("title")
    p.add_argument("--slug", help="Optional URL-safe file name")
    p.add_argument("--description", default="")
    p.add_argument("--category", action="append", default=[], help="Repeat for each tag")
    p.add_argument("--date", type=date.fromisoformat, help="Actual publication or note date (YYYY-MM-DD)")
    p.add_argument("--image", help="Image path relative to the entry, e.g. ../assets/my-chart.png")
    p.add_argument("--engine", choices=["python", "r"], help="Enable an executable Python or R note")
    args = p.parse_args()
    slug = args.slug or slugify(args.title)
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        p.error("Use a nonempty lowercase slug with hyphens.")
    if args.kind == "publication" and args.date is None:
        p.error("For a publication, supply its verified actual --date.")
    if args.engine and args.kind != "note":
        p.error("--engine is supported for analysis notes.")
    target = ROOT / FOLDERS[args.kind] / f"{slug}.qmd"
    title = json.dumps(args.title, ensure_ascii=False)
    desc = json.dumps(args.description, ensure_ascii=False)
    lines = ["---", f"title: {title}", f"description: {desc}"]
    if args.kind == "project":
        lines.append("priority: 100")
    if args.category:
        lines.append(f"categories: {json.dumps(args.category, ensure_ascii=False)}")
    if args.date or args.kind == "note":
        lines.append(f"date: {args.date or date.today()}")
    if args.image:
        lines.append(f"image: {json.dumps(args.image, ensure_ascii=False)}")
    if args.engine == "python":
        lines.append("jupyter: python3")
    elif args.engine == "r":
        lines.append("engine: knitr")
    lines += ["---", ""]
    if args.kind == "project":
        lines += ["## Objective", "", "Explain the question and its relevance.", "", "## Data and methods", "", "Document data sources and assumptions.", "", "## Evaluation and limitations", "", "Report validated results and limitations.", "", "## Source code", "", "Add a public repository link.", ""]
    elif args.kind == "publication":
        lines += ["**Journal:**", "", "**DOI:**", "", "Briefly describe the research and add a verified publication link.", ""]
    else:
        lines += ["## Question", "", "Explain the analysis.", "", "## Method", "", "Explain assumptions.", ""]
        if args.engine == "python":
            lines += ["```{python}", "# Add reproducible Python code here", "```", ""]
        elif args.engine == "r":
            lines += ["```{r}", "# Add reproducible R code here", "```", ""]
        lines += ["## Interpretation", "", "Explain what the output means and what it cannot show.", ""]
    try:
        # Exclusive creation protects existing entries.
        with target.open("x", encoding="utf-8") as file:
            file.write("\n".join(lines))
    except FileExistsError:
        p.error(f"{target.name} already exists; choose another slug.")
    print(f"Created {target.relative_to(ROOT)}. Edit it, then run quarto preview.")

if __name__ == "__main__":
    main()
