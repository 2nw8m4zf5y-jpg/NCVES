import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

async function read(path) {
  return readFile(path, "utf8");
}

function parseCsv(input) {
  const rows = [];
  let row = [];
  let field = "";
  let state = "FIELD_START";
  let recordTouched = false;
  const source = input.charCodeAt(0) === 0xfeff ? input.slice(1) : input;

  function endField() {
    row.push(field);
    field = "";
    state = "FIELD_START";
  }

  function endRecord() {
    endField();
    rows.push(row);
    row = [];
    recordTouched = false;
  }

  for (let i = 0; i < source.length; i += 1) {
    const char = source[i];
    const next = source[i + 1];

    if (state === "QUOTED") {
      recordTouched = true;
      if (char === '"' && next === '"') {
        field += '"';
        i += 1;
      } else if (char === '"') {
        state = "AFTER_QUOTE";
      } else {
        field += char;
      }
      continue;
    }

    if (char === "\r") {
      assert.equal(next, "\n", "CSV contains a bare carriage return outside a quoted field");
      endRecord();
      i += 1;
      continue;
    }

    if (char === "\n") {
      endRecord();
      continue;
    }

    if (state === "AFTER_QUOTE") {
      if (char === ",") {
        endField();
        recordTouched = true;
      } else {
        assert.fail(`CSV contains character ${JSON.stringify(char)} after a closing quote at offset ${i}`);
      }
      continue;
    }

    if (state === "FIELD_START") {
      if (char === '"') {
        state = "QUOTED";
        recordTouched = true;
      } else if (char === ",") {
        endField();
        recordTouched = true;
      } else {
        field += char;
        state = "UNQUOTED";
        recordTouched = true;
      }
      continue;
    }

    assert.equal(state, "UNQUOTED");
    if (char === '"') {
      assert.fail(`CSV contains a quote inside an unquoted field at offset ${i}`);
    } else if (char === ",") {
      endField();
      recordTouched = true;
    } else {
      field += char;
      recordTouched = true;
    }
  }

  assert.notEqual(state, "QUOTED", "CSV contains an unterminated quoted field");
  if (recordTouched || row.length > 0 || field.length > 0 || state === "AFTER_QUOTE") {
    endField();
    rows.push(row);
  }
  return rows;
}

function validateCsvParser() {
  const valid = [
    { input: "a,b\n1,2", expected: [["a", "b"], ["1", "2"]] },
    { input: '"a,b","c""d"\n"x\ny",z', expected: [["a,b", 'c"d'], ["x\ny", "z"]] },
    { input: '," "\n,', expected: [["", " "], ["", ""]] },
    { input: "a,b\r\n1,2\r\n", expected: [["a", "b"], ["1", "2"]] },
  ];
  for (const fixture of valid) {
    assert.deepEqual(parseCsv(fixture.input), fixture.expected, "Strict CSV parser must preserve valid CSV semantics");
  }

  const invalid = [
    'a"b",c',
    '"a"x,b',
    '"unterminated,b',
    'a,b\rX',
    '"a", "b"',
  ];
  for (const fixture of invalid) {
    assert.throws(() => parseCsv(fixture), undefined, `Strict CSV parser must reject malformed input: ${JSON.stringify(fixture)}`);
  }
}


const contractPath = "specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md";
const traceabilityPath = "specifications/traceability/NCVES_UNIVERSAL_SYSTEM_CONTRACT_TRACEABILITY_Rev0.3.0.csv";
const registerPath = "specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv";
const testsPath = "specifications/verification/NCVES_FOUNDATION_ACCEPTANCE_TESTS_Rev0.1.0_DRAFT.csv";
const fixturePath = "specifications/fixtures/synthetic/NCVES_THREE_FAMILY_MODEL_FIXTURES_Rev0.1.0_DRAFT.json";

validateCsvParser();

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
const acceptanceRequirementIds = new Set(register.slice(1).map((row) => row[0]));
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

