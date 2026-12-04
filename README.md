
<div align="center">

# 🏦 LEDGER

### Transaction Integrity Engine

**Software Engineering · Python · Financial Systems**

*An experimental desktop application focused on financial correctness, accounting consistency, transactional persistence, and reliable software design.*

![Status](https://img.shields.io/badge/Status-In_Development-2563EB?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/PySide6-6.12-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Persistence-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-74_Passing-16A34A?style=for-the-badge&logo=pytest&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

---

`CORRECTNESS` → `CONSISTENCY` → `RELIABILITY` → `VERIFICATION`

</div>

---

## 📖 Overview

**LEDGER** is an experimental financial transaction engine developed in Python with a desktop interface built using PySide6.

The project investigates an important software engineering problem:

**How can financial operations remain correct and consistent when multiple accounting records must be processed together?**

LEDGER is not intended to replicate a complete banking platform.

Instead, it focuses on the engineering principles behind dependable transactional software:

- Financial domain modeling
- Double-entry bookkeeping
- Exact monetary representation
- Immutable domain objects
- Explicit validation rules
- SQLite persistence
- Atomic database operations
- Transaction rollback
- Automated testing
- Modular software architecture
- Desktop application development
- Maintainable Python code

The project is developed incrementally.

Features are implemented, tested, and documented as the architecture evolves.

> **Project scope:** LEDGER is an educational and experimental software engineering project. It does not process real money, connect to banking institutions, or provide banking or financial services.

---

## 🎯 Engineering Objectives

LEDGER explores several engineering objectives.

| Objective | Description |
|---|---|
| Correctness | Validate financial operations against explicit business rules |
| Accounting consistency | Require balanced debit and credit entries |
| Precision | Represent monetary values without binary floating-point arithmetic |
| Immutability | Protect validated domain objects from ordinary reassignment |
| Persistence | Store accounting records in a relational database |
| Atomicity | Commit related database changes together or roll them back |
| Integrity | Detect invalid or inconsistent accounting records |
| Testability | Verify expected behavior using automated tests |
| Maintainability | Separate responsibilities into architectural layers |
| Reliability | Handle failures without silently accepting partial operations |
| Security | Minimize unsafe operations and validate untrusted inputs |

Additional objectives include concurrency testing, idempotent transaction processing, stronger database integrity guarantees, and optional local AI assistance.

These objectives are not all complete.

---

## 🧠 The Engineering Problem

Consider two simulated accounts:

| Account | Initial Balance |
|---|---:|
| Account A | 1,000.00 |
| Account B | 500.00 |

A simulated transfer of 200.00 from Account A to Account B should produce:

| Account | Final Balance |
|---|---:|
| Account A | 800.00 |
| Account B | 700.00 |

The combined balance must remain unchanged.

However, financial correctness requires more than performing arithmetic.

A reliable system must consider questions such as:

- What happens if an operation fails halfway through?
- Can a transaction be partially persisted?
- What happens if a referenced account does not exist?
- Can the same transaction be recorded twice?
- What happens when two operations execute concurrently?
- How should invalid monetary amounts be rejected?
- Can corrupted accounting records be detected?
- How can financial values be stored without floating-point errors?
- How can the system recover after unexpected failures?

LEDGER uses these questions to guide its architecture and testing.

The current implementation provides foundational accounting models, SQLite persistence, atomic journal writes, transaction retrieval, and automated integrity tests.

Concurrency handling and complete failure-recovery guarantees remain future work.

---

## ⚖️ Double-Entry Bookkeeping

LEDGER uses double-entry bookkeeping principles.

Each valid journal transaction must contain at least two entries and satisfy this invariant:

**Total Debits = Total Credits**

Example:

| Account | Debit | Credit |
|---|---:|---:|
| Cash | 100.00 | — |
| Capital | — | 100.00 |
| **Total** | **100.00** | **100.00** |

This example represents a simulated capital contribution.

An operation containing a debit of 100.00 and a credit of 90.00 is invalid.

The `JournalTransaction` domain model rejects unbalanced transactions.

The persistence layer stores journal entries in SQLite, while the reading layer reconstructs domain objects and validates their consistency.

**Important limitation:** SQLite does not independently enforce the complete debit-credit balance invariant in the current schema.

The system therefore relies on validated application paths and domain reconstruction. Direct database modifications can bypass some domain rules.

---

## 🏗️ Software Architecture

LEDGER uses a modular, layered architecture.

The project separates:

1. Domain logic
2. Application use cases
3. Infrastructure
4. Desktop presentation

### Project Structure

```text
ledger/
├── main.py
├── pyproject.toml
├── README.md
├── LICENSE
├── .gitignore
│
├── src/
│   └── ledger/
│       ├── __init__.py
│       │
│       ├── domain/
│       │   ├── __init__.py
│       │   ├── money.py
│       │   ├── account.py
│       │   ├── journal_entry.py
│       │   └── journal_transaction.py
│       │
│       ├── application/
│       │   ├── __init__.py
│       │   └── record_transaction.py
│       │
│       ├── infrastructure/
│       │   ├── __init__.py
│       │   ├── database.py
│       │   ├── schema.py
│       │   ├── journal_repository.py
│       │   └── journal_reader.py
│       │
│       └── presentation/
│           ├── __init__.py
│           └── desktop/
│               ├── __init__.py
│               └── main_window.py
│
└── tests/
    ├── test_money.py
    ├── test_account.py
    ├── test_journal_entry.py
    ├── test_journal_transaction.py
    ├── test_database.py
    ├── test_schema.py
    ├── test_journal_repository.py
    └── test_journal_reader.py
```

The structure above reflects the current local development state. Some recent application and presentation changes may not yet be committed to Git.

### Architecture Responsibilities

| Layer | Responsibility | Current Status |
|---|---|---|
| Domain | Monetary values, accounts, entries, accounting invariants | Initial implementation complete |
| Application | Coordinate use cases and operations | Initial implementation |
| Infrastructure | SQLite connections, schema, journal persistence and retrieval | Implemented and tested initially |
| Presentation | Desktop graphical interface using PySide6 | Dashboard preview implemented |

### Dependency Direction

The domain layer does not depend on the desktop interface or SQLite.

The infrastructure layer handles database operations.

The presentation layer is responsible for the user interface.

The application layer coordinates operations.

The current application use case calls the concrete persistence implementation directly.

Introducing repository interfaces and dependency injection remains a possible future refactoring.

The architecture is intentionally evolving rather than being presented as a completed Clean Architecture implementation.

---

## 🧩 Financial Domain Models

### Money

The `Money` value object represents monetary amounts using Python's `Decimal` type.

Implemented behavior:

- Immutable dataclass
- Exact decimal representation
- Rejection of floating-point inputs
- Rejection of `NaN`
- Rejection of infinite values
- Maximum of two decimal places
- Support for zero and negative values at the value-object level

Example:

```python
from decimal import Decimal

from ledger.domain.money import Money

amount = Money(Decimal("125.50"))
```

Using `Decimal` prevents the binary floating-point representation problems associated with ordinary Python `float` values.

The current model assumes a two-decimal-place monetary context and is primarily designed around Brazilian reais.

Explicit currency identifiers, conversion rules, and advanced rounding policies are not yet implemented.

### Account

The `Account` model represents an accounting account.

Each account contains:

- UUID identifier
- Name
- Account classification

Supported classifications:

- Asset
- Liability
- Equity
- Revenue
- Expense

Account objects are immutable.

The domain model does not maintain an independently mutable balance field.

Future account balances are intended to be derived from accounting entries using explicitly defined accounting rules.

### JournalEntry

The `JournalEntry` model represents an individual accounting entry.

Each entry contains:

- Account identifier
- Monetary amount
- Entry classification

Supported entry classifications:

- Debit
- Credit

Every journal entry must have a strictly positive monetary amount.

### JournalTransaction

The `JournalTransaction` model groups multiple journal entries into a single validated operation.

Implemented validation rules include:

- UUID transaction identifier
- Immutable tuple of entries
- At least two entries
- Valid journal entry objects
- Equal total debit and credit amounts

Unbalanced transactions are rejected.

These rules are applied when journal transactions are constructed in memory and when stored transactions are reconstructed by the reading layer.

---

## 🗄️ SQLite Persistence

LEDGER uses SQLite as its initial relational database.

The database infrastructure is implemented using Python's standard `sqlite3` module.

### Database Connection

The `connect_database()` function provides a centralized database connection mechanism.

Its current behavior includes:

- Filesystem path validation
- SQLite connection creation
- Foreign-key enforcement
- Explicit transaction management
- Connection cleanup when initialization fails

The application does not currently implement database encryption.

### Database Schema

The SQLite schema contains three principal tables:

| Table | Purpose |
|---|---|
| `accounts` | Accounting account records |
| `journal_transactions` | Journal transaction identifiers |
| `journal_entries` | Debit and credit accounting entries |

The schema uses:

- Primary keys
- Foreign keys
- Referential integrity constraints
- `CHECK` constraints
- SQLite `STRICT` tables
- Indexes for journal queries

The journal entry table stores monetary amounts as integer cents.

For example:

```text
10.50 BRL → 1050 cents
```

This avoids storing accounting amounts as floating-point values in SQLite.

Database migrations and schema versioning are not yet implemented.

### JournalRepository

The `journal_repository.py` module implements transaction persistence through:

```python
save_journal_transaction(
    database_path,
    transaction,
)
```

The function:

1. Accepts a validated `JournalTransaction`.
2. Opens a database connection.
3. Inserts the transaction identifier.
4. Inserts its journal entries.
5. Commits all database changes when successful.
6. Rolls back pending changes when an exception occurs.
7. Closes the database connection.

SQL statements use parameterized placeholders.

The current implementation rejects duplicate transaction identifiers through database uniqueness constraints.

**Duplicate rejection is not equivalent to idempotent request processing.**

Idempotency remains a planned feature.

### JournalReader

The `journal_reader.py` module implements transaction retrieval:

```python
get_journal_transaction(
    database_path,
    transaction_id,
)
```

The function:

- Retrieves a journal transaction by UUID
- Loads its accounting entries
- Converts stored integer cents into `Decimal` monetary amounts
- Reconstructs domain objects
- Revalidates the transaction's accounting balance
- Returns `None` when the requested transaction is absent

The reading layer is designed to reject inconsistent accounting records rather than return an invalid `JournalTransaction`.

Additional tests for malformed database values and concurrent modifications are still required.

### Current Persistence Limitations

The implementation does not yet provide:

- Database encryption
- Schema migration management
- Fully database-enforced double-entry balancing
- Idempotent operation processing
- Comprehensive concurrency handling
- Production-grade backup and recovery
- Complete auditing and tamper detection
- Secure management of persistent database locations

These capabilities require further design, implementation, and verification.

---

## ⚙️ Application Layer

LEDGER has begun implementing application-level use cases.

### RecordTransaction

The `record_transaction.py` module introduces:

```python
record_transaction(
    database_path,
    transaction,
)
```

This function coordinates the recording of a validated journal transaction.

It delegates database operations to the infrastructure layer instead of duplicating SQL logic.

At present, this is a minimal application use case.

Future improvements may include:

- Application-specific error handling
- Repository interfaces
- Transaction orchestration
- Input command objects
- Dependency injection
- Structured application responses
- Additional unit tests for use cases

The desktop interface is not yet connected to this use case.

---

## 🖥️ Desktop Application

LEDGER uses **PySide6**, the official Qt for Python bindings, for its desktop interface.

The current application includes a preliminary dark-themed Dashboard.

### Implemented Visual Components

- Application branding
- Sidebar navigation
- Dashboard page
- Accounts indicator
- Transactions indicator
- Integrity status indicator
- Recent transactions table
- Development preview status
- Dark visual theme

The Dashboard is currently a visual preview.

It does not yet query the SQLite database to display live accounting information.

The Accounts and Transactions navigation controls remain disabled until their corresponding screens are implemented.

No fictitious financial balances are displayed as if they were actual accounting data.

### Planned Interface Features

- Account management
- Account creation forms
- Transaction creation
- Transaction history
- Journal entry inspection
- Input validation feedback
- Accounting integrity reports
- Error and recovery messages
- Database-backed Dashboard indicators
- Optional local AI explanations

The financial domain will remain independent of the graphical interface.

Packaging for Windows and Linux is planned for a later stage.

---

## 🛠️ Technology Stack

| Technology | Purpose | Status |
|---|---|---|
| Python 3.15 | Primary programming language | In use |
| PySide6 6.12 | Desktop user interface | In use |
| SQLite | Local relational persistence | In use |
| `sqlite3` | Database access | In use |
| `Decimal` | Exact monetary representation | In use |
| Dataclasses | Domain modeling | In use |
| UUID | Entity and transaction identifiers | In use |
| Pytest | Automated testing | In use |
| Ruff | Static analysis and linting | In use locally |
| Setuptools | Python package configuration | In use |
| Git | Version control | In use |
| GitHub | Source code repository | In use |
| SQLAlchemy | Potential database abstraction | Under evaluation |
| PostgreSQL | Potential future database | Under evaluation |
| GitHub Actions | Continuous integration | Planned |
| Qwen3-0.6B | Optional local AI assistant | Planned |
| Ollama | Local model execution | Planned |

The project avoids introducing unnecessary dependencies before their technical benefits are established.

A REST API is not currently required for the desktop application.

Any future API will be introduced through a separate architectural decision.

---

## 🧪 Automated Testing

LEDGER uses Pytest to verify domain behavior and database operations.

The latest completed local test suite reported:

**74 passing tests**

### Test Distribution

| Test Module | Passing Tests |
|---|---:|
| Money | 9 |
| Account | 14 |
| JournalEntry | 8 |
| JournalTransaction | 9 |
| Database | 8 |
| Schema | 14 |
| JournalRepository | 6 |
| JournalReader | 6 |
| **Total** | **74** |

### Current Test Coverage Areas

Tests verify:

- Valid and invalid monetary amounts
- Decimal precision restrictions
- Invalid monetary representations
- Account classification rules
- Account identifier validation
- Immutable domain models
- Positive journal entry amounts
- Debit and credit classifications
- Balanced journal transactions
- Rejection of unbalanced transactions
- SQLite foreign-key enforcement
- Database schema constraints
- Atomic journal persistence
- Transaction rollback on tested failures
- Duplicate transaction rejection
- Integer-cent storage
- SQLite integer overflow behavior
- Journal transaction retrieval
- Exact monetary value reconstruction
- Detection of tested inconsistent records

### Latest Verified Test Result

```text
74 passed
```

The exact execution time depends on the development environment.

### Run All Tests

```bash
python -m pytest -v
```

### Run Journal Repository Tests

```bash
python -m pytest tests/test_journal_repository.py -v
```

### Run Journal Reader Tests

```bash
python -m pytest tests/test_journal_reader.py -v
```

### Static Analysis

```bash
python -m ruff check .
```

The latest locally executed Ruff check reported:

```text
All checks passed!
```

Ruff must be installed in the Python environment used to run this command.

The project will later formalize and automate its development-tool configuration.

### Testing Limitations

The current automated tests do not yet comprehensively cover:

- PySide6 graphical interactions
- Application-layer orchestration
- Concurrent database operations
- Process termination during transactions
- Corrupted SQLite database files
- Backup and recovery procedures
- Database migrations
- Cryptographic protections
- End-to-end desktop workflows
- Property-based financial invariants

Passing tests verify specified cases.

They do not guarantee the absence of defects, security vulnerabilities, or financial inconsistencies under every possible condition.

---

## 🚀 Getting Started

### Requirements

- Python 3.15
- Git
- A supported desktop environment
- Python virtual environment support

The current development environment uses Windows 11.

Linux compatibility remains a target and has not yet been fully verified.

### 1. Clone the Repository

```bash
git clone https://github.com/alexbonnamain/ledger.git
cd ledger
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows — Git Bash:**

```bash
source .venv/Scripts/activate
```

**Linux — Bash:**

```bash
source .venv/bin/activate
```

### 4. Install Project Dependencies

```bash
python -m pip install -e ".[dev]"
```

This installs the project in editable mode with the development dependencies defined in `pyproject.toml`.

If Ruff is not included in the currently configured development dependencies, install it separately:

```bash
python -m pip install ruff
```

### 5. Verify the Python Interpreter

```bash
python -c "import sys; print(sys.executable)"
```

On Windows, the result should point to the project's virtual environment, for example:

```text
C:\Projects\ledger\.venv\Scripts\python.exe
```

Using the correct interpreter is important because a global Python installation may not contain the project's dependencies.

### 6. Run the Desktop Application

```bash
python main.py
```

This launches the PySide6 desktop application.

The Dashboard currently provides a visual preview rather than a complete database-connected financial workflow.

### 7. Run Automated Tests

```bash
python -m pytest -v
```

### 8. Run Static Analysis

```bash
python -m ruff check .
```

---

## 🤖 Planned AI Integration

LEDGER is planned to include an optional local AI assistant using **Qwen3-0.6B**.

Ollama is an initial candidate for local model execution.

Potential capabilities include:

- Explaining simulated accounting transactions
- Describing validation errors
- Summarizing transaction information
- Helping users interpret financial domain rules
- Providing natural-language explanations of system behavior

The AI assistant will be designed as an informational component.

It must not independently:

- Modify accounting records
- Approve financial operations
- Change account balances
- Override accounting invariants
- Execute unauthorized transactions
- Replace deterministic domain validation

Financial correctness must remain the responsibility of deterministic application and domain logic.

**Current status:** AI integration has not yet been implemented.

Any future model distribution must respect the applicable third-party licenses.

---

## 🛡️ Engineering Principles

| Principle | Approach |
|---|---|
| Correctness | Explicit financial domain validation |
| Consistency | Balanced debit and credit transactions |
| Precision | Decimal arithmetic and integer-cent persistence |
| Immutability | Frozen domain objects |
| Atomicity | Commit or roll back related database changes |
| Integrity | Foreign keys, constraints, and domain reconstruction |
| Security | Input validation and parameterized SQL |
| Separation of concerns | Domain, application, infrastructure, and presentation layers |
| Maintainability | Small modules with explicit responsibilities |
| Testability | Automated verification of important invariants |
| Observability | Future structured diagnostics and audit capabilities |
| Simplicity | Avoid unnecessary architectural complexity |
| Documentation | Record implementation status and limitations |

The implementation prioritizes clear, understandable, testable behavior over architectural complexity introduced only for appearance.

---

## 🗺️ Development Roadmap

### Phase 1 — Project Foundation

- [x] Initialize Git repository
- [x] Configure Python virtual environment
- [x] Add MIT License
- [x] Create project README
- [x] Configure `pyproject.toml`
- [x] Establish modular package structure
- [x] Implement PySide6 desktop entry point

### Phase 2 — Financial Domain

- [x] Implement Money value object
- [x] Implement Account model
- [x] Implement JournalEntry model
- [x] Implement JournalTransaction model
- [x] Validate debit-credit balance
- [x] Create initial domain tests
- [ ] Extend accounting invariants
- [ ] Define account balance calculation rules
- [ ] Implement advanced financial validation policies

### Phase 3 — Persistence and Transactions

- [x] Implement SQLite connection management
- [x] Create initial accounting schema
- [x] Enable SQLite foreign-key enforcement
- [x] Implement atomic journal persistence
- [x] Test transaction rollback scenarios
- [x] Implement journal transaction retrieval
- [x] Test stored transaction reconstruction
- [x] Test duplicate transaction rejection
- [ ] Implement account repository operations
- [ ] Implement schema migrations
- [ ] Introduce idempotent request processing
- [ ] Test concurrent database operations
- [ ] Strengthen database-enforced accounting invariants
- [ ] Develop backup and recovery procedures

### Phase 4 — Application Layer

- [x] Introduce initial RecordTransaction use case
- [ ] Add dedicated application-layer tests
- [ ] Introduce additional use cases
- [ ] Improve dependency boundaries
- [ ] Implement structured application error handling
- [ ] Integrate use cases with the desktop interface

### Phase 5 — Desktop Interface

- [x] Implement basic PySide6 window
- [x] Create initial dark-themed Dashboard
- [x] Add sidebar navigation layout
- [x] Add financial indicator placeholders
- [x] Add recent transactions table layout
- [ ] Connect Dashboard to SQLite
- [ ] Implement accounting account management
- [ ] Implement simulated transaction forms
- [ ] Display persisted transaction history
- [ ] Implement validation feedback
- [ ] Add accounting integrity reports
- [ ] Add automated graphical interface tests

### Phase 6 — Artificial Intelligence

- [ ] Evaluate Qwen3-0.6B locally
- [ ] Integrate optional AI assistant
- [ ] Implement transaction explanation features
- [ ] Separate AI output from financial decisions
- [ ] Validate AI integration boundaries
- [ ] Test local model behavior

### Phase 7 — Quality and Distribution

- [x] Introduce local Ruff linting
- [x] Expand automated test suite
- [ ] Formalize development tooling configuration
- [ ] Configure GitHub Actions
- [ ] Introduce additional failure tests
- [ ] Add property-based testing
- [ ] Validate concurrency behavior
- [ ] Improve technical documentation
- [ ] Validate Linux compatibility
- [ ] Implement optional storage encryption strategy
- [ ] Package desktop application
- [ ] Prepare an initial public release

Roadmap entries describe implementation goals.

Unchecked features are not presented as available functionality.

---

## 🔒 Security and Limitations

LEDGER is an educational project working with simulated financial information.

It is not a production-ready accounting or banking system.

### Currently Implemented Protections

- Domain input validation
- Exact decimal monetary representation
- Integer-cent monetary persistence
- Parameterized SQL statements
- SQLite foreign-key enforcement
- Database constraints
- Transaction commit and rollback
- Duplicate transaction identifier rejection
- Revalidation of retrieved accounting transactions
- Automated tests for selected failure conditions

These controls reduce specific risks.

They do not establish complete application security.

### Current Limitations

LEDGER does not currently provide:

- Real banking integration
- Payment processing
- Financial custody
- Investment services
- Regulatory compliance certification
- Database encryption at rest
- Encrypted backup management
- Secure key management
- Complete concurrency guarantees
- Full database audit trails
- Database migration infrastructure
- Production-grade disaster recovery
- Comprehensive authentication and authorization
- Complete graphical transaction workflows
- Independent security assessment

The default SQLite database format does not encrypt stored data.

Encryption technologies and secure key management may be evaluated before any future use involving sensitive information.

Users should not store real financial secrets, banking credentials, or other sensitive information in the current experimental application.

### Responsible Development

Security and financial integrity require more than passing unit tests.

Further work is necessary to assess:

- Failure recovery
- Input boundaries
- Database corruption
- Concurrent access
- File permissions
- Dependency security
- Sensitive information handling
- Storage protection
- Error reporting
- Backup integrity

No claim of absolute security or complete protection against data loss is made.

---

## 📚 Learning Through Engineering

LEDGER is part of the **Bonnamain Engineering Lab**, a personal software engineering environment focused on practical development, technical reasoning, and continuous improvement.

The project serves as a long-term engineering exercise involving:

- Python software development
- Financial domain modeling
- Database transactions
- Software architecture
- Test-driven verification
- Desktop application development
- Security-conscious engineering
- Technical documentation
- Incremental system improvement

Each major design decision should be understandable, justified, and verifiable.

**The objective is not to simulate the complexity of a bank. It is to understand the engineering discipline required to build reliable transactional software.**

---

## ⚖️ License

LEDGER is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for the complete license terms.

Copyright (c) 2026 Alexandre Bonnamain.

Third-party dependencies, including PySide6 and Qt, remain subject to their respective licenses.

---

## 👨‍💻 Author

**Alexandre Bonnamain**

Software Engineering · Python

[GitHub](https://github.com/alexbonnamain) · [LinkedIn](https://www.linkedin.com/in/alexandre-bonnamain/)

---

<div align="center">

**"What worries me isn't the advancement of artificial intelligence,**  
**but the decline of natural human intelligence."**

</div>