# CryptoLabX - Cryptography Toolkit

**A modular cryptanalysis and cryptography framework for educational purposes.**

## Project Overview

CryptoLabX is a comprehensive toolkit designed for learning and practicing cryptography and cryptanalysis. Built during Cryptography Laboratory (22CPP307), this project gradually evolves into a complete framework covering classical ciphers, modern cryptography, mathematical utilities, and advanced cryptanalysis techniques.

**Week 1 Focus**: Foundation and project scaffolding with professional structure, CLI menu, file analysis, and logging infrastructure.

---

## Team Members

- **Daniel** — Developer & Junior Cryptanalyst
- **Krupa** — Developer & Junior Cryptanalyst

*Collaborators contributing to CryptoLabX framework development.*

---

## Folder Structure

```
CryptoLabX/
├── classical/          # Classical cipher implementations (Caesar, Vigenère, etc.)
├── attacks/            # Cryptanalysis attacks (frequency analysis, brute force, etc.)
├── math/               # Mathematical utilities (GCD, modular arithmetic, etc.)
├── modern/             # Modern cryptography (AES, RSA, etc.)
├── analysis/           # Text analysis and cryptanalysis tools
├── datasets/           # Sample text files for testing and analysis
├── outputs/            # Generated files (decrypted texts, analysis reports)
├── docs/               # Project documentation
├── tests/              # Unit tests for modules
├── utils/              # Utility modules (file_analyzer, logger)
├── logs/               # Application logs (auto-generated)
├── main.py             # Main CLI application entry point
├── README.md           # This file
├── requirements.txt    # Python dependencies
└── .gitignore          # Git ignore rules
```

---

## Installation & Setup

### Prerequisites
- Python 3.9 or higher
- Git
- pip (Python package manager)

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/2024ucp1107-dev/CryptoLabX_10_Daniel_krupa.git
   cd CryptoLabX
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   (Week 1 has no external dependencies; all modules use Python standard library)

---

## Usage

### Running the Application

Start the CLI application:
```bash
python main.py
```

### Menu Options

1. **Encrypt** — Coming Soon (Week 2+)
2. **Decrypt** — Coming Soon (Week 2+)
3. **Attack** — Coming Soon (Week 3+)
4. **Analyze** — Analyze text files from the datasets folder
   - View available text files
   - Select a file to analyze
   - Get statistics: character count, word count, line count, unique characters, letter frequency
5. **Exit** — Quit the application

### Example: File Analysis

```
1. Select "Analyze" from the menu
2. Choose a dataset file (e.g., sample_text.txt)
3. View analysis results:
   - Total Characters: 5432
   - Total Words: 987
   - Total Lines: 142
   - Unique Characters: 58
   - Letter Frequency: a(523), e(487), t(456), ...
```

---

## Features Implemented (Week 1)

✅ **Professional Project Structure** — Organized folder layout for future expansion  
✅ **Menu-Driven CLI** — User-friendly command-line interface  
✅ **File Analysis** — Character/word/line counting, unique character detection, letter frequency analysis  
✅ **Logging System** — Automatic logging of user actions with timestamps  
✅ **Sample Datasets** — 5+ text files for testing and demonstration  
✅ **Documentation** — README, architecture guide, and contribution guidelines  
✅ **Git Version Control** — Full git history with meaningful commits  

---

## Future Modules (Roadmap)

### Week 2: Classical Ciphers
- Caesar Cipher (encryption/decryption)
- Substitution Cipher
- Vigenère Cipher
- Implementation of classical cipher toolkit

### Week 3: Cryptanalysis Attacks
- Frequency Analysis
- Brute Force Attack
- Vigenère Cipher Breaking
- Known Plaintext Attack

### Week 4: Mathematical Utilities
- GCD and LCM calculations
- Modular arithmetic
- Prime number generation
- Extended Euclidean Algorithm

### Week 5+: Modern Cryptography
- RSA Algorithm
- AES Encryption
- Hash Functions
- Digital Signatures

---

## Logging

The application automatically logs all user actions to `logs/cryptolabx.log` with the following format:

```
[2024-08-14 14:32:10] ACTION: STARTUP | DETAILS: Application started
[2024-08-14 14:32:15] ACTION: ANALYZE | DETAILS: SUCCESS - analyzed sample.txt
[2024-08-14 14:32:45] ACTION: EXIT | DETAILS: Application closed normally
```

View logs anytime:
```bash
cat logs/cryptolabx.log
```

---

## Project Statistics

**Week 1 Deliverables:**
- 11 Python modules (main.py, utils/*, classical/*, attacks/*, math/*, modern/*, analysis/*, tests/*)
- 5+ sample datasets in plain text
- 3+ supporting documentation files
- Automatic logging infrastructure
- Complete Git history

---

## Architecture & Design

### Module Breakdown

- **`main.py`** — Entry point, CLI menu orchestration, user interaction handling
- **`utils/file_analyzer.py`** — Text file parsing, statistical analysis, frequency calculation
- **`utils/logger.py`** — Event logging with timestamp, file I/O management
- **`classical/`** — Classical cipher implementations (future weeks)
- **`attacks/`** — Cryptanalysis attack algorithms (future weeks)
- **`math/`** — Mathematical utilities and helper functions
- **`modern/`** — Modern cryptography implementations (future weeks)
- **`analysis/`** — Text and cipher analysis tools
- **`datasets/`** — Static text files for testing
- **`tests/`** — Unit tests for all modules

### Design Principles

1. **Modularity** — Each component is independent and reusable
2. **Extensibility** — Easy to add new ciphers and attacks
3. **Documentation** — Every module is well-commented
4. **Testing** — Comprehensive test coverage (to grow)
5. **Professional Standards** — Follows PEP 8 style guide

---

## Contributing

### Contribution Guidelines

See `docs/CONTRIBUTING.md` for detailed guidelines.

**Quick Start:**
1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make meaningful commits: `git commit -m "Add specific feature"`
3. Push and create a pull request
4. Ensure all tests pass before merging

### Commit Message Format

```
[Category] Short description

Detailed explanation of changes (if needed)
```

**Categories:** Feature, Fix, Docs, Refactor, Test, Chore

---

## Testing

Run unit tests:
```bash
python -m pytest tests/
```

Current test coverage: Basic functionality tests for Week 1.
*Comprehensive testing framework to be added in Week 2.*

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "datasets folder not found" | Ensure datasets/ folder exists; create if missing: `mkdir datasets` |
| "No text files found" | Add `.txt` files to datasets/ folder |
| Import errors | Verify you're running from the project root directory |
| Log file not created | Check write permissions in the project folder |

---

## License

This project is for educational purposes as part of Cryptography Laboratory (22CPP307). 
Attribution required for any use outside the course.

---

## Resources

- **Course**: Cryptography Laboratory (22CPP307)
- **Institution**: [Your Institution Name]
- **Duration**: 1 Semester (13 weeks)
- **Level**: Intermediate Programming & Cryptography

---

## Contact & Support

For issues, questions, or contributions:
- **GitHub Issues**: [Create an issue on the repository](https://github.com/2024ucp1107-dev/CryptoLabX_10_Daniel_krupa/issues)
- **Email**: [Add contact if desired]

---

**Last Updated**: August 2026  
**Version**: 1.0.0 (Foundation - Week 1)  
**Status**: Active Development
