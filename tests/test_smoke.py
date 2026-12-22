import json
import unittest
from pathlib import Path
from uuid import uuid4

from pydantic import ValidationError

import schemas
from viewer import build_mermaid, get_models


class NarrativeSchemaSmokeTests(unittest.TestCase):
    def test_entity_serialization(self):
        entity = schemas.EntityCreate(
            type=schemas.EntityType.CHARACTER,
            name="Ari",
            state={"location": "Harbor"},
        )
        self.assertEqual(entity.model_dump(mode="json")["type"], "character")
        self.assertEqual(entity.state["location"], "Harbor")

    def test_invalid_entity_type_rejected(self):
        with self.assertRaises(ValidationError):
            schemas.EntityCreate(type="invalid", name="Ari")

    def test_relationship_strength_bounds(self):
        with self.assertRaises(ValidationError):
            schemas.RelationshipCreate(
                source_id=uuid4(), target_id=uuid4(),
                type=schemas.RelationshipType.PARTICIPANT, strength=11,
            )

    def test_model_discovery_and_mermaid_output(self):
        models = get_models(schemas)
        self.assertIn("EntityCreate", models)
        self.assertNotIn("BaseModel", models)
        diagram = build_mermaid(models)
        self.assertTrue(diagram.startswith("classDiagram\n"))
        self.assertIn("class EntityCreate {", diagram)
        self.assertEqual(diagram, build_mermaid(models))

    def test_state_schema_document_has_required_fields(self):
        schema_path = Path(__file__).resolve().parents[1] / "docs/specs/state_schema.json"
        state_schema = json.loads(schema_path.read_text(encoding="utf-8"))
        self.assertIn("event_ledger", state_schema["required"])
        self.assertIn("memory_pack", state_schema["properties"])


if __name__ == "__main__":
    unittest.main()
