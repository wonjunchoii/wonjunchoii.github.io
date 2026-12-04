# CV source

`cv.html` is the source of the downloadable CV (`/assets/cv.pdf`, linked from the CV tab).
It reproduces the original Word layout: US Letter, Garamond 10pt, 0.5in margins.

Build the PDF (needs Microsoft Edge or Chrome, and the Garamond font that ships with Windows/Office):

```
python _cv/build.py              # writes assets/cv.pdf
python _cv/build.py out.pdf      # writes somewhere else, e.g. for a preview
```

Notes
- It can run over several pages; entries never split across a page break and pages are numbered. Check the result before committing.
- The PDF is public: no phone number, birth date or home address.
- This folder starts with `_`, so Jekyll does not publish it.
