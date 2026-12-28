# Unit 4: Database Security

## Learning objectives
By the end of this unit you will be able to:

1. List the security requirements of a database and explain each with an example. *(Remember)*
2. Explain how two-phase update, redundancy, recovery, concurrency control and monitors keep a database reliable, and trace a two-phase update through a failure. *(Apply)*
3. Identify sensitive data and classify a disclosure as exact, bounds, negative result, existence or probable value. *(Analyze)*
4. Carry out direct, indirect (sum, count, mean, median) and tracker inference attacks on a small database with sqlite3, and evaluate suppression and concealment as controls. *(Evaluate)*
5. Explain why a multilevel database needs element-level labels, and what polyinstantiation is. *(Understand)*
6. Compare partitioning, encryption, integrity lock, trusted front end, commutative filters, distributed databases and views as designs for multilevel security. *(Evaluate)*

## Before you start
- **DBMS course**: SQL `SELECT`, `WHERE`, `GROUP BY`, `COUNT`/`SUM`/`AVG`, and transactions (statements that succeed or fail together).
- **Unit 1**: confidentiality, integrity, availability.
- **Units 1 and 2**: hashes detect change; only a key holder can read encrypted data.
- **Unit 3 (models of security)**: levels unclassified < confidential < secret < top secret, and Bell-LaPadula's "no read up, no write down".

::: check
1. A transfer of Rs 1,000 crashes after A is debited but before B is credited. What should the DBMS do on restart, and which ACID property is this?
2. Under Bell-LaPadula, may a user cleared for *confidential* read a *secret* file? May a *secret* user write into a *confidential* file? Give the rule for each.
3. Write SQL for the total `salary` of the `Accounts` department in `staff(name, dept, salary)`.
:::

## The big picture
A college keeps marks, fees, scholarships and hostel fines in one database. Clerks, teachers and the statistics office each should see only part of it; the statistics office only totals and averages.

This unit asks (Figure 4.1): what must a database guarantee, how does it stay correct when the power fails, and how can people learn secrets from data they are allowed to see? The last question, **inference**, is special to databases. You will run these attacks with Python's built-in `sqlite3` module, then study designs for databases that hold data at several secrecy levels.

```mermaid
%% caption: Figure 4.1 — Concept map of Unit 4
mindmap
  root((Database security))
    Requirements
      Integrity, auditability
      Access control, authentication
      Availability
    Reliability
      Two-phase update
      Redundancy, recovery
      Concurrency, monitors
    Sensitive data
      Why sensitive
      Five kinds of disclosure
    Inference
      Direct, sum, count, mean
      Trackers
      Suppression, concealment
    Multilevel
      Element labels
      Polyinstantiation
      Partition, encrypt, lock
      Front end, filters, views
```

## 4.1 Security requirements
Suppose you build the college database. What exactly should it promise its users? "Keep the data safe" is too vague to build or test. Pfleeger gives a precise list.

::: definition
A **database** is a collection of data stored in a structured way. A **database management system (DBMS)** is the program that stores the data and answers users' requests. The **security requirements** of a database are: **physical database integrity**, **logical database integrity**, **element integrity**, **auditability**, **access control**, **user authentication** and **availability**.
:::

In plain words: the data must survive accidents, stay correct, be traceable, be shown only to the right people, and be there when needed (Figure 4.2).

```mermaid
%% caption: Figure 4.2 — Database security requirements grouped by goal
flowchart TB
  subgraph I[Integrity]
    direction LR
    P[Physical integrity] ~~~ L[Logical integrity] ~~~ E[Element integrity]
  end
  subgraph C[Confidentiality]
    direction LR
    AC[Access control] ~~~ UA[User authentication] ~~~ AU[Auditability]
  end
  subgraph A[Availability]
    direction LR
    AV[Available to authorized users]
  end
  I ~~~ C ~~~ A
```

### Integrity of the database
**Physical database integrity** means the data survives a power cut, a disk failure or a fire. The control is a **backup** (a copy stored elsewhere) plus a **change log** (every change since the backup).

**Logical database integrity** means the structure stays correct: changing one field must not damage others. Changing a student's roll number must also change it in the marks table.

**Element integrity** means each single value (an **element**, one cell of a table) is correct. It is protected by **field checks** (is the value in range and in the right format?), by access control, and by a change log that keeps old values.

### Auditability, access control and authentication
**Auditability** means the DBMS can produce an **audit trail**: a record of who read or changed which data, and when. Pfleeger notes the **pass-through problem**: a query such as "average fine" reads every record but returns one number. Logging every record makes the log huge; logging only the result hides what the query touched.

**Access control** decides who may read or change each table, row, column or element. It is harder than in an operating system: a database has millions of elements, and users can combine allowed values to learn a forbidden one (4.4).

**User authentication** proves who the user is. The DBMS runs as an ordinary program on the operating system, so it needs its own authentication, not only the OS login.

**Availability** means authorized users get the data when needed. It conflicts with integrity: while one user updates a record, others must wait.

The code below shows two of these requirements in `sqlite3`, the small database built into Python. A `CHECK` constraint does field checking, and a **trigger** (code the DBMS runs automatically when a table changes) keeps an audit trail.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE marks(roll INTEGER PRIMARY KEY,
                   subject TEXT NOT NULL,
                   score INTEGER CHECK (score BETWEEN 0 AND 60));
CREATE TABLE audit(roll INTEGER, old INTEGER, new INTEGER);
-- every change of a score is written to the audit table automatically
CREATE TRIGGER log_change AFTER UPDATE OF score ON marks
BEGIN
  INSERT INTO audit VALUES (OLD.roll, OLD.score, NEW.score);
