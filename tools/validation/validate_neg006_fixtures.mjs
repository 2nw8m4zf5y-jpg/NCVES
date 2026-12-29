import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const fixturePath =
  "research/PH00/NCVES_SYS288_BATCH007_SYS172_SYS175_NEG006_STATIC_CHECK_TEST_VECTORS_Rev0.4.0_DRAFT.csv";
const matrixPath =
  "research/PH00/NCVES_SYS288_BATCH007_SYS172_SYS175_NEG006_FIXTURE_PARSER_VALIDATION_MATRIX_Rev0.5.0_DRAFT.csv";

function parseCsv(input) {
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
      assert.equal(next, "\n", "Bare CR outside a quoted field is invalid");
      endRow(); i += 1; continue;
    }
    if (ch === "\n") { endRow(); continue; }
    if (state === "AFTER_QUOTE") {
      if (ch === ",") { endField(); touched = true; }
      else assert.fail(`Unexpected character after closing quote at offset ${i}`);
      continue;
    }
    if (state === "START") {
      if (ch === '"') { state = "QUOTED"; touched = true; }
      else if (ch === ",") { endField(); touched = true; }
      else { field += ch; state = "UNQUOTED"; touched = true; }
      continue;
    }
    assert.equal(state, "UNQUOTED");
    if (ch === '"') assert.fail(`Quote inside unquoted field at offset ${i}`);
    if (ch === ",") { endField(); touched = true; }
    else { field += ch; touched = true; }
  }
  assert.notEqual(state, "QUOTED", "Unterminated quoted field");
  if (touched || row.length || field.length || state === "AFTER_QUOTE") {
    endField(); rows.push(row);
  }
  return rows;
}

function parseClaimRows(cell) {
  if (cell === "ABSENT") return [];
  return cell.split(";").map((tuple, index) => {
    const fields = tuple.split("|");
    assert.equal(fields.length, 6, `Claim tuple ${index + 1} must contain exactly six fields`);
    assert.ok(fields.every((value) => value.length > 0), `Claim tuple ${index + 1} contains an empty field`);
    return fields;
  });
}

function validateUniqueIds(ids) {
  assert.equal(new Set(ids).size, ids.length, "Fixture IDs must be unique");
}
function validateRowWidth(row, expected) {
  assert.equal(row.length, expected, `Expected exactly ${expected} columns`);
}
function validateRequiredCells(row) {
  assert.ok(row.every((cell) => cell.length > 0), "Required fixture cells cannot be blank");
}

// PFM-005..009: tuple arity, reserved delimiters and empty tokens.
assert.throws(() => parseClaimRows("C1@R1|E-01#FIELD:F-01|AUTH-A|ACCEPTED|DEC-01@R1"), /exactly six fields/);
assert.throws(() => parseClaimRows("C1@R1|E-01#FIELD:F-01|AUTH-A|ACCEPTED|DEC-01@R1|SNAP-01|EXTRA"), /exactly six fields/);
assert.throws(() => parseClaimRows("C1@R1|E-01#FIELD:F-01|AUTH|A|ACCEPTED|DEC-01@R1|SNAP-01"), /exactly six fields/);
assert.throws(() => parseClaimRows("C1@R1|E-01#FIELD:F-01|AUTH-A;ALT|ACCEPTED|DEC-01@R1|SNAP-01"), /exactly six fields/);
assert.throws(() => parseClaimRows("C1@R1||AUTH-A|ACCEPTED|DEC-01@R1|SNAP-01"), /empty field/);

// PFM-010..012 and PFM-025: explicit sentinels remain literal and visible.
assert.deepEqual(parseClaimRows("ABSENT"), []);
const unknownClaim = parseClaimRows("C15@R1|E-02#ENTITY|UNKNOWN|UNKNOWN|NO_DECISION|NO_SNAPSHOT");
assert.equal(unknownClaim[0][2], "UNKNOWN");
assert.equal(unknownClaim[0][3], "UNKNOWN");
assert.equal(unknownClaim[0][4], "NO_DECISION");
assert.equal(unknownClaim[0][5], "NO_SNAPSHOT");

// PFM-018: quoted comma remains inside one CSV cell.
// PFM-023: unterminated quoted field is rejected, never guessed or salvaged.
assert.deepEqual(parseCsv('"Reason contains comma, and remains one cell",x'), [
  ["Reason contains comma, and remains one cell", "x"],
]);
assert.throws(() => parseCsv('"unterminated,field'), /Unterminated quoted field/);