const stakeholderTraceability = parseCsv(await read("specifications/traceability/NCVES_STAKEHOLDER_NEEDS_TRACEABILITY_Rev0.1.0_DRAFT.csv"));
assert.equal(stakeholderTraceability.length, 13, "Stakeholder traceability must contain 12 need records");
assert.equal(stakeholderTraceability[0].length, 8, "Stakeholder traceability must contain 8 columns");
assert.ok(stakeholderTraceability.slice(1).every((row) => row.length === 8), "Stakeholder traceability rows must have consistent columns");
const stakeholderNeedIds = stakeholderTraceability.slice(1).map((row) => row[0]);
assert.equal(new Set(stakeholderNeedIds).size, 12, "Stakeholder need IDs must be unique");
const validNeedIds = new Set(stakeholderNeedIds);

const roadmapCatalogPath = "specifications/traceability/NCVES_ROADMAP_REFERENCE_CATALOG_Rev1.2.0_DRAFT.csv";
const roadmapCatalog = parseCsv(await read(roadmapCatalogPath));
assert.equal(roadmapCatalog.length, 121, "Pinned Roadmap Rev1.2.0 catalog must contain 120 identifiers");
assert.deepEqual(roadmapCatalog[0], ["identifier_type", "identifier", "roadmap_revision", "roadmap_git_blob_sha", "authority_status"], "Roadmap catalog header must match");
assert.ok(roadmapCatalog.slice(1).every((row) => row.length === 5 && row[2] === "1.2.0" && row[3] === "dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7" && row[4] === "PINNED_DRAFT_REFERENCE_ONLY"), "Every roadmap catalog entry must bind to the exact pinned Rev1.2.0 blob");
const validPhaseIds = new Set(roadmapCatalog.slice(1).filter((row) => row[0] === "PHASE").map((row) => row[1]));
const validWorkItemIds = new Set(roadmapCatalog.slice(1).filter((row) => row[0] === "WORK_ITEM").map((row) => row[1]));
const validGateIds = new Set(roadmapCatalog.slice(1).filter((row) => row[0] === "GATE").map((row) => row[1]));
assert.equal(validPhaseIds.size, 15, "Pinned roadmap catalog must contain 15 phase IDs");
assert.equal(validWorkItemIds.size, 94, "Pinned roadmap catalog must contain 94 work-item IDs");
assert.equal(validGateIds.size, 11, "Pinned roadmap catalog must contain 11 gate IDs");

function splitIds(value, label, allowed) {
  if (value === "") return [];
  const ids = value.split(";");
  assert.ok(ids.every((id) => id.length > 0 && id === id.trim()), `${label} contains an empty or whitespace-padded identifier`);
  assert.equal(new Set(ids).size, ids.length, `${label} contains duplicate identifiers`);
  if (allowed) {
    for (const id of ids) assert.ok(allowed.has(id), `${label} contains unknown identifier ${id}`);
  }
  return ids;
}

function expectAssertionFailure(run, expectedMessage, label) {
  assert.throws(run, (error) => error?.name === "AssertionError" && expectedMessage.test(error.message), label + " must fail through the intended assertion");
}

function assertRequirementDeclarationMatch(registerDeclaration, traceDeclaration, requirementId) {
  assert.equal(registerDeclaration, traceDeclaration, "Requirement declaration mismatch between register and traceability for " + requirementId);
}

function assertExactInventory(actualIds, expectedIds, label) {
  assert.deepEqual(actualIds, expectedIds, label + " must match its exact reviewed inventory");
}

function assertAllCandidatesCovered(candidateIds, testedIds, label) {
  for (const id of candidateIds) assert.ok(testedIds.has(id), label + " contains uncovered candidate " + id);
}