END;
INSERT INTO marks VALUES (17, 'Information Security', 54);
""")

try:
    db.execute("UPDATE marks SET score = 95 WHERE roll = 17")   # outside 0..60
except sqlite3.IntegrityError as e:
    print("rejected:", e)

db.execute("UPDATE marks SET score = 56 WHERE roll = 17")       # a valid change
print("marks:", db.execute("SELECT * FROM marks").fetchall())
print("audit:", db.execute("SELECT * FROM audit").fetchall())
```

```text
rejected: CHECK constraint failed: score BETWEEN 0 AND 60
marks: [(17, 'Information Security', 56)]
audit: [(17, 54, 56)]
```

The impossible score 95 never reaches the table; the valid change is logged with its old and new values. A real audit trail also stores the user and time.

::: {.example title="Matching problems to requirements"}
Name the requirement each problem breaks, and a control.

1. **A clerk types a fee of Rs −500.** **Element integrity**; a field check like the `CHECK` above.
2. **A fire destroys the server and its only copy.** **Physical integrity**; off-site backup plus change log.
3. **Nobody can say who changed a student's marks.** **Auditability**; an audit trail like the trigger above.
4. **A student logs in with a teacher's password.** **User authentication**, so access control used the wrong identity; two-factor login (Unit 1).
:::

::: misconception
**"If the operating system protects the database files, the database is secure."** The OS sees one file. It cannot let a clerk read fees but not marks, or stop users combining allowed totals.
:::

::: keyidea
A secure database keeps its data physically, logically and element by element correct, records who did what, shows each user only what they may see after proving who they are, and stays available.
:::

::: check
1. Explain the difference between logical database integrity and element integrity with one example of each.
2. Why can a DBMS not rely only on the operating system for user authentication and access control?
3. What is the pass-through problem in auditing?
:::

## 4.2 Reliability and integrity
The college store has 107 boxes of A4 paper and Accounts orders 50. The DBMS must lower the stock, charge the budget, maybe reorder, and print a delivery note. What if the power fails between the first and second change?

::: definition
**Reliability** means the DBMS runs for long periods without failure; **integrity** here means the data stays correct after failures and concurrent use. A **two-phase update** makes an update safe against failure: in the **intent phase** the DBMS prepares everything but changes nothing permanent; it then writes a **commit flag**; in the **commit phase** it makes the permanent changes.
:::

In plain words: plan the change on scratch paper, put up a sign "change in progress", copy the plan into the records, take the sign down.

### Two-phase update
In Figure 4.3, intent-phase results are kept as **shadow values** (temporary copies: T-stock, T-budget).

```mermaid
%% caption: Figure 4.3 — The two-phase update
flowchart LR
  subgraph IP[Intent phase]
    direction TB
    A[Check request] --> B[Compute shadow values]
  end
  subgraph CP[Commit phase]
    direction TB
    D[Copy shadows to records] --> E[Remove commit flag]
  end
  IP --> C{{Write commit flag}} --> CP
```

The trick is that both phases can be **repeated safely**:

- Failure **before** the flag: nothing permanent changed, so discard the shadows and repeat the intent phase.
- Failure **after** the flag: the shadows are complete, so repeat the commit phase. This is safe because it only **copies** (stock := T-stock); recalculating "stock − 50" would subtract twice.

::: {.example title="Two-phase update for the paper order (adapted from Pfleeger)"}
Stock 107 boxes, reorder point 100 boxes (below this, the store orders more), Accounts budget Rs 25,000, price Rs 350 a box. Accounts orders 50 boxes.

*Intent phase*

1. Check that the commit flag is not set (no other update is half-finished).
2. Check stock: 107 ≥ 50, so the order can be met.
3. Compute T-stock = 107 − 50 = 57.
4. Compute the cost 50 × 350 = Rs 17,500 and check the budget: 25,000 ≥ 17,500. T-budget = 25,000 − 17,500 = Rs 7,500.
5. Since 57 < 100, set T-reorder = yes.

*Commit phase*

6. Write the commit flag.
7. Copy T-stock to stock (57), T-budget to budget (Rs 7,500), T-reorder to reorder (yes).
8. Print the delivery note for Accounts.
9. Remove the commit flag.

**Failure after step 4:** no flag, so repeat from step 1. **Failure after the first copy in step 7:** stock shows 57 but budget still Rs 25,000. The flag is set, so steps 7 to 9 are repeated from the shadows: stock 57 again (not 7), budget Rs 7,500.
:::

Pfleeger describes writing the flag as the last act of the intent phase; his worked example lists it as the first commit step. Either way, it is the point of no return.

::: {.try title="Your turn: the Library order"}
Next the Library (budget Rs 16,000) orders 40 boxes. Power fails in step 7, after stock is copied.

1. T-stock = 57 − 40 = ... ; the cost is 40 × 350 = ... ; T-budget = ... .
2. Is the reorder flag set? After recovery, what are the stock and budget? What would stock be if the commit phase recalculated "stock − 40" instead of copying?
:::

::: {.interactive file="two-phase-update.html"}
Load the Accounts order (50 boxes). Predict the stock and budget if the power fails right after stock is copied in the commit phase and you then press **Recover**. Then crash the page at that step and check. Next, crash before the commit flag is written and predict again.
:::

### Redundancy, recovery and concurrency
Pfleeger lists other reliability tools:

- **Error detection and correction codes**: extra bits (a parity bit, a checksum) stored with a field; an accidental change no longer matches.
- **Shadow fields**: a copy of an important field, so the old value can be restored.
- **Recovery**: restore the backup, then repeat the logged changes up to the failure.
- **Concurrency control**: two clerks both read "1 seat left" and both sell it. The DBMS **locks** the record during a read-modify-write, so the second clerk waits, then reads "0 seats".
- **Monitors**: checks on every update. A **range comparison** tests a value against limits (score 0 to 60). A **state constraint** describes a correct state of the database (every roll number in marks exists in students). A **transition constraint** describes a correct change (stock drops only when a delivery note is printed).

A modern DBMS offers this as a **transaction**: all its statements succeed or none take effect (**atomicity**). Python's `with db:` runs one:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE stock(item TEXT PRIMARY KEY, qty INTEGER CHECK (qty >= 0));
CREATE TABLE shipments(dept TEXT, item TEXT, qty INTEGER);
INSERT INTO stock VALUES ('A4 paper', 107);
""")

def order(dept, n):
    try:
        with db:   # one transaction: commit if all succeed, roll back on error
            db.execute("INSERT INTO shipments VALUES (?, 'A4 paper', ?)", (dept, n))
            db.execute("UPDATE stock SET qty = qty - ? WHERE item = 'A4 paper'", (n,))
        print(f"{dept}: shipped {n}")
    except sqlite3.IntegrityError:
        print(f"{dept}: refused, whole order rolled back")

order("Accounts", 50)
order("Library", 80)      # 57 - 80 would be negative
print("stock:", db.execute("SELECT qty FROM stock").fetchone()[0])
print("shipments:", db.execute("SELECT dept, qty FROM shipments").fetchall())
```

```text
Accounts: shipped 50
Library: refused, whole order rolled back
stock: 57
shipments: [('Accounts', 50)]
```

The Library's shipment row was already inserted when the stock update failed the `CHECK`; the rollback removed it.

::: misconception
**"A backup alone protects integrity."** Last night's backup loses today's changes. Recovery needs the backup *and* the log, and half-finished updates need two-phase update or transactions.
:::

::: keyidea
Two-phase update prepares everything first, marks the point of no return with a commit flag, and makes the commit phase a pure copy, so either phase can be repeated safely after a failure.
:::

::: check
1. Why must the commit phase copy shadow values instead of recalculating them?
2. Two clerks book the last bus seat at the same moment. Which reliability tool prevents double booking, and how?
3. Give one range comparison and one state constraint for a hostel database.
:::

## 4.3 Sensitive data
In 2000, Latanya Sweeney showed that most people in the USA can be identified from their ZIP (postal) code, gender and date of birth [verify]. None is secret, yet together they point at one person. So which data must a database protect?

::: definition
**Sensitive data** is data that should not be made public. A database with sensitive data must decide, for each request, whether to release it. **Disclosure** is any release of information about sensitive data, even partial.
:::

### What makes data sensitive
Pfleeger's reasons: **inherently sensitive** (a patient's disease); **from a sensitive source** (an informer's report); **declared sensitive** (unpublished results); **part of a sensitive attribute or record** (the salary column); and **sensitive in relation to earlier disclosed data** (a location plus a date).

For each request the DBMS weighs **availability of the data** (is it locked by an update?), **acceptability of the access** (will the answer reveal something forbidden, even indirectly?) and **assurance of authenticity** (is the user who they claim?). Figure 4.4 shows this decision.

```mermaid
%% caption: Figure 4.4 — Deciding whether to release sensitive data
flowchart LR
  R[Request] --> A{Data available?}
  A -- no --> W[Wait]
  A -- yes --> B{Access acceptable?}
  B -- no --> X[Refuse]
  B -- yes --> C{User authentic?}
  C -- no --> X
  C -- yes --> S[Release]
```

### Types of disclosure
A disclosure does not have to show the exact value.

::: definition
The five **types of disclosure** are: **exact data** (the value itself); **bounds** (the value lies between two limits); **negative result** (the value is *not* something, such as "fine is not zero"); **existence** (the fact that a record or value exists); and **probable value** (the value is likely, from statistics).
:::

Many bounds make an exact value. If a DBMS answers only "yes" or "no" to "is the salary at least x?", a program can halve the range with each answer:

```python
SECRET = 47_350            # the salary the database protects

def is_at_least(x):        # the only query allowed: "is the salary >= x?"
    return SECRET >= x

