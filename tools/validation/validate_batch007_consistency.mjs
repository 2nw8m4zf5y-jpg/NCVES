import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const files = {
  deep: "research/PH00/NCVES_SYS288_BATCH007_DEEP_QUALITY_MATRIX_Rev0.2.0_DRAFT.csv",
  ledger: "research/PH00/NCVES_SYS288_BATCH007_MASTER_QUALITY_LEDGER_Rev0.2.0_DRAFT.csv",
  oracle: "research/PH00/NCVES_SYS288_BATCH007_SYS151_SYS175_ACCEPTANCE_ORACLE_MATRIX_Rev0.2.0_DRAFT.csv",
};

function parseCsv(input, label) {
  const source = input.charCodeAt(0) === 0xfeff ? input.slice(1) : input;
  const rows = [];
  let row = [], field = "", state = "START", touched = false;
  const endField = () => { row.push(field); field = ""; state = "START"; };
  const endRow = () => { endField(); rows.push(row); row = []; touched = false; };
  for (let i = 0; i < source.length; i += 1) {
    const ch = source[i], next = source[i + 1];
    if (state === "QUOTED") {
      touched = true;
      if (ch === '"' && next === '"') { field += '"'; i += 1; }
      else if (ch === '"') state = "AFTER_QUOTE";
      else field += ch;
      continue;
    }
    if (ch === "\r") {
      assert.equal(next, "\n", `${label}: bare CR outside quoted field`);
      endRow(); i += 1; continue;
    }
    if (ch === "\n") { endRow(); continue; }
    if (state === "AFTER_QUOTE") {
      if (ch === ",") { endField(); touched = true; }
      else assert.fail(`${label}: unexpected character after closing quote at offset ${i}`);
      continue;
    }
    if (state === "START") {
      if (ch === '"') { state = "QUOTED"; touched = true; }
      else if (ch === ",") { endField(); touched = true; }
      else { field += ch; state = "UNQUOTED"; touched = true; }
      continue;
    }
    assert.equal(state, "UNQUOTED");
    if (ch === '"') assert.fail(`${label}: quote inside unquoted field at offset ${i}`);
    if (ch === ",") { endField(); touched = true; }
    else { field += ch; touched = true; }
  }
  assert.notEqual(state, "QUOTED", `${label}: unterminated quoted field`);
  if (touched || row.length || field.length || state === "AFTER_QUOTE") {
    endField(); rows.push(row);
  }
  return rows;
}

const deep = parseCsv(await readFile(files.deep, "utf8"), "deep quality matrix");
const ledger = parseCsv(await readFile(files.ledger, "utf8"), "master quality ledger");
const oracle = parseCsv(await readFile(files.oracle, "utf8"), "acceptance oracle matrix");

assert.equal(deep.length, 26, "Deep quality matrix must contain 25 data rows");
assert.equal(ledger.length, 26, "Master quality ledger must contain 25 data rows");
assert.equal(oracle.length, 26, "Oracle matrix must contain 25 data rows");
assert.equal(deep[0].length, 14, "Deep quality matrix must contain 14 columns");
assert.equal(ledger[0].length, 40, "Master quality ledger must contain 40 columns");
assert.equal(oracle[0].length, 16, "Oracle matrix must contain 16 columns");
assert.ok(deep.slice(1).every((r) => r.length === 14), "Deep matrix row width mismatch");
assert.ok(ledger.slice(1).every((r) => r.length === 40), "Ledger row width mismatch");
assert.ok(oracle.slice(1).every((r) => r.length === 16), "Oracle row width mismatch");

const expectedIds = Array.from({ length: 25 }, (_, i) => `NCVES-SYS-${String(i + 151).padStart(3, "0")}`);
const index = (rows, label) => {
  const ids = rows.slice(1).map((r) => r[0]);
  assert.deepEqual(ids, expectedIds, `${label} must cover SYS-151..SYS-175 in exact order`);
  return new Map(rows.slice(1).map((r) => [r[0], r]));
};
const d = index(deep, "Deep quality matrix");
const l = index(ledger, "Master quality ledger");
const o = index(oracle, "Acceptance oracle matrix");

for (const id of expectedIds) {
  const dr = d.get(id), lr = l.get(id), or = o.get(id);
  assert.equal(lr[2], or[1], `${id}: exact declaration differs between ledger and oracle matrix`);
  assert.equal(dr[3], lr[15], `${id}: atomicity assessment differs`);
  assert.equal(dr[3], or[2], `${id}: atomicity/oracle decomposition differs`);
  assert.equal(dr[4], lr[24], `${id}: acceptance criterion differs from ledger`);
  assert.equal(dr[4], or[3], `${id}: acceptance criterion differs from oracle matrix`);
  assert.equal(dr[5], or[4], `${id}: positive scenario differs`);
  assert.equal(dr[6], or[5], `${id}: negative scenario differs`);
  assert.equal(dr[7], or[6], `${id}: proposed oracle differs from oracle matrix`);
  assert.ok(lr[27].startsWith(dr[7]), `${id}: ledger oracle field lost the deep-matrix oracle text`);
  assert.equal(dr[9], lr[29], `${id}: evidence expectation differs from ledger`);
  assert.equal(dr[9], or[7], `${id}: evidence expectation differs from oracle matrix`);
  assert.ok(dr[12].startsWith(or[8]), `${id}: owner/external dependencies omit oracle preconditions`);
  assert.ok(dr[13].includes("INCOMPLETE_DRAFT") && dr[13].includes("NOT_EXECUTED"), `${id}: deep matrix status was promoted`);
  assert.ok(lr[39].includes("NOT_OWNER_APPROVED") && lr[39].includes("NOT_EXECUTED"), `${id}: ledger status was promoted`);
  assert.ok(or[15].includes("PROPOSED_ONLY") && or[15].includes("NOT_EXECUTED"), `${id}: oracle matrix status was promoted`);
  assert.equal(lr[17], "PENDING_OWNER_ASSIGNMENT", `${id}: Owner assignment was silently populated`);
  assert.equal(lr[18], "UNASSESSED", `${id}: priority was silently assessed`);
  assert.equal(lr[19], "UNASSESSED", `${id}: risk/criticality was silently assessed`);
  assert.equal(lr[20], "UNASSESSED", `${id}: applicability was silently assessed`);
}

process.stdout.write(JSON.stringify({
  result: "B007_CROSS_ARTIFACT_CONSISTENCY_PASS",
  requirements: expectedIds.length,
  compared_artifacts: 3,
  checks: [
    "exact SYS-151..SYS-175 coverage and order",
    "contract declaration parity",
    "atomicity, acceptance, positive and negative scenario parity",
    "oracle and evidence parity",
    "dependency/precondition inclusion",
    "Owner-controlled fields remain unresolved",
    "all three artifacts retain draft/not-executed status"
  ],
  scope_limit: "Engineering cross-artifact consistency only. Does not establish requirement quality, source origin, stakeholder validation, independent Oracle, test execution, Owner acceptance, or Independent Audit."
}, null, 2) + "\n");
