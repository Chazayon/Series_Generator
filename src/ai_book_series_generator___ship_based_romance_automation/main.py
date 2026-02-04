#!/usr/bin/env python
import os
import sys
from pathlib import Path
from ai_book_series_generator___ship_based_romance_automation.crew import AiBookSeriesGeneratorShipBasedRomanceAutomationCrew


def _load_env_file(path: Path) -> None:
    try:
        if not path.exists() or not path.is_file():
            return
        for raw_line in path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value
    except Exception:
        return

# This main file is intended to be a way for your to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    run_series_bucket_1_two_chapters()


def run_with_trigger():
    run()


def run_series_bucket_1_two_chapters():
    project_root = Path(__file__).resolve().parents[3]
    _load_env_file(project_root / ".env")

    books_root = Path(__file__).resolve().parents[4]
    series_bucket_dir = books_root / "Series_Bucket_1"

    if not series_bucket_dir.exists():
        raise FileNotFoundError(f"Series_Bucket_1 not found at {series_bucket_dir}")

    if not os.getenv("OPENROUTER_API_KEY"):
        raise EnvironmentError("OPENROUTER_API_KEY is not set")

    automation_dir = series_bucket_dir / "Automation"
    sanctuary_dir = series_bucket_dir / "Sancturay_of_the_Damned"
    callsheets_dir = series_bucket_dir / "Character_Voice_Callsheets" / "Series_1_Sanctuary"
    production_context_root = series_bucket_dir / "Production_Context" / "Sanctuary_of_the_Damned" / "Book_1_Healer_and_Warden"

    chapter_outline_path = sanctuary_dir / "book_1_npe_outline.md"
    series_bible_path = sanctuary_dir / "sanctuary_damned_series_bible.md"
    idea_path = series_bucket_dir / "Idea.md"

    orchestrator_spec_path = automation_dir / "ORCHESTRATOR_AGENT.md"
    scene_brief_spec_path = automation_dir / "SCENE_BRIEF_CREATOR_AGENT.md"
    prose_writer_spec_path = automation_dir / "PROSE_WRITER_AGENT.md"

    chapters = [
        {
            "n": 1,
            "pov": "Kael Darkhaven",
            "callsheet": callsheets_dir / "VoiceCallSheet_KaelDarkhaven_Sanctuary.md",
            "prev_prose": "",
        },
        {
            "n": 2,
            "pov": "Lyra Moonshadow",
            "callsheet": callsheets_dir / "VoiceCallSheet_LyraMoonshadow_Sanctuary.md",
            "prev_prose": str(production_context_root / "Chapter_01" / "prose.md"),
        },
    ]

    for ch in chapters:
        production_context_dir = production_context_root / f"Chapter_{ch['n']:02d}"

        prev_prose_path = ch["prev_prose"]
        if prev_prose_path and not Path(prev_prose_path).exists():
            prev_prose_path = ""

        inputs = {
            "book_title": "The Healer & The Warden",
            "current_chapter": str(ch["n"]),
            "total_chapters": "24",
            "pov_character": ch["pov"],
            "ship_vibes": "Astarion × Tav; Husk × Angel Dust; Gothic devotion; safety inside danger; hurt/comfort; consent-first healing",
            "chapter_outline_path": str(chapter_outline_path),
            "series_bible_path": str(series_bible_path),
            "idea_path": str(idea_path),
            "pov_call_sheet_path": str(ch["callsheet"]),
            "previous_chapter_prose_path": prev_prose_path,
            "production_context_dir": str(production_context_dir),
            "orchestrator_spec_path": str(orchestrator_spec_path),
            "scene_brief_spec_path": str(scene_brief_spec_path),
            "prose_writer_spec_path": str(prose_writer_spec_path),
        }

        AiBookSeriesGeneratorShipBasedRomanceAutomationCrew().crew().kickoff(inputs=inputs)


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        'book_title': 'sample_value',
        'current_chapter': 'sample_value',
        'total_chapters': 'sample_value',
        'pov_character': 'sample_value',
        'series_bible': 'sample_value',
        'ship_vibes': 'sample_value'
    }
    try:
        AiBookSeriesGeneratorShipBasedRomanceAutomationCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        AiBookSeriesGeneratorShipBasedRomanceAutomationCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        'book_title': 'sample_value',
        'current_chapter': 'sample_value',
        'total_chapters': 'sample_value',
        'pov_character': 'sample_value',
        'series_bible': 'sample_value',
        'ship_vibes': 'sample_value'
    }
    try:
        AiBookSeriesGeneratorShipBasedRomanceAutomationCrew().crew().test(n_iterations=int(sys.argv[1]), openai_model_name=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: main.py <command> [<args>]")
        sys.exit(1)

    command = sys.argv[1]
    if command == "run":
        run()
    elif command == "train":
        train()
    elif command == "replay":
        replay()
    elif command == "test":
        test()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
