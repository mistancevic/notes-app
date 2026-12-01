---
name: pptx-maker
description: Generate a PowerPoint presentation as a .pptx file. Use when the user asks for a slide deck, a presentation, or a PowerPoint on any topic.
---

# pptx-maker

Builds a .pptx with a title slide plus 4-5 content slides. You write the slide text; the script lays it out.

## Steps

1. **Pick the title and topic.** Use what the user gave. If they gave only a topic, make a short title from it.

2. **Write the slide text to a JSON file** in a temporary location (your scratchpad directory, or `/tmp`), not in the repo. Use exactly this shape:

   ```json
   {
     "slides": [
       {"heading": "Slide heading", "bullets": ["Point one", "Point two", "Point three"]}
     ]
   }
   ```

   - 4 or 5 slides, each with 3 or 4 bullets. The script rejects anything else.
   - Make the content real and specific to the topic, not generic placeholders.
   - Keep each bullet short (one line, about 10 words or fewer).

3. **Run the script** from the directory where the file should be saved (normally the project root):

   ```bash
   ~/.venvs/pptx/bin/python .claude/skills/pptx-maker/scripts/generate_pptx.py "<title>" "<topic>" --content <path-to-json>
   ```

   The file is saved in the current working directory as `<topic>.pptx`, with spaces replaced by underscores.

4. **Confirm the result.** Tell the user the full path the script printed (`Saved <path>`). If the script printed an error, fix the JSON and run it again. Delete the temporary JSON file afterwards.

## If the environment is missing

If `~/.venvs/pptx/bin/python` doesn't exist or can't import `pptx`, tell the user. Don't install anything without asking. To set it up:

```bash
python3 -m venv ~/.venvs/pptx && ~/.venvs/pptx/bin/pip install python-pptx
```
