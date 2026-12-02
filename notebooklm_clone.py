"""Study pack from your own sources."""
from __future__ import annotations
import re

def sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]

def words(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if len(word) > 2}

class Study:
    def __init__(self) -> None:
        self.sources: dict[str, str] = {}
    def add(self, name: str, text: str) -> None:
        title = name.strip()
        body = text.strip()
        if not title or len(sentences(body)) < 1:
            raise ValueError("source name and text required")
        if title in self.sources:
            raise ValueError("source already added")
        self.sources[title] = body
    def guide(self, question: str) -> dict:
        query = words(question)
        if not query or not self.sources:
            raise ValueError("question and sources required")
        summary = [sentences(text)[0] for text in self.sources.values()]
        questions = [f"What is the point of: {line}" for line in summary]
        best = None
        for name, text in self.sources.items():
            for line in sentences(text):
                score = len(query & words(line))
                if score and (best is None or score > best[0]):
                    best = (score, name, line)
        if best is None:
            raise LookupError("no source answers that")
        return {"summary": summary, "questions": questions, "answer": best[2], "source": best[1]}

def main() -> None:
    study = Study()
    study.add("bio", "Cells store DNA. DNA copies before division.")
    print(study.guide("Where is DNA stored?")["answer"])

if __name__ == "__main__":
    main()
