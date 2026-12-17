/**
 * Kickstand v1 note validator + public-only PII screen for edge submissions.
 * Mirrors scripts/validate_v1.py & scripts/workflow.py promote.
 */

export const ISSUE_TYPE_TO_FAMILY: Record<string, string> = {
  // 1. Source & Scope
  "sibling-or-secondary-source": "source-and-scope",
  "coverage-and-reporting-bias": "source-and-scope",
  "omitted-variables": "source-and-scope",
  "access-and-api-quirks": "source-and-scope",
  // 2. Time, Releases & Series Breaks
  "series-break": "time-and-releases",
  "overlapping-periods": "time-and-releases",
  "preliminary-and-revisions": "time-and-releases",
  "schema-and-layout-drift": "time-and-releases",
  // 3. Missing Values, Suppression & Flags
  "disclosure-suppression": "missing-and-suppression",
  "sentinel-values": "missing-and-suppression",
  "quality-and-precision-flags": "missing-and-suppression",
  // 4. Parsing, Types & Identifiers
  "corrupted-identifiers": "parsing-and-types",
  "encoding-and-truncation": "parsing-and-types",
  "ambiguous-units-and-scales": "parsing-and-types",
  // 5. Rows, Duplicates & Double-Counting
  "unit-of-analysis-mismatch": "rows-and-duplicates",
  "mixed-totals-and-subtotals": "rows-and-duplicates",
  "amendments-and-duplicates": "rows-and-duplicates",
  // 6. Geography & Joins
  "geography-mismatch": "geography-and-joins",
  "boundary-and-code-changes": "geography-and-joins",
  "geocoding-and-centroids": "geography-and-joins",
  "entity-resolution": "geography-and-joins",
  // 7. Statistical Validity & Publication Safety
  "sampling-and-modeled-uncertainty": "statistics-and-safety",
  "denominator-and-eligibility": "statistics-and-safety",
  "non-additive-measures": "statistics-and-safety",
  "privacy-and-reidentification": "statistics-and-safety",
  // 8. Positive Guidance & Reference
  "better-source": "guidance-and-reference",
  "recommended-loader": "guidance-and-reference",
  "field-reference": "guidance-and-reference",
  "publisher-route": "guidance-and-reference",
};

const PII_PATTERNS: Array<[string, RegExp]> = [
  ["email_address", /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/],
  ["ssn_like", /\b\d{3}-\d{2}-\d{4}\b/],
  ["local_path", /(\/Users\/|\/home\/|\/tmp\/|C:\\Users\\|kickstand-private)/i],
];

export interface ValidationResult {
  ok: boolean;
  schema_ok: boolean;
  pii_clean: boolean;
  errors: string[];
  note_count: number;
}

export function validateV1Payload(raw: unknown): ValidationResult {
  const notes = Array.isArray(raw) ? raw : [raw];
  const errors: string[] = [];
  let piiClean = true;

  if (notes.length === 0 || notes.length > 50) {
    return { ok: false, schema_ok: false, pii_clean: true, errors: ["Expected 1–50 note objects."], note_count: notes.length };
  }

  notes.forEach((n: any, idx: number) => {
    const label = n?.id || `#${idx + 1}`;
    if (!n || typeof n !== "object") {
      errors.push(`${label}: not a JSON object`);
      return;
    }
    if ("kind" in n) {
      errors.push(`${label}: legacy Ergo 'kind' field not allowed; use family + issue_type`);
    }
    const itype = String(n.issue_type || "");
    const expectedFam = ISSUE_TYPE_TO_FAMILY[itype];
    if (!expectedFam) {
      errors.push(`${label}: unknown issue_type '${itype}'`);
    } else if (n.family !== expectedFam) {
      errors.push(`${label}: family '${n.family}' does not match issue_type '${itype}' (expected '${expectedFam}')`);
    }
    for (const req of ["observation", "action", "source_url", "retrieved"]) {
      if (!String(n[req] || "").trim()) {
        errors.push(`${label}: missing required field '${req}'`);
      }
    }
    if (n.source_url && !/^https?:\/\//i.test(String(n.source_url))) {
      errors.push(`${label}: source_url must be http(s)`);
    }
    const blob = JSON.stringify(n);
    for (const [pname, rx] of PII_PATTERNS) {
      if (rx.test(blob)) {
        piiClean = false;
        errors.push(`${label}: blocked by public-only screen (${pname})`);
      }
    }
  });

  const schemaOk = errors.filter((e) => !e.includes("public-only screen")).length === 0;
  return { ok: errors.length === 0, schema_ok: schemaOk, pii_clean: piiClean, errors, note_count: notes.length };
}
