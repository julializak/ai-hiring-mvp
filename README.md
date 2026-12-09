# ai-hiring-mvp
Wizard of Oz prototype for CSE 60427 research project: The Two Sides of the AI Hiring Process

A recruiter review screen for one entry-level job posting. Instead of a match score, each applicant gets a checklist showing which requirements their resume actually backs up. No AI is running: the labels are prepared ahead of time in `data/sample.json`.

> **What's a Wizard of Oz prototype?** It's named after the wizard who turns out to be a person behind a curtain pulling levers. The prototype looks like it's powered by AI, but a human prepared all the answers in advance. That way we can test whether recruiters find the idea useful before building the real thing. Pay no attention to the JSON file behind the curtain.

## Run it
Needs Python 3 only, with no packages to install.

```bash
python3 app.py
```

Then open http://127.0.0.1:8000. Press `Ctrl+C` in the terminal to stop the server.

## Using the page
- **Left:** applicants in the order they applied. Click one to open it.
- **Middle:** their resume, shown like a one-page PDF.
- **Right:** the checklist. Each item is labeled *Backed by evidence* (green), *Claimed but not shown* (red) or *Missing* (grey).
  - Hover over or tap an item to highlight the resume line behind it.
  - Tick the box to approve an item.
  - Use **Mark as reviewed** and **Next applicant →** to move through the list.

Click **Applicant** at the top to see the selected applicant's side: their application, their resume, and suggestions for the items their resume didn't back up.

Approvals reset when you reload the page. Nothing is saved.

## How it's built
Plain Python standard library (`http.server`) plus one HTML page. There are no frameworks.

```
app.py                 local server: "/" serves the page; "/api/sample", "/api/labels" and "/api/suggestions" serve JSON
labels.py              load_sample(), get_labels(data, applicant_id) and get_suggestions(data, applicant_id)
data/sample.json       posting, checklist, both resumes, and the pre-made labels and suggestions
templates/review.html  the page; its JavaScript fetches the three /api routes on load
```

To check the data the page receives, run this while the server is running:

```bash
curl http://127.0.0.1:8000/api/labels
```

`get_labels()` currently just returns the labels stored in `sample.json`. A real LLM call could replace it later if it returns the same shape, and nothing else would need to change:

```python
{"labels": {"sql": ["backed", "Used both in the Hartwell internship", ["j1-0", "j1-2"]], ...},
 "extra":  ["Power BI", "Agile", "NumPy"]}
```
