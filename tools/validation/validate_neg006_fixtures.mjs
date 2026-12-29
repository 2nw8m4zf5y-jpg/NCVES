import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const fixturePath =
  "research/PH00/NCVES_SYS288_BATCH007_SYS172_SYS175_NEG006_STATIC_CHECK_TEST_VECTORS_Rev0.4.0_DRAFT.csv";
const matrixPath =
  "research/PH00/NCVES_SYS288_BATCH007_SYS172_SYS175_NEG006_FIXTURE_PARSER_VALIDATION_MATRIX_Rev0.5.0_DRAFT.csv";

function parseCsv(input) {
  const source = input.charCodeAt(0) === 0xfeff ? input.slice(1) : input;
  const rows = [];
  let row = [];
  let field = "";
  let state = "START";
  let touched = false;
  const endField = () => { row.push(field); field = ""; state = "START"; };
  const endRow = () => { endField(); rows.push(row); row = []; touched = false; };

  for (let i = 0; i < source.length; i += 1) {
    const ch = source[i];
    const next = source[i + 1];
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
  if (touched || row.length > 0 || field.length > 0 || state === "AFTER_QUOTE") {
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

// PFM-018: quoted comma remains inside one cell.
assert.deepEqual(parseCsv('"Reason contains comma, and remains one cell",x'), [
  ["Reason contains comma, and remains one cell", "x"],
]);
// PFM-023: unterminated quoted field is rejected, never guessed or salvaged.
assert.throws(() => parseCsv('"unterminated,field'), /Unterminated quoted field/);

// Lexical boundaries: escaped quote, malformed quote placement and CR handling.
assert.deepEqual(parseCsv('"a""b",c\r\n1,2'), [['a"b', "c"], ["1", "2"]]);
assert.throws(() => parseCsv('a"b,c'), /Quote inside unquoted field/);
assert.throws(() => parseCsv('"a"x,b'), /Unexpected character after closing quote/);
assert.throws(() => parseCsv("a,b\rX"), /Bare CR outside a quoted field/);

const vectors = parseCsv(await readFile(fixturePath, "utf8"));
const expectedHeader = [
  "vector_id", "fixture_name", "scope_inventory", "claim_rows",
  "expected_disposition", "reason", "negative_inference_guard",
  "fixture_precondition_declaration", "physical_writer_fixture_only",
];
assert.deepEqual(vectors[0], expectedHeader, "Vector header must match the nine-column fixture contract");
assert.equal(vectors.length, 20, "Expected header plus 19 authority vectors");
assert.ok(vectors.slice(1).every((row) => row.length === 9), "Every vector must contain exactly nine cells");
assert.ok(vectors.slice(1).every((row) => row.every((cell) => cell.length > 0)), "Blank fixture cells are invalid");
const vectorIds = vectors.slice(1).map((row) => row[0]);
assert.deepEqual(vectorIds, Array.from({ length: 19 }, (_, i) => `DAC-V${String(i + 1).padStart(2, "0")}`));
assert.equal(new Set(vectorIds).size, vectorIds.length, "Vector IDs must be unique");
for (const row of vectors.slice(1)) parseClaimRows(row[3]);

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
  executed_parser_cases: ["PFM-018", "PFM-023"],
  scope_limit: "Synthetic fixture CSV lexical and structural validation only; no real authority map, acceptance semantics, physical writer inventory, runtime behavior, independent Oracle, or Owner/Auditor acceptance is established."
}, null, 2) + "\n");
