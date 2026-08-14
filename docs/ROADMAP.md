# CryptoLabX Development Roadmap

## Project Overview

CryptoLabX is a semester-long project spanning 13 weeks of Cryptography Laboratory (22CPP307). Each week introduces new cryptographic concepts and builds upon previous foundations.

---

## Weekly Breakdown

### **Week 1: Foundation & Toolkit Setup** ✅ CURRENT
**Duration**: 1 week  
**Status**: In Progress

**Learning Outcomes**:
- Create professional software project structure
- Use Git for version control
- Design modular architecture
- Build command-line interface
- Implement basic file analysis

**Deliverables**:
- ✅ Git repository created
- ✅ Complete folder structure
- ✅ Menu-driven CLI (Encrypt, Decrypt, Attack, Analyze, Exit)
- ✅ File analysis module (character count, frequency)
- ✅ Logging system (timestamp tracking)
- ✅ Sample datasets (5+ text files)
- ✅ Professional README and documentation
- ✅ Screenshots of structure, menu, and output

**Components to Implement**:
```
- main.py              [✅ Done]
- utils/file_analyzer  [✅ Done]
- utils/logger         [✅ Done]
- Folder structure     [✅ Done]
- Documentation        [✅ Done]
```

---

### **Week 2: Classical Ciphers - Part 1** 📅 NEXT
**Duration**: 1 week  
**Status**: Planned

**Learning Outcomes**:
- Implement classical cipher algorithms
- Understand substitution ciphers
- Apply encryption/decryption logic
- Integrate ciphers with CLI menu

**Ciphers to Implement**:
1. **Caesar Cipher**
   - Fixed shift cipher
   - Brute force recovery (all 25 shifts)
   - Support for any shift value

2. **Substitution Cipher**
   - Custom key-based substitution
   - Encryption/decryption functions
   - Key management

3. **ROT13**
   - Special case of Caesar (shift=13)
   - Quick text transformation

**Deliverables**:
- Caesar cipher implementation
- Substitution cipher implementation
- Encrypted/decrypted text files in `outputs/`
- Unit tests for all ciphers
- Updated README with usage examples

**Directory Structure Updates**:
```
classical/
├── __init__.py
├── caesar.py          [NEW]
├── substitution.py    [NEW]
└── rot13.py           [NEW]

tests/
├── test_caesar.py     [NEW]
└── test_substitution.py [NEW]
```

---

### **Week 3: Classical Ciphers - Part 2** 📅 PLANNED
**Duration**: 1 week

**Learning Outcomes**:
- Implement polyalphabetic ciphers
- Handle key-based encryption
- Apply text preprocessing techniques

**Ciphers to Implement**:
1. **Vigenère Cipher**
   - Keyword-based encryption
   - Variable shift per character
   - Decryption with known key

2. **Playfair Cipher**
   - Digraph-based substitution
   - Key matrix generation
   - Padding techniques

3. **Atbash Cipher**
   - Reverse alphabet substitution
   - Quick implementation

**Deliverables**:
- Vigenère cipher implementation
- Playfair cipher implementation
- Sample encrypted messages
- Updated attack module with new attack methods

---

### **Week 4: Cryptanalysis - Frequency Analysis** 📅 PLANNED
**Duration**: 1 week

**Learning Outcomes**:
- Analyze character and digraph frequencies
- Compare with known language patterns
- Implement frequency-based attacks

**Attacks to Implement**:
1. **Letter Frequency Analysis**
   - Count frequency of each letter
   - Compare with English/language standards
   - Identify patterns

2. **Bigram & Trigram Analysis**
   - Two-letter and three-letter patterns
   - Compare with known combinations

3. **Chi-Squared Test**
   - Statistical analysis of frequencies
   - Scoring function for attack success

4. **Dictionary Attack**
   - Load dictionary of common words
   - Test substitution candidates

**Deliverables**:
- Frequency analysis module (`analysis/frequency.py`)
- Chi-squared implementation
- Attack visualization/reporting
- Analysis reports in `outputs/`

**Directory Structure Updates**:
```
analysis/
├── __init__.py
├── frequency.py       [NEW]
└── chi_squared.py     [NEW]

attacks/
├── __init__.py
├── brute_force.py     [NEW]
└── frequency_attack.py [NEW]
```

---

### **Week 5: Cryptanalysis - Attacks** 📅 PLANNED
**Duration**: 1 week

**Learning Outcomes**:
- Break classical ciphers systematically
- Implement known plaintext attacks
- Develop ciphertext-only attacks