// CSV lexical boundaries: escaped quote, quote placement and CR handling.
assert.deepEqual(parseCsv('"a""b",c\r\n1,2'), [['a"b', "c"], ["1", "2"]]);
assert.throws(() => parseCsv('a"b,c'), /Quote inside unquoted field/);
assert.throws(() => parseCsv('"a"x,b'), /Unexpected character after closing quote/);
assert.throws(() => parseCsv("a,b\rX"), /Bare CR outside a quoted field/);

// PFM-017: physical-writer fixture stays in its separate CSV cell.
const vectors = parseCsv(await readFile(fixturePath, "utf8"));
const expectedHeader = [
  "vector_id", "fixture_name", "scope_inventory", "claim_rows",
  "expected_disposition", "reason", "negative_inference_guard",
  "fixture_precondition_declaration", "physical_writer_fixture_only",
];
assert.deepEqual(vectors[0], expectedHeader, "Vector header must match the nine-column fixture contract");
assert.equal(vectors.length, 20, "Expected header plus 19 authority vectors");
for (const row of vectors.slice(1)) {
  validateRowWidth(row, 9);
  validateRequiredCells(row);
  parseClaimRows(row[3]);
}
const vectorIds = vectors.slice(1).map((row) => row[0]);
assert.deepEqual(vectorIds, Array.from({ length: 19 }, (_, i) => `DAC-V${String(i + 1).padStart(2, "0")}`));
validateUniqueIds(vectorIds);
const vectorById = new Map(vectors.slice(1).map((row) => [row[0], row]));
assert.equal(vectorById.get("DAC-V12")[8], "SYNTHETIC_ONLY: HANDLER-1;HANDLER-2");
assert.equal(parseClaimRows(vectorById.get("DAC-V12")[3]).length, 1);
assert.equal(vectorById.get("DAC-V19")[7], "NO_PRECONDITION_DECLARED");

// PFM-020/021: preserve duplicate rows; do not deduplicate or adjudicate identity.
const duplicateRows = parseClaimRows(
  "C1@R1|E-01#FIELD:F-01|AUTH-A|PROPOSED|NO_DECISION|NO_SNAPSHOT;C1@R1|E-01#FIELD:F-01|AUTH-A|PROPOSED|NO_DECISION|NO_SNAPSHOT",
);
assert.equal(duplicateRows.length, 2, "Duplicate claim rows must remain observable");

// PFM-019/022/024: fixture-set ID, column-count and required-cell guards.
assert.throws(() => validateUniqueIds(["DAC-V02", "DAC-V02"]), /must be unique/);
assert.throws(() => validateRowWidth(["a", "b", "c", "d", "e", "f", "g", "h"], 9), /exactly 9 columns/);
assert.throws(() => validateRequiredCells(["present", "", "present"]), /cannot be blank/);

const matrix = parseCsv(await readFile(matrixPath, "utf8"));
assert.equal(matrix.length, 26, "Expected header plus 25 parser cases");
assert.ok(matrix.slice(1).every((row) => row.length === 11), "Every parser case must contain eleven columns");
const cases = new Map(matrix.slice(1).map((row) => [row[0], row]));
assert.equal(cases.size, 25, "Parser case IDs must be unique");
assert.equal(cases.get("PFM-018")[3], "PARSE_SUCCESS; ONE_CELL_PRESERVED");
assert.equal(cases.get("PFM-023")[3], "PARSE_ERROR; UNTERMINATED_QUOTED_FIELD");
assert.ok(matrix.slice(1).every((row) => row[7] === "NOT_EXECUTED"), "Authored test cases must not claim execution");

process.stdout.write(JSON.stringify({
  result: "NEG006_FIXTURE_PARSER_VALIDATION_PASS",
  vectors: vectors.length - 1,
  parser_cases: matrix.length - 1,
  exercised_boundaries: ["PFM-005..009", "PFM-010..012", "PFM-017..025 lexical/structural subset"],
  scope_limit: "Synthetic fixture CSV lexical and structural validation only; no real authority map, acceptance semantics, physical writer inventory, runtime behavior, independent Oracle, or Owner/Auditor acceptance is established."
}, null, 2) + "\n");
