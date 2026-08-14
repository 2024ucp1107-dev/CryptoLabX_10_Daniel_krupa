# CryptoLabX Architecture Guide

## Overview

CryptoLabX follows a **modular, layered architecture** designed for extensibility and maintainability. This document outlines the high-level design and component interactions.

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface Layer                     │
│                     (CLI - main.py)                          │
└──────────┬────────────────────────────────────┬──────────────┘
           │                                    │
           │                                    │
    ┌──────▼──────┐                    ┌──────▼──────┐
    │   Encrypt   │                    │  Decrypt    │
    │ (classical/)│                    │(classical/) │
    └──────┬──────┘                    └──────┬──────┘
           │                                    │
    ┌──────▼────────────────────────────────────▼──────┐
    │          Analysis & Attack Layer                 │
    │  (analysis/, attacks/, math/)                    │
    └──────┬────────────────────────────────────┬──────┘
           │                                    │
    ┌──────▼──────┐                    ┌──────▼──────┐
    │ File        │                    │ Frequency   │
    │ Analyzer    │                    │ Analysis    │
    │(utils/)     │                    │(analysis/)  │
    └──────┬──────┘                    └──────┬──────┘
           │                                    │
    ┌──────▼────────────────────────────────────▼──────┐
    │            Utility & Support Layer               │
    │  (utils/logger, utils/file_analyzer)             │
    │  (datasets/, outputs/)                           │
    └─────────────────────────────────────────────────┘
```

---

## Core Components

### 1. **User Interface Layer** (`main.py`)
- **Responsibility**: Handle user interaction and menu navigation
- **Key Functions**:
  - `display_menu()` — Display CLI menu options
  - `handle_analyze()` — Orchestrate file analysis workflow
  - `main()` — Main event loop
- **Interaction**: Calls analysis/attack modules based on user selection

### 2. **Cryptanalysis Layer** (`analysis/`, `attacks/`)
- **Responsibility**: Implement cryptanalysis techniques and text analysis
- **Current Modules** (Week 1): File analysis only
- **Future Modules** (Week 2+): Frequency analysis, brute force attacks, etc.

### 3. **Classical Cryptography Layer** (`classical/`)
- **Responsibility**: Implement classical ciphers
- **Current Status**: Structure only (Week 1)
- **Future** (Week 2): Caesar, Substitution, Vigenère, Playfair, etc.

### 4. **Modern Cryptography Layer** (`modern/`)
- **Responsibility**: Implement modern encryption algorithms
- **Current Status**: Structure only
- **Future** (Week 5): RSA, AES, ECC, etc.

### 5. **Mathematical Utilities** (`math/`)
- **Responsibility**: Provide mathematical operations for cryptography
- **Current Status**: Structure only
- **Future**: GCD, LCM, modular arithmetic, prime generation, etc.

### 6. **Utility & Support Layer** (`utils/`)
- **Responsibility**: Cross-cutting concerns and general utilities
- **Key Modules**:
  - **`logger.py`** — Event logging with timestamps
  - **`file_analyzer.py`** — Text file parsing and statistical analysis

### 7. **Data Layer** (`datasets/`, `outputs/`)
- **datasets/** — Input text files for testing
- **outputs/** — Generated files (decrypted texts, reports)

### 8. **Logging System** (`logs/`)
- **Responsibility**: Persistent logging of application events
- **Format**: Timestamp | Action | Details
- **File**: `logs/cryptolabx.log` (auto-created)

---

## Data Flow

### File Analysis Workflow

```
User Input (menu option 4)
        │
        ▼
handle_analyze() [main.py]
        │
        ├─→ List files in datasets/
        │
        ├─→ User selects file
        │
        ▼
analyzer.analyze_file(filepath) [file_analyzer.py]
        │
        ├─→ Read file content
        ├─→ Count characters, words, lines
        ├─→ Extract unique characters
        ├─→ Calculate letter frequency
        │
        ▼
Return results dict
        │
        ├─→ Display results to user
        │
        ▼
logger.log(action, details) [logger.py]
        │
        ├─→ Write to logs/cryptolabx.log
        │
        ▼