low, high, asked = 0, 100_000, 0
while low < high:          # binary search: halve the range with each answer
    mid = (low + high + 1) // 2
    asked += 1
    if is_at_least(mid):
        low = mid
    else:
        high = mid - 1
print(f"salary = {low}, found with {asked} yes/no queries")
```

```text
salary = 47350, found with 17 yes/no queries
```

Seventeen bounds give the exact salary.

### Security versus precision
A DBMS wants **precision** (release all allowed data) and **security** (release no sensitive data). Refusing everything is secure but useless; answering everything leaks. Real controls lie between and cost some precision.

::: {.example title="Classifying disclosures in the scholarship office"}
Name the type of disclosure each answer gives about Deepa's scholarship.

1. "Deepa's scholarship is Rs 4,000." **Exact data**.
2. "Every Everest hall student gets between Rs 0 and Rs 5,000." Deepa lives in Everest, so: **bounds**.
3. "Deepa is not on the list of students with no scholarship." **Negative result**: her scholarship is not zero.
4. "There is a record for Deepa in the disciplinary table." **Existence**: she has been disciplined, even with no detail shown.
5. "Nine out of ten women in Everest hall receive a scholarship." **Probable value**: Deepa probably receives one.
:::

::: misconception
**"If the exact value is never shown, nothing is disclosed."** Bounds, negative results and mere existence are disclosures too. The binary search above turns harmless yes/no answers into the exact value.
:::

::: keyidea
Data can be disclosed without being shown: bounds, negative results, existence and probable values all leak, so a DBMS must balance security against precision.
:::

::: check
1. Name the type of disclosure: "The query returned no rows for students fined more than Rs 500."
2. Explain, using the binary search output, why answering only yes/no questions does not protect a salary.
3. Why is perfect security with full precision usually impossible?
:::

## 4.4 Inference
The statistics office may ask for totals and averages, never for one student's record. Can it still learn that Januka was fined? Yes, with ordinary SQL.

::: definition
**Inference** is deriving sensitive data from non-sensitive data, usually from **statistical queries** (a count, sum or average over a group of records). A query's **query set** is the set of records its condition selects.
:::

In plain words: ask for allowed numbers, then do arithmetic.

### The sample database
Ten hostel students, with hall, scholarship (`aid`) and disciplinary `fine` in rupees. Name, gender and hall are public; `aid` and `fine` are sensitive. Run the blocks in order in one Python file; later blocks use earlier names.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE students(name TEXT, gender TEXT, hall TEXT, aid INTEGER, fine INTEGER);
INSERT INTO students VALUES
 ('Asha','F','Annapurna',5000,0),  ('Bikash','M','Everest',0,400),
 ('Chandra','M','Annapurna',3000,0), ('Deepa','F','Everest',4000,100),
 ('Eman','M','Everest',0,0),       ('Gita','F','Annapurna',0,300),
 ('Hari','M','Kanchenjunga',2000,0), ('Ishan','M','Everest',5000,0),
 ('Januka','F','Kanchenjunga',0,200), ('Kiran','M','Annapurna',1000,0);
""")
N = db.execute("SELECT COUNT(*) FROM students").fetchone()[0]

def stat(expr, where, n=0):
    """Answer, unless the query set size is outside n..N-n."""
    # teaching only: 'where' is typed by us; never paste user input into SQL text
    k = db.execute(f"SELECT COUNT(*) FROM students WHERE {where}").fetchone()[0]
    if not n <= k <= N - n:
        return f"refused (query set {k})"
    return db.execute(f"SELECT {expr} FROM students WHERE {where}").fetchone()[0]

print("N =", N)
```

```text
N = 10
```

### Direct and indirect attacks
::: definition
A **direct attack** uses a query set of one record, so the "statistic" is that record's value. An **indirect attack** combines **sums**, **counts**, **means** or **medians** to find a value no single answer shows.
:::

```python
# Direct attack: a condition that only one record satisfies
print(stat("SUM(fine)", "hall = 'Kanchenjunga' AND gender = 'F'"))
# Count attack: "how many ... were fined?" answers 0 or 1 for one person
print(stat("COUNT(*)", "hall = 'Kanchenjunga' AND gender = 'F' AND fine > 0"))
# A harmless-looking summary table of aid by hall and gender
for row in db.execute("""SELECT hall, gender, COUNT(*), SUM(aid) FROM students
                         GROUP BY hall, gender ORDER BY hall, gender"""):
    print(row)
```

```text
200
1
('Annapurna', 'F', 2, 5000)
('Annapurna', 'M', 2, 4000)
('Everest', 'F', 1, 4000)
('Everest', 'M', 3, 5000)
('Kanchenjunga', 'F', 1, 0)
('Kanchenjunga', 'M', 1, 2000)
```

The first query is a **direct attack**: only Januka is a woman in Kanchenjunga, so the group's "total fine" is her fine, Rs 200. The second is a **count attack**: a count of 1 says she was fined. The table is a **sum attack**: each cell with count 1 prints one student's scholarship.

The **mean attack** works with larger groups. Mean × count gives a sum, and two groups that differ by one person give that person's value:

```python
n = 2                                   # refuse query sets smaller than 2
avg_all, cnt_all = stat("AVG(aid)", "hall = 'Everest'", n), stat("COUNT(*)", "hall = 'Everest'", n)
avg_m, cnt_m = stat("AVG(aid)", "hall = 'Everest' AND gender = 'M'", n), stat("COUNT(*)", "hall = 'Everest' AND gender = 'M'", n)
print(f"Everest: mean {avg_all:.2f} x {cnt_all} = {avg_all * cnt_all:.0f}")
print(f"Everest men: mean {avg_m:.2f} x {cnt_m} = {avg_m * cnt_m:.0f}")
print(f"Everest women (only Deepa): {avg_all * cnt_all - avg_m * cnt_m:.0f}")
```

```text
Everest: mean 2250.00 x 4 = 9000
Everest men: mean 1666.67 x 3 = 5000
Everest women (only Deepa): 4000
```

Both query sets (4 and 3 students) passed the size rule `n = 2`, yet the difference revealed Deepa's scholarship.

A **median attack** asks for the medians of two groups that share only one record; if both medians are equal, the attacker concludes that record holds the median value. In **linear system vulnerability**, many sums over overlapping sets form equations that can be solved for single values.

### Trackers
The obvious control is to refuse tiny query sets. A **tracker** defeats it.

::: definition
**Query-set-size restriction** answers only if the query set size k satisfies n ≤ k ≤ N − n (N records, n chosen by the administrator). The upper limit matters because N − 1 records, subtracted from the total, give the missing one. A **tracker** is an extra condition T that pads a forbidden query into allowed ones.
:::

In the **individual tracker** (Figure 4.5), the target condition C picks one person and is refused. Split it as C = C1 AND C2, where C1 alone selects enough records, and use the tracker T = C1 AND NOT C2. Then

$$q(C) = q(C1) - q(T)$$

where q(X) is the answer (a sum) for condition X.

```mermaid
%% caption: Figure 4.5 — An individual tracker: two allowed queries give a refused one
flowchart LR
  Q1["q(C1): all women<br/>4 records, allowed"] --> D((subtract))
  QT["q(T): women not in<br/>Kanchenjunga, 3, allowed"] --> D
  D --> R["q(C): Januka<br/>1 record, refused"]
```

```python
C1, C2 = "gender = 'F'", "hall = 'Kanchenjunga'"
print("q(C):  ", stat("SUM(fine)", f"{C1} AND {C2}", n))          # Januka alone
q_c1 = stat("SUM(fine)", C1, n)                                  # all women
q_t = stat("SUM(fine)", f"{C1} AND NOT {C2}", n)                 # the tracker T
print("q(C1): ", q_c1, " q(T):", q_t, " q(C1) - q(T) =", q_c1 - q_t)
```

