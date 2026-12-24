import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const fixturePath =
  "specifications/fixtures/synthetic/NCVES_THREE_FAMILY_MODEL_FIXTURES_Rev0.1.0_DRAFT.json";

const fixture = JSON.parse(await readFile(fixturePath, "utf8"));
const requiredCoreFields = fixture.common_core_fields;

assert.equal(fixture.subjects.length, 3, "Expected exactly three synthetic subjects");
assert.equal(
  new Set(fixture.subjects.map((subject) => subject.subject_family)).size,
  3,
  "Subject families must be distinct",
);

const allIds = [];
for (const subject of fixture.subjects) {
  for (const field of requiredCoreFields) {
    assert.ok(
      Object.hasOwn(subject, field),
      `Missing common core field ${field} in ${subject.subject_family}`,
    );
  }

  assert.equal(subject.session.active_subject_id, subject.subject.id);
  assert.ok(subject.extension_data && typeof subject.extension_data === "object");

  allIds.push(
    subject.project.id,
    subject.session.id,
    subject.subject.id,
    subject.source_artifact.id,
    subject.source_revision.id,
  );

  for (const item of subject.source_items) {
    assert.equal(item.source_revision_id, subject.source_revision.id);
    allIds.push(item.id);
  }

  for (const item of subject.research_items) {
    assert.ok(subject.source_items.some((source) => source.id === item.source_item_id));
    allIds.push(item.id);
  }

  for (const requirement of subject.requirements) {
    assert.ok(subject.source_items.some((source) => source.id === requirement.derived_from));
    allIds.push(requirement.id);
  }

  for (const question of subject.questions) allIds.push(question.id);

  // The fixture uses explicit placeholders, never purported cryptographic digests.
  assert.equal(
    subject.source_revision.content_digest,
    "sha256:synthetic-placeholder-not-a-real-digest",
  );
}

assert.equal(new Set(allIds).size, allIds.length, "Illustrative IDs must be unique");

process.stdout.write(
  JSON.stringify(
    {
      result: "STRUCTURAL_FIXTURE_CHECK_PASS",
      subject_count: fixture.subjects.length,
      distinct_families: 3,
      common_core_fields: requiredCoreFields.length,
      unique_illustrative_ids: allIds.length,
      scope_limit: "Structural fixture check only; not full semantic universality acceptance.",
    },
    null,
    2,
  ) + "\n",
);
