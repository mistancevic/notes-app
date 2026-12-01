"""Generate a simple .pptx presentation: a title slide plus 4-5 content slides.

Usage:
    generate_pptx.py "<title>" "<topic>" [--content slides.json]

The optional JSON file supplies the slide text:
    {"slides": [{"heading": "...", "bullets": ["...", "...", "..."]}, ...]}
It must hold 4-5 slides with 3-4 bullets each. Without it, a generic
template outline built from the topic name is used.

The file is saved in the current working directory as <topic>.pptx,
with spaces in the topic replaced by underscores.
"""

import argparse
import json
import sys
from pathlib import Path

from pptx import Presentation

MIN_SLIDES, MAX_SLIDES = 4, 5
MIN_BULLETS, MAX_BULLETS = 3, 4

TITLE_LAYOUT = 0
TITLE_AND_CONTENT_LAYOUT = 1


def template_slides(topic):
    return [
        {
            "heading": f"What is {topic}?",
            "bullets": [
                f"A short definition of {topic}",
                f"Where {topic} comes from",
                f"The main parts of {topic}",
            ],
        },
        {
            "heading": f"Why {topic} matters",
            "bullets": [
                f"Problems {topic} helps solve",
                f"Who benefits from {topic}",
                f"What happens without {topic}",
            ],
        },
        {
            "heading": "Key ideas",
            "bullets": [
                f"The core principle behind {topic}",
                "Important terms to know",
                "Common misconceptions",
                "How the pieces fit together",
            ],
        },
        {
            "heading": "Getting started",
            "bullets": [
                f"First steps with {topic}",
                "Tools and resources",
                "Mistakes to avoid",
            ],
        },
        {
            "heading": "Summary",
            "bullets": [
                f"{topic} in one sentence",
                "The three things to remember",
                "Where to learn more",
            ],
        },
    ]


def load_slides(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        sys.exit(f"Error: could not read content file {path}: {err}")

    slides = data.get("slides") if isinstance(data, dict) else None
    if not isinstance(slides, list):
        sys.exit('Error: content file must be an object with a "slides" list.')
    if not MIN_SLIDES <= len(slides) <= MAX_SLIDES:
        sys.exit(
            f"Error: content file has {len(slides)} slides; "
            f"expected {MIN_SLIDES}-{MAX_SLIDES}."
        )

    for i, slide in enumerate(slides, start=1):
        if not isinstance(slide, dict):
            sys.exit(f"Error: slide {i} must be an object.")
        heading = slide.get("heading")
        bullets = slide.get("bullets")
        if not isinstance(heading, str) or not heading.strip():
            sys.exit(f'Error: slide {i} needs a non-empty "heading" string.')
        if not isinstance(bullets, list) or not all(
            isinstance(b, str) and b.strip() for b in bullets
        ):
            sys.exit(f'Error: slide {i} needs a "bullets" list of non-empty strings.')
        if not MIN_BULLETS <= len(bullets) <= MAX_BULLETS:
            sys.exit(
                f"Error: slide {i} has {len(bullets)} bullets; "
                f"expected {MIN_BULLETS}-{MAX_BULLETS}."
            )
    return slides


def build_presentation(title, topic, slides):
    prs = Presentation()

    title_slide = prs.slides.add_slide(prs.slide_layouts[TITLE_LAYOUT])
    title_slide.shapes.title.text = title
    title_slide.placeholders[1].text = topic

    for content in slides:
        slide = prs.slides.add_slide(prs.slide_layouts[TITLE_AND_CONTENT_LAYOUT])
        slide.shapes.title.text = content["heading"]
        body = slide.placeholders[1].text_frame
        body.text = content["bullets"][0]
        for bullet in content["bullets"][1:]:
            body.add_paragraph().text = bullet

    return prs


def output_name(topic):
    name = "_".join(topic.split())
    # Keep the file name safe on any OS.
    name = "".join(c for c in name if c not in '<>:"/\\|?*')
    return f"{name or 'presentation'}.pptx"


def main():
    parser = argparse.ArgumentParser(description="Generate a .pptx presentation.")
    parser.add_argument("title", help="presentation title")
    parser.add_argument("topic", help="presentation topic (also names the file)")
    parser.add_argument(
        "--content",
        help="JSON file with slide headings and bullets (optional)",
    )
    args = parser.parse_args()

    slides = load_slides(args.content) if args.content else template_slides(args.topic)
    prs = build_presentation(args.title, args.topic, slides)

    out_path = Path.cwd() / output_name(args.topic)
    prs.save(out_path)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()
