#!/usr/bin/env python3
"""Validate NCGS contract-index entries and unified typed-edge graph."""
from __future__ import annotations
import argparse
import hashlib,json,sys
from pathlib import Path
from typing import Any,Iterable
from jsonschema import Draft202012Validator
FAMILIES=["GOVERNANCE","PRODUCT","ROADMAP_STAGE","ARCHITECTURE","SUBSYSTEM","FUNCTION","GEOMETRY_NUMERICAL","INTERFACE_PROTOCOL","DATA_PERSISTENCE","SECURITY_PRIVACY_IP","VERIFICATION_QUALITY","PERFORMANCE_RELIABILITY","BUILD_RELEASE_DELIVERY"]
LEVELS=["L0","L1","L2","L3","L4","L5"]
def _schema_path(): return Path(__file__).resolve().parents[1]/"schemas"/"contract-index-entry.schema.json"
def _root_schema_path(): return Path(__file__).resolve().parents[1]/"schemas"/"contract-index.schema.json"
def _iter_entries(d):
 if isinstance(d,list): yield from d
 elif isinstance(d,dict) and isinstance(d.get("entries"),list): yield from d["entries"]
 elif isinstance(d,dict): yield d
 else: raise ValueError("input must be an object, an entries object, or an array of objects")

def _expected_inventory_path(): return Path(__file__).resolve().parents[1]/"index"/"contract-index-expected-inventory.rev040.engineering.json"
def _expected_inventory_schema_path(): return Path(__file__).resolve().parents[1]/"schemas"/"contract-index-expected-inventory.schema.json"
def validate_expected_inventory(document, expected_inventory, repository_root=None):
 errors=[]
 if not isinstance(expected_inventory,dict): return ["expected inventory must be an object"]
 if expected_inventory.get("source_decision_ref")!="ENG-NCGS-OD-005": errors.append("expected inventory must bind ENG-NCGS-OD-005")
 scope=expected_inventory.get("scope_status")
 if scope not in {"PARTIAL","COMPLETE"}: errors.append("expected inventory scope_status must be PARTIAL or COMPLETE")
 try: entries=list(_iter_entries(document))
 except Exception as exc: return errors+[f"index entries cannot be read: {exc}"]
 expected_items=expected_inventory.get("expected_contracts")
 if not isinstance(expected_items,list): return errors+["expected_contracts must be an array"]
 expected_by_id={}
 for item in expected_items:
  if not isinstance(item,dict): errors.append("expected_contracts contains a non-object");continue
  cid=item.get("contract_id")
  if not isinstance(cid,str) or not cid: errors.append("expected inventory item has an invalid contract_id");continue
  if cid in expected_by_id: errors.append(f"duplicate expected contract_id: {cid}")
  expected_by_id[cid]=item
 index_by_id={}
 for item in entries:
  if not isinstance(item,dict): continue
  cid=item.get("contract_id")
  if not isinstance(cid,str): continue
  if cid in index_by_id: errors.append(f"duplicate indexed contract_id: {cid}")
  index_by_id[cid]=item
 expected_ids=set(expected_by_id);actual_ids=set(index_by_id)
 missing=expected_ids-actual_ids;extra=actual_ids-expected_ids
 if missing: errors.append(f"index omits expected contract identities: {sorted(missing)}")
 if extra: errors.append(f"index contains identities outside the expected inventory: {sorted(extra)}")
 for cid in sorted(expected_ids&actual_ids):
  expected=expected_by_id[cid];actual=index_by_id[cid]
  for field in ("revision","lifecycle_state","primary_subject_family","applicable_subject_families","refinement_levels","cross_cutting"):
   if actual.get(field)!=expected.get(field): errors.append(f"{cid}: {field} differs from Owner-approved expected inventory")
  source=expected.get("canonical_source",{});actual_source=actual.get("canonical_source",{})
  if not isinstance(source,dict) or not isinstance(actual_source,dict):
   errors.append(f"{cid}: canonical_source must be an object");continue
  for field in ("repository","path"):
   if actual_source.get(field)!=source.get(field): errors.append(f"{cid}: canonical_source.{field} differs from expected inventory")
  blob=source.get("blob_sha")
  if not isinstance(blob,str) or actual_source.get("exact_revision_identity")!=f"git-blob:{blob}":
   errors.append(f"{cid}: canonical source exact_revision_identity differs from expected blob SHA")
 if repository_root is not None:
  root=Path(repository_root).resolve()
  decision=expected_inventory.get("source_decision_register")
  if not isinstance(decision,dict):
   errors.append("expected inventory source_decision_register must be an object")
  else:
   relative=decision.get("path")
   if not isinstance(relative,str) or not relative:
    errors.append("expected inventory source decision register path is invalid")
   else:
    target=(root/relative).resolve()
    try: target.relative_to(root)
    except ValueError: errors.append("source decision register path escapes repository root");target=None
    if target is not None:
     if not target.is_file(): errors.append("source decision register file is missing from repository checkout")
     else:
      data=target.read_bytes()
      actual_sha=hashlib.sha1(b"blob "+str(len(data)).encode("ascii")+b"\0"+data).hexdigest()
      if actual_sha!=decision.get("blob_sha"): errors.append("source decision register blob SHA differs from expected inventory")
  for cid,item in expected_by_id.items():
   source=item.get("canonical_source",{})
   relative=source.get("path") if isinstance(source,dict) else None
   if not isinstance(relative,str) or not relative:
    errors.append(f"{cid}: expected canonical source path is invalid")
    continue
   target=(root/relative).resolve()
   try: target.relative_to(root)
   except ValueError: errors.append(f"{cid}: canonical source path escapes repository root");continue
   if not target.is_file():
    errors.append(f"{cid}: canonical source file is missing from repository checkout")
    continue
   data=target.read_bytes()
   actual_sha=hashlib.sha1(b"blob "+str(len(data)).encode("ascii")+b"\0"+data).hexdigest()
   if actual_sha!=source.get("blob_sha"): errors.append(f"{cid}: canonical source file blob SHA differs from expected inventory")
 index_status=document.get("index_status") if isinstance(document,dict) else None
 if scope=="PARTIAL" and index_status=="COMPLETE":
  errors.append("index cannot be COMPLETE while expected inventory scope is PARTIAL")
 return errors