Done
```

---

## Module Dependencies

```
main.py
├── utils/logger.py
│   └── (datetime, os)
├── utils/file_analyzer.py
│   └── (collections.Counter, os)
└── classical/ (future)
├── attacks/ (future)
├── analysis/ (future)
└── modern/ (future)

tests/
├── test_file_analyzer.py (future)
├── test_logger.py (future)
└── test_ciphers.py (future)
```

---

## Design Patterns

### 1. **Module Pattern**
Each folder represents a logical module with its own `__init__.py` and related functions.

### 2. **Utility Class Pattern**
Helper classes (`FileAnalyzer`, `Logger`) encapsulate functionality and state.

### 3. **Menu-Driven Pattern**
Main application uses a loop-based menu for user interaction.

### 4. **Strategy Pattern** (Future)
Different cipher and attack implementations will be interchangeable strategies.

---

## Extensibility Points

### Adding a New Cipher

1. Create file in `classical/` (e.g., `caesar.py`)
2. Implement cipher class with `encrypt()` and `decrypt()` methods
3. Import in `main.py` and add menu option
4. Add tests in `tests/test_caesar.py`

### Adding an Attack Algorithm

1. Create file in `attacks/` (e.g., `frequency_analysis.py`)
2. Implement attack class with `analyze()` method
3. Import in `main.py` and add menu option
4. Add tests in `tests/test_attacks.py`

### Adding Mathematical Utilities

1. Create file in `math/` (e.g., `number_theory.py`)
2. Implement utility functions (GCD, modular arithmetic, etc.)
3. Import where needed across modules
4. Add comprehensive tests

---

## Performance Considerations

### Current (Week 1)
- File I/O: Optimized for files up to 10MB (typical for academic use)
- Logging: Append-only (minimal overhead)
- Letter frequency: O(n) with single pass via Counter

### Future Optimizations
- Implement caching for frequently analyzed files
- Use memory-mapped I/O for very large files
- Parallel processing for attack algorithms
- Database instead of text logs (optional)

---

## Security Considerations

### Current Scope
- This is an **educational tool**, NOT for production cryptography
- Focus is on learning, not security
- Use standard Python libraries for now

### Future Precautions
- Implement secure random number generation (`secrets` module)
- Add input validation for all user inputs
- Sanitize file paths to prevent directory traversal
- Never store plaintext keys or sensitive data in logs

---

## Testing Strategy

### Unit Tests (Week 2+)
- Test each cipher independently
- Test file analyzer with various file types
- Test logger functionality

### Integration Tests (Week 3+)
- Test cipher encryption/decryption cycles
- Test attack algorithms against known ciphers

### Performance Tests (Week 4+)
- Measure speed of attacks against large files
- Profile memory usage

---

## Configuration & Constants

Currently, no configuration file needed (all settings hardcoded).

**Future considerations:**
- Config file for default settings (languages, file paths, etc.)
- Environment variables for sensitive data
- Configurable log level (DEBUG, INFO, WARNING, ERROR)

---

## Dependency Management

### Python Version: 3.9+

### External Dependencies: None (Week 1)

### Future Dependencies:
- `cryptography` — Modern crypto algorithms
- `numpy` — Mathematical operations
- `matplotlib` — Visualization
- `pytest` — Testing framework

---

## Error Handling

- File not found → User-friendly error message + log
- Invalid input → Prompt retry or cancel
- Encoding errors → Use `errors='ignore'` for robustness
- Exceptions → Catch, log, and continue gracefully

---

## Versioning & Deployment

**Current Version**: 1.0.0 (Foundation - Week 1)

**Versioning Scheme**:
- Major version: New semester/major feature set
- Minor version: New week/minor features
- Patch version: Bug fixes

**Deployment**: GitHub repository, cloned locally for development/submission.

---

## Future Architectural Changes

1. **Week 3**: Refactor to use strategy pattern for cipher selection
2. **Week 4**: Add configuration file support
3. **Week 5**: Separate analysis engine into independent service (optional)
4. **Week 6**: Add web interface alongside CLI (optional)

---

**Document Version**: 1.0  
**Last Updated**: August 2026  
**Authors**: Daniel, Krupa