```text
q(C):   refused (query set 1)
q(C1):  600  q(T): 400  q(C1) - q(T) = 200
```

The DBMS refused the direct question but answered two padded ones: 600 − 400 = 200. A **general tracker** T, with between 2n and N − 2n records, works for *any* target: q(C) = q(C OR T) + q(C OR NOT T) − q(T) − q(NOT T). Trackers can almost always be found [verify], so size restriction alone is weak.

::: {.example title="Finding a tracker for Hari's scholarship"}
With n = 2 (sizes 2 to 8 allowed), find Hari's `aid`.

1. **Target.** C = gender = 'M' AND hall = 'Kanchenjunga': only Hari, refused.
2. **First split.** C1 = hall = 'Kanchenjunga' (size 2), T = women in Kanchenjunga (size 1): refused. This split fails.
3. **Swap.** C1 = gender = 'M' (6 men), T = men not in Kanchenjunga (5): both allowed.
4. **Compute.** q(C1) = 0 + 3000 + 0 + 2000 + 5000 + 1000 = 11000; q(T) = 0 + 3000 + 0 + 5000 + 1000 = 9000; q(C) = 11000 − 9000 = 2000.
:::

::: {.try title="Your turn: a general tracker for Januka's fine"}
Use n = 2, the target C = gender = 'F' AND hall = 'Kanchenjunga', and the general tracker T = hall = 'Annapurna' (4 records; 2n = 4 ≤ 4 ≤ N − 2n = 6).

1. Find the sizes of the query sets C OR T and C OR NOT T, and check that both are allowed. *C OR T = Januka + the four Annapurna students = 5 records...*
2. From the table, find q(C OR T), q(C OR NOT T), q(T) and q(NOT T) for `SUM(fine)`, and compute q(C).
:::

::: {.interactive file="inference-lab.html"}
Set the restriction to n = 2. Predict whether the page answers `SUM(fine)` for gender = F AND hall = Kanchenjunga. Then predict the answers for gender = F, and for gender = F AND NOT hall = Kanchenjunga, and run all three. Finally switch on rounding (the page rounds sums and averages to the nearest 500) and predict what the tracker gives now.
:::

### Controls against inference
::: definition
Pfleeger's two families of control: **suppression** refuses or removes answers that would be sensitive; **concealment** gives answers close to the truth but not exact.
:::

**Suppression** methods:

- **Query-set-size restriction**, as in `stat(..., n)`.
- **Limited response suppression** hides table cells with small counts (the **n-item k-percent rule** hides a cell if n records make up more than k percent of its total). Other cells must be hidden too, so hidden ones cannot be rebuilt from row and column totals.
- **Combined results** merges rows or columns (two halls in one row) or reports ranges (Rs 0-2,000), so no cell describes one person.
- **Query analysis** keeps each user's query history and refuses a query that would complete a disclosure. It is strong but slow, and users can share answers.

**Concealment** methods:

- **Rounding** each answer.
- **Random perturbation** adds a small random error.
- **Random sample**: answer from part of the query set only.
- **Data swapping** exchanges values between records, so totals stay right but rows are wrong.

Rounding the two tracker answers to the nearest 500:

```python
def rounded(x, step=500):              # concealment: report sums to the nearest 500
    return step * round(x / step)

print("q(C1) ->", rounded(q_c1), " q(T) ->", rounded(q_t),
      " difference ->", rounded(q_c1) - rounded(q_t))
```

```text
q(C1) -> 500  q(T) -> 500  difference -> 0
```

The tracker now gives 0, not 200, but every total is less precise, and many queries can sometimes narrow the truth. The 2020 United States census used **differential privacy**: carefully calibrated random noise, so adding or removing one person barely changes any answer.

| Control | Family | Stops | Weakness |
|---|---|---|---|
| Query-set-size restriction | Suppression | Direct attack, small groups | Trackers, mean attack |
| Limited response suppression | Suppression | Sum attack on tables | Hides useful data |
| Combined results | Suppression | Small cells | Less detail |
| Query analysis | Suppression | Trackers over time | Slow; users collude |
| Rounding | Concealment | Exact differences | Lower precision; may be narrowed |
| Random perturbation or sample | Concealment | Exact values | Answers vary; less precise |

::: misconception
**"Refusing queries about fewer than n people makes statistics safe."** The tracker used only allowed queries of 4 and 3 records.
:::

::: keyidea
Inference turns allowed statistics into forbidden values by subtraction; suppression refuses risky answers and concealment blurs them, and both trade precision for security.
:::

::: check
1. Explain why the upper limit N − n is needed in query-set-size restriction.
2. The summary table above has three cells with a count of 1. Which suppression method fixes this, and why must more cells be hidden than those three?
3. Which would you choose for a public health statistics website, suppression or concealment? Justify.
:::

## 4.5 Multilevel database
For each exam paper, the code and date are public, the exam centre is confidential, and the printing press is secret (knowing it is the first step to a leak). All sit in the *same* row. How can one database show each person only what they are cleared for?

::: definition
A **multilevel database** stores data of several sensitivity levels (for example **U** unclassified < **C** confidential < **S** secret) and shows each user only the data at or below their **clearance**. Sensitivity may differ from element to element, not only between tables or rows.
:::

### Why the label must be on each element
A normal DBMS controls whole tables, columns or rows. Pfleeger calls the multilevel need **differentiated security**: values in one record can have different levels. Problems follow:

- **Granularity**: a label on every element costs storage and checking time. A record's level is usually its key's level; an aggregate may be more sensitive than any element in it.
- **Integrity**: under Bell-LaPadula's *-property ("no write down", Unit 3), a secret user who knows a confidential value is wrong may not correct it.
- **Confidentiality**: polyinstantiation, below.

The code shows what each clearance sees. Hidden elements appear as `None`; a record whose key is above the clearance disappears.

```python
RANK = {"U": 0, "C": 1, "S": 2}         # unclassified < confidential < secret
rows = [  # every element is (value, label)
    [("MCA154", "U"), ("Bhaktapur Press", "S"), ("Balkhu", "C"), ("2027-01-10", "U")],
    [("MCA152", "C"), ("Lalitpur Press", "S"), ("Kirtipur", "C"), ("2027-01-14", "C")],
]

def view(clearance):
    """What a user with this clearance sees: hidden elements become None."""
    out = []
    for r in rows:
        if RANK[r[0][1]] > RANK[clearance]:
            continue                      # key above clearance: hide the whole record
        out.append(tuple(v if RANK[lab] <= RANK[clearance] else None for v, lab in r))
    return out

for level in "UCS":
    print(level, view(level))
```

```text
U [('MCA154', None, None, '2027-01-10')]
C [('MCA154', None, 'Balkhu', '2027-01-10'), ('MCA152', None, 'Kirtipur', '2027-01-14')]
S [('MCA154', 'Bhaktapur Press', 'Balkhu', '2027-01-10'), ('MCA152', 'Lalitpur Press', 'Kirtipur', '2027-01-14')]
```

The U user does not even learn that paper MCA152 exists; the C user sees both papers but no press.

### Polyinstantiation
The C clerk fills in the empty press of MCA154. If the DBMS refuses ("field already has a value"), the clerk learns that a secret value exists: an existence disclosure (4.3). So the DBMS keeps both versions.

::: definition
**Polyinstantiation** means that one record (one key) has several versions, one per sensitivity level, each showing the values valid at that level.
:::