def _semantic_errors(e,i):
 out=[];p=f"entry[{i}]";f=e.get("applicable_subject_families");l=e.get("refinement_levels");primary=e.get("primary_subject_family")
 if isinstance(f,list):
  u=[x for x in f if x not in FAMILIES]
  if u: out.append(f"{p}: unknown applicable_subject_families values: {u}")
  elif f!=sorted(f,key=FAMILIES.index): out.append(f"{p}: applicable_subject_families is not in canonical order")
  if primary not in f: out.append(f"{p}: primary_subject_family is not a member of applicable_subject_families")
 if isinstance(l,list):
  u=[x for x in l if x not in LEVELS]
  if u: out.append(f"{p}: unknown refinement_levels values: {u}")
  elif l!=sorted(l,key=LEVELS.index): out.append(f"{p}: refinement_levels is not in canonical order")
 if isinstance(f,list) and isinstance(l,list) and e.get("cross_cutting") is not (len(f)>1 or len(l)>1): out.append(f"{p}: cross_cutting does not match applicability arrays")
 return out
def _edge_cycles(entries,relation_type=None,dependency_type=None):
 adj={};reverse={}
 for e in entries:
  for edge in e.get("edges",[]) if isinstance(e.get("edges",[]),list) else []:
   if not isinstance(edge,dict): continue
   if relation_type is not None and edge.get("relation_type")!=relation_type: continue
   if dependency_type is not None and edge.get("dependency_type")!=dependency_type: continue
   a=edge.get("source",{});b=edge.get("target",{})
   src=a.get("contract_id") if isinstance(a,dict) else None
   dst=b.get("contract_id") if isinstance(b,dict) else None
   if isinstance(src,str) and isinstance(dst,str):
    adj.setdefault(src,[]).append((dst,edge));adj.setdefault(dst,[])
    reverse.setdefault(src,[]);reverse.setdefault(dst,[]).append(src)
 for node in adj:
  adj[node].sort(key=lambda x:(x[0],x[1].get("relation_id","")))
  reverse.setdefault(node,[]).sort()
 targets={node:[dst for dst,_ in adj[node]] for node in adj}
 visited=set();finish=[]
 for root in sorted(adj):
  if root in visited: continue
  visited.add(root);stack=[(root,0)]
  while stack:
   node,index=stack[-1];neighbors=targets[node]
   if index<len(neighbors):
    target=neighbors[index];stack[-1]=(node,index+1)
    if target not in visited:
     visited.add(target);stack.append((target,0))
   else:
    finish.append(node);stack.pop()
 assigned=set();cycles=[]
 for root in reversed(finish):
  if root in assigned: continue
  assigned.add(root);stack=[root];component=[]
  while stack:
   node=stack.pop();component.append(node)
   for pred in reverse[node]:
    if pred not in assigned:
     assigned.add(pred);stack.append(pred)
  members=set(component)
  internal_edges=[edge for src in component for dst,edge in adj[src] if dst in members]
  self_loop=any(src==dst for src in component for dst,_ in adj[src])
  if len(component)==1 and not self_loop: continue
  color={};parent={};witness=None
  for start_node in sorted(component):
   if color.get(start_node): continue
   color[start_node]=1;stack=[(start_node,0)]
   while stack and witness is None:
    node,index=stack[-1];neighbors=[dst for dst in targets[node] if dst in members]
    if index>=len(neighbors):
     color[node]=2;stack.pop();continue
    target=neighbors[index];stack[-1]=(node,index+1)
    if color.get(target,0)==0:
     parent[target]=node;color[target]=1;stack.append((target,0))
    elif color[target]==1:
     witness=[node]
     while witness[-1]!=target: witness.append(parent[witness[-1]])
     witness.reverse();witness.append(target)
  if witness is None:
   ordered=sorted(component);witness=ordered+[ordered[0]]
  resolved=all(isinstance(x.get("cycle_resolution"),dict) and x["cycle_resolution"].get("strategy")=="STAGED_BOOTSTRAP" and isinstance(x["cycle_resolution"].get("rationale"),str) and bool(x["cycle_resolution"]["rationale"].strip()) for x in internal_edges)
  cycles.append({"path":witness,"resolved":resolved,"edges":internal_edges})
 return cycles
