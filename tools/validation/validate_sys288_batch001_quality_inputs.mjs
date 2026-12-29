import fs from "node:fs";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";

const ROOT = process.cwd();
const CONTRACT_PATHS = [
  ["specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.1.0.md", "120407d9cd749348f0de242bd045beba831f4d7b"],
  ["specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.2.0.md", "8ad3d83dea15ead366177ce516c861ca3ce90764"],
  ["specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md", "e6a0bf2f11ac32467db93595202566b9e96cc575"]
];
const INPUTS = [
  ["specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv", "48ba9c818ce27ba001fef303e790782f726b39fe"],
  ["specifications/requirements/NCVES_REQUIREMENT_ORIGIN_AND_SYS288_COMPLETION_WORKSHEET_Rev0.1.0_DRAFT.csv", "f65bf6a862276eeeee594095f145db82c3320009"],
  ["specifications/traceability/NCVES_UNIVERSAL_SYSTEM_CONTRACT_TRACEABILITY_Rev0.3.0.csv", "05ba18d3297d5ca7704c451868cb8a361de22b81"],
  ["research/PH00/NCVES_PH00_SYS288_BATCH001_TWO_LEVEL_PROVENANCE_QUALITY_MATRIX_Rev0.1.0_DRAFT.csv", "7e98628d661dd5e8f6e1834b13dce7b12f583472"],
  ["research/PH00/NCVES_PH00_ORIGIN_SYS288_PH00_MATRIX_Rev0.1.0_DRAFT.csv", "f4009f37203241d41e892347ca88093f76d06453"]
];

function read(path) {
  return fs.readFileSync(ROOT + "/" + path, "utf8").replace(/^\uFEFF/, "");
}

function verifyBlob(path, expected) {
  const actual = execFileSync("git", ["hash-object", path], { encoding: "utf8" }).trim();
  assert.equal(actual, expected, path + ": Git blob pin mismatch");
}

function parseCsv(source, label) {
  const rows = [];
  let row = [], field = "", quoted = false;
  for (let i = 0; i < source.length; i++) {
    const ch = source[i];
    if (quoted) {
      if (ch === '"' && source[i + 1] === '"') { field += '"'; i++; }
      else if (ch === '"') quoted = false;
      else field += ch;
    } else if (ch === '"') {
      assert.equal(field, "", label + ": quote inside unquoted field at offset " + i);
      quoted = true;
    } else if (ch === ",") {
      row.push(field); field = "";
    } else if (ch === "\n") {
      row.push(field); rows.push(row); row = []; field = "";
    } else if (ch !== "\r") field += ch;
  }
  assert.equal(quoted, false, label + ": unterminated quoted field");
  if (field.length || row.length) { row.push(field); rows.push(row); }
  while (rows.length && rows[rows.length - 1].every(value => value === "")) rows.pop();
  assert.ok(rows.length >= 2, label + ": header/data rows missing");
  const header = rows.shift();
  assert.equal(new Set(header).size, header.length, label + ": duplicate header");
  return rows.map((values, index) => {
    assert.equal(values.length, header.length, label + ": row " + (index + 2) + " field-count mismatch");
    return Object.fromEntries(header.map((key, i) => [key, values[i]]));
  });
}

function uniqueIndex(rows, label) {
  const map = new Map();
  for (const row of rows) {
    assert.ok(row.requirement_id, label + ": missing requirement_id");
    assert.ok(!map.has(row.requirement_id), label + ": duplicate " + row.requirement_id);
    map.set(row.requirement_id, row);
  }
  return map;
}

for (const [path, blob] of CONTRACT_PATHS) verifyBlob(path, blob);
for (const [path, blob] of INPUTS) verifyBlob(path, blob);

const contracts = CONTRACT_PATHS.map(([path, blob]) => ({ path, blob, text: read(path) }));
const register = parseCsv(read(INPUTS[0][0]), "requirements register");
const worksheet = parseCsv(read(INPUTS[1][0]), "origin/SYS-288 worksheet");
const traceability = parseCsv(read(INPUTS[2][0]), "contract traceability");
const quality = parseCsv(read(INPUTS[3][0]), "Batch001 quality matrix");
const ph00Origin = parseCsv(read(INPUTS[4][0]), "PH00 origin matrix");

assert.equal(register.length, 310, "register denominator must be 310");
assert.equal(worksheet.length, 310, "worksheet denominator must be 310");
assert.equal(traceability.length, 310, "traceability denominator must be 310");
assert.equal(quality.length, 25, "Batch001 quality group must contain 25 rows");
assert.equal(ph00Origin.length, 38, "PH00 phase-mapped origin matrix must contain 38 rows");

