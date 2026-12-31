# Unit 4: Database Security — Summary

## Big ideas

- A secure database needs **physical, logical and element integrity**, **auditability**, **access control**, its own **user authentication**, and **availability**.
- A **two-phase update** computes shadow values, writes a **commit flag**, then **copies** the shadows; either phase can be repeated safely after a failure. Backup with a log, locking and monitors add reliability.
- Data can be disclosed without being shown: **exact data, bounds, negative result, existence, probable value**. Security costs precision.
- **Inference** turns allowed statistics into a forbidden value by arithmetic; **trackers** beat query-set-size restriction. **Suppression** refuses risky answers, **concealment** blurs them.
- A **multilevel database** labels each element and uses **polyinstantiation**; seven proposals give multilevel security with a small trusted part.

## Key terms

| Term | Meaning |
|------|---------|
| Element integrity / auditability | each value is correct / record of who read or changed what |
| Pass-through problem | a query reads many records, returns one result |
| Two-phase update / commit flag | intent phase, flag, commit phase / commit phase has started |
| Shadow value | temporary copy computed in the intent phase |
| Disclosure | any release of information about sensitive data |
| Inference / query set | sensitive data from non-sensitive data / records a condition selects |
| Query-set-size restriction | answer only if the query set size is from n to N − n |
| Tracker | condition that pads a refused query into allowed ones |
| Suppression / concealment | refuse or hide risky answers / close, inexact answers |
| Polyinstantiation | one key, several versions at different levels |
| Integrity lock | label + keyed checksum per element, checked by a trusted filter |

## Algorithms and code at a glance

- **Two-phase update (paper order):** 107 ≥ 50; T-stock = 57; cost 50 × 350 = Rs 17,500; T-budget = Rs 7,500; 57 < 100 → reorder. Flag, copy, print note, remove flag. Fail before flag → repeat intent; after → repeat commit (stock 57, not 7). Library: 17, Rs 2,000 (recalculating gives −23).
- **Binary search on bounds:** "is salary ≥ x?" halves the range; 47,350 found in 17 queries.
- **Mean attack:** 2250 × 4 − 1666.67 × 3 = 9000 − 5000 = 4000 (Deepa's aid), with both sets allowed at n = 2.
- **Individual tracker:** q(C) = q(C1) − q(T), T = C1 AND NOT C2: 600 − 400 = 200 (Januka's fine). Choose the larger condition as C1. Rounding to 500 gives 500 − 500 = 0.
- **General tracker:** q(C) = q(C OR T) + q(C OR NOT T) − q(T) − q(NOT T), T with 2n to N − 2n records: 500 + 700 − 300 − 700 = 200.
- **Integrity lock:** `hmac.new(KEY, "record|field|value|label", sha256)`; lowering the label or moving the value → rejected.

- **Multilevel proposals:** partitioning (simple; copies), encryption (hides from DBMS; slow), integrity lock (detects tampering; data in clear), trusted front end (any DBMS; fetches then discards), commutative filter (efficient; relies on DBMS), distributed database (unmodified DBMSs; copied data), views (hidden data cannot be asked about; complex).

## Mistakes to avoid

- "If the OS protects the database files, the database is secure." The OS sees one file, not tables, rows or elements.
- "A backup alone protects integrity." It loses today's changes; recovery needs backup and log.
- "If the exact value is never shown, nothing is disclosed." Bounds, negative results and existence leak too.
- "Refusing queries about fewer than n people makes statistics safe." Trackers use only allowed queries.
- "One label per table is enough." One exam row mixes U, C and S values.
- "An integrity lock keeps the data secret." It only detects change.

## Exam checklist

- I can list the seven requirements, define commit flag, inference, polyinstantiation, and tell suppression from concealment; I can classify a disclosure. *(2 marks)*
- I can trace a two-phase update through a failure, find a value with a tracker giving each query's size and answer, explain the integrity lock, and explain element labels and the \*-property problem. *(5 marks)*
- I can evaluate inference attacks and controls with the security–precision trade-off, and recommend controls and a multilevel design for a case study. *(10 marks)*
