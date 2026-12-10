# AeroIntent Intent Semantic Library

Bilingual, machine-readable semantic definitions for the five UAV mission intent labels used by AeroIntent: `transit`, `reconnaissance`, `probe`, `strike`, and `escape`.

## Contents

- `intent_taxonomy.json` provides English and Simplified Chinese names and definitions, representative behavior descriptions, evidence cues, neighboring-class distinctions, and uncertainty caveats.
- `intent_taxonomy.schema.json` validates the top-level library and the five canonical label IDs.
- `README.md` describes intended use, annotation boundaries, and versioning.

The library is a community draft derived from the AeroIntent benchmark descriptions and behavior feature documentation. It does not contain benchmark data, model weights, or a separately validated ontology. Use the dataset-provided labels as ground truth. Treat evidence cues as explanatory aids and retain uncertainty when observations are insufficient.

## Quick start

```python
import json
from pathlib import Path

library = json.loads(Path("intent_taxonomy.json").read_text(encoding="utf-8"))
for intent in library["intents"]:
    print(intent["id"], intent["name"]["zh-CN"])
```

Follow AeroIntent's review notice, citation guidance, and data terms when using or redistributing benchmark materials. This repository contains no benchmark data.