```python
# a C clerk fills in the press of MCA154: stored as a second version.
# Its key gets the writer's level C, so this version stays hidden from U.
rows.append([("MCA154", "C"), ("Kathmandu Press", "C"), ("Balkhu", "C"), ("2027-01-10", "U")])
for level in "US":
    for r in view(level):
        print(level, r)
```

```text
U ('MCA154', None, None, '2027-01-10')
S ('MCA154', 'Bhaktapur Press', 'Balkhu', '2027-01-10')
S ('MCA152', 'Lalitpur Press', 'Kirtipur', '2027-01-14')
S ('MCA154', 'Kathmandu Press', 'Balkhu', '2027-01-10')
```

A polyinstantiated record gets a level at least as high as its writer's; with key label U, the U user would see MCA154 twice and learn of the hidden write. The secret user now sees two records for MCA154. Confidentiality is kept, but the key is no longer unique and users must know which version to trust. Polyinstantiation is sometimes used on purpose as a **cover story**: a believable false low value that hides the true one. Figure 4.6 summarizes who sees what.

```mermaid
%% caption: Figure 4.6 — One record, three views by clearance
flowchart LR
  R[(MCA154 record)] --> U[U user: code, date]
  R --> C[C user: + centre]
  R --> S[S user: + press]
```

::: {.example title="Reading a multilevel table"}
Using the first code output, answer as each user.

1. **U user: "How many papers?"** The U view has one record, so the answer is 1, though 2 exist. Saying 2 would reveal a C record.
2. **C user: centre of MCA152?** Key C, centre C: Kirtipur.
3. **S user: press of MCA154 after the clerk's write?** Bhaktapur Press (S) and Kathmandu Press (C); trust the higher-level value, Bhaktapur Press.
:::

::: misconception
**"One label per table is enough."** The exam row mixes U, C and S values; a table label would hide the public date from U users or show the secret press to C users.
:::

::: keyidea
A multilevel database labels each element, hides data above a user's clearance, and uses polyinstantiation so that refusing a write does not reveal a hidden value.
:::

::: check
1. Why must the U user's count of papers be 1, not 2?
2. Explain why the *-property creates an integrity problem in a multilevel database.
3. What goes wrong if the DBMS refuses the C clerk's write to the press field?
:::

## 4.6 Proposals for multilevel security
Ordinary DBMSs do not enforce element labels, and a fully trusted DBMS is costly. Can we get multilevel security from *untrusted* parts plus a small trusted part?

::: definition
A **trusted** component is one checked carefully enough to rely on it to enforce the security policy (Unit 3). An **untrusted** DBMS is an ordinary one that might leak. The **proposals for multilevel security** are: **partitioning**, **encryption**, **integrity lock**, **trusted front end**, **commutative filters**, **distributed databases** and **views**.
:::

### Separation: partitioning and encryption
**Partitioning** splits the data into one database per level. It is simple and strong, but data needed at several levels is copied (copies can disagree), and an S user must combine databases to get one record.

**Encryption** encrypts each level's data with that level's key. The DBMS must decrypt fields to compare them in a `WHERE`, which is slow. And if equal values give equal ciphertexts, a low user can insert a known value and spot its ciphertext in other records (a **chosen-plaintext attack**: the attacker chooses a value, sees its ciphertext, and looks for it elsewhere); the fix is to include the record number when encrypting each element.

### Integrity lock
::: definition
An **integrity lock** attaches to each element a **sensitivity label** and a cryptographic checksum (the lock) computed by a trusted filter over the element's value, its label and its position (record and field). An untrusted DBMS stores all three; the trusted filter recomputes the checksum on every read and rejects data whose lock does not match.
:::

Figure 4.7 shows the structure. The label must be **unforgeable**, **unique** (not movable to another element) and **concealed** (users cannot read it); the keyed checksum gives the first two. Python's `hmac` module computes a **keyed hash** (one only the key holder can compute, Unit 2):

```mermaid
%% caption: Figure 4.7 — An element under an integrity lock
flowchart LR
  subgraph EL[Stored element]
    direction LR
    V[Value] ~~~ L[Label] ~~~ K[Lock]
  end
  F[Trusted filter with key] -- computes and checks --> K
  DB[(Untrusted DBMS)] -- stores --> EL
```

```python
import hashlib
import hmac

KEY = b"known only to the trusted filter"

def lock(record, field, value, label):
    """Integrity lock: a keyed checksum over the element, its place and its label."""
    msg = f"{record}|{field}|{value}|{label}".encode()
    return hmac.new(KEY, msg, hashlib.sha256).hexdigest()[:16]

def check(record, field, value, label, stored):
    ok = hmac.compare_digest(lock(record, field, value, label), stored)
    return "accepted" if ok else "rejected: lock does not match"

stored = lock("MCA154", "press", "Bhaktapur Press", "S")
print("stored lock:", stored)
print("unchanged:     ", check("MCA154", "press", "Bhaktapur Press", "S", stored))
print("label set to U:", check("MCA154", "press", "Bhaktapur Press", "U", stored))
print("moved to MCA152:", check("MCA152", "press", "Bhaktapur Press", "S", stored))
```

```text
stored lock: 23d17b178af43744
unchanged:      accepted
label set to U: rejected: lock does not match
moved to MCA152: rejected: lock does not match
```

Lowering the label or moving the value is caught. The lock protects **integrity**, not confidentiality: the value is stored in clear, and every element needs extra storage. A variant, the **sensitivity lock**, encrypts the label with a unique record identifier, so the label cannot be read or moved either.

### Trusted front end
A **trusted front end** (or **guard**) sits between users and an untrusted DBMS (Figure 4.8). It authenticates the user, passes the query on, and returns only result elements the user is cleared for.

```mermaid
%% caption: Figure 4.8 — A trusted front end filtering results
sequenceDiagram
  participant U as User (C)
  participant F as Trusted front end
  participant D as Untrusted DBMS
  U->>F: login, query
  F->>F: authenticate, note clearance C
  F->>D: query
  D-->>F: all matching records, all levels
  F->>F: drop elements above C
  F-->>U: filtered result
```

It is wasteful: most fetched records are thrown away.

### Commutative filters
A **commutative filter** also sits between user and DBMS, but **rewrites the query** so the DBMS does most of the screening: a C user's "SELECT press WHERE paper = 'MCA154'" becomes "... AND label(press) ≤ C". The filter still checks the results at record, attribute and element level. It is more efficient than a front end, but relies on the DBMS to run the rewritten query correctly.

### Distributed databases
A trusted front end controls two or more unmodified DBMSs, one per level. It sends a low user's query to the low DBMS only; a high user's query goes to both, and the front end merges the results. Its strength is that ordinary DBMSs are used unchanged. Its weaknesses are data copied across levels and a complex front end.

### Views
A **view** (or **window**) is a subset of the database containing exactly the data a user may access, computed from the base data like `view()` in 4.5. The user queries it as if it were the whole database, so cannot even ask about hidden data. Views over element labels are complex to define and maintain.

| Design | Trusted part | Main strength | Main weakness |
|---|---|---|---|
| Partitioning | Each level's system | Simple, strong | Redundant copies |
| Encryption | Key handling | Hides data from the DBMS | Slow queries; equal values may leak |
| Integrity lock | Filter with key | Detects tampering | Data in clear; storage |
| Trusted front end | Front end | Works with any DBMS | Fetches then discards |
| Commutative filter | Filter | Efficient | Relies on DBMS |
| Distributed database | Front end | Unmodified DBMSs | Copied data; complex front end |
| Views | View definitions | Hidden data cannot be asked about | Complex to maintain |

::: {.example title="Choosing a design for the exam cell"}
The exam cell runs MySQL and cannot replace it; staff often list all papers.

