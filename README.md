# DraftSpan

**DraftSpan** is a lightweight Python library for managing and extracting
text spans from a larger document. It lets you define spans manually or
via regular expressions, merges overlapping ranges, and returns the
combined excerpt.

## Features
- Add spans by character indices  
- Find spans automatically using regular expressions  
- Merge overlapping or adjacent spans  
- Extract concatenated text in original or reversed order  
- Simple, zero‑dependency API  

## Installation
```bash
pip install draftspan
```
*(The package is currently a single‑file module, so you can also copy
`draftspan.py` directly into your project.)*

## Usage
```python
from draftspan import DraftSpan

text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
ds = DraftSpan(text)

# Add a manual span
ds.add_span(0, 11)          # "Lorem ipsum"

# Add all 5‑letter words as spans
ds.add_regex(r"\b\w{5}\b")

print(ds.extract())        # Concatenated result
```

## License
MIT License – feel free to use, modify, and distribute.