# NotebookLM Clone

Turn your own sources into a study pack: a short summary, questions, and an answer that names the source.

People look this up as `notebooklm open source github` when they want source code they can run, read, and change.

## Features

- Add named sources.
- Summary keeps the first sentence of each source.
- Questions are built from those sentences.
- Answers cite the source name.

## Quick start

```bash
python notebooklm_clone.py
python test_notebooklm_clone.py
```

## Example

```python
from notebooklm_clone import Study
s = Study()
s.add('bio', 'Cells store DNA. DNA copies before division.')
print(s.guide('What stores DNA?')['source'])
```

## How it fits together

Study.add() stores a source. guide() returns summary lines, questions, and the best cited answer for a query.

## Limits

The summary is extractive. It uses the sentences you stored and does not call a hosted model.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