expectAssertionFailure(() => splitIds("NCVES-SYS-999", "mutation unknown requirement", acceptanceRequirementIds), /unknown identifier NCVES-SYS-999/, "Unknown requirement reference mutation");
expectAssertionFailure(() => splitIds("SN-999", "mutation unknown need", validNeedIds), /unknown identifier SN-999/, "Unknown stakeholder need mutation");
expectAssertionFailure(() => splitIds("SN-001;SN-001", "mutation duplicate need", validNeedIds), /duplicate identifiers/, "Duplicate stakeholder need mutation");
expectAssertionFailure(() => splitIds("SN-001;;SN-002", "mutation empty reference", validNeedIds), /empty or whitespace-padded identifier/, "Empty reference mutation");
expectAssertionFailure(() => splitIds("PH-99", "mutation unknown phase", validPhaseIds), /unknown identifier PH-99/, "Unknown phase mutation");
expectAssertionFailure(() => splitIds("RM-NCVES-PH-00-WI-999", "mutation unknown work item", validWorkItemIds), /unknown identifier RM-NCVES-PH-00-WI-999/, "Unknown work-item mutation");
expectAssertionFailure(() => splitIds("NCVES-GATE-99", "mutation unknown gate", validGateIds), /unknown identifier NCVES-GATE-99/, "Unknown gate mutation");
expectAssertionFailure(() => splitIds("RM-NCVES-PH-00-WI-001;RM-NCVES-PH-00-WI-001", "mutation duplicate work item", validWorkItemIds), /duplicate identifiers/, "Duplicate work-item mutation");
expectAssertionFailure(() => splitIds("NCVES-GATE-00;NCVES-GATE-00", "mutation duplicate gate", validGateIds), /duplicate identifiers/, "Duplicate gate mutation");
expectAssertionFailure(() => splitIds(" SN-001", "mutation padded reference", validNeedIds), /empty or whitespace-padded identifier/, "Whitespace-padded reference mutation");
expectAssertionFailure(() => assertRequirementDeclarationMatch("declared text A", "declared text B", "NCVES-SYS-001"), /Requirement declaration mismatch/, "Requirement declaration mismatch mutation");
expectAssertionFailure(() => assertExactInventory(["FND-001"], ["FND-001", "FND-002"], "PH-00 inventory mutation"), /exact reviewed inventory/, "PH-00 inventory mutation");
expectAssertionFailure(() => assertAllCandidatesCovered(["NCVES-SYS-001", "NCVES-SYS-002"], new Set(["NCVES-SYS-001"]), "PH-00 candidate requirements"), /uncovered candidate NCVES-SYS-002/, "PH-00 coverage mutation");

const reconciliationMatrixPath = "research/non-PH00/NCVES_NONPH00_SYS172_187_TRACEABILITY_RECONCILIATION_MATRIX_Rev0.1.1_DRAFT.csv";
const reconciliationMatrix = parseCsv(await read(reconciliationMatrixPath));
assert.equal(reconciliationMatrix.length, 17, "SYS-172–SYS-187 reconciliation matrix must contain 16 data rows");
assert.equal(reconciliationMatrix[0].length, 16, "SYS-172–SYS-187 reconciliation matrix must contain 16 columns");
assert.ok(reconciliationMatrix.slice(1).every((row) => row.length === 16), "Reconciliation matrix rows must have consistent columns");
const expectedReconciliationIds = Array.from({ length: 16 }, (_, index) => "NCVES-SYS-" + String(index + 172).padStart(3, "0"));
assert.deepEqual(reconciliationMatrix.slice(1).map((row) => row[0]), expectedReconciliationIds, "Reconciliation matrix must cover SYS-172 through SYS-187 exactly once");
for (const row of reconciliationMatrix.slice(1)) {
  for (const index of [3, 7, 8, 9]) splitIds(row[index], "canonical Roadmap work-item references " + row[0] + " column " + (index + 1), validWorkItemIds);
  splitIds(row[4], "register candidate gates " + row[0], validGateIds);
  splitIds(row[10], "proposed candidate phases " + row[0], validPhaseIds);
  splitIds(row[11], "proposed candidate gates " + row[0], validGateIds);
  assert.equal(row[13], "PROPOSED_ONLY_NOT_OWNER_APPROVED", "Reconciliation disposition must remain proposed for " + row[0]);
  assert.equal(row[15], "PENDING_OWNER_DECISION", "Owner approval must remain pending for " + row[0]);
}

