"""Fail-closed parent graph and split/merge lineage validator for the NCGS ID registry."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from typing import Any
from jsonschema import Draft202012Validator

def validate_graph(registry: Any) -> list[dict[str,str]]:
    errors=[]
    if not isinstance(registry,dict) or not isinstance(registry.get("entries"),list):
        return [{"code":"REGISTRY_SHAPE_INVALID","path":"$","message":"registry object with entries array is required"}]
    entries=registry["entries"]
    by_id={}
    for i,e in enumerate(entries):
        if not isinstance(e,dict):
            errors.append({"code":"ENTRY_NOT_OBJECT","path":f"$.entries[{i}]","message":"entry must be object"}); continue
        oid=e.get("id")
        if not isinstance(oid,str) or not oid:
            errors.append({"code":"OBJECT_ID_INVALID","path":f"$.entries[{i}].id","message":"object id required"}); continue
        if oid in by_id:
            errors.append({"code":"DUPLICATE_OBJECT_ID","path":f"$.entries[{i}].id","message":f"duplicate object id {oid}"})
        else: by_id[oid]=e
    roots=[oid for oid,e in by_id.items() if e.get("parent_id") is None]
    if len(roots)!=1:
        errors.append({"code":"ROOT_CARDINALITY_INVALID","path":"$.entries","message":f"exactly one document root required; found {len(roots)}"})
    elif by_id[roots[0]].get("kind")!="DOCUMENT":
        errors.append({"code":"ROOT_KIND_INVALID","path":f"$.entries[{roots[0]}].kind","message":"only the document object may be root"})
    for oid,e in by_id.items():
        parent_present="parent_id" in e
        if not parent_present:
            errors.append({"code":"PARENT_FIELD_MISSING","path":f"$.entries[{oid}].parent_id","message":"parent_id must be explicitly present; the document root uses null"})
        parent=e.get("parent_id")
        if e.get("kind")=="DOCUMENT":
            if parent_present and parent is not None:
                errors.append({"code":"DOCUMENT_PARENT_NOT_NULL","path":f"$.entries[{oid}].parent_id","message":"document root parent_id must be null"})
        elif parent_present:
            if not isinstance(parent,str) or not parent:
                errors.append({"code":"NONROOT_PARENT_REQUIRED","path":f"$.entries[{oid}].parent_id","message":"non-root objects require exactly one parent"})
            elif parent==oid:
                errors.append({"code":"SELF_PARENT","path":f"$.entries[{oid}].parent_id","message":"object cannot parent itself"})
            elif parent not in by_id:
                errors.append({"code":"PARENT_UNRESOLVED","path":f"$.entries[{oid}].parent_id","message":f"parent {parent} is not registered"})
    # Parent pointers form a functional directed graph. Use iterative walks so valid
    # registries are not constrained by Python's recursion limit.
    state={}
    for start in by_id:
        if state.get(start)==2:
            continue
        trail=[]
        positions={}
        cursor=start
        while cursor in by_id and state.get(cursor,0)==0:
            state[cursor]=1
            positions[cursor]=len(trail)
            trail.append(cursor)
            parent=by_id[cursor].get("parent_id")
            if not isinstance(parent,str) or parent not in by_id:
                cursor=None
                break
            cursor=parent
        if isinstance(cursor,str) and cursor in positions:
            cycle=trail[positions[cursor]:]+[cursor]
            errors.append({"code":"PARENT_CYCLE","path":f"$.entries[{cursor}].parent_id","message":"parent cycle: "+" -> ".join(cycle)})
        for oid in trail:
            state[oid]=2
    if len(roots)==1:
        root=roots[0]
        reaches_root={root:True}
        for start in by_id:
            if start in reaches_root:
                continue
            trail=[]
            seen=set()
            cursor=start
            while cursor in by_id and cursor not in reaches_root and cursor not in seen:
                seen.add(cursor)
                trail.append(cursor)
                parent=by_id[cursor].get("parent_id")
                if not isinstance(parent,str):
                    cursor=None
                    break
                cursor=parent
            reachable=(cursor==root) or reaches_root.get(cursor,False)
            for oid in reversed(trail):
                reaches_root[oid]=reachable
            if not reachable:
                for oid in trail:
                    errors.append({"code":"OBJECT_NOT_ROOT_REACHABLE","path":f"$.entries[{oid}]","message":"object does not reach the unique document root"})
    declared=registry.get("entry_count")
    if declared is not None and declared!=len(entries):
        errors.append({"code":"ENTRY_COUNT_MISMATCH","path":"$.entry_count","message":f"declared {declared}, actual {len(entries)}"})
    return errors

def validate_lineage(events: Any, registry: Any, schema_path: Path) -> list[dict[str,str]]:
    errors=[]
    if not isinstance(registry,dict) or not isinstance(registry.get("entries"),list):
        return [{"code":"REGISTRY_SHAPE_INVALID","path":"$.registry","message":"registry object with entries array is required"}]
    by_id={}
    for i,entry in enumerate(registry["entries"]):
        if not isinstance(entry,dict):
            errors.append({"code":"REGISTRY_ENTRY_INVALID","path":f"$.registry.entries[{i}]","message":"registry entry must be an object"})
            continue
        oid=entry.get("id")
        if not isinstance(oid,str) or not oid:
            errors.append({"code":"REGISTRY_OBJECT_ID_INVALID","path":f"$.registry.entries[{i}].id","message":"registry object ID must be a non-empty string"})
            continue
        if oid in by_id:
            errors.append({"code":"REGISTRY_DUPLICATE_OBJECT_ID","path":f"$.registry.entries[{i}].id","message":f"duplicate registry object ID {oid}"})
        else:
            by_id[oid]=entry
    if errors:
        return errors
    if not isinstance(events,list):
        return [{"code":"LINEAGE_NOT_ARRAY","path":"$","message":"lineage events must be array"}]
    schema=json.loads(schema_path.read_bytes().decode("utf-8","strict"))
    Draft202012Validator.check_schema(schema)
    validator=Draft202012Validator(schema)
    for i,event in enumerate(events):
        path=f"$[{i}]"
        schema_errors=list(validator.iter_errors(event))
        if schema_errors:
            for err in schema_errors:
                errors.append({"code":"LINEAGE_SCHEMA_ERROR","path":path,"message":err.message})
            # Never run semantic extraction on an instance that failed its schema.
            continue
        if event["event_type"]=="SPLIT":
            source=event["source_object"]["object_id"]
            targets=[x["object_id"] for x in event["target_objects"]]
            if source not in by_id:
                errors.append({"code":"SPLIT_SOURCE_UNRESOLVED","path":path,"message":"split source is not registered"})
            for target in targets:
                if target not in by_id:
                    errors.append({"code":"SPLIT_TARGET_UNRESOLVED","path":path,"message":f"split target {target} is not registered"})
                elif by_id[target].get("parent_id")!=source:
                    errors.append({"code":"SPLIT_PARENT_LINK_MISMATCH","path":path,"message":f"split child {target} must retain source object as parent"})
        if event["event_type"]=="MERGE":
            sources=[x["object_id"] for x in event["source_objects"]]
            target=event["target_object"]["object_id"]
            link_ids=[x["predecessor_id"] for x in event["predecessor_links"]]
            if target not in by_id:
                errors.append({"code":"MERGE_TARGET_UNRESOLVED","path":path,"message":"merge target is not registered"})
            for source in sources:
                if source not in by_id:
                    errors.append({"code":"MERGE_SOURCE_UNRESOLVED","path":path,"message":f"merge predecessor {source} is not registered"})
            if len(link_ids)!=len(set(link_ids)):
                errors.append({"code":"MERGE_PREDECESSOR_LINK_DUPLICATE","path":path,"message":"each merge predecessor must have exactly one preservation link"})
            if set(sources)!=set(link_ids):
                errors.append({"code":"MERGE_PREDECESSOR_LINK_COVERAGE","path":path,"message":"every predecessor must be preserved by exactly a listed alias/supersession link"})
    return errors

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--registry",required=True,type=Path)
    parser.add_argument("--lineage",type=Path)
    parser.add_argument("--lineage-schema",type=Path)
    parser.add_argument("--report",type=Path)
    args=parser.parse_args()
    registry=json.loads(args.registry.read_bytes().decode("utf-8","strict"))
    errors=validate_graph(registry)
    if args.lineage:
        if not args.lineage_schema: parser.error("--lineage-schema is required with --lineage")
        events=json.loads(args.lineage.read_bytes().decode("utf-8","strict"))
        errors.extend(validate_lineage(events,registry,args.lineage_schema))
    report={"validator":"NCGS object graph and lineage validator v1","entry_count":len(registry.get("entries",[])) if isinstance(registry,dict) else None,"error_count":len(errors),"errors":errors,"valid":not errors}
    output=json.dumps(report,ensure_ascii=False,indent=2)+"\n"
    if args.report: args.report.write_text(output,encoding="utf-8",newline="\n")
    print(output,end="")
    return 0 if not errors else 1
if __name__=="__main__": raise SystemExit(main())
