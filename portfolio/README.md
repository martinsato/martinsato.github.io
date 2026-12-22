# Martin Sato — personal portfolio (Quarto)

The public portfolio sources live here, independent of the legacy HTML website at the repository root. Quarto generates the browsing interface from Markdown, YAML, R and Python; you do not have to hand-write HTML or JavaScript.

## 1. Preview on your computer

Install [Quarto](https://quarto.org/docs/get-started/), Python 3, and R. You can edit the files in RStudio, VS Code or GitHub.

From the repository root:

```bash
cd portfolio
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux instead:
# source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ipykernel install --user --name python3 --display-name "Python 3"
Rscript -e 'install.packages(c("knitr", "rmarkdown"), repos="https://cloud.r-project.org")'
quarto check
python scripts/check_site.py
quarto preview
```

You can use the RStudio Terminal for these commands. On Windows, ensure the R installation's bin directory is on PATH so Rscript works. If PowerShell blocks activation, use the Python executable inside .venv directly or use a Conda environment. For a production build, run `quarto render`, then `python scripts/check_site.py --rendered`.

## 2. Add content without touching the site layout

| What | Add or edit |
|---|---|
| New project | projects/my-new-project.qmd |
| New publication | publications/my-new-paper.qmd |
| New Python/R note | notes/my-note.qmd |
| New chart or photo | assets/ |
| Professional experience / education | experience.qmd |
| Personal biography | about.qmd |
| Contact and links | contact.qmd |
| Navigation or global style (rarely) | _quarto.yml, theme.scss, styles.css |

The project, publication and notes listings read their folders automatically. The three highest-priority projects appear on the home page (lower numeric priority appears earlier). For a new item, copy an existing .qmd file or use the helper:

```bash
python scripts/new_entry.py project "My new data analysis" --description "A concise summary" --category Python
python scripts/new_entry.py publication "My published paper" --date 2027-01-15 --description "Research summary"
python scripts/new_entry.py note "An R example" --engine r --category R --description "A short reproducible analysis"
```

The example date is illustrative; publications must use their real publication date. Add the DOI and journal link, and use your own project data and documentation. Do not copy private thesis data, sensitive personal information or credentials into the public repo. For an image in a project entry, place the image in assets/ and set `image: ../assets/my-chart.png` in the YAML front matter. The helper does not overwrite existing entries.

## 3. Publish through GitHub Pages

This migration keeps the current root HTML files untouched. When you have reviewed the PR and its build:

1. Merge the reviewed pull request into main.
2. Open the repository **Settings → Pages** and select **GitHub Actions** as the Source (instead of the existing branch source).
3. From **Actions → Quarto portfolio → Run workflow**, select main. The workflow renders this folder and deploys the static site to your existing website address.
4. Future changes to portfolio/ on main automatically rebuild and deploy.

The action runs build and validation for pull requests but only deploys from main. The old website files remain recoverable in the root. To roll back, change the Pages source to the previous branch/folder after reviewing its configuration, or revert to a prior approved workflow commit.

Publishing a new version is a separate step from creating the source; do not switch Pages until you have reviewed the new portfolio.

## 4. How it works

- Quarto: website generation, mobile navigation, search and automatic listings.
- Python: executable analysis notes, charting and maintainers' entry/validation scripts.
- R: executable statistical notes via knitr.
- CSS/SCSS: centralized styling.
- GitHub Actions: build and deployment; no manual HTML editing.

All content uses public professional information and public repositories. Synthetic coursework is labelled as such. The original paper is linked but findings are not republished. Project results are limited to what the public repository documents.