def _index_graph_errors(d):
 if isinstance(d,list): raw,status=d,None
 elif isinstance(d,dict) and isinstance(d.get("entries"),list): raw,status=d["entries"],d.get("index_status")
 elif isinstance(d,dict) and isinstance(d.get("contract_id"),str): raw,status=[d],None
 else: return []
 entries=[x for x in raw if isinstance(x,dict)];by={};errors=[]
 for e in entries:
  cid=e.get("contract_id")
  if isinstance(cid,str):
   if cid in by: errors.append(f"duplicate contract_id in index: {cid}")
   by[cid]=e
 for i,e in enumerate(entries):
  cid,rev=e.get("contract_id"),e.get("revision")
  for edge in e.get("edges",[]) if isinstance(e.get("edges",[]),list) else []:
   if not isinstance(edge,dict): continue
   src,tgt=edge.get("source",{}),edge.get("target",{})
   if isinstance(src,dict) and (src.get("contract_id")!=cid or src.get("revision")!=rev): errors.append(f"entry[{i}] edges: source reference must bind containing contract and revision")
   if isinstance(tgt,dict):
    tid=tgt.get("contract_id");te=by.get(tid)
    if te is None and status=="COMPLETE": errors.append(f"entry[{i}] edges: target {tid} absent from COMPLETE index")
    elif te is not None and te.get("revision")!=tgt.get("revision"): errors.append(f"entry[{i}] edges: target revision mismatch for {tid}")
    if edge.get("target_revision")!=tgt.get("revision"): errors.append(f"entry[{i}] edges: target_revision must equal target.revision")
  for coll in ("parent_contracts","child_contracts"):
   for ref in e.get(coll,[]):
    if isinstance(ref,dict):
     te=by.get(ref.get("contract_id"))
     if te is None and status=="COMPLETE": errors.append(f"entry[{i}] {coll}: {ref.get('contract_id')} absent from COMPLETE index")
     elif te is not None and te.get("revision")!=ref.get("revision"): errors.append(f"entry[{i}] {coll}: revision mismatch")
 for e in entries:
  cid=e.get("contract_id")
  for parent in e.get("parent_contracts",[]):
   if isinstance(parent,dict) and parent.get("contract_id") in by:
    pe=by[parent["contract_id"]]
    if not any(isinstance(c,dict) and c.get("contract_id")==cid for c in pe.get("child_contracts",[])): errors.append(f"parent/child reciprocity missing: {parent['contract_id']} -> {cid}")
  for child in e.get("child_contracts",[]):
   if isinstance(child,dict) and child.get("contract_id") in by:
    ce=by[child["contract_id"]]
    if not any(isinstance(p,dict) and p.get("contract_id")==cid for p in ce.get("parent_contracts",[])): errors.append(f"parent/child reciprocity missing: {cid} -> {child['contract_id']}")
 return errors
def graph_warnings(d):
 if isinstance(d,list): entries,status=d,None
 elif isinstance(d,dict) and isinstance(d.get("entries"),list): entries,status=d["entries"],d.get("index_status")
 else: return []
 if status!="PARTIAL": return []
 known={e.get("contract_id") for e in entries if isinstance(e,dict)};out=[]
 for i,e in enumerate(entries):
  if isinstance(e,dict):
   for edge in e.get("edges",[]) if isinstance(e.get("edges",[]),list) else []:
    if isinstance(edge,dict):
     t=edge.get("target",{});tid=t.get("contract_id") if isinstance(t,dict) else None
     if tid not in known: out.append(f"entry[{i}] edge {edge.get('relation_id')}: target {tid} unresolved in PARTIAL index")
  for collection in ("parent_contracts","child_contracts"):
   for ref in e.get(collection,[]):
    if isinstance(ref,dict) and ref.get("contract_id") not in known:
     out.append(f"entry[{i}] {collection}: target {ref.get('contract_id')} unresolved in PARTIAL index")
 return out
