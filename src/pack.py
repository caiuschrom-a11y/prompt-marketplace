"""Package a prompt-pack as a downloadable bundle.

Output:
  - JSON file (machine-readable; for buyers using API tools)
  - PDF (human-readable; for buyers using web ChatGPT/Claude)
  - README.md (Gumroad listing copy)
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import yaml
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


@dataclass
class PromptPackSpec:
    name: str
    target_tool: str           # "claude" | "midjourney" | "suno" | "chatgpt"
    description: str
    prompts: list[dict]        # [{title, prompt, notes (optional)}]
    price_usd: int = 19


def from_yaml(path: Path) -> PromptPackSpec:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    return PromptPackSpec(
        name=raw["name"],
        target_tool=raw["target_tool"],
        description=raw["description"],
        prompts=raw.get("prompts", []),
        price_usd=int(raw.get("price_usd", 19)),
    )


def write_json(spec: PromptPackSpec, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "pack_name": spec.name,
        "target_tool": spec.target_tool,
        "description": spec.description,
        "prompts": spec.prompts,
    }
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return out


def write_pdf(spec: PromptPackSpec, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(out), pagesize=letter)
    styles = getSampleStyleSheet()
    title = ParagraphStyle("title", parent=styles["Title"], spaceAfter=18)
    h = ParagraphStyle("h", parent=styles["Heading2"], spaceBefore=18, spaceAfter=8)
    body = ParagraphStyle("body", parent=styles["Normal"], leading=14)
    code = ParagraphStyle("code", parent=styles["Normal"], fontName="Courier", fontSize=10, leading=12,
                           backColor="#f5f5f5", borderPadding=6, spaceAfter=12)

    story: list = [
        Paragraph(spec.name, title),
        Paragraph(f"For: <b>{spec.target_tool}</b>", body),
        Spacer(1, 6),
        Paragraph(spec.description, body),
    ]
    for p in spec.prompts:
        story.append(Paragraph(p.get("title", "(untitled)"), h))
        story.append(Paragraph(p.get("prompt", "").replace("\n", "<br/>"), code))
        if p.get("notes"):
            story.append(Paragraph(f"<i>Notes: {p['notes']}</i>", body))

    doc.build(story)
    return out


def write_readme(spec: PromptPackSpec, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    sample = spec.prompts[0]["title"] if spec.prompts else ""
    out.write_text(
        f"# {spec.name}\n\n"
        f"_{spec.description}_\n\n"
        f"**For:** {spec.target_tool}\n\n"
        f"**Includes:** {len(spec.prompts)} prompts\n\n"
        f"**Format:** PDF + JSON\n\n"
        f"**Price:** ${spec.price_usd}\n\n"
        f"## Sample\n\n{sample}\n",
        encoding="utf-8",
    )
    return out
