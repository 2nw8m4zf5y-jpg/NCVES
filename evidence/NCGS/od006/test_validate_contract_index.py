import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from validate_contract_index import graph_warnings, validate_document, validate_expected_inventory
BASE={"contract_id":"NAGAPLAS-CGF-001","title":"NCGS","revision":"0.4.0","primary_subject_family":"GOVERNANCE","applicable_subject_families":["GOVERNANCE","SECURITY_PRIVACY_IP"],"refinement_levels":["L0","L1"],"cross_cutting":True,"lifecycle_state":"DRAFT","owner":"Owner","approver":"Owner","canonical_source":{"repository":"2nw8m4zf5y-jpg/Documents","path":"contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md","exact_revision_identity":"git-blob:0123456789012345678901234567890123456789"},"parent_contracts":[],"child_contracts":[],"implementation_authorization_status":"NOT_AUTHORIZED","verification_status":"NOT_EXECUTED","integration_status":"NOT_ASSESSED","delivery_status":"NOT_DELIVERED","acceptance_status":"PENDING","open_conflicts":[],"deviations":[],"unresolved_blockers":[],"edges":[]}
def edge(source,target,suffix,relation="INFORMS",dependency="OPTIONAL_RELATIONSHIP",control=None,resolution=None):
 x={"relation_id":f"REL-{suffix}","source":{"contract_id":source,"revision":"1.0.0","requirement_id":"REQ-1"},"target":{"contract_id":target,"revision":"1.0.0","requirement_id":"REQ-2"},"target_revision":"1.0.0","relation_type":relation,"dependency_type":dependency,"owner":"Test Owner","version":"1.0.0","rationale":"Fixture rationale.","exit_condition":"Target requirement verified.","control":control or {"non_normative_source":"fixture"}}
 if resolution is not None:x["cycle_resolution"]=resolution
 return x
