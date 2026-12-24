import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

async function read(path) {
  return readFile(path, "utf8");
}

function parseCsv(input) {
  const rows = [];
  let row = [];
  let field = "";
  let quoted = false;

  for (let i = 0; i < input.length; i += 1) {
    const char = input[i];

    if (quoted) {
      if (char === '"' && input[i + 1] === '"') {
        field += '"';
        i += 1;
      } else if (char === '"') {
        quoted = false;
      } else {
        field += char;
      }
      continue;
    }

    if (char === '"') quoted = true;
    else if (char === ",") {
      row.push(field);
      field = "";
    } else if (char === "\n") {
      row.push(field.replace(/\r$/, ""));
      rows.push(row);
      row = [];
      field = "";
    } else {
      field += char;
    }
  }

  assert.equal(quoted, false, "CSV contains an unterminated quoted field");
  if (field.length > 0 || row.length > 0) {
    row.push(field.replace(/\r$/, ""));
    rows.push(row);
  }
  return rows;
}

const contractPath = "specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md";
const traceabilityPath = "specifications/traceability/NCVES_UNIVERSAL_SYSTEM_CONTRACT_TRACEABILITY_Rev0.3.0.csv";
const registerPath = "specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv";
const testsPath = "specifications/verification/NCVES_FOUNDATION_ACCEPTANCE_TESTS_Rev0.1.0_DRAFT.csv";
const fixturePath = "specifications/fixtures/synthetic/NCVES_THREE_FAMILY_MODEL_FIXTURES_Rev0.1.0_DRAFT.json";

const contract = await read(contractPath);
const sourceDeclarations = contract
  .split(/\r?\n/)
  .map((line) => line.trimEnd())
  .filter((line) => /^\*\*NCVES-SYS-\d{3}/.test(line));

assert.equal(sourceDeclarations.length, 310, "Pinned contract must expose 310 requirement declarations");
const sourceIds = sourceDeclarations.map((line) => line.match(/^\*\*(NCVES-SYS-\d{3})/)[1]);
assert.equal(new Set(sourceIds).size, 310, "Contract requirement IDs must be unique");
assert.deepEqual(
  sourceIds,
  Array.from({ length: 310 }, (_, index) => `NCVES-SYS-${String(index + 1).padStart(3, "0")}`),
  "Contract requirement IDs must be sequential from 001 through 310",
);

const traceability = parseCsv(await read(traceabilityPath));
assert.equal(traceability.length, 311, "Traceability matrix must contain 310 data rows");
assert.equal(traceability[0].length, 12, "Traceability header must contain 12 columns");
assert.ok(traceability.slice(1).every((row) => row.length === 12), "Traceability rows must have consistent columns");
assert.deepEqual(traceability.slice(1).map((row) => row[0]), sourceIds, "Traceability IDs must match contract order");
assert.ok(traceability.slice(1).every((row) => row[7] === "PROPOSED_CANDIDATE"), "Candidate mappings must remain explicitly proposed");

const register = parseCsv(await read(registerPath));
assert.equal(register.length, 311, "Requirement register must contain 310 data rows");
assert.equal(register[0].length, 24, "Requirement register must contain 24 columns");
assert.ok(register.slice(1).every((row) => row.length === 24), "Requirement register rows must have consistent columns");
assert.deepEqual(register.slice(1).map((row) => row[0]), sourceIds, "Requirement register IDs must match contract");
assert.deepEqual(
  register.slice(1).map((row) => row[2]),
  sourceDeclarations,
  "Requirement declarations must exactly match the pinned contract text",
);
assert.ok(
  register.slice(1).every((row) => row[12] === "PROPOSED" && row[13] === "DRAFT_INPUT_ONLY" && row[14] === "NOT_RECORDED"),
  "Draft requirements must not be silently promoted to approved",
);
assert.ok(
  register.slice(1).every((row) => row[15].length > 0 && row[16] === "PENDING_OWNER_ASSIGNMENT" && row[17] === "UNASSESSED" && row[18] === "UNASSESSED" && row[19] === "UNASSESSED" && row[20] === "PENDING_DECOMPOSITION" && row[21] === "PENDING_VALIDATION_PLAN" && row[22] === "PENDING_CHANGE_CONTROL_RECORD" && row[23] === "INCOMPLETE_DRAFT"),
  "SYS-288 acceptance attributes must be explicit, including unresolved placeholders; no field may be silently omitted",
);


