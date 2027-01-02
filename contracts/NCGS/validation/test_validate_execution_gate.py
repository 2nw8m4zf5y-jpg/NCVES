import json
import tempfile
import unittest
from pathlib import Path
from validate_execution_gate import validate_record

SCHEMA = {
    "$schema":"https://json-schema.org/draft/2020-12/schema",
    "type":"object",
    "required":["startup_checks","gate_status","queue","selection","execution","sync"],
    "properties":{
        "startup_checks":{"type":"array","items":{"type":"object","required":["id","status"]}},
        "gate_status":{"type":"string"},
        "queue":{"type":"array","items":{"type":"object","required":["item_id","order","actionable"]}},
        "selection":{"type":"object","required":["item_id"]},
        "execution":{"type":"object","required":["continuous_until_queue_exhausted"]},
        "sync":{"type":"object","required":["status","verified_pairs"]}
    }
}

def sample():
    return {
        "startup_checks":[{"id":x,"status":"PASS"} for x in (
            "G0-EAX-RECOVERY","G1-AUTHORITY","G1-ROLE-REPORTS-AND-OWNER-DECISIONS",
            "G2-LIVE-BASELINES","G2-REGISTERS-CHECKPOINT","G2-AUDIT-INTAKE",
            "G2-CANONICAL-CANDIDATE-SEPARATION","G3-RESUME-AND-QUEUE")],
        "gate_status":"READY",
        "queue":[{"item_id":"ENG-NCGS-WP-006","order":6,"actionable":True},
                 {"item_id":"ENG-NCGS-WP-007","order":7,"actionable":True}],
        "selection":{"item_id":"ENG-NCGS-WP-006"},
        "execution":{"continuous_until_queue_exhausted":True},
        "sync":{"status":"PARTIAL","verified_pairs":[]}
    }

class ExecutionGateTests(unittest.TestCase):
    def validate(self, record):
        with tempfile.TemporaryDirectory() as tmp:
            schema_path=Path(tmp)/"schema.json"
            record_path=Path(tmp)/"record.json"
            schema_path.write_text(json.dumps(SCHEMA),encoding="utf-8")
            record_path.write_text(json.dumps(record),encoding="utf-8")
            return validate_record(schema_path,record_path)

    def test_accepts_first_actionable_item(self):
        self.assertEqual(self.validate(sample()),[])

    def test_rejects_skipping_first_actionable_item(self):
        record=sample()
        record["selection"]["item_id"]="ENG-NCGS-WP-007"
        self.assertTrue(any("skipped first actionable" in e for e in self.validate(record)))

    def test_rejects_missing_startup_gate(self):
        record=sample()
        record["startup_checks"]=[x for x in record["startup_checks"] if x["id"]!="G0-EAX-RECOVERY"]
        self.assertTrue(any("missing mandatory startup checks" in e for e in self.validate(record)))

    def test_rejects_non_pass_startup_gate(self):
        record=sample()
        record["startup_checks"][0]["status"]="BLOCKED"
        self.assertTrue(any("not PASS" in e for e in self.validate(record)))

    def test_rejects_non_continuous_execution(self):
        record=sample()
        record["execution"]["continuous_until_queue_exhausted"]=False
        self.assertTrue(any("continuous execution" in e for e in self.validate(record)))

if __name__=="__main__":
    unittest.main()