**Attacks to Implement**:
1. **Brute Force Attack**
   - Try all possible keys
   - Apply to Caesar cipher
   - Measure computational complexity

2. **Known Plaintext Attack**
   - Recover key from known plaintext-ciphertext pair
   - Apply to Vigenère cipher

3. **Chosen Plaintext Attack**
   - Select specific plaintexts
   - Analyze resulting ciphertexts
   - Recover encryption key

4. **Vigenère Breaking (Kasiski/Index of Coincidence)**
   - Determine key length
   - Recover key
   - Full decryption

**Deliverables**:
- Attack implementations
- Success rate analysis
- Computational complexity comparison
- Attack reports and statistics

---

### **Week 6: Mathematical Foundations** 📅 PLANNED
**Duration**: 1 week

**Learning Outcomes**:
- Implement mathematical utilities for cryptography
- Understand modular arithmetic
- Apply number theory concepts

**Modules to Implement**:
1. **Basic Number Theory** (`math/number_theory.py`)
   - GCD (Greatest Common Divisor)
   - LCM (Least Common Multiple)
   - Extended Euclidean Algorithm

2. **Modular Arithmetic** (`math/modular.py`)
   - Modular exponentiation
   - Modular inverse
   - Chinese Remainder Theorem

3. **Prime Numbers** (`math/primes.py`)
   - Primality testing (Miller-Rabin)
   - Prime number generation
   - Carmichael numbers

4. **Random Number Generation**
   - Secure random (using `secrets` module)
   - Cryptographically secure RNG

**Deliverables**:
- Math utilities module complete
- Comprehensive unit tests
- Performance benchmarks
- Documentation with examples

---

### **Weeks 7-9: Modern Cryptography** 📅 PLANNED
**Duration**: 3 weeks

#### **Week 7: RSA Cryptosystem**
- RSA key generation
- Encryption/decryption
- Digital signatures (basic)

#### **Week 8: Symmetric Encryption**
- AES (Advanced Encryption Standard)
- Block cipher modes (ECB, CBC, CTR)
- Message authentication codes

#### **Week 9: Hash Functions**
- SHA-256 implementation
- Collision resistance
- Password hashing with salt

**Deliverables**:
- Modern crypto implementations
- Encrypted file handling
- Key management system
- Integration with CLI menu

---

### **Weeks 10-12: Advanced Topics** 📅 PLANNED
**Duration**: 3 weeks

**Topics**:
- Elliptic Curve Cryptography (ECC)
- Key exchange protocols (Diffie-Hellman)
- Message signing and verification
- Certificate handling

---

### **Week 13: Final Integration & Testing** 📅 PLANNED
**Duration**: 1 week

**Activities**:
- Comprehensive system testing
- Performance optimization
- Security review
- Final documentation
- Project presentation preparation

---

## Feature Matrix

| Feature | Week | Status | Priority |
|---------|------|--------|----------|
| Project Structure | 1 | ✅ Done | Critical |
| CLI Menu | 1 | ✅ Done | Critical |
| File Analysis | 1 | ✅ Done | Critical |
| Logging System | 1 | ✅ Done | Critical |
| Caesar Cipher | 2 | 📅 Planned | High |
| Vigenère Cipher | 3 | 📅 Planned | High |
| Frequency Analysis | 4 | 📅 Planned | High |
| Attack Algorithms | 5 | 📅 Planned | High |
| Math Utilities | 6 | 📅 Planned | Medium |
| RSA | 7 | 📅 Planned | Medium |
| AES | 8 | 📅 Planned | Medium |
| Hash Functions | 9 | 📅 Planned | Medium |
| ECC | 10 | 📅 Planned | Low |
| Web UI (Optional) | 12+ | 💭 Proposed | Low |
| Documentation | Ongoing | ✅ Updated | Critical |

---

## Directory Structure Evolution

### Week 1 (Current)
```
CryptoLabX/
├── classical/        [Structure only]
├── attacks/         [Structure only]
├── math/            [Structure only]
├── modern/          [Structure only]
├── analysis/        [Structure only]
├── datasets/        [Sample files]
├── utils/           [file_analyzer, logger]
├── main.py
├── README.md
└── requirements.txt
```

### Week 2-3 (Classical Ciphers)
```
classical/
├── caesar.py        [NEW]
├── substitution.py  [NEW]
├── vigenere.py      [NEW]
└── playfair.py      [NEW]
```

### Week 4-5 (Cryptanalysis)
```
analysis/
├── frequency.py     [NEW]
└── chi_squared.py   [NEW]

attacks/
├── brute_force.py   [NEW]
└── frequency_attack.py [NEW]
```