const acceptance = parseCsv(await read(testsPath));
assert.equal(acceptance.length, 56, "Foundation acceptance suite must contain 55 data rows");
assert.equal(acceptance[0].length, 10, "Acceptance test header must contain 10 columns");
assert.ok(acceptance.slice(1).every((row) => row.length === 10), "Acceptance test rows must have consistent columns");
const testIds = acceptance.slice(1).map((row) => row[0]);
assert.equal(new Set(testIds).size, 55, "Acceptance test IDs must be unique");
assert.ok(acceptance.slice(1).every((row) => row[9] === "NOT_EXECUTED"), "Test definitions must not claim execution");

const fixture = JSON.parse(await read(fixturePath));
assert.equal(fixture.subjects.length, 3, "Exactly three synthetic subjects are required");
assert.equal(new Set(fixture.subjects.map((subject) => subject.subject_family)).size, 3, "Subject families must be distinct");
const ids = [];
for (const subject of fixture.subjects) {
  for (const field of fixture.common_core_fields) {
    assert.ok(Object.hasOwn(subject, field), `Missing common field ${field}`);
  }
  assert.equal(subject.session.active_subject_id, subject.subject.id);
  assert.ok(subject.extension_data && typeof subject.extension_data === "object");
  ids.push(subject.project.id, subject.session.id, subject.subject.id, subject.source_artifact.id, subject.source_revision.id);
  for (const item of subject.source_items) {
    assert.equal(item.source_revision_id, subject.source_revision.id);
    ids.push(item.id);
  }
  for (const item of subject.research_items) {
    assert.ok(subject.source_items.some((source) => source.id === item.source_item_id));
    ids.push(item.id);
  }
  for (const requirement of subject.requirements) {
    assert.ok(subject.source_items.some((source) => source.id === requirement.derived_from));
    ids.push(requirement.id);
  }
  for (const question of subject.questions) ids.push(question.id);
  assert.equal(subject.source_revision.content_digest, "sha256:synthetic-placeholder-not-a-real-digest");
}
assert.equal(new Set(ids).size, ids.length, "Illustrative fixture IDs must be unique");

const charter = await read("specifications/architecture/NCVES_PRODUCT_CHARTER_DRAFT.md");
const readme = await read("README.md");
assert.ok(charter.includes("new standalone product"), "Charter must identify NCVES as a new standalone product");
assert.ok(charter.includes("not the starting backlog"), "Historical Level 4 must not become the new product baseline");
assert.ok(readme.includes("PH-00"), "README must identify PH-00 as the starting phase");


const ownerDecisionPath = "specifications/governance/NCVES_PH00_OWNER_DECISION_REGISTER_Rev0.1.0_DRAFT.csv";
const ownerDecisions = parseCsv(await read(ownerDecisionPath));
assert.equal(ownerDecisions.length, 16, "PH-00 owner decision register must contain 15 decision records");
assert.equal(ownerDecisions[0].length, 12, "PH-00 owner decision register must contain 12 columns");
assert.ok(ownerDecisions.slice(1).every((row) => row.length === 12), "Owner decision rows must have consistent columns");
const ownerDecisionIds = ownerDecisions.slice(1).map((row) => row[0]);
assert.equal(new Set(ownerDecisionIds).size, 15, "Owner decision IDs must be unique");
assert.ok(ownerDecisionIds.every((id) => /^ODR-PH00-\d{3}$/.test(id)), "Owner decision IDs must use the ODR-PH00-NNN format");
assert.ok(ownerDecisions.slice(1).every((row) => row[9] === "PENDING_OWNER_DECISION" && row[10] === "NOT_RECORDED"), "Owner decisions must remain pending until an explicit owner disposition is recorded");
assert.ok(ownerDecisions.slice(1).every((row) => row[1].length > 0 && row[2].length > 0 && row[4].length > 0), "Every owner decision must state its question, candidate default and evidence needed");


