from pathlib import Path

README_FILE = Path("README.md")
SCREENSHOTS_DIR = Path("screenshots")

START_MARKER = "<!-- SCREENSHOTS:START -->"
END_MARKER = "<!-- SCREENSHOTS:END -->"

SUPPORTED_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif"
}


def generate_screenshot_section():
    if not SCREENSHOTS_DIR.exists():
        print("Screenshots directory not found.")
        return

    images = sorted(
        file for file in SCREENSHOTS_DIR.iterdir()
        if file.is_file()
        and file.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    if not images:
        print("No screenshots found.")
        return

    content = []

    for image in images:
        title = image.stem.replace("-", " ").replace("_", " ").title()

        content.append(f"### {title}\n")
        content.append(
            f'<div align="center">\n\n'
            f'<img src="./screenshots/{image.name}" '
            f'alt="{title}" width="100%"/>\n\n'
            f'</div>\n'
        )

    return "\n".join(content)


def update_readme():
    if not README_FILE.exists():
        print("README.md not found.")
        return

    readme = README_FILE.read_text(encoding="utf-8")

    if START_MARKER not in readme or END_MARKER not in readme:
        print("Screenshot markers not found in README.")
        return

    screenshot_content = generate_screenshot_section()

    if not screenshot_content:
        return

    start = readme.index(START_MARKER) + len(START_MARKER)
    end = readme.index(END_MARKER)

    updated_readme = (
        readme[:start]
        + "\n\n"
        + screenshot_content
        + "\n"
        + readme[end:]
    )

    README_FILE.write_text(
        updated_readme,
        encoding="utf-8"
    )

    print("README screenshot section updated successfully.")


if __name__ == "__main__":
    update_readme()
