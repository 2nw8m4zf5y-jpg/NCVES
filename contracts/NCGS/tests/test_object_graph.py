from __future__ import annotations
import copy,json,sys,unittest
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(HERE/"validators"))
from object_graph_validator import validate_graph,validate_lineage

class ObjectGraphTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.registry=json.loads((ROOT/"contracts/NCGS/registry/NCGS_ID_Registry_Rev0.4.0.json").read_text(encoding="utf-8"))
  cls.lineage_schema=ROOT/"contracts/NCGS/schemas/object-lineage-event.schema.json"
  cls.positive=json.loads((HERE/"fixtures/records/record-schema-positive-fixtures.json").read_text(encoding="utf-8"))["object-lineage-event.schema.json"]
  cls.merge_positive=json.loads((HERE/"fixtures/records/valid-merge-lineage-event.json").read_text(encoding="utf-8"))
 def test_current_757_registry_has_one_root_and_resolved_acyclic_parent_graph(self):
  self.assertEqual(validate_graph(self.registry),[])
 def test_multiple_document_roots_are_rejected(self):
  x={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None},{"id":"NCGS-000002","kind":"DOCUMENT","parent_id":None}]}
  self.assertTrue(any(e["code"]=="ROOT_CARDINALITY_INVALID" for e in validate_graph(x)))
 def test_orphan_parent_is_rejected(self):
  x={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None},{"id":"NCGS-000002","kind":"PARAGRAPH","parent_id":"NCGS-999999"}]}
  self.assertTrue(any(e["code"]=="PARENT_UNRESOLVED" for e in validate_graph(x)))
 def test_parent_cycle_is_rejected(self):
  x={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None},{"id":"NCGS-000002","kind":"PARAGRAPH","parent_id":"NCGS-000003"},{"id":"NCGS-000003","kind":"PARAGRAPH","parent_id":"NCGS-000002"}]}
  self.assertTrue(any(e["code"]=="PARENT_CYCLE" for e in validate_graph(x)))
 def test_split_lineage_requires_children_to_point_to_preserved_parent(self):
  registry={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None},{"id":"NCGS-000002","kind":"PARAGRAPH","parent_id":"NCGS-000001"}]}
  self.assertEqual(validate_lineage([self.positive],registry,self.lineage_schema),[])
  wrong={"event_id":"LINEAGE-SYN-002","event_type":"SPLIT","reason":"negative fixture","recorded_at":"2026-12-27T00:00:00Z","source_object":{"object_id":"NCGS-000001"},"target_objects":[{"object_id":"NCGS-000002"}],"source_disposition":"RETIRED","preserve_original_id_as_parent":True}
  registry["entries"][1]["parent_id"]="NCGS-999999"
  self.assertTrue(any(e["code"]=="SPLIT_PARENT_LINK_MISMATCH" for e in validate_lineage([wrong],registry,self.lineage_schema)))

 def test_merge_lineage_preserves_each_predecessor_once(self):
  registry={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None},{"id":"NCGS-000002","kind":"PARAGRAPH","parent_id":"NCGS-000001"},{"id":"NCGS-000003","kind":"PARAGRAPH","parent_id":"NCGS-000001"},{"id":"NCGS-000004","kind":"PARAGRAPH","parent_id":"NCGS-000001"}]}
  self.assertEqual(validate_lineage([self.merge_positive],registry,self.lineage_schema),[])
 def test_merge_duplicate_predecessor_link_is_rejected(self):
  registry={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None},{"id":"NCGS-000002","kind":"PARAGRAPH","parent_id":"NCGS-000001"},{"id":"NCGS-000003","kind":"PARAGRAPH","parent_id":"NCGS-000001"},{"id":"NCGS-000004","kind":"PARAGRAPH","parent_id":"NCGS-000001"}]}
  event=copy.deepcopy(self.merge_positive)
  event["predecessor_links"]=[{"predecessor_id":"NCGS-000002","link_type":"LEGACY_ALIAS"},{"predecessor_id":"NCGS-000002","link_type":"SUPERSEDES"},{"predecessor_id":"NCGS-000003","link_type":"LEGACY_ALIAS"}]
  self.assertTrue(any(e["code"]=="MERGE_PREDECESSOR_LINK_DUPLICATE" for e in validate_lineage([event],registry,self.lineage_schema)))
 def test_merge_missing_predecessor_link_is_rejected(self):
  registry={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None},{"id":"NCGS-000002","kind":"PARAGRAPH","parent_id":"NCGS-000001"},{"id":"NCGS-000003","kind":"PARAGRAPH","parent_id":"NCGS-000001"},{"id":"NCGS-000004","kind":"PARAGRAPH","parent_id":"NCGS-000001"}]}
  event=copy.deepcopy(self.merge_positive)
  event["predecessor_links"]=[{"predecessor_id":"NCGS-000002","link_type":"LEGACY_ALIAS"},{"predecessor_id":"NCGS-000999","link_type":"SUPERSEDES"}]
  self.assertTrue(any(e["code"]=="MERGE_PREDECESSOR_LINK_COVERAGE" for e in validate_lineage([event],registry,self.lineage_schema)))
 def test_malformed_split_endpoint_returns_schema_error_without_exception(self):
  registry={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None},{"id":"NCGS-000002","kind":"PARAGRAPH","parent_id":"NCGS-000001"}]}
  event=copy.deepcopy(self.positive)
  event["source_object"]=None
  self.assertTrue(any(e["code"]=="LINEAGE_SCHEMA_ERROR" for e in validate_lineage([event],registry,self.lineage_schema)))
 def test_malformed_merge_predecessor_links_return_schema_error_without_exception(self):
  registry={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None},{"id":"NCGS-000002","kind":"PARAGRAPH","parent_id":"NCGS-000001"},{"id":"NCGS-000003","kind":"PARAGRAPH","parent_id":"NCGS-000001"},{"id":"NCGS-000004","kind":"PARAGRAPH","parent_id":"NCGS-000001"}]}
  event=copy.deepcopy(self.merge_positive)
  event["predecessor_links"]=None
  self.assertTrue(any(e["code"]=="LINEAGE_SCHEMA_ERROR" for e in validate_lineage([event],registry,self.lineage_schema)))
 def test_lineage_rejects_malformed_registry_without_exception(self):
  self.assertTrue(any(e["code"]=="REGISTRY_SHAPE_INVALID" for e in validate_lineage([self.positive],None,self.lineage_schema)))


 def test_document_root_must_explicitly_declare_null_parent(self):
  registry={"entries":[{"id":"NCGS-000001","kind":"DOCUMENT"}]}
  self.assertTrue(any(e["code"]=="PARENT_FIELD_MISSING" for e in validate_graph(registry)))

 def test_deep_parent_graph_is_checked_without_recursion_limit_failure(self):
  count=1505
  entries=[{"id":f"NCGS-{i:06d}","kind":"DOCUMENT" if i==1 else "PARAGRAPH","parent_id":None if i==1 else f"NCGS-{i-1:06d}"} for i in range(1,count+1)]
  self.assertEqual(validate_graph({"entries":entries}),[])
  cyclic=[{"id":"NCGS-000001","kind":"DOCUMENT","parent_id":None}]
  cyclic += [{"id":f"NCGS-{i:06d}","kind":"PARAGRAPH","parent_id":f"NCGS-{i+1:06d}"} for i in range(2,count)]
  cyclic += [{"id":f"NCGS-{count:06d}","kind":"PARAGRAPH","parent_id":"NCGS-000002"}]
  errors=validate_graph({"entries":cyclic})
  codes={error["code"] for error in errors}
  self.assertIn("PARENT_CYCLE",codes)
  self.assertIn("OBJECT_NOT_ROOT_REACHABLE",codes)

if __name__=="__main__": unittest.main()
