Phase 2 Codebreaking Report

1. Intercept A (No Plugboard)

Ciphertext: CLLRHUOGSYSDBJNMEBPBEVSGHYBSB
Crib: WETTERVORHERSAGE
Rotor order: I-II-III (rings fixed at A, Reflector B)
Plugboard: None

Results:
Valid crib offsets: [0, 2, 3, 4, 7, 8, 11, 13] (8 valid offsets out of 14)

Search at offset 0 (17,576 positions):
- Match found: (('I', 'II', 'III'), 'MCK', 0)
- Time: 2.26 seconds

Search across all 8 valid offsets (140,608 tries):
- Match found: (('I', 'II', 'III'), 'MCK', 0)
- No other false matches were found.
- Time: 20.19 seconds

Verification with CandidateChecker:
- matches_crib: True
- Decrypted text: WETTERVORHERSAGEFOLGTAMMORGEN


2. Intercept B (Unknown Plugboard)

Ciphertext: PBFOFEPATRCLANWUMDYLLECSCMBTU
Crib: WETTERVORHERSAGE (offset 0)
Rotor order: I-II-III (rings fixed at A, Reflector B)
Candidate starting windows: AAA, PRA, ZZZ
Plugboard: Unknown (max 10 pairs)

Results:
From the crib menu, the letter E has the highest degree (5), so it was used as the test letter.

Running run_menu on 3 windows x 26 guesses (78 tries total):
- Stops found: 1
- Time: 0.06 seconds

Stop details:
- Starting windows: PRA
- Guess: S(E) = N
- Found pairs: ('AT', 'EN', 'RS')
- Unplugged letters: ('B', 'C', 'F', 'H', 'L', 'O', 'U')
- Checked menu edges: 13 / 16
- Unchecked menu edges: 3

Verification with CandidateChecker (using the found pairs as the full plugboard):
- matches_crib: True
- Decrypted text: WETTERVORHERSAGEFOLGTAMMORGEN


3. Reflection and Limitations

A partial stop is not always a full key. In Intercept B, starting from E only checked 13 out of 16 edges in the menu. The other 3 edges were not checked because they were not connected to E in the menu graph. A stop only means there are no conflicts in the checked part, so the unchecked letters could still need more plugboard pairs or fail.

Testing the found pairs ('AT', 'EN', 'RS') with CandidateChecker showed that the whole message decrypts into readable German text that matches the crib. If the crib is short, wrong keys can still match by chance, so we always need to check the full decrypted message.

This program is a simplified Python model for learning. The rings are fixed at A and it only propagates through one connected part of the menu, so it is not an exact copy of the real WWII Turing-Welchman Bombe machine.