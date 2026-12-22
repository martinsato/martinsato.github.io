# Martin Sato — personal portfolio (Quarto)

The public portfolio sources live here. The original HTML website is preserved on the `archive/legacy-website` branch, separate from the active site. Quarto generates the browsing interface from Markdown, YAML, R and Python; you do not have to hand-write HTML or JavaScript.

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
| Homepage banner | assets/farm-data-banner.jpg, banner-compact.css |
| Professional experience / education | experience.qmd |
| Personal biography | about.qmd |
| Contact and links | contact.qmd |
| Navigation or global style (rarely) | _quarto.yml, theme.scss, styles.css, branding.css, banner-compact.css |

The project, publication and notes listings read their folders automatically. The three highest-priority projects appear on the home page (lower numeric priority appears earlier). For a new item, copy an existing .qmd file or use the helper:

```bash
python scripts/new_entry.py project "My new data analysis" --description "A concise summary" --category Python
python scripts/new_entry.py publication "My published paper" --date 2027-01-15 --description "Research summary"
python scripts/new_entry.py note "An R example" --engine r --category R --description "A short reproducible analysis"
```

The example date is illustrative; publications must use their real publication date. Add the DOI and journal link, and use your own project data and documentation. Do not copy private thesis data, sensitive personal information or credentials into the public repo. For an image in a project entry, place the image in assets/ and set `image: ../assets/my-chart.png` in the YAML front matter. The helper does not overwrite existing entries.

## 3. Publish through GitHub Pages

GitHub Pages is configured to publish through **GitHub Actions**. The Quarto portfolio workflow renders this directory and deploys the generated site to [martinsato.github.io](https://martinsato.github.io/).

1. Edit or add the appropriate Markdown/Quarto file in this directory.
2. Commit changes to main, or open a pull request and merge it after reviewing the build.
3. Changes under portfolio/ on main automatically trigger the build and deployment. For a manual rebuild, use **Actions → Quarto portfolio → Run workflow** and select main.

Pull requests are built and validated without deployment. Only main deploys. The old HTML website is preserved in the [archive/legacy-website branch](https://github.com/martinsato/martinsato.github.io/tree/archive/legacy-website); its assets and code are no longer in the active branch. To roll back the Quarto site, revert a reviewed commit and let the workflow redeploy it.

## 4. How it works

- Quarto: website generation, mobile navigation, search and automatic listings.
- Python: executable analysis notes, charting and maintainers' entry/validation scripts.
- R: executable statistical notes via knitr.
- CSS/SCSS: centralized styling.
- GitHub Actions: build and deployment; no manual HTML editing.

All content uses public professional information and public repositories. Synthetic coursework is labelled as such. The original paper is linked but findings are not republished. Project results are limited to what the public repository documents.