const traceById = new Map(traceability.slice(1).map((row) => [row[0], row]));
for (const row of register.slice(1)) {
  const trace = traceById.get(row[0]);
  assert.ok(trace, `Missing contract traceability row for ${row[0]}`);
  assertRequirementDeclarationMatch(row[2], trace[2], row[0]);
  for (const [index, label, allowed] of [
    [4, "requirement candidate phase IDs", validPhaseIds],
    [5, "requirement candidate work-item IDs", validWorkItemIds],
    [6, "requirement candidate gate IDs", validGateIds],
  ]) {
    const registerIds = splitIds(row[index], `${label} ${row[0]}`, allowed);
    const traceIds = splitIds(trace[index], `traceability ${label} ${row[0]}`, allowed);
    assert.deepEqual(registerIds, traceIds, `Requirement and traceability references differ for ${row[0]} at ${label}`);
  }
  if (row[15] !== "UNMAPPED_PENDING_REVIEW") splitIds(row[15], `stakeholder need IDs ${row[0]}`, validNeedIds);
}

for (const row of traceability.slice(1)) {
  splitIds(row[4], `traceability phase IDs ${row[0]}`, validPhaseIds);
  splitIds(row[5], `traceability work-item IDs ${row[0]}`, validWorkItemIds);
  splitIds(row[6], `traceability gate IDs ${row[0]}`, validGateIds);
}

const testWorkItems = new Set(validWorkItemIds);
const testPhases = new Set(validPhaseIds);
for (const row of acceptance.slice(1)) {
  assert.ok(testPhases.has(row[1]), `Unknown phase ID in test ${row[0]}`);
  assert.ok(testWorkItems.has(row[2]), `Unknown roadmap work-item ID in test ${row[0]}`);
  assert.equal(row[2].split("-WI-")[0].slice("RM-NCVES-".length), row[1], `Test phase and work-item phase disagree for ${row[0]}`);
  const requirementIds = splitIds(row[3], `acceptance requirement IDs ${row[0]}`, acceptanceRequirementIds);
  assert.ok(requirementIds.length > 0, `Acceptance test ${row[0]} must reference at least one requirement`);
}
const charterReviewMatrix = parseCsv(await read("specifications/architecture/NCVES_CHARTER_REVIEW_MATRIX_DRAFT.csv"));
const charterReviewIds = charterReviewMatrix.slice(1).map((row) => row[0]);
const expectedPh00TestIds = Array.from({ length: 21 }, (_, index) => `FND-${String(index + 1).padStart(3, "0")}`);
const actualPh00TestIds = acceptance.slice(1).filter((row) => row[1] === "PH-00").map((row) => row[0]);
assertExactInventory(actualPh00TestIds, expectedPh00TestIds, "PH-00 acceptance test inventory");
const ph00CandidateRequirementIds = register.slice(1).filter((row) => row[4].split(";").includes("PH-00")).map((row) => row[0]);
const testedPh00RequirementIds = new Set(acceptance.slice(1).filter((row) => row[1] === "PH-00").flatMap((row) => splitIds(row[3], "PH-00 test requirement IDs", acceptanceRequirementIds)));
assertAllCandidatesCovered(ph00CandidateRequirementIds, testedPh00RequirementIds, "PH-00 candidate requirements");

