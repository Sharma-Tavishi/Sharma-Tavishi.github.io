# sharma-tavishi.github.io

Personal site, generated from one content file.

| File | What it holds |
| --- | --- |
| `resume.json` | All content: education, research, projects, experience, skills, links |
| `template.html` | Page skeleton (head, nav, hero, footer) |
| `styles.css`, `main.js` | Look and behavior |
| `build.py` | Renders `index.html` from the files above (Python 3, no dependencies) |
| `Tavishi_Sharma_Resume.pdf` | The file behind the Résumé button |

`index.html` is generated, so don't edit it by hand.

## Updating

1. Edit `resume.json`. Text fields accept `**bold**` and `[label](https://link)`.
   Leave out any field you don't need; empty sections disappear from the page and the nav.
2. Replace `Tavishi_Sharma_Resume.pdf` if the resume changed.
3. Run `python3 build.py`, open `index.html` to check it, then commit and push.

Or give Claude Code the new resume PDF and ask it to update the site; the steps it follows are in `CLAUDE.md`.