def validate_document(document,schema=None,root_schema=None):
 if schema is None: schema=json.loads(_schema_path().read_text(encoding="utf-8"))
 Draft202012Validator.check_schema(schema);v=Draft202012Validator(schema);errors=[]
 if isinstance(document,dict) and "index_id" in document:
  if root_schema is None: root_schema=json.loads(_root_schema_path().read_text(encoding="utf-8"))
  Draft202012Validator.check_schema(root_schema);errors.extend(f"index: {x.message}" for x in Draft202012Validator(root_schema).iter_errors(document))
 entries=list(_iter_entries(document))
 for i,e in enumerate(entries):
  if not isinstance(e,dict): errors.append(f"entry[{i}]: each entry must be an object");continue
  errors.extend(f"entry[{i}]: {x.message}" for x in v.iter_errors(e));errors.extend(_semantic_errors(e,i))
 ids=set()
 for i,e in enumerate(entries):
  if isinstance(e,dict):
   for edge in e.get("edges",[]) if isinstance(e.get("edges",[]),list) else []:
    if isinstance(edge,dict) and isinstance(edge.get("relation_id"),str):
     rid=edge["relation_id"]
     if rid in ids: errors.append(f"entry[{i}]: duplicate relation_id {rid}")
     ids.add(rid)
 errors.extend(_index_graph_errors(document));valid=[e for e in entries if isinstance(e,dict)]
 hard_cycles=_edge_cycles(valid,dependency_type="HARD_PREREQUISITE")
 cycle_edge_ids={edge.get("relation_id") for cycle in hard_cycles for edge in cycle.get("edges",[])}
 for entry in valid:
  for edge in entry.get("edges",[]) if isinstance(entry.get("edges",[]),list) else []:
   if isinstance(edge,dict) and edge.get("cycle_resolution") is not None:
    if edge.get("dependency_type")!="HARD_PREREQUISITE" or edge.get("relation_id") not in cycle_edge_ids:
     errors.append(f"cycle_resolution is only permitted on HARD_PREREQUISITE cycle edges: {edge.get('relation_id')}")
 for c in hard_cycles:
  if not c["resolved"]: errors.append("HARD_PREREQUISITE cycle requires STAGED_BOOTSTRAP on every cycle edge: "+" -> ".join(c["path"]))
 for c in _edge_cycles(valid,relation_type="SUPERSEDES"): errors.append("SUPERSEDES cycle is forbidden: "+" -> ".join(c["path"]))
 return errors
def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument("input",type=Path)
 parser.add_argument("--expected-inventory",type=Path,default=_expected_inventory_path())
 args=parser.parse_args()
 try:
  d=json.loads(args.input.read_text(encoding="utf-8"));s=json.loads(_schema_path().read_text(encoding="utf-8"));r=json.loads(_root_schema_path().read_text(encoding="utf-8"))
  expected_schema=json.loads(_expected_inventory_schema_path().read_text(encoding="utf-8"))
  expected=json.loads(args.expected_inventory.read_text(encoding="utf-8"))
  Draft202012Validator.check_schema(s);Draft202012Validator.check_schema(r);Draft202012Validator.check_schema(expected_schema)
  expected_schema_errors=list(Draft202012Validator(expected_schema).iter_errors(expected))
  entries=[e for e in _iter_entries(d) if isinstance(e,dict)]
  for w in graph_warnings(d): print(f"WARNING: {w}",file=sys.stderr)
  for c in _edge_cycles(entries,dependency_type="HARD_PREREQUISITE"): print(f"CYCLE_DETECTED[{'RESOLVED_STAGED_BOOTSTRAP' if c['resolved'] else 'UNRESOLVED'}]: {' -> '.join(c['path'])}")
  for c in _edge_cycles(entries,relation_type="SUPERSEDES"): print(f"CYCLE_DETECTED[FORBIDDEN_SUPERSEDES]: {' -> '.join(c['path'])}")
  errors=validate_document(d,s,r)
  errors.extend(f"expected inventory: {x.message}" for x in expected_schema_errors)
  if not expected_schema_errors: errors.extend(validate_expected_inventory(d,expected,Path.cwd()))
 except Exception as exc: print(f"VALIDATION_ERROR: {exc}",file=sys.stderr);return 2
 if errors:
  for e in errors: print(f"ERROR: {e}",file=sys.stderr)
  print(f"FAILED: {len(errors)} validation error(s)",file=sys.stderr);return 1
 print("PASS: Draft 2020-12 index and entry schemas; unified typed-edge graph invariants")
 print(f"PASS: expected inventory exact match ({len(expected['expected_contracts'])} identities); scope={expected['scope_status']}")
 return 0
if __name__=="__main__": raise SystemExit(main())
