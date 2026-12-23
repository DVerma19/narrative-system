# Narrative System

A Python data-modeling prototype for representing the evolving state of a long-form narrative. The aim is to make characters, events, relationships, story commitments and memory explicit, so future narrative-generation tools can reason over structured context rather than relying solely on free-form text.

This repository contains the schema and architecture foundation, not a complete LLM application.

## What's implemented

- Typed Pydantic models for narrative entities, scenes, relationships, events, promises, arcs, memories, timelines, themes, projects and related request/response structures.
- A [JSON Schema](docs/specs/state_schema.json) specification for the story state document: character and location state, event ledger, open promises, memory pack and chapter history.
- A [DBML relational model](project.dbml) for the corresponding persistence design.
- A Python utility that inspects Pydantic models and generates a Mermaid class diagram.
- Five smoke tests for schema validation, model discovery and diagram generation, run automatically on pushes and pull requests via [GitHub Actions](https://github.com/DVerma19/narrative-system/actions).

## Design

```mermaid
flowchart LR
    A["Narrative state specification"] --> B["Pydantic schema models"]
    A --> C["Relational data model (DBML)"]
    B --> D["Schema inspection"]
    D --> E["Mermaid class diagram"]
```

The JSON Schema, Python models and DBML describe complementary design artifacts. They are evolving independently; a runtime database, synchronization layer and generation API have not yet been implemented in this repository.

## Getting started

Requires Python 3.10+ and Pydantic 2.

```bash
git clone https://github.com/DVerma19/narrative-system.git
cd narrative-system
python -m venv .venv
```

Activate the environment (Windows: `.venv\Scripts\activate`; macOS/Linux: `source .venv/bin/activate`).

```bash
python -m pip install -r requirements.txt
python viewer.py
python -m unittest discover -s tests -v
```

Running `viewer.py` regenerates [schemas_diagram.md](schemas_diagram.md), which can be viewed in GitHub as a Mermaid diagram. It does not require an API key or external AI service.

### Example: validate a narrative entity

```python
from schemas import EntityCreate, EntityType

character = EntityCreate(
    type=EntityType.CHARACTER,
    name="Ari",
    state={"location": "Harbor", "goal": "Find a missing map"},
)
print(character.model_dump(mode="json"))
```

## Source map

| File | Purpose |
| --- | --- |
| [schemas.py](schemas.py) | Typed request, update and response models |
| [viewer.py](viewer.py) | Schema discovery and Mermaid diagram generation |
| [schemas_diagram.md](schemas_diagram.md) | Generated class diagram |
| [project.dbml](project.dbml) | Proposed relational database model |
| [docs/specs/state_schema.json](docs/specs/state_schema.json) | Story-state JSON Schema |
| [tests/](tests/) | Schema and diagram smoke tests |

## Next milestones

- Reconcile the different schema representations and version the story-state contract.
- Implement persistence and a narrative-event API.
- Validate continuity, event dependencies and unresolved narrative promises.
- Connect generation models only after the state model and its invariants are dependable.

**Status:** early architecture and schema prototype.
