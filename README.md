# Our Hope for Isabelle

Elizabeth and Taylor Bloomquist’s free Christian [family resource site](https://ourhopeforisabelle.com/) supports families facing trisomy 18, pregnancy decisions, birth planning, parenting and grief. [Guías en español](https://ourhopeforisabelle.com/es/).

**Start with [AGENTS.md](AGENTS.md)** for maintenance instructions, privacy requirements, technical setup and release checklist. Update it when a long-term decision changes. Keep the manuscript and private information out of this public repository.

## Quick check

From the repository root with Python 3 and SITE_URL unset, run

```sh
python3 build.py
python3 check.py
python3 layout_check.py
```

The last command needs Chrome or Chromium. Run `python3 resource_links.py` with network access to check outside destinations. Review changes to both source and generated files before publishing.

GitHub Pages publishes the `docs` directory on `main`. Follow [workflow results](https://github.com/6542r2gmks-cell/ourhopeforisabelle/actions) for layout, resource links, deployment, IndexNow and live delivery. Review resources quarterly for eligibility and contact changes. Automated access errors alone are insufficient reason to remove a link.

Copyright Elizabeth and Taylor Bloomquist. All rights reserved.
