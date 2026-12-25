import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")


def check_fences(text, source, *, readme=False):
    # Markdown examples must also be balanced when copied out of their wrapper.
    stack = []
    wrapped_end = False
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.fullmatch(line)
        if not match:
            if line.startswith("*End. Last updated:"):
                wrapped_end = len(stack) == 1 and stack[0][1]
            continue

        marker, info = match.groups()
        info = info.strip()
        if marker.startswith("`") and "`" in info:
            continue
        for opener, markdown, start in stack:
            if marker.startswith(opener):
                if info or start != stack[-1][2]:
                    raise ValueError(
                        f"{source}:{number}: fence conflicts with {opener} on line {start}"
                    )
                stack.pop()
                break
        else:
            if not stack or stack[-1][1]:
                stack.append((marker, info.lower() in ("markdown", "md"), number))

    if stack:
        marker, _, start = stack[-1]
        raise ValueError(f"{source}:{start}: unclosed {marker}")
    if readme and not wrapped_end:
        raise ValueError(f"{source}: template end outside Markdown wrapper")


class TemplateFences(unittest.TestCase):
    def test_repository_templates(self):
        for name in ("README.md", "RESPAWN_TEMPLATE.md"):
            with self.subTest(name=name):
                check_fences(
                    (ROOT / name).read_text(encoding="utf-8"),
                    name,
                    readme=name == "README.md",
                )

    def test_valid_examples(self):
        for example in (
            "Inline ``` and `code`\n    ```",
            "  ~~~bash\nexample\n~~~~  ",
            "````markdown\n```bash\nexample\n```\n````",
            "~~~md\n```\nexample\n```\n~~~",
        ):
            with self.subTest(example=example):
                check_fences(example, "fixture")

    def test_broken_examples(self):
        for example in (
            "text\n```bash\ntruncated",
            "```bash\n~~~",
            "````\n```",
            "```bash\n``` trailing",
            "~~~markdown\n```bash\n~~~",
            "```markdown\n```bash\n```\n```",
            "````markdown\n```bash\n````\n```",
        ):
            with self.subTest(example=example), self.assertRaisesRegex(
                ValueError, r"fixture:\d+:"
            ):
                check_fences(example, "fixture")

    def test_balanced_but_premature_wrapper_close(self):
        with self.assertRaisesRegex(ValueError, "outside Markdown wrapper"):
            check_fences(
                "```markdown\n```\nexample\n```\n*End. Last updated: <date>.*\n```",
                "fixture",
                readme=True,
            )