const reg = uniqueIndex(register, "register");
const work = uniqueIndex(worksheet, "worksheet");
const trace = uniqueIndex(traceability, "traceability");
const qual = uniqueIndex(quality, "Batch001 quality matrix");
const origin = uniqueIndex(ph00Origin, "PH00 origin matrix");

for (const [label, index, expected] of [
  ["register", reg, 310], ["worksheet", work, 310], ["traceability", trace, 310],
  ["Batch001 quality matrix", qual, 25], ["PH00 origin matrix", origin, 38]
]) assert.equal(index.size, expected, label + ": unique row count mismatch");

const expectedIds = Array.from({ length: 25 }, (_, i) => "NCVES-SYS-" + String(i + 1).padStart(3, "0"));
assert.deepEqual(quality.map(row => row.requirement_id), expectedIds, "Batch001 must be the ordered SYS-001…SYS-025 group");

for (const id of expectedIds) {
  const r = reg.get(id), w = work.get(id), t = trace.get(id), q = qual.get(id), p = origin.get(id);
  assert.ok(r && w && t && q && p, id + ": missing from one or more required sources");
  for (const [label, candidate] of [["worksheet", w], ["traceability", t], ["quality matrix", q], ["PH00 origin matrix", p]]) {
    assert.equal(candidate.exact_requirement_declaration, r.exact_requirement_declaration, id + ": declaration mismatch in " + label);
  }
  for (const contract of contracts) {
    assert.ok(contract.text.includes(r.exact_requirement_declaration), id + ": exact declaration absent from " + contract.path);
  }
  assert.equal(r.contract_revision, "0.3.0", id + ": unexpected register contract revision");
  assert.equal(q.contract_revision, "0.3.0", id + ": unexpected quality-matrix contract revision");
  assert.equal(q.immediate_source_blob_sha, "e6a0bf2f11ac32467db93595202566b9e96cc575", id + ": immediate-source blob pin mismatch");
  assert.equal(q.immediate_source_status, "VERIFIED_AS_IMMEDIATE_DECLARATION_SOURCE", id + ": immediate-source status changed");
  assert.equal(q.root_origin_status, "UNKNOWN_NOT_ESTABLISHED", id + ": root-origin uncertainty was not preserved");
  assert.equal(q.root_origin_locator, "NOT_RECORDED", id + ": unverified root-origin locator was introduced");
  assert.equal(q.owner_controlled_attributes_status, "PENDING_OWNER_ASSIGNMENT_OR_APPROVAL", id + ": Owner-controlled fields were promoted");
  assert.equal(q.independent_review_status, "NOT_STARTED_FOR_THIS_310_ROW_QUALITY_REVIEW", id + ": independent review status was promoted");
  assert.equal(q.sys288_batch_status, "PARTIAL_ENGINEERING_REVIEW_ROOT_ORIGIN_OPEN", id + ": Batch001 status was falsely closed");
  assert.ok(q.preliminary_engineering_quality_verdict, id + ": missing preliminary quality assessment");
}

const linkCounts = Object.fromEntries([...new Set(quality.map(x => x.stakeholder_link_status))]
  .sort().map(status => [status, quality.filter(x => x.stakeholder_link_status === status).length]));
assert.deepEqual(linkCounts, {
  AUDITOR_ACCEPTED_AS_PROPOSAL_NOT_PROMOTED: 1,
  NO_DIRECT_STAKEHOLDER_NEED_IDENTIFIED: 3,
  REGISTER_CANDIDATE_ONLY: 21
}, "stakeholder-link disposition counts changed");

console.log(JSON.stringify({
  result: "SYS288_B001_INPUT_INTEGRITY_PASS",
  scope: "SYS-001…SYS-025",
  denominator: { register: register.length, worksheet: worksheet.length, traceability: traceability.length, batch001: quality.length, ph00OriginMatrix: ph00Origin.length },
  exactDeclarationParity: "25/25 across register, worksheet, traceability, Batch001 matrix, PH00 origin matrix and preserved Contract Rev0.1.0/0.2.0/0.3.0",
  earliestPreservedContractOccurrence: "Rev0.1.0; repository occurrence lineage only, not proof of original authorship or root origin",
  blobPins: "8/8 verified with git hash-object",
  immediateSource: "VERIFIED_AS_IMMEDIATE_DECLARATION_SOURCE 25/25",
  rootOrigin: "UNKNOWN_NOT_ESTABLISHED 25/25",
  ownerControlledAttributes: "PENDING_OWNER_ASSIGNMENT_OR_APPROVAL 25/25",
  independentReview: "NOT_STARTED 25/25",
  batchStatus: "PARTIAL_ENGINEERING_REVIEW_ROOT_ORIGIN_OPEN 25/25",
  stakeholderLinkDisposition: linkCounts,
  interpretation: "Static source/input integrity only; not semantic acceptance, origin proof, test execution, independent audit or Owner acceptance."
}, null, 2));
