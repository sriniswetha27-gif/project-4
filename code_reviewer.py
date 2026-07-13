import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


SUPPORTED_EXTENSIONS = {".py", ".js", ".java"}

LANGUAGE_BY_EXTENSION = {
    ".py": "python",
    ".js": "javascript",
    ".java": "java",
}

SYSTEM_INSTRUCTIONS = """
You are an expert senior software engineer and code reviewer.

Return your answer in Markdown using exactly these sections:

## Bug Report
- List concrete bugs, risky behavior, edge cases, or maintainability problems.
- If no bug is found, say so clearly.

## Plain-Language Explanation
Explain what the code does in beginner-friendly language.

## Optimized Code
Return a complete improved version of the code in one fenced code block.
Use the correct language tag for syntax highlighting.

## Improvement Notes
- Summarize the most important changes.
- Mention any assumptions you made.

Rules:
- Do not omit the optimized code block.
- Do not invent external files.
- Keep the code runnable as a standalone file when possible.
- Preserve the original intent of the program.
""".strip()


def validate_file(path: Path) -> None:
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        supported = ", ".join(sorted(SUPPORTED_EXTENSIONS))
        raise ValueError(f"Unsupported file type '{path.suffix}'. Supported types: {supported}.")


def read_code_file(path: Path) -> str:
    validate_file(path)
    return path.read_text(encoding="utf-8", errors="replace")


def build_user_prompt(file_name: str, code_text: str) -> str:
    extension = Path(file_name).suffix.lower()
    language = LANGUAGE_BY_EXTENSION.get(extension, "text")

    return f"""
Review this raw code file.

File name: {file_name}
Detected language: {language}

Raw code string:
```{language}
{code_text}
```
""".strip()


def review_code(
    file_name: str,
    code_text: str,
    model: str | None = None,
    temperature: float = 0.2,
) -> str:
    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Missing OPENAI_API_KEY. Add it to a .env file first.")

    extension = Path(file_name).suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        supported = ", ".join(sorted(SUPPORTED_EXTENSIONS))
        raise ValueError(f"Unsupported file type '{extension}'. Supported types: {supported}.")

    client = OpenAI()
    selected_model = model or os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    response = client.chat.completions.create(
        model=selected_model,
        messages=[
            {"role": "system", "content": SYSTEM_INSTRUCTIONS},
            {"role": "user", "content": build_user_prompt(file_name, code_text)},
        ],
        temperature=temperature,
    )

    return response.choices[0].message.content or ""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze a .py, .js, or .java file and return a structured AI code review."
    )
    parser.add_argument("file", help="Path to the code file to review.")
    parser.add_argument("--model", default=None, help="OpenAI model to use.")
    parser.add_argument("--temperature", type=float, default=0.2)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    path = Path(args.file)

    try:
        code_text = read_code_file(path)
        review = review_code(
            file_name=path.name,
            code_text=code_text,
            model=args.model,
            temperature=args.temperature,
        )
    except Exception as exc:
        print(f"Review failed: {exc}")
        sys.exit(1)

    print(review)


if __name__ == "__main__":
    main()
