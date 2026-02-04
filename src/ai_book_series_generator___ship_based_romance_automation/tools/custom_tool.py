from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

import os
import re


class MyCustomToolInput(BaseModel):
    """Input schema for MyCustomTool."""
    argument: str = Field(..., description="Description of the argument.")

class MyCustomTool(BaseTool):
    name: str = "Name of my tool"
    description: str = (
        "Clear description for what this tool is useful for, your agent will need this information to use it."
    )
    args_schema: Type[BaseModel] = MyCustomToolInput

    def _run(self, argument: str) -> str:
        # Implementation goes here
        return "this is an example of a tool output, ignore it and move along."


class ValidateSceneBriefToolInput(BaseModel):
    scene_brief_markdown: str = Field(..., description="The full scene brief markdown to validate.")


class ValidateSceneBriefTool(BaseTool):
    name: str = "validate_scene_brief"
    description: str = (
        "Validate that a scene brief includes all required sections and minimum counts (e.g., 25 action beats, 3 opening hook lines). "
        "Returns a JSON-like report with pass/fail and a list of missing/invalid items."
    )
    args_schema: Type[BaseModel] = ValidateSceneBriefToolInput

    def _run(self, scene_brief_markdown: str) -> str:
        text = scene_brief_markdown or ""

        required_headings = [
            "Core Identifiers",
            "Plot & Structure",
            "Action Beats",
            "Emotional Architecture",
            "Character Details",
            "Setting & Atmosphere",
            "Daily Life Details (Color & Grounding)",
            "Conflict & Stakes",
            "Narrative Function & Style",
            "World-Building Integration",
            "Symbolism & Theme",
            "Reveals & Information",
            "Continuity & Connections",
            "Technical Considerations",
            "Other Notes",
        ]

        missing = []
        for h in required_headings:
            if h.lower() not in text.lower():
                missing.append(f"Missing section heading: {h}")

        yaml_keys = [
            "Title:",
            "Chapter_Scene_Number:",
            "POV_Character:",
            "POV_Alternation_Scheme:",
            "Time_of_Day:",
            "Duration:",
            "Trope_Scene_Type:",
        ]
        yaml_block_present = "```yaml" in text.lower()
        if not yaml_block_present:
            missing.append("Missing YAML block for Core Identifiers")
        else:
            for k in yaml_keys:
                if k.lower() not in text.lower():
                    missing.append(f"Missing core identifier key: {k.rstrip(':')}")

        opening_hook_count = 0
        hook_block = _extract_between(text, "Opening Hook", "Action Beats")
        if hook_block:
            opening_hook_count = len(re.findall(r"^\s*\d+\.", hook_block, flags=re.MULTILINE))
        if opening_hook_count < 3:
            missing.append("Opening Hook must include 3 numbered first-line options")

        action_beats_count = 0
        beats_block = _extract_between(text, "Action Beats", "Emotional Architecture")
        if beats_block:
            action_beats_count = len(re.findall(r"^\s*\d+\.", beats_block, flags=re.MULTILINE))
        if action_beats_count < 25:
            missing.append(f"Action Beats must include at least 25 numbered beats (found {action_beats_count})")

        passed = len(missing) == 0
        return str(
            {
                "passed": passed,
                "missing_or_invalid": missing,
                "counts": {
                    "opening_hook_numbered_lines": opening_hook_count,
                    "action_beats_numbered_lines": action_beats_count,
                },
            }
        )


class WriteTextFileToolInput(BaseModel):
    path: str = Field(..., description="Absolute or relative file path to write.")
    content: str = Field(..., description="Text content to write.")
    overwrite: bool = Field(default=False, description="If true, overwrite existing file.")


class WriteTextFileTool(BaseTool):
    name: str = "write_text_file"
    description: str = (
        "Write text content to a file path, creating parent directories as needed. "
        "By default will not overwrite existing files unless overwrite=true."
    )
    args_schema: Type[BaseModel] = WriteTextFileToolInput

    def _run(self, path: str, content: str, overwrite: bool = False) -> str:
        if not path:
            raise ValueError("path is required")

        target_path = os.path.abspath(path)
        parent = os.path.dirname(target_path)
        if parent:
            os.makedirs(parent, exist_ok=True)

        if os.path.exists(target_path) and not overwrite:
            return str({"written": False, "path": target_path, "reason": "file exists"})

        with open(target_path, "w", encoding="utf-8") as f:
            f.write(content or "")

        return str({"written": True, "path": target_path, "bytes": len((content or "").encode("utf-8"))})


def _extract_between(text: str, start_marker: str, end_marker: str) -> str:
    start_idx = text.lower().find(start_marker.lower())
    if start_idx == -1:
        return ""
    end_idx = text.lower().find(end_marker.lower(), start_idx + 1)
    if end_idx == -1:
        return text[start_idx:]
    return text[start_idx:end_idx]