const lexicalCandidatePath = "specifications/traceability/NCVES_STAKEHOLDER_NEEDS_LEXICAL_CANDIDATES_Rev0.1.0_DRAFT.csv";
const lexicalCandidates = parseCsv(await read(lexicalCandidatePath));
assert.equal(lexicalCandidates.length, 276, "Lexical candidate matrix must contain 275 unmapped requirement records");
assert.equal(lexicalCandidates[0].length, 13, "Lexical candidate matrix must contain 13 columns");
assert.ok(lexicalCandidates.slice(1).every((row) => row.length === 13), "Lexical candidate rows must have consistent columns");
const lexicalCandidateIds = lexicalCandidates.slice(1).map((row) => row[0]);
assert.equal(new Set(lexicalCandidateIds).size, 275, "Lexical candidate requirement IDs must be unique");
assert.ok(lexicalCandidates.slice(1).every((row) => row[2] === "UNMAPPED_PENDING_REVIEW" && row[11] === "UNREVIEWED"), "Lexical candidates must remain unreviewed and unmapped");
assert.ok(lexicalCandidates.slice(1).every((row) => row[10] === "TF-IDF cosine over requirement declaration and stakeholder need statement; lexical ranking only, not semantic inference"), "Candidate generation method must be explicit and non-semantic");
assert.ok(lexicalCandidates.slice(1).every((row) => row[3] === "NO_LEXICAL_CANDIDATE" || /^SN-\d{3}$/.test(row[3])), "Candidate rank must be a stakeholder need ID or explicit no-candidate marker");
assert.ok(lexicalCandidates.slice(1).every((row) => Number.isFinite(Number(row[4])) && Number(row[4]) >= 0 && Number(row[4]) <= 1), "Candidate similarity scores must be numeric cosine scores");
assert.ok(lexicalCandidates.slice(1).every((row) => row[12].includes("Do not write candidate IDs")), "Candidate rows must preserve the no-auto-promotion warning");
const sys288Assessment = await read("specifications/verification/NCVES_SYS288_ATTRIBUTE_GAP_ASSESSMENT_Rev0.1.0_DRAFT.md");
assert.ok(sys288Assessment.includes("SYS-288: NOT SATISFIED / INCOMPLETE DRAFT"), "SYS-288 assessment must explicitly preserve its incomplete disposition");
assert.ok(sys288Assessment.includes("275/310"), "SYS-288 assessment must state the unmapped stakeholder count");


const ph00SemanticReviewPath = "specifications/traceability/NCVES_PH00_STAKEHOLDER_MAPPING_PRELIMINARY_REVIEW_Rev0.1.0_DRAFT.csv";
const ph00SemanticReview = parseCsv(await read(ph00SemanticReviewPath));
assert.equal(ph00SemanticReview.length, 13, "PH-00 semantic review must contain 12 requirement records");
assert.equal(ph00SemanticReview[0].length, 11, "PH-00 semantic review must contain 11 columns");
assert.ok(ph00SemanticReview.slice(1).every((row) => row.length === 11), "PH-00 semantic review rows must have consistent columns");
const ph00ReviewIds = ph00SemanticReview.slice(1).map((row) => row[0]);
assert.equal(new Set(ph00ReviewIds).size, 12, "PH-00 semantic review requirement IDs must be unique");
const expectedPh00Unmapped = register.slice(1).filter((row) => row[4].split(";").includes("PH-00") && row[15] === "UNMAPPED_PENDING_REVIEW").map((row) => row[0]).sort();
assert.deepEqual([...ph00ReviewIds].sort(), expectedPh00Unmapped, "PH-00 semantic review must cover exactly the current unmapped PH-00 requirement set");
const allowedPreliminaryDispositions = new Set(["PROPOSED_LINKS_FOR_REVIEW", "PARTIAL_LINK_AND_NEED_GAP", "NO_DIRECT_NEED_IDENTIFIED"]);
assert.ok(ph00SemanticReview.slice(1).every((row) => allowedPreliminaryDispositions.has(row[2])), "PH-00 review must use an allowed preliminary disposition");
assert.ok(ph00SemanticReview.slice(1).every((row) => row[10] === "PRELIMINARY_ANALYST_REVIEW_ONLY"), "PH-00 review must not claim independent or owner acceptance");
assert.ok(ph00SemanticReview.slice(1).every((row) => row[7].length > 0 && row[8].length > 0 && row[9].length > 0), "Every preliminary mapping must state reviewer, owner and register-change controls");
const ph00NeedGap = await read("specifications/requirements/NCVES_STAKEHOLDER_NEED_GAP_PROPOSALS_Rev0.1.0_DRAFT.md");
assert.ok(ph00NeedGap.includes("SN-013") && ph00NeedGap.includes("NOT APPROVED"), "Stakeholder-need gap proposal must remain explicitly unapproved");

process.stdout.write(JSON.stringify({
  result: "FOUNDATION_STATIC_VALIDATION_PASS",
  contract_requirements: sourceDeclarations.length,
  traceability_rows: traceability.length - 1,
  requirement_register_rows: register.length - 1,
  candidate_mappings_preserved: true,
  acceptance_test_definitions: testIds.length,
  owner_decision_records: ownerDecisionIds.length,
  owner_decisions_recorded: 0,
  executed_acceptance_tests: 0,
  synthetic_subject_families: fixture.subjects.map((subject) => subject.subject_family),
  illustrative_ids: ids.length,
  scope_limit: "Static integrity and structural validation only; no semantic acceptance, runtime engine or production behavior is tested."
}, null, 2) + "\n");