1. **Partitioning?** Copies each paper's code and date into three databases. Rejected.
2. **Trusted front end?** Works with MySQL, but every list fetches the secret presses only to discard them.
3. **Commutative filter?** Works with MySQL and fetches only allowed data: better.
4. **Add integrity locks**, so a database administrator cannot quietly lower the press label.
5. **Decision:** commutative filter plus integrity locks; the filter and its key are the small trusted part.
:::

::: misconception
**"An integrity lock keeps the data secret."** It only detects changes. Confidentiality needs the trusted filter to control reads, or encryption.
:::

::: keyidea
Multilevel proposals keep the trusted part small: separate the data (partitioning, encryption), make tampering visible (integrity lock), or screen every query and result through a trusted filter or view.
:::

::: check
1. Why is a trusted front end less efficient than a commutative filter?
2. An integrity lock covers the value and the label. Why must it also cover the record and field?
3. Which design would you choose if the DBMS files might be stolen, and why?
:::

## Connections
This unit applies Unit 1's C-I-A goals to the database, reuses Unit 2's keyed hashes and encryption in the integrity lock, and applies Unit 3's Bell-LaPadula rules and small trusted parts to elements.

The syllabus also lists "Security in Network" at the end of this unit; it is taught in full in **Unit 5, Security in Networks**. A database is usually reached across a network, so it also depends on Unit 5's controls.

## Summary
- A secure database needs physical, logical and element integrity, auditability, access control, its own user authentication, and availability.
- Two-phase update computes shadow values, writes a commit flag, then copies the shadows; either phase can be safely repeated after a failure.
- Error codes, shadow fields, backup with a log, locking and monitors also keep a database reliable.
- Data can be disclosed as exact data, bounds, negative result, existence or probable value; a DBMS must balance security against precision.
- Inference derives sensitive values from allowed statistics through direct, sum, count and mean attacks, and trackers defeat query-set-size restriction.
- Suppression refuses or hides risky answers; concealment (rounding, perturbation, sampling, swapping) blurs them; both cost precision.
- A multilevel database labels each element and uses polyinstantiation so that a refused write does not reveal a hidden value.
- Partitioning, encryption, integrity lock, trusted front end, commutative filters, distributed databases and views give multilevel security with a small trusted part, each with its own cost.

## Key terms
| Term | Meaning |
|---|---|
| Element integrity | Each single value in the database is correct |
| Auditability | The DBMS can record who read or changed which data, and when |
| Pass-through problem | A query reads many records but returns one result, so auditing it is hard |
| Two-phase update | Prepare in an intent phase, write a commit flag, then copy in a commit phase |
| Commit flag | A marker showing that the commit phase has started |
| Shadow value | A temporary copy computed in the intent phase |
| State constraint | A rule every correct state of the database must satisfy |
| Transition constraint | A rule every correct change of the database must satisfy |
| Sensitive data | Data that should not be made public |
| Disclosure | Any release of information about sensitive data, exact or partial |
| Inference | Deriving sensitive data from non-sensitive data |
| Query set | The set of records a query's condition selects |
| Query-set-size restriction | Answer only if the query set size is from n to N − n |
| Tracker | An extra condition that pads a refused query into allowed ones |
| Suppression | Refusing or hiding answers that would be sensitive |
| Concealment | Giving close but inexact answers |
| Polyinstantiation | One key with several versions of a record at different levels |
| Integrity lock | A sensitivity label plus a keyed checksum on each element, checked by a trusted filter |

## Practice questions

### Short answer
**Q1.** List the security requirements of a database. *[2 marks · Remember]*

**Q2.** What is a commit flag in a two-phase update? *[2 marks · Remember]*

**Q3.** Define inference in a database with an example. *[2 marks · Understand]*

**Q4.** Name the type of disclosure: "Januka's name does not appear in the list of students with no fine." *[2 marks · Apply]*

**Q5.** Define polyinstantiation. *[2 marks · Remember]*

**Q6.** Distinguish suppression from concealment. *[2 marks · Understand]*

### Medium answer
**Q7.** Explain the two-phase update with an example, and show what happens if the system fails during each phase. *[5 marks · Apply]*

**Q8.** Using the hostel table of this unit and n = 2, show how an individual tracker finds Deepa's fine. Give each query, its query set size and its answer. *[5 marks · Apply]*

**Q9.** Explain the integrity lock. What properties must its checksum have, and how does it use the keyed hash of Unit 2? *[5 marks · Understand]* *(links Unit 2)*

**Q10.** Explain why a multilevel database needs labels on each element, and how the Bell-LaPadula *-property creates an integrity problem in it. *[5 marks · Analyze]* *(links Unit 3)*

### Long answer
**Q11.** What is inference? Explain direct, indirect (sum, count, mean) and tracker attacks, and evaluate the controls against inference, including the trade-off between security and precision. *[10 marks · Evaluate]*

**Q12.** *Case study.* A district health office in Nepal keeps patient records (name, ward, age group, disease, cost) in MySQL. Doctors need full records; the public health team needs ward statistics; a research partner wants disease by ward and age group; HIV status must be secret even from most doctors. Identify the requirements at risk and the inference risks, and recommend controls and a multilevel design, with reasons. *[10 marks · Evaluate]* *(links Unit 1)*

## Answers

### Before you start
1. The DBMS must undo the debit from A (roll back) because the transaction did not finish, so either both changes happen or neither does. This is **atomicity**.
2. No: the simple security property ("no read up") stops a confidential user reading secret data. No: the *-property ("no write down") stops a secret user writing into a confidential file, because secret data could leak down.
3. `SELECT SUM(salary) FROM staff WHERE dept = 'Accounts';`

### 4.1 Security requirements
1. Logical integrity is about the structure: changing one field must not damage others, for example changing a roll number in the students table without changing it in the marks table. Element integrity is about each single value being correct, for example a score of 95 out of 60 is an element integrity error.
2. The DBMS runs as an ordinary program, so the OS sees the database as one file. The OS cannot control access to individual tables, rows or elements, or recognize inference. The DBMS therefore needs its own authentication and fine-grained access control.
3. A query such as an average reads (passes through) many records but returns one number. If the audit trail logs every record read, it becomes huge; if it logs only the result, it hides which data the user's query touched.

### 4.2 Reliability and integrity
1. The commit phase may be repeated after a failure. Copying a stored value (stock := 57) gives the same result every time. Recalculating (stock − 50) would subtract again on each repeat and corrupt the data.
2. Concurrency control by locking: the first clerk's read-modify-write locks the seat record; the second clerk waits, then reads that 0 seats are left.
3. Range comparison: a fine must be from Rs 0 to Rs 5,000. State constraint: every student in the fines table must exist in the students table (or: no room has more students than beds).

**Your turn:** T-stock = 57 − 40 = 17. Cost = 40 × 350 = Rs 14,000. T-budget = 16,000 − 14,000 = Rs 2,000. Since 17 < 100, the reorder flag is set. The commit flag was set, so recovery repeats the commit phase from the shadow values: stock = 17, budget = Rs 2,000. If the commit phase recalculated "stock − 40" on the repeat, stock would become 17 − 40 = −23, which is impossible.

### 4.3 Sensitive data
1. Negative result (no student in that group was fined more than Rs 500). It may also be read as a bound (all fines are at most Rs 500).
2. Each yes/no answer is a bound that halves the possible range. The program needed only 17 answers to narrow 0 to 100,000 down to the exact salary of 47,350. Many safe-looking bounds together give exact data.
3. Precision means releasing all allowed data; security means releasing no sensitive data. Allowed data can be combined to infer sensitive data, so a fully precise DBMS leaks, and a fully secure DBMS must refuse or blur some allowed answers.