for (const row of stakeholderTraceability.slice(1)) {
  splitIds(row[3], `stakeholder candidate requirement IDs ${row[0]}`, acceptanceRequirementIds);
  splitIds(row[4], `stakeholder validation case IDs ${row[0]}`, new Set(testIds));
  splitIds(row[5], `stakeholder candidate phase IDs ${row[0]}`, validPhaseIds);
}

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
assert.ok(readme.includes("20261226_NCVES_PHASE_STATUS_TRACKER_Rev0.4.2_DRAFT.md"), "README must point to the exact current Phase Tracker successor");
assert.ok(!readme.includes("20261224_NCVES_PHASE_STATUS_TRACKER.md"), "README must not continue to advertise the legacy Phase Tracker");
assert.ok(readme.includes("Engineering Mandate Rev0.7.1"), "README must identify the active Engineering Mandate");
assert.ok(readme.includes("ODR-REQ-001 Option A"), "README must reflect the recorded Gate-08 Owner direction");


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
for (const row of ph00SemanticReview.slice(1)) {
  assert.equal(row[1], register.slice(1).find((requirement) => requirement[0] === row[0])?.[2], `PH-00 mapping review declaration mismatch for ${row[0]}`);
  splitIds(row[3], `PH-00 proposed stakeholder need IDs ${row[0]}`, validNeedIds);
}

const ph00NeedGap = await read("specifications/requirements/NCVES_STAKEHOLDER_NEED_GAP_PROPOSALS_Rev0.1.0_DRAFT.md");
assert.ok(ph00NeedGap.includes("SN-013") && ph00NeedGap.includes("NOT APPROVED"), "Stakeholder-need gap proposal must remain explicitly unapproved");

const originWorksheet = parseCsv(await read("specifications/requirements/NCVES_REQUIREMENT_ORIGIN_AND_SYS288_COMPLETION_WORKSHEET_Rev0.1.0_DRAFT.csv"));
assert.equal(originWorksheet.length, 311, "Requirement origin worksheet must contain 310 requirement records");
assert.equal(originWorksheet[0].length, 21, "Requirement origin worksheet must contain 21 columns");
assert.ok(originWorksheet.slice(1).every((row) => row.length === 21), "Requirement origin worksheet rows must have consistent columns");
assert.deepEqual(originWorksheet.slice(1).map((row) => row[0]), sourceIds, "Origin worksheet must preserve all 310 requirement IDs in contract order");
assert.ok(originWorksheet.slice(1).every((row, index) => row[2] === register[index + 1][2] && row[7] === register[index + 1][15]), "Origin worksheet must preserve exact requirement declarations and existing candidate stakeholder links");
assert.ok(originWorksheet.slice(1).every((row) => row[4] === "UNASSESSED" && row[5] === "NOT_RECORDED" && row[6] === "NOT_ESTABLISHED" && row[19] === "PENDING_DECOMPOSITION" && row[20] === "INCOMPLETE_DRAFT"), "Origin worksheet must not invent or promote origin and SYS-288 attributes");

const threatWorksheet = parseCsv(await read("specifications/security/NCVES_THREAT_AND_DATA_FLOW_ASSESSMENT_WORKSHEET_Rev0.1.0_DRAFT.csv"));
assert.equal(threatWorksheet.length, 16, "Threat assessment worksheet must contain 15 threat records");
assert.equal(threatWorksheet[0].length, 17, "Threat assessment worksheet must contain 17 columns");
assert.ok(threatWorksheet.slice(1).every((row) => row.length === 17), "Threat assessment worksheet rows must have consistent columns");
assert.deepEqual(threatWorksheet.slice(1).map((row) => row[0]), Array.from({ length: 15 }, (_, index) => "TM-" + String(index + 1).padStart(3, "0")), "Threat worksheet must preserve all 15 threat IDs in order");
assert.ok(threatWorksheet.slice(1).every((row) => row[5] === "UNASSESSED" && row[6] === "UNASSESSED" && row[7] === "UNASSESSED" && row[11] === "UNASSESSED" && row[12] === "PENDING_OWNER_ASSIGNMENT" && row[15] === "PENDING_OWNER_DECISION" && row[16] === "DRAFT_NOT_TESTED"), "Threat worksheet must preserve unknown risk values and Owner authority");