class ContractIndexValidationTests(unittest.TestCase):
 def test_valid_complete_entry(self): self.assertEqual(validate_document(BASE),[])
 def test_required_contract_index_fields_are_enforced(self):
  x=dict(BASE);del x["canonical_source"];self.assertTrue(any("canonical_source" in e for e in validate_document(x)))
 def test_unknown_contract_index_property_is_rejected(self): self.assertTrue(any("Additional properties" in e for e in validate_document({**BASE,"unmodeled_property":"fail"})))
 def test_partial_engineering_index_instance_validates(self):
  p=Path(__file__).resolve().parents[1]/"index"/"contract-index.rev040.engineering.json";x=json.loads(p.read_text(encoding="utf-8"))
  self.assertEqual(x["index_status"],"PARTIAL");self.assertEqual(x["authority"],"ENGINEERING_DRAFT");self.assertEqual(validate_document(x),[])
 def test_primary_family_must_be_applicable(self): self.assertTrue(any("primary_subject_family" in e for e in validate_document({**BASE,"primary_subject_family":"PRODUCT"})))
 def test_family_array_must_be_canonically_ordered(self): self.assertTrue(any("canonical order" in e for e in validate_document({**BASE,"applicable_subject_families":["SECURITY_PRIVACY_IP","GOVERNANCE"]})))
 def test_refinement_array_must_be_canonically_ordered(self): self.assertTrue(any("canonical order" in e for e in validate_document({**BASE,"refinement_levels":["L2","L1"]})))
 def test_cross_cutting_is_derived_from_both_arrays(self):
  x={**BASE,"applicable_subject_families":["GOVERNANCE"],"refinement_levels":["L0"],"cross_cutting":True};self.assertTrue(any("cross_cutting" in e for e in validate_document(x)))
 def test_verifies_relation_requires_oracle_and_evidence_controls(self):
  x=edge("NAGAPLAS-CGF-001","NAGAPLAS-TEST-001","V","VERIFIES",control={"test_id":"T-001","inputs":"fixture"});self.assertTrue(any("oracle" in e or "evidence" in e for e in validate_document({**BASE,"edges":[x]})))
 def test_edge_requires_source_and_target_requirement_ids(self):
  x=edge("NAGAPLAS-CGF-001","NAGAPLAS-TEST-001","R");del x["target"]["requirement_id"];self.assertTrue(any("requirement_id" in e for e in validate_document({**BASE,"edges":[x]})))
 def test_target_revision_must_equal_target_reference_revision(self):
  x=edge("NAGAPLAS-CGF-001","NAGAPLAS-TEST-001","TR");x["target_revision"]="9.9.9";self.assertTrue(any("target_revision" in e for e in validate_document({**BASE,"edges":[x]})))
 def test_hard_prerequisite_cycle_requires_resolution(self):
  a={**BASE,"contract_id":"A","revision":"1.0.0","edges":[edge("A","B","1",dependency="HARD_PREREQUISITE")]};b={**BASE,"contract_id":"B","revision":"1.0.0","edges":[edge("B","A","2",dependency="HARD_PREREQUISITE")]}
  self.assertTrue(any("HARD_PREREQUISITE cycle" in e for e in validate_document([a,b])))
 def test_staged_bootstrap_cycle_is_explicitly_permitted(self):
  r={"strategy":"STAGED_BOOTSTRAP","rationale":"Temporary bootstrap breaks ordering cycle."};a={**BASE,"contract_id":"A","revision":"1.0.0","edges":[edge("A","B","1",dependency="HARD_PREREQUISITE",resolution=r)]};b={**BASE,"contract_id":"B","revision":"1.0.0","edges":[edge("B","A","2",dependency="HARD_PREREQUISITE",resolution=r)]}
  self.assertEqual(validate_document([a,b]),[])
 def test_duplicate_contract_ids_are_rejected_for_array_input(self): self.assertTrue(any("duplicate contract_id" in e for e in validate_document([{**BASE,"contract_id":"DUP"},{**BASE,"contract_id":"DUP"}])))
 def test_duplicate_relation_ids_are_rejected_across_all_edges(self):
  a={**BASE,"contract_id":"A","edges":[edge("A","B","DUP")]};b={**BASE,"contract_id":"B","edges":[edge("B","C","DUP")]};self.assertTrue(any("duplicate relation_id" in e for e in validate_document([a,b])))
 def test_supersedes_cycles_are_rejected(self):
  a={**BASE,"contract_id":"A","revision":"1.0.0","edges":[edge("A","B","S1","SUPERSEDES")]};b={**BASE,"contract_id":"B","revision":"1.0.0","edges":[edge("B","A","S2","SUPERSEDES")]};self.assertTrue(any("SUPERSEDES cycle" in e for e in validate_document([a,b])))
 def test_parent_child_reciprocity_is_enforced(self):
  a={**BASE,"contract_id":"P","revision":"1.0.0","child_contracts":[{"contract_id":"C","revision":"1.0.0"}]};b={**BASE,"contract_id":"C","revision":"1.0.0"};self.assertTrue(any("parent/child reciprocity" in e for e in validate_document([a,b])))
 def test_cycle_resolution_is_rejected_outside_hard_prerequisite_cycle(self):
  r={"strategy":"STAGED_BOOTSTRAP","rationale":"Not applicable here."};x=edge("A","B","NO-CYCLE",resolution=r)
  self.assertTrue(any("cycle_resolution is only permitted" in e for e in validate_document({**BASE,"edges":[x]})))
 def test_partial_index_emits_unresolved_target_warning(self):
  x=edge("NAGAPLAS-CGF-001","NAGAPLAS-MISSING-001","WARN")
  d={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_revision":"test","index_status":"PARTIAL","authority":"ENGINEERING_DRAFT","scope_notice":"partial fixture","entries":[{**BASE,"edges":[x]}]}
  self.assertTrue(any("unresolved in PARTIAL index" in w for w in graph_warnings(d)))
 def test_deprecated_lifecycle_projection_is_supported(self):
  self.assertEqual(validate_document({**BASE,"lifecycle_state":"DEPRECATED"}),[])
 def test_partial_index_emits_unresolved_parent_warning(self):
  d={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_revision":"test","index_status":"PARTIAL","authority":"ENGINEERING_DRAFT","scope_notice":"partial fixture","entries":[{**BASE,"parent_contracts":[{"contract_id":"NAGAPLAS-MISSING-PARENT","revision":"1.0.0"}]}]}
  self.assertTrue(any("parent_contracts" in w and "unresolved in PARTIAL index" in w for w in graph_warnings(d)))
 def test_partial_index_emits_unresolved_child_warning(self):
  d={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_revision":"test","index_status":"PARTIAL","authority":"ENGINEERING_DRAFT","scope_notice":"partial fixture","entries":[{**BASE,"child_contracts":[{"contract_id":"NAGAPLAS-MISSING-CHILD","revision":"1.0.0"}]}]}
  self.assertTrue(any("child_contracts" in w and "unresolved in PARTIAL index" in w for w in graph_warnings(d)))
 def test_long_hard_prerequisite_chain_avoids_recursion_limit(self):
  entries=[]
  for i in range(1200):
   cid=f"CHAIN-{i:04d}";edges=[]
   if i<1199: edges=[edge(cid,f"CHAIN-{i+1:04d}",f"LONG-{i:04d}",dependency="HARD_PREREQUISITE")]
   entries.append({**BASE,"contract_id":cid,"revision":"1.0.0","edges":edges})
  self.assertEqual(validate_document(entries),[])
 def test_cycle_resolution_is_rejected_on_acyclic_hard_edge(self):
  r={"strategy":"STAGED_BOOTSTRAP","rationale":"No cycle exists."};x=edge("A","B","ACYCLIC",dependency="HARD_PREREQUISITE",resolution=r)
  self.assertTrue(any("cycle_resolution is only permitted" in e for e in validate_document({**BASE,"edges":[x]})))
 def test_every_hard_cycle_edge_requires_resolution(self):
  r={"strategy":"STAGED_BOOTSTRAP","rationale":"Temporary bootstrap breaks ordering cycle."}
  a={**BASE,"contract_id":"A","revision":"1.0.0","edges":[edge("A","B","RESOLVED",dependency="HARD_PREREQUISITE",resolution=r)]}
  b={**BASE,"contract_id":"B","revision":"1.0.0","edges":[edge("B","A","UNRESOLVED",dependency="HARD_PREREQUISITE")]}
  self.assertTrue(any("HARD_PREREQUISITE cycle requires STAGED_BOOTSTRAP" in e for e in validate_document([a,b])))

 def _expected_item(self, entry):
  source=entry["canonical_source"]
  return {"contract_id":entry["contract_id"],"revision":entry["revision"],"lifecycle_state":entry["lifecycle_state"],"primary_subject_family":entry["primary_subject_family"],"applicable_subject_families":entry["applicable_subject_families"],"refinement_levels":entry["refinement_levels"],"cross_cutting":entry["cross_cutting"],"canonical_source":{"repository":source["repository"],"path":source["path"],"blob_sha":source["exact_revision_identity"].removeprefix("git-blob:")}}
 def _expected(self, entries):
  return {"inventory_id":"NAGAPLAS-CONTRACT-INVENTORY-OD005-001","inventory_revision":"1.0.0-engineering-draft","source_decision_ref":"ENG-NCGS-OD-005","scope_status":"PARTIAL","scope_notice":"Five Owner-approved identities only; full authorized repository scope remains incomplete.","expected_contracts":[self._expected_item(entry) for entry in entries]}
 def test_expected_inventory_exact_identity_set_passes(self):
  index={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_status":"PARTIAL","entries":[BASE]}
  self.assertEqual(validate_expected_inventory(index,self._expected([BASE])),[])
 def test_expected_inventory_rejects_missing_identity(self):
  index={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_status":"PARTIAL","entries":[]}
  self.assertTrue(any("omits expected contract identities" in e for e in validate_expected_inventory(index,self._expected([BASE]))))
 def test_expected_inventory_rejects_extra_identity(self):
  extra={**BASE,"contract_id":"NAGAPLAS-EXTRA-001"}
  index={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_status":"PARTIAL","entries":[BASE,extra]}
  self.assertTrue(any("outside the expected inventory" in e for e in validate_expected_inventory(index,self._expected([BASE]))))
 def test_expected_inventory_rejects_source_blob_mismatch(self):
  expected=self._expected([BASE]);expected["expected_contracts"][0]["canonical_source"]["blob_sha"]="f"*40
  index={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_status":"PARTIAL","entries":[BASE]}
  self.assertTrue(any("exact_revision_identity differs" in e for e in validate_expected_inventory(index,expected)))
 def test_partial_expected_inventory_cannot_mark_index_complete(self):
  index={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_status":"COMPLETE","entries":[BASE]}
  self.assertTrue(any("cannot be COMPLETE" in e for e in validate_expected_inventory(index,self._expected([BASE]))))


 def _test_git_blob_sha(self, data):
  return hashlib.sha1(b"blob "+str(len(data)).encode("ascii")+b"\0"+data).hexdigest()
 def test_expected_inventory_verifies_repository_source_blobs(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);owner_path=root/"owner.md";source_path=root/"contract.md"
   owner_data=b"approved owner decision";source_data=b"canonical contract source"
   owner_path.write_bytes(owner_data);source_path.write_bytes(source_data)
   source_sha=self._test_git_blob_sha(source_data);owner_sha=self._test_git_blob_sha(owner_data)
   entry={**BASE,"canonical_source":{"repository":"2nw8m4zf5y-jpg/Documents","path":"contract.md","exact_revision_identity":f"git-blob:{source_sha}"}}
   expected=self._expected([entry]);expected["source_decision_register"]={"repository":"2nw8m4zf5y-jpg/Documents","branch":"test","path":"owner.md","blob_sha":owner_sha}
   expected["expected_contracts"][0]["canonical_source"]["path"]="contract.md"
   expected["expected_contracts"][0]["canonical_source"]["blob_sha"]=source_sha
   index={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_status":"PARTIAL","entries":[entry]}
   self.assertEqual(validate_expected_inventory(index,expected,root),[])
 def test_expected_inventory_rejects_canonical_file_blob_mismatch(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/"owner.md").write_bytes(b"approved owner decision");(root/"contract.md").write_bytes(b"actual contract")
   owner_sha=self._test_git_blob_sha(b"approved owner decision");wrong_sha="f"*40
   entry={**BASE,"canonical_source":{"repository":"2nw8m4zf5y-jpg/Documents","path":"contract.md","exact_revision_identity":f"git-blob:{wrong_sha}"}}
   expected=self._expected([entry]);expected["source_decision_register"]={"repository":"2nw8m4zf5y-jpg/Documents","branch":"test","path":"owner.md","blob_sha":owner_sha}
   expected["expected_contracts"][0]["canonical_source"]["path"]="contract.md";expected["expected_contracts"][0]["canonical_source"]["blob_sha"]=wrong_sha
   index={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_status":"PARTIAL","entries":[entry]}
   self.assertTrue(any("canonical source file blob SHA differs" in e for e in validate_expected_inventory(index,expected,root)))
 def test_expected_inventory_rejects_owner_decision_blob_mismatch(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/"owner.md").write_bytes(b"actual owner decision");(root/"contract.md").write_bytes(b"canonical contract source")
   source_sha=self._test_git_blob_sha(b"canonical contract source")
   entry={**BASE,"canonical_source":{"repository":"2nw8m4zf5y-jpg/Documents","path":"contract.md","exact_revision_identity":f"git-blob:{source_sha}"}}
   expected=self._expected([entry]);expected["source_decision_register"]={"repository":"2nw8m4zf5y-jpg/Documents","branch":"test","path":"owner.md","blob_sha":"f"*40}
   expected["expected_contracts"][0]["canonical_source"]["path"]="contract.md";expected["expected_contracts"][0]["canonical_source"]["blob_sha"]=source_sha
   index={"index_id":"NAGAPLAS-CONTRACT-INDEX-001","index_status":"PARTIAL","entries":[entry]}
   self.assertTrue(any("source decision register blob SHA differs" in e for e in validate_expected_inventory(index,expected,root)))

if __name__=="__main__": unittest.main()