### 4.4 Inference
1. A query set of N − 1 records lets an attacker subtract its sum from the total of all N records, which gives the one missing record's value. So very large query sets are as dangerous as very small ones.
2. Limited response (cell) suppression hides cells with small counts. Hiding only those three is not enough, because a hidden cell can be computed from the row and column totals; more cells must be hidden too. This is still limited response suppression; combining rows or columns is an alternative.
3. Concealment, such as rounding or random perturbation. A public site must answer many queries, and users can combine them; suppression alone is beaten by trackers. Concealment keeps statistics useful at ward or district level while stopping exact differences. (Suppression of tiny cells may be added as well.)

**Your turn:** C OR T = Januka + Asha, Chandra, Gita, Kiran = 5 records; C OR NOT T = all six students not in Annapurna (Januka is already among them) = 6 records. Both are in 2 to 8, so both are answered. q(C OR T) = 200 + 0 + 0 + 300 + 0 = 500. q(C OR NOT T) = Bikash 400 + Deepa 100 + Eman 0 + Hari 0 + Ishan 0 + Januka 200 = 700. q(T) = 300 and q(NOT T) = 700. q(C) = 500 + 700 − 300 − 700 = 200, Januka's fine.

### 4.5 Multilevel database
1. Answering 2 would reveal that a record above U exists (an existence disclosure). The DBMS must answer from the U view only.
2. The *-property forbids a secret user from writing into confidential data. If the secret user knows a confidential value is wrong, they cannot correct it, so the low data stays wrong. Allowing the correction would let secret knowledge flow down.
3. The refusal tells the clerk that a hidden, higher-level value exists for that field: an existence disclosure. The DBMS avoids this by accepting the write as a new C-level version (polyinstantiation).

### 4.6 Proposals for multilevel security
1. A trusted front end receives every matching record at every level from the DBMS and discards those above the user's clearance. A commutative filter rewrites the query so that the DBMS returns only allowed data, so far less data is fetched and thrown away.
2. Otherwise an attacker inside the DBMS could copy a valid value, label and lock from one record into another record or field, and the lock would still match. Including the position makes each lock unique to its place.
3. Encryption (with keys per level and position included). Stolen files show only ciphertext to anyone without the keys; an integrity lock would only detect changes, and the values would be readable in clear.

### Practice questions
**Q1.** Physical database integrity, logical database integrity, element integrity, auditability, access control, user authentication and availability.

**Q2.** A commit flag is a marker written at the end of the intent phase. It shows that all shadow values are ready and the commit phase has started. After a failure, if the flag is set, the DBMS repeats the commit phase; if not, it repeats the intent phase.

**Q3.** Inference is deriving sensitive data from non-sensitive data, usually by combining statistical answers. Example: the total fine of "women in Kanchenjunga hall" is Rs 200, but only Januka matches, so this is her fine.

**Q4.** Negative result: it tells us Januka's fine is not zero, without giving its value.

**Q5.** Polyinstantiation means one key has several versions of a record, one per sensitivity level, each with the values valid at that level. It arises when a low user writes a field that already has a hidden higher value.

**Q6.** Suppression refuses an answer or hides data that would be sensitive, for example query-set-size restriction or hiding small table cells. Concealment gives an answer close to the true one but not exact, for example rounding or random perturbation.

**Q7.** Marking points:

- Intent phase: checks and shadow values, nothing permanent changed (1 mark)
- Commit flag as the point of no return (1 mark)
- Commit phase copies shadows, then removes the flag (1 mark)
- Failure before the flag: repeat intent phase; after the flag: repeat commit phase (1 mark)
- A worked example with values (1 mark)

Model answer: A two-phase update makes an update safe if the system fails part-way. In the **intent phase** the DBMS checks the request and computes all the new values as shadow values, but changes nothing permanent. Then it writes a **commit flag**. In the **commit phase** it copies each shadow value into the real record, and finally removes the flag. Example: the store has 107 boxes of paper, the reorder point is 100, and Accounts, with a budget of Rs 25,000, orders 50 boxes at Rs 350. Intent phase: 107 ≥ 50, so T-stock = 57; cost 17,500 ≤ 25,000, so T-budget = Rs 7,500; 57 < 100, so T-reorder = yes. The DBMS writes the commit flag, copies 57, Rs 7,500 and yes into the records, prints the delivery note and removes the flag. If the system fails **during the intent phase**, no flag is set and nothing permanent has changed, so the DBMS discards the shadows and repeats the intent phase. If it fails **during the commit phase**, the flag is set and the shadows are complete, so the DBMS repeats the commit phase from the start. Because the commit phase only copies values, repeating it gives the same correct result: stock 57, not 7. The commit flag is therefore the point of no return: before it, the update can be abandoned without trace; after it, the update must be completed. This is why a crash never leaves stock lowered but the budget unchanged.

**Q8.** Marking points:

- Target condition and why it is refused (1 mark)
- Correct choice of C1 and the tracker T, with sizes (2 marks)
- Answers and subtraction (1 mark)
- Conclusion about size restriction (1 mark)

Model answer: With n = 2 and N = 10, only query sets of size 2 to 8 are answered. Deepa is the only woman in Everest hall, so the target C = gender = 'F' AND hall = 'Everest' has size 1 and is refused. Split C into C1 = gender = 'F' and C2 = hall = 'Everest'. C1 (Asha, Deepa, Gita, Januka) has size 4, so it is allowed: SUM(fine) = 0 + 100 + 300 + 200 = 600. The tracker T = C1 AND NOT C2 = women not in Everest (Asha, Gita, Januka) has size 3, also allowed: SUM(fine) = 0 + 300 + 200 = 500. Then q(C) = q(C1) − q(T) = 600 − 500 = 100. Deepa's fine is Rs 100. The DBMS refused the direct question but answered two padded ones, so query-set-size restriction alone does not stop inference. A general tracker gives the same result: with T = hall = 'Annapurna' (4 records), q(C OR T) = 400 and q(C OR NOT T) = 700, q(T) = 300 and q(NOT T) = 700, so q(C) = 400 + 700 − 300 − 700 = 100. The attacker therefore always has an alternative if one split fails. The upper limit N − n does not help either: every query above has between 3 and 6 records, well inside the allowed range. Only controls such as query analysis or rounding the answers would stop this attack, and both cost precision.

**Q9.** Marking points:

- Each element stored with a sensitivity label and a lock (1 mark)
- Lock is a keyed checksum over value, label and position, computed by a trusted filter (1 mark)
- Label properties: unforgeable, unique, concealed (2 marks)
- Link to keyed hash, and limitation (data in clear) (1 mark)

Model answer: The integrity lock lets an untrusted DBMS store multilevel data. Every element is stored as three parts: the value, its sensitivity label, and a lock. The lock is a cryptographic checksum computed by a trusted filter over the value, the label and the element's position (record and field). On every read, the filter recomputes the checksum and rejects the element if it does not match. The label must be **unforgeable** (only the filter can make a matching lock, so lowering S to U is detected), **unique** (the lock covers the position, so it cannot be copied into another record) and **concealed**, which the sensitivity lock variant below provides. The keyed hash of Unit 2 (HMAC) gives exactly this: without the key nobody can compute a matching value, and any change in value, label or position changes the result. This is what lets the DBMS itself stay untrusted: even a database administrator who edits the files directly cannot produce a matching lock. In this unit's Python example, lowering the label to U and moving the value to MCA152 were both rejected. The integrity lock protects integrity only: the value is stored in clear, so it does not keep data secret from someone who reads the files. Every element also needs extra storage for its label and lock, and every read costs a checksum computation. The sensitivity lock variant encrypts the label with a unique record identifier, so the label cannot be read or moved either.