const readinessMatrix = parseCsv(await read("specifications/verification/NCVES_PH00_ACCEPTANCE_READINESS_MATRIX_Rev0.1.0_DRAFT.csv"));
assert.equal(readinessMatrix.length, 34, "PH-00 readiness matrix must contain 33 case records");
assert.equal(readinessMatrix[0].length, 19, "PH-00 readiness matrix must contain 19 columns");
assert.ok(readinessMatrix.slice(1).every((row) => row.length === 19), "PH-00 readiness matrix rows must have consistent columns");
const expectedReadinessIds = [...expectedPh00TestIds, ...charterReviewIds];
assert.deepEqual(readinessMatrix.slice(1).map((row) => row[0]), expectedReadinessIds, "Readiness matrix must preserve the 21 PH-00 tests and 12 charter review cases");
assert.ok(readinessMatrix.slice(1).every((row) => row[17] === "NOT_READY" && row[18] === "NOT_EXECUTED"), "Readiness matrix must not claim readiness or execution");

const oracleRegistry = parseCsv(await read("specifications/verification/NCVES_ORACLE_REGISTRY_SCHEMA_Rev0.1.0_DRAFT.csv"));
assert.equal(oracleRegistry.length, 1, "Oracle registry schema must contain zero instantiated Oracle records");
assert.equal(oracleRegistry[0].length, 19, "Oracle registry schema must contain 19 columns");

const phaseTracker = await read("reports/foundation/20261226_NCVES_PHASE_STATUS_TRACKER_Rev0.4.2_DRAFT.md");
assert.ok(phaseTracker.includes("GATE-08: Independent review — NOT STARTED / OPEN / NOT ACCEPTED."), "Gate-08 canonical name and status must match Owner Disposition ODR-REQ-001 Option A");
assert.ok(phaseTracker.includes("Oracle/evaluation readiness remains required acceptance criteria"), "Oracle/evaluation readiness must remain a Gate-08 acceptance criterion");
assert.ok(phaseTracker.includes("Mandate:** Rev0.7.1 APPROVED / ACTIVE"), "Phase tracker must reference active Engineering Mandate Rev0.7.1");
assert.ok(phaseTracker.includes("PH-01 remains NOT AUTHORIZED"), "Phase tracker must preserve PH-01 authorization boundary");
assert.ok(!phaseTracker.includes("GATE-08: CONFLICTED / OWNER DIRECTION REQUIRED"), "Resolved Gate-08 label conflict must not remain current tracker state");
const ownerDisposition = await read("research/PH00/NCVES_AUDIT032_OWNER_DISPOSITION_001.md");
assert.ok(ownerDisposition.includes("ODR-REQ-001 / Gate-08"), "Owner disposition must contain the Gate-08 decision");
assert.ok(ownerDisposition.includes("**Option A.** Canonical name remains **Independent review**"), "Validator must bind Gate-08 semantics to the recorded Owner option");
assert.ok(ownerDisposition.includes("Oracle/evaluation readiness is part of its acceptance criteria"), "Owner decision must keep Oracle/evaluation readiness as criteria");


const ownerDecisionProposal = await read("specifications/governance/NCVES_PH00_OWNER_DECISION_RECONCILIATION_PROPOSAL_Rev0.1.0_DRAFT.md");
assert.ok(ownerDecisionProposal.includes("ID intentionally NOT ALLOCATED"), "Missing methodology applicability decision must not receive an unauthorized ID");
assert.ok(ownerDecisionProposal.includes("ODR-PH00-011A") && ownerDecisionProposal.includes("ODR-PH00-011B"), "ODR-011 split candidates must be explicitly identified as placeholders");
assert.ok(ownerDecisionProposal.includes("does not close F-008"), "Owner decision proposal must preserve its non-approval status");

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
  pinned_roadmap_catalog: { phases: validPhaseIds.size, work_items: validWorkItemIds.size, gates: validGateIds.size },
  reference_integrity: "PASS",
  strict_csv_parser_self_tests: "PASS",
  illustrative_ids: ids.length,
  scope_limit: "Static integrity and structural validation only; no semantic acceptance, runtime engine or production behavior is tested."
}, null, 2) + "\n");
