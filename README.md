Enigma Simulator (Phase 1)

A simple text-based Enigma I simulator written in Python.

How to run

You need Python 3.10 or newer. No extra packages are needed.

Run the program:

python enigma.py

Then type the starting windows (for example AAA), the plugboard pairs (for example AB CD, or leave it empty), and your message.

Example:

Starting windows [AAA]: AAA
Plugboard pairs (e.g. AB CD):
Message: HELLOWORLD
Output: ILBDAAMTAZ
Final windows: AAK

To decrypt, run the program again with the same starting windows and plugboard pairs, and type the ciphertext as the message.

Run the tests:

python -m unittest -v test_enigma_student.py
Files
enigma.py - the Enigma simulator
test_enigma_student.py - my tests
classical_ciphers.py - Caesar, substitution and Vigenere ciphers (Part A)
Classes
Plugboard - swaps pairs of letters
Rotor - one rotor, it can move forward and has a window position
Reflector - sends the signal back through the rotors
EnigmaMachine - puts everything together and handles the rotor stepping
Limitations
Ring settings are always A.
Only rotors I, II, III and reflector B are used.
Only letters A-Z are encrypted. Spaces, numbers and punctuation are removed.
The plugboard can have at most 10 pairs.
There is no GUI and no code breaking.