# Enigma Simulator & Simplified Bombe Cryptanalysis (Phase 1 & Phase 2)

A text-based Enigma I simulator (Phase 1) and a simplified, Bombe-inspired
cryptanalysis tool (Phase 2), written in Python 3.10+ using only the standard
library.

## Requirements

- Python 3.10 or newer
- Standard library only (no external packages)

## Files

### Phase 1
- `enigma.py` - Enigma I simulator (`Plugboard`, `Rotor`, `Reflector`, `EnigmaMachine`, `make_machine`)
- `test_enigma_student.py` - my unit tests for Phase 1
- `test_enigma_public_simplified.py` - public tests for Phase 1
- `classical_ciphers.py` - Caesar, substitution and Vigenere ciphers (Part A)

### Phase 2
- `bombe_starter_simplified.py` - simplified Bombe-inspired tool (`crib_alignments`, `CribMenu`, `BombeSimulator`, `CandidateChecker`)
- `test_bombe_public_simplified.py` - public tests for Phase 2
- `test_bombe_student.py` - my extra tests (invalid crib, contradiction, non-unique candidates)
- `phase2_intercepts_simplified.txt` - the two synthetic intercepts (Case A and Case B)
- `report_phase2.md` - Phase 2 report (results, timing, reflection)

Keep all `.py` files in the same folder, because Phase 2 imports `enigma.py`.

## How to Run

### Phase 1: Enigma simulator
```
python enigma.py
```
Type the starting windows (for example AAA), the plugboard pairs (for example
AB CD, or leave it empty), and your message.

```
Starting windows [AAA]: AAA
Plugboard pairs (e.g. AB CD):
Message: HELLOWORLD
Output: ILBDAAMTAZ
Final windows: AAK
```

To decrypt, run it again with the same starting windows and plugboard pairs,
and type the ciphertext as the message.

Part A demo:
```
python classical_ciphers.py
```

Phase 1 tests:
```
python -m unittest -v test_enigma_student.py
python -m unittest -v test_enigma_public_simplified.py
```

### Phase 2: Bombe-inspired search
```
python bombe_starter_simplified.py
python -m unittest -v test_bombe_public_simplified.py
python -m unittest -v test_bombe_student.py
python -m doctest -v bombe_starter_simplified.py
```

## Classes

- `Plugboard` - swaps pairs of letters
- `Rotor` - one rotor with a window position, moves forward and backward
- `Reflector` - sends the signal back through the rotors
- `EnigmaMachine` - puts everything together and handles the rotor stepping
- `CribMenu` - the crib edges (position, plain letter, cipher letter)
- `BombeSimulator` - searches rotor settings and propagates plugboard constraints
- `CandidateChecker` - decrypts the full message with a full key and checks the crib

## Limitations

- Ring settings are always A.
- Only rotors I, II, III and reflector B are used.
- Only letters A-Z are used. Spaces, numbers and punctuation are removed, and
  the rotors step only for letters.
- The plugboard can have at most 10 pairs.
- There is no GUI and no network part.
- Phase 2 is a simplified teaching model, not a copy of the real Turing-Welchman
  Bombe. The plugboard search only follows one connected part of the menu, so a
  stop is a partial result and needs to be checked with a full key.
- The intercepts are synthetic classroom examples, not real WWII messages.