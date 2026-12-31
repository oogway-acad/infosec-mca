# Unit 4: Database Security

## Session 1: The big picture and security requirements (4.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A DBMS is the program that stores the data and answers users' requests. Its seven security requirements are grouped by three goals: integrity, {{confidentiality}} and {{availability}}.

**2.** Complete the three kinds of integrity.

| Requirement | Means | Example or control |
|----------------------|------------------------------------------|---------------------------------|
| Physical integrity | Data survives power cut or fire | Backup + {{change log}} |
| {{Logical}} integrity | One change does not damage other fields | Roll number changed in marks too |
| Element integrity | Each single {{value}} (cell) is correct | {{Field checks}}, change log |

**3.** An audit trail records who read or changed which data, and when. A query such as "average fine" reads every record but returns {{one number}}: this is the {{pass-through}} problem.

**4.** In the `sqlite3` program, a {{CHECK}} constraint rejected the score 95, and a {{trigger}} wrote the change from 54 to 56 into the `audit` table. After the program, the audit table has {{one}} row.

**5.** Name the requirement each problem breaks. A fee of Rs −500: {{element integrity}}. A fire destroys the only copy: {{physical integrity}}. Nobody can say who changed the marks: {{auditability}}. A student logs in with a teacher's password: {{user authentication}}.

**6.** Why can a DBMS not rely only on the operating system for user authentication and access control?

::: answer 3
The DBMS runs as an ordinary program, so the OS sees the database as one file. The OS cannot control access to tables, rows or elements, or stop users combining allowed totals. The DBMS needs its own authentication and fine-grained access control.
:::

## Session 2: Reliability and integrity (4.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** In a two-phase update, the {{intent}} phase prepares everything but changes nothing permanent. Then the DBMS writes the {{commit flag}}. The commit phase makes the permanent changes. Temporary copies made in the first phase are called {{shadow}} values.

**2.** Complete the paper order: stock 107, reorder point 100, Accounts budget Rs 25,000, price Rs 350 a box, order 50 boxes.

| Step | Working |
|------|---------|
| Check stock | 107 ≥ 50 |
| T-stock | 107 − 50 = {{57}} |
| Cost | 50 × 350 = Rs {{17,500}} |
| T-budget | 25,000 − 17,500 = Rs {{7,500}} |
| T-reorder | 57 < 100, so {{yes}} |

**3.** Power fails **before** the flag: discard the shadows and repeat the {{intent}} phase. Power fails **after** the flag: repeat the {{commit}} phase. This is safe because it only {{copies}}; recalculating "stock − 50" would give stock = {{7}}.

**4.** Two clerks both read "1 seat left". {{Concurrency control}} stops this by {{locking}} the record during the read-modify-write.

**5.** A {{transaction}} makes all its statements succeed or none take effect. In the program, the Library's shipment row was removed by the {{rollback}}, and stock stayed {{57}}.

**6.** Why must the commit phase copy shadow values instead of recalculating them?

::: answer 3
The commit phase may be repeated after a failure. Copying a stored value (stock := 57) gives the same result every time. Recalculating (stock − 50) would subtract again on each repeat and corrupt the data.
:::

## Session 3: Sensitive data and the first inference attacks (4.3, 4.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Disclosure is any release of information about sensitive data, even {{partial}}. For each request, the DBMS checks that the data is available, the access is {{acceptable}} and the user is {{authentic}}.

**2.** Name the type of disclosure about Deepa's scholarship.

| Statement | Type |
|-----------|------|
| "Deepa's scholarship is Rs 4,000." | {{Exact data}} |
| "Every Everest student gets Rs 0 to Rs 5,000." | {{Bounds}} |
| "Deepa is not on the no-scholarship list." | {{Negative result}} |
| "There is a record for Deepa in the disciplinary table." | {{Existence}} |
| "Nine out of ten Everest women receive a scholarship." | {{Probable value}} |

**3.** The binary search found the salary 47,350 with {{17}} yes/no queries. Each answer is a {{bound}} that halves the range.

**4.** {{Inference}} is deriving sensitive data from non-sensitive data. A query's {{query set}} is the set of records its condition selects.

**5.** SUM(fine) for women in Kanchenjunga gives Rs {{200}}, Januka's fine: a {{direct}} attack. The mean attack: Everest 2250 × 4 = 9000, Everest men 1666.67 × 3 = {{5000}}, so Deepa's aid = {{4000}}.

**6.** How did the mean attack find Deepa's aid when both groups had 3 or more students?

::: answer 3
Mean × count gives each group's sum: 9000 for Everest and 5000 for Everest men. The two groups differ only by Deepa, so 9000 − 5000 = 4000 is her scholarship. Both queries passed the size rule.
:::

## Session 4: Trackers and controls against inference (4.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Query-set-size restriction answers only if {{n}} ≤ k ≤ {{N − n}}. With N = 10 and n = 2, sizes 2 to {{8}} are answered.

**2.** Individual tracker: C = C1 AND C2 is refused; use T = C1 AND NOT C2. Then q(C) = {{q(C1) − q(T)}}.

**3.** Complete the tracker for Januka's fine (n = 2).

| Query | Condition | Size | SUM(fine) |
|-------|-----------|------|-----------|
| q(C) | women in Kanchenjunga | 1 | refused |
| q(C1) | all women | {{4}} | {{600}} |
| q(T) | women not in Kanchenjunga | {{3}} | {{400}} |
| Result | q(C1) − q(T) | | {{200}} |

**4.** For Hari's aid, C1 = hall = 'Kanchenjunga' fails because T has size {{1}}. Choose the {{larger}} condition as C1: men (6), giving q(C) = 11000 − 9000 = {{2000}}.

**5.** {{Suppression}} refuses or removes risky answers; {{concealment}} gives answers close to the truth but not exact. Rounding to the nearest 500 makes the tracker give {{0}}, not 200.

**6.** Explain why the upper limit N − n is needed in query-set-size restriction.

::: answer 3
A query set of N − 1 records lets an attacker subtract its sum from the total of all N records. That gives the one missing record's value, so very large query sets are as dangerous as very small ones.
:::

## Session 5: Multilevel databases and the proposals (4.5, 4.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** In the exam-paper row, the code and date are U, the centre is C and the press is S, so each {{element}} needs its own label. If a record's {{key}} is above the user's clearance, the whole record is hidden.

**2.** Complete what each user sees.

| Clearance | Records seen | Press shown? |
|-----------|--------------|--------------|
| U | {{MCA154}} only | No |
| C | MCA154 and {{MCA152}} | {{No}} |
| S | Both | {{Yes}} |

**3.** {{Polyinstantiation}} means one key has several versions of a record, one per level. Refusing the C clerk's write would cause an {{existence}} disclosure.

**4.** An integrity lock is a {{keyed}} checksum over the value, its {{label}} and its position. Lowering the label to U gives "{{rejected}}". The lock protects integrity, not {{confidentiality}}.

**5.** Complete the comparison.

| Design | Main weakness |
|--------|---------------|
| Partitioning | {{Redundant copies}} |
| Trusted front end | {{Fetches then discards}} |
| Commutative filter | Relies on the {{DBMS}} |
| Views | Complex to {{maintain}} |

**6.** Why must the U user's count of papers be 1, not 2?

::: answer 2
Answering 2 would reveal that a record above U exists, an existence disclosure. The DBMS must answer from the U view only.
:::
