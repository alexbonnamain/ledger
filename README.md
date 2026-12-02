
<div align="center">

# 🏦 LEDGER

### Transaction Integrity Engine

**Software Engineering · Python · Financial Systems**

*A desktop software engineering project focused on financial correctness, accounting consistency, and reliable system design.*

![Status](https://img.shields.io/badge/Status-In_Development-2563EB?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/PySide6-6.12-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-40_Passing-16A34A?style=for-the-badge&logo=pytest&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

---

`CORRECTNESS` → `CONSISTENCY` → `RELIABILITY` → `VERIFICATION`

</div>

## 📖 Overview

**LEDGER** is an experimental desktop financial transaction engine developed with Python and PySide6.

The project explores a fundamental challenge in software engineering: maintaining data integrity when financial operations involve multiple accounting entries that must remain consistent.

Rather than building a complete banking platform, LEDGER focuses on the engineering principles behind reliable transactional software.

Its development emphasizes:

- Financial domain modeling
- Double-entry bookkeeping
- Explicit business rules
- Immutable domain objects
- Automated testing
- Modular software architecture
- Transactional consistency
- Maintainable Python code

The application is being developed incrementally. Features are introduced only after their responsibilities and expected behavior have been defined.

> **Project scope:** LEDGER is an educational and experimental software engineering project. It does not process real money, connect to banking institutions, or provide financial services.

---

## 🎯 Engineering Objectives

The project is designed around the following objectives:

- **Correctness:** Validate financial operations against explicit business rules.
- **Accounting consistency:** Enforce balanced debit and credit entries.
- **Transaction integrity:** Prevent invalid accounting records.
- **Immutability:** Protect validated domain objects against direct modification.
- **Reliable persistence:** Store accounting information using transactional database operations.
- **Atomicity:** Ensure related database changes succeed or fail together.
- **Concurrency safety:** Investigate simultaneous operations and consistency guarantees.
- **Idempotency:** Prevent duplicate processing of repeated transaction requests.
- **Automated verification:** Test valid operations, invalid inputs, and accounting invariants.
- **Maintainability:** Separate presentation, business logic, and infrastructure concerns.

Some objectives are already partially implemented, while others remain part of the development roadmap.

---

## 🧠 The Engineering Problem

Consider two simulated accounts:

| Account | Initial Balance |
|---|---:|
| Account A | 1,000.00 |
| Account B | 500.00 |

A simulated transfer of 200.00 from Account A to Account B should result in:

| Account | Final Balance |
|---|---:|
| Account A | 800.00 |
| Account B | 700.00 |

The combined balance remains unchanged.

However, a reliable financial system must also handle exceptional situations.

For example:

- What happens if the application closes during a transfer?
- What happens if the same operation is submitted twice?
- What happens when two operations affect the same account simultaneously?
- What happens if the database fails during an operation?
- What happens when an invalid monetary amount is supplied?
- How can the system detect an unbalanced accounting transaction?

These questions guide the development of LEDGER.

The current implementation establishes foundational domain rules. Database transactions, failure recovery, and concurrency handling are planned for later stages.

---

## ⚖️ Double-Entry Bookkeeping

LEDGER uses double-entry bookkeeping principles as the foundation of its accounting domain.

Each valid accounting transaction must contain at least two entries and satisfy the following invariant:

**Total Debits = Total Credits**

For example:

| Account | Debit | Credit |
|---|---:|---:|
| Cash | 100.00 | — |
| Capital | — | 100.00 |
| **Total** | **100.00** | **100.00** |

This example represents a simulated capital contribution.

A transaction containing a debit of 100.00 and a credit of 90.00 is invalid because its entries are not balanced.

The current `JournalTransaction` model validates this invariant in memory.

Future development will extend these rules to persistent accounting records and database transactions.

---

## 🏗️ Software Architecture

LEDGER follows a modular architecture that separates its financial domain from the desktop interface and infrastructure concerns.

The project currently uses the following package structure:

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
│       │   └── __init__.py
│       │
│       ├── infrastructure/
│       │   └── __init__.py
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
    └── test_journal_transaction.py
```

### Architecture Responsibilities

| Layer | Responsibility | Current Status |
|---|---|---|
| Domain | Financial entities, value objects, and accounting invariants | Partially implemented |
| Application | Coordinate business operations and use cases | Planned |
| Infrastructure | Database persistence and external integrations | Planned |
| Presentation | Desktop graphical interface using PySide6 | Basic window implemented |

The domain layer does not depend on the desktop interface.

This separation allows financial rules to be tested independently of graphical components.

The project currently uses `main.py` as its desktop entry point.

---

## 🧩 Implemented Domain Models

### Money

The `Money` value object represents monetary amounts using Python's `Decimal` type.

Its current behavior includes:

- Immutable monetary values
- Rejection of floating-point inputs
- Rejection of `NaN` and infinite values
- Validation of decimal precision
- Support for zero and negative values at the representation level

The current model uses a strict maximum of two decimal places and is designed around Brazilian reais.

Currency handling, arithmetic operations, and rounding policies may be expanded in future versions.

### Account

The `Account` model represents an accounting account using:

- A UUID identifier
- An account name
- An accounting classification

Supported classifications include:

- Asset
- Liability
- Equity
- Revenue
- Expense

Account objects are immutable.

The model does not contain an independently mutable balance field.

Future account balances will be derived from validated accounting records.

### JournalEntry

The `JournalEntry` model represents an individual accounting entry.

Each entry contains:

- An account identifier
- A monetary amount
- An accounting entry type

Supported entry types:

- Debit
- Credit

Individual entries must have positive monetary amounts.

The debit or credit classification determines the accounting direction of an entry.

### JournalTransaction

The `JournalTransaction` model represents a collection of accounting entries.

Its current validation rules include:

- A valid UUID transaction identifier
- An immutable tuple of entries
- At least two accounting entries
- Valid `JournalEntry` objects
- Balanced debit and credit totals

Transactions with unbalanced totals are rejected.

These validations currently operate in memory. Database persistence and account existence checks are not yet implemented.

---

## 🛠️ Technology Stack

The project uses Python as its primary development language.

| Technology | Purpose | Status |
|---|---|---|
| Python 3.15 | Application and domain logic | In use |
| PySide6 6.12 | Desktop graphical interface | In use |
| Decimal | Monetary value representation | In use |
| Dataclasses | Domain modeling | In use |
| UUID | Domain identifiers | In use |
| Pytest | Automated unit testing | In use |
| Setuptools | Python package configuration | In use |
| SQLite | Initial local persistence | Planned |
| SQLAlchemy | Database mapping and persistence | Planned |
| PostgreSQL | Future relational database option | Under evaluation |
| Ruff | Linting and formatting | Planned |
| GitHub Actions | Automated testing and quality checks | Planned |
| Qwen3-0.6B | Optional local AI assistant | Planned |
| Ollama | Local model execution | Planned |

Technologies will be introduced progressively, based on the actual requirements of the project.

A REST API is not required for the current desktop application. Any future API will be treated as a separate architectural decision.

---

## 🧪 Automated Testing

LEDGER uses Pytest to verify its financial domain independently of the desktop interface.

The currently implemented test suite contains:

| Module | Passing Tests |
|---|---:|
| Money | 9 |
| Account | 14 |
| JournalEntry | 8 |
| JournalTransaction | 9 |
| **Total** | **40** |

The tests cover:

- Valid monetary amounts
- Invalid monetary inputs
- Accounting account classifications
- Account property validation
- Immutable domain objects
- Positive accounting entry amounts
- Valid debit and credit classifications
- Balanced journal transactions
- Rejection of unbalanced transactions
- Invalid transaction structures

The latest locally executed test suite completed with:

```text
40 passed
```

### Run All Tests

```bash
python -m pytest -v
```

### Run a Specific Test Module

```bash
python -m pytest tests/test_journal_transaction.py -v
```

Future testing will include:

- Database integration tests
- Transaction rollback scenarios
- Duplicate operation handling
- Concurrent transaction scenarios
- Property-based testing
- Persistence integrity checks

Passing unit tests do not constitute certification for production financial operations.

---

## 🚀 Getting Started

### Requirements

- Python 3.15
- Git
- A supported desktop environment
- A Python virtual environment

The current development environment uses Windows 11.

Linux compatibility is a target but has not yet been fully validated.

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

Windows — Git Bash:

```bash
source .venv/Scripts/activate
```

Linux — Bash:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -e ".[dev]"
```

This installs LEDGER in editable mode, including its development dependencies.

### 5. Run the Desktop Application

```bash
python main.py
```

This starts the current PySide6 desktop window.

The interface is still under development and does not yet expose the financial transaction engine through interactive controls.

### 6. Run Automated Tests

```bash
python -m pytest -v
```

The test suite verifies the currently implemented financial domain models.

---

## 🖥️ Desktop Application

LEDGER uses PySide6, the official Qt for Python bindings, to build its desktop user interface.

The current application provides a basic graphical window that validates desktop initialization and establishes the presentation layer.

Future interface development is planned to include:

- Accounting account management
- Simulated financial operations
- Transaction history
- Journal entry visualization
- Validation feedback
- Accounting consistency reports
- Optional local AI assistance

The financial domain will remain independent of the graphical interface.

Executable packaging for Windows and Linux is planned for a later development stage.

---

## 🤖 Planned AI Integration

LEDGER is planned to include an optional local AI assistant using **Qwen3-0.6B**.

Ollama is the initial candidate for local model execution.

Potential assistant capabilities include:

- Explaining simulated transaction results
- Describing accounting validation errors
- Summarizing transaction information
- Helping users understand the application's financial rules

AI-generated responses will be treated as informational output, not authoritative financial decisions.

The AI assistant will not be responsible for:

- Modifying account balances
- Approving financial operations
- Enforcing accounting invariants
- Replacing deterministic validation rules
- Executing unauthorized transactions

**Current status:** AI integration has not yet been implemented.

The model and its runtime have separate licensing requirements that must be respected if included in a future distribution.

---

## 🛡️ Engineering Principles

| Principle | Engineering Approach |
|---|---|
| Correctness | Explicit validation of financial rules |
| Consistency | Balanced debit and credit entries |
| Immutability | Protect validated domain objects |
| Atomicity | Plan database operations as indivisible units |
| Maintainability | Separate responsibilities and minimize coupling |
| Testability | Verify domain behavior independently |
| Security | Validate inputs and protect configuration data |
| Simplicity | Avoid unnecessary architectural complexity |
| Documentation | Record decisions, assumptions, and limitations |

The implementation prioritizes understandable and verifiable behavior over unnecessary complexity.

---

## 🗺️ Development Roadmap

### Phase 1 — Project Foundation

- [x] Initialize the Git repository
- [x] Configure the Python virtual environment
- [x] Add the MIT License
- [x] Create the project README
- [x] Configure `pyproject.toml`
- [x] Implement the basic PySide6 desktop window
- [x] Establish the modular package structure

### Phase 2 — Financial Domain

- [x] Implement the Money value object
- [x] Implement the Account model
- [x] Implement the JournalEntry model
- [x] Implement the JournalTransaction model
- [x] Validate balanced debit and credit entries
- [x] Create initial automated unit tests
- [ ] Extend accounting domain invariants
- [ ] Define account balance calculation rules

### Phase 3 — Persistence and Transactions

- [ ] Define the database schema
- [ ] Implement persistent account records
- [ ] Implement persistent journal transactions
- [ ] Enforce atomic database operations
- [ ] Implement transaction rollback behavior
- [ ] Introduce duplicate operation protection
- [ ] Test persistence integrity

### Phase 4 — Desktop Interface

- [ ] Design the main application dashboard
- [ ] Implement accounting account management
- [ ] Create simulated transaction forms
- [ ] Display transaction and journal history
- [ ] Implement validation feedback
- [ ] Add transaction integrity reports

### Phase 5 — Artificial Intelligence

- [ ] Evaluate Qwen3-0.6B locally
- [ ] Integrate an optional AI assistant
- [ ] Implement transaction explanation features
- [ ] Separate AI output from financial decision logic
- [ ] Validate AI integration boundaries

### Phase 6 — Quality and Distribution

- [ ] Introduce automated formatting and linting
- [ ] Configure continuous integration
- [ ] Add database integration tests
- [ ] Test concurrency and failure scenarios
- [ ] Improve technical documentation
- [ ] Validate Linux compatibility
- [ ] Package the desktop application
- [ ] Prepare an initial public release

Roadmap entries describe implementation goals. Uncompleted items are not presented as available features.

---

## 🔒 Security and Limitations

LEDGER operates exclusively with simulated financial information.

The project is intended for educational use, software engineering practice, and experimentation.

It does not currently provide:

- Real banking integration
- Payment processing
- Financial custody
- Investment services
- Production-ready accounting infrastructure
- Persistent financial transaction storage
- Guaranteed concurrency safety
- A completed graphical transaction workflow

Automated tests verify specified behavior under defined conditions but do not eliminate all possible defects.

Real financial applications require additional security controls, operational safeguards, compliance measures, and independent validation.

---

## 📚 Learning Through Engineering

LEDGER is part of the **Bonnamain Engineering Lab**, a personal software engineering environment focused on practical development, technical reasoning, and continuous improvement.

The project provides an opportunity to explore how financial correctness, database behavior, software architecture, and testing interact in systems where inconsistent data can have significant consequences.

Every major implementation decision should be understandable, justified, and verifiable.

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