### Week 6 (Mathematics)
```
math/
├── number_theory.py [NEW]
├── modular.py       [NEW]
└── primes.py        [NEW]
```

### Weeks 7+ (Modern Crypto)
```
modern/
├── rsa.py           [NEW]
├── aes.py           [NEW]
├── hash.py          [NEW]
└── ecc.py           [NEW]
```

---

## Milestones & Deadlines

| Milestone | Week | Deadline | Status |
|-----------|------|----------|--------|
| **Toolkit Foundation** | 1 | Aug 21 | 🔄 In Progress |
| **Classical Ciphers - Part 1** | 2 | Aug 28 | 📅 Scheduled |
| **Classical Ciphers - Part 2** | 3 | Sep 04 | 📅 Scheduled |
| **Frequency Analysis** | 4 | Sep 11 | 📅 Scheduled |
| **Attack Algorithms** | 5 | Sep 18 | 📅 Scheduled |
| **Math Foundations** | 6 | Sep 25 | 📅 Scheduled |
| **RSA Cryptosystem** | 7 | Oct 02 | 📅 Scheduled |
| **Symmetric Encryption** | 8 | Oct 09 | 📅 Scheduled |
| **Hash Functions** | 9 | Oct 16 | 📅 Scheduled |
| **Midterm Checkpoint** | 9 | Oct 16 | 📅 Scheduled |
| **Advanced Topics - Part 1** | 10 | Oct 23 | 📅 Scheduled |
| **Advanced Topics - Part 2** | 11 | Oct 30 | 📅 Scheduled |
| **Advanced Topics - Part 3** | 12 | Nov 06 | 📅 Scheduled |
| **Final Integration** | 13 | Nov 13 | 📅 Scheduled |
| **Final Submission** | 13 | Nov 20 | 📅 Deadline |

---

## Deliverables by Phase

### Phase 1 (Week 1): ✅ FOUNDATION
- [✅] Git repository setup
- [✅] Project structure
- [✅] CLI menu system
- [✅] File analysis module
- [✅] Logging infrastructure
- [✅] Sample datasets
- [✅] Professional documentation

### Phase 2 (Weeks 2-5): 🔄 CLASSICAL & CRYPTANALYSIS
- [ ] Classical cipher implementations
- [ ] Attack algorithms
- [ ] Frequency analysis tools
- [ ] Test suite

### Phase 3 (Weeks 6-9): 📅 MODERN CRYPTOGRAPHY
- [ ] Mathematical utilities
- [ ] RSA implementation
- [ ] AES encryption
- [ ] Hash functions

### Phase 4 (Weeks 10-12): 📅 ADVANCED TOPICS
- [ ] ECC implementation
- [ ] Key exchange protocols
- [ ] Digital signatures
- [ ] Web UI (optional)

### Phase 5 (Week 13): 📅 FINAL INTEGRATION
- [ ] Comprehensive testing
- [ ] Performance optimization
- [ ] Final documentation
- [ ] Presentation ready

---

## Success Criteria

Each week's deliverable must meet:
1. ✅ **Functionality** — Features work as specified
2. ✅ **Code Quality** — Clean, documented, PEP 8 compliant
3. ✅ **Testing** — Comprehensive unit and integration tests
4. ✅ **Documentation** — README, docstrings, examples updated
5. ✅ **Git Hygiene** — Meaningful commits, clear history
6. ✅ **Performance** — Acceptable speed for educational use
7. ✅ **Security** — No hardcoded secrets, secure defaults

---

## Risk Mitigation

| Risk | Impact | Mitigation |
|------|--------|-----------|
| Scope creep | Schedule | Weekly reviews of feature priority |
| Dependency issues | Functionality | Minimal external dependencies |
| Test coverage gaps | Quality | 80%+ code coverage target |
| Git conflicts | Collaboration | Clear branching strategy |
| Documentation lag | Usability | Doc updates in same PR as code |

---

## Optional Enhancements

These features may be added if time permits:

- **Web UI** — Flask/Django-based web interface
- **Visualization** — Matplotlib graphs for frequency analysis
- **Database** — SQLite for results tracking
- **Performance Analysis** — CPU/memory profiling tools
- **Batch Processing** — Analyze multiple files at once
- **Export Formats** — JSON, CSV, PDF report generation

---

## Contact & Feedback

- **Instructor**: [Course Instructor Name]
- **Repository**: https://github.com/2024ucp1107-dev/CryptoLabX_10_Daniel_krupa
- **Issues/Questions**: GitHub Issues or direct contact

---

**Last Updated**: August 2026  
**Next Review**: End of Week 1  
**Version**: 1.0