**Q10.** Marking points:

- Differentiated security: elements in one record can have different levels, with an example (2 marks)
- Granularity cost; record level from the key (1 mark)
- *-property and the integrity problem (2 marks)

Model answer: In a multilevel database, sensitivity differs not only between tables but within one record. In the exam table, the paper code and date are unclassified, the exam centre is confidential and the printing press is secret. A label per table or row would either hide the public date from U users or show the secret press to C users, so each element needs its own label. This costs storage and checking time, and the level of a whole record is usually taken from its key. The Bell-LaPadula *-property ("no write down", Unit 3) stops a secret user from writing into confidential data, so that secret information cannot leak downward. In a database this causes an integrity problem: if a secret user knows that a confidential value is wrong, they are not allowed to correct it. The low data stays wrong unless a properly cleared low user fixes it. Allowing the correction would leak secret knowledge downward, because the change itself carries information. So a multilevel database must trade integrity against confidentiality. Confidentiality causes a second problem, **polyinstantiation**: if a confidential clerk writes into a field that already holds a secret value, refusing the write would reveal that the hidden value exists. The DBMS therefore stores a second, confidential version of the record, so one key now has two versions and users must know which to trust.

**Q11.** Marking points:

- Definition of inference and query set (1 mark)
- Direct attack with example (1 mark)
- Sum, count, mean and median attacks and linear system vulnerability, with examples (2 marks)
- Tracker attack and why it beats size restriction (2 marks)
- Suppression controls (1.5 marks) and concealment controls (1.5 marks)
- Evaluation: security versus precision, no single perfect control (1 mark)

Model answer: **Inference** is deriving sensitive data from non-sensitive data. Users may see statistics (counts, sums, means) over a **query set**, the records a query selects, but by combining them they can find individual values.

A **direct attack** uses a condition that only one record satisfies. In the hostel table, SUM(fine) for women in Kanchenjunga hall returns Rs 200, which is Januka's own fine. **Indirect attacks** combine statistics. A **sum attack** reads a published table: a cell of aid by hall and gender with a count of 1 shows one student's scholarship. A **count attack** asks how many students in a one-person group were fined; the answer 1 reveals that Januka was fined. A **mean attack** uses mean × count = sum: the mean aid of Everest hall (2,250 over 4 students = 9,000) minus that of Everest men (1,666.67 over 3 = 5,000) gives Deepa's Rs 4,000, although both groups are larger than one. A **median attack** compares the medians of two groups that share one record: if both medians are equal, that record holds the median value. **Linear system vulnerability** goes further: many sums over overlapping sets form equations that can be solved for single values.

The obvious control, **query-set-size restriction**, answers only if the query set size is from n to N − n. A **tracker** defeats it. To find q(C) for C = C1 AND C2, the attacker asks q(C1) and q(T) for T = C1 AND NOT C2, both of allowed size, and subtracts: 600 − 400 = 200 gives Januka's fine with n = 2. A general tracker works for any target, and trackers are usually easy to find.

**Controls.** *Suppression* refuses or hides risky answers: size restriction; limited response suppression of small table cells, plus extra cells so totals cannot rebuild them; combined results, which merge rows or columns or report ranges; and query analysis, which tracks each user's history but is slow and fails if users share answers. Limited response suppression often uses the **n-item k-percent rule**: hide a cell if n records make up more than k percent of its total. With n = 1 and k = 50, the Everest-women aid cell (one student, Rs 4,000) is hidden, and so is the Annapurna-women cell: it has two students, but its total of Rs 5,000 is all Asha's. *Concealment* gives close but inexact answers: rounding (the tracker gave 500 − 500 = 0 instead of 200), random perturbation, random samples, and data swapping.

**Evaluation.** Every control loses some **precision**: refusing or blurring answers also hides useful statistics. Size restriction alone is weak against trackers and mean attacks; query analysis is strong but costly; concealment is practical for large public statistics but can sometimes be narrowed by many queries. A good design combines suppression of tiny groups with concealment and accepts some loss of precision for security. Modern statistical agencies go further with differential privacy, which adds calibrated noise so that no single person changes any answer much.

**Q12.** Marking points:

- Requirements at risk: confidentiality of disease and HIV status, element integrity of costs, auditability, authentication of doctors (2 marks)
- Inference risks in the research table: small cells, count and sum attacks, trackers (2 marks)
- Inference controls: limited response suppression or combined results, rounding or perturbation, size restriction (2 marks)
- Multilevel design: element labels, HIV status at a higher level, choice among the designs (including distributed database) with reason (3 marks)
- Justification of trade-offs (1 mark)

Model answer: **Requirements at risk.** Confidentiality of disease, treatment and especially HIV status (inherently sensitive data). Element integrity of treatment costs and diagnoses, protected by field checks and two-phase update or transactions. Auditability: an audit trail of who read which patient's record, so misuse by staff can be traced. User authentication: the DBMS must verify each doctor itself, not rely only on the OS login. Availability: doctors need records in emergencies, so backup with a change log is required.

**Inference risks.** A table of disease by ward and age group will have many small cells, for example one patient aged 60+ in a small ward with a rare disease. A count of 1 is a count attack: it reveals that a known neighbour has that disease. For example, suppose ward 3 has one TB patient aged 60+ costing Rs 18,000 and four diabetes patients costing Rs 22,000, with a row total of Rs 40,000. Hiding only the TB cell is not enough: 40,000 − 22,000 = 18,000 rebuilds it, so a second cell in that row (and one in the TB column) must be hidden too, or the age groups merged (combined results). Sums of treatment cost in a one-person cell reveal that patient's cost. If the public health team can ask its own statistical queries, a tracker (padding a refused query with an allowed condition) can rebuild one patient's data even if tiny query sets are refused.

**Inference controls.** For the published research table: limited response suppression of cells with small counts, plus extra hidden cells so the hidden ones cannot be rebuilt from totals; and rounding of counts and costs. For the public health team's queries: query-set-size restriction (n to N − n) together with concealment such as rounding or random perturbation, because size restriction alone is beaten by trackers. This loses some precision at ward level, which is acceptable for public health planning.

**Multilevel design.** Label each element: ward and age group low, disease and cost confidential, HIV status secret. Only specially cleared doctors see HIV status; others see the record without it, and polyinstantiation avoids revealing that a hidden value exists. Since the office already uses MySQL and cannot build a trusted DBMS, use a **commutative filter** as the small trusted part, so MySQL does most of the screening efficiently, and add an **integrity lock** on labelled elements so an administrator cannot quietly lower the HIV label. If the database files might leave the office (backups, a laptop), add **encryption** of the secret level with its own key. Other options are weaker here: **partitioning** or a **distributed database** (one unmodified MySQL per level behind a trusted front end) would copy ward and age data into each level's database, and a plain **trusted front end** would fetch HIV status for every query only to discard it. This keeps the trusted part small, protects the most sensitive field most strongly, and keeps the data useful for doctors and researchers.

## Further reading
- Charles P. Pfleeger, *Security in Computing* (Pearson Education): the main text for this unit, following the syllabus wording: database security requirements, reliability and integrity, sensitive data, inference, multilevel databases and proposals for multilevel security.
- Matt Bishop, *Computer Security: Art and Science* (Addison-Wesley): a more formal treatment of multilevel security models, which underlie multilevel databases.
- Michael E. Whitman and Herbert J. Mattord, *Principles of Information Security*, 4th edition (Thomson/Course Technology, 2012): backup, recovery and the protection of data as an organizational asset.
- Mark Stamp, *Information Security: Principles and Practice* (Wiley): inference control and multilevel security from a practical viewpoint.
