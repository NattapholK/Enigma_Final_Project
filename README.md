# Enigma Simulator & Simplified Bombe Cryptanalysis (Phase 1 & Phase 2)

A text-based Enigma I simulator (Phase 1) and a simplified, Bombe-inspired cryptanalysis tool (Phase 2) written in Python 3.10+ using only the standard library.

## Requirements

- Python 3.10 or newer
- Standard library only (no external packages)

## Files

### Phase 1
- `enigma.py` — Enigma I simulator (`Plugboard`, `Rotor`, `Reflector`, `EnigmaMachine`, `make_machine`)
- `test_enigma_student.py` — Student unit tests for Phase 1
- `test_enigma_public_simplified.py` — Public development tests for Phase 1
- `classical_ciphers.py` — Caesar, monoalphabetic substitution, and Vigenère ciphers

### Phase 2
- `bombe_starter_simplified.py` — Simplified Bombe-inspired cryptanalysis (`crib_alignments`, `CribMenu`, `BombeSimulator`, `CandidateChecker`)
- `test_bombe_public_simplified.py` — Public development tests for Phase 2
- `test_bombe_student.py` — Additional student unit tests (invalid crib, contradiction, nonunique candidates)
- `phase2_intercepts_simplified.txt` — Synthetic classroom intercepts (Case A and Case B)
- `report_phase2.md` — Codebreaking report with results, timings, and reflections

## How to Run

### Phase 1: Enigma Simulator
```bash
python enigma.py