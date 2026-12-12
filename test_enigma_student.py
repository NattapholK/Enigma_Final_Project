"""Student tests for enigma.py (rings fixed at A).

Run:  python -m unittest -v test_enigma_student.py
"""
import unittest

from enigma import ALPHABET, REFLECTOR_B, Plugboard, Reflector, Rotor, make_machine

ROTOR_I = "EKMFLGDQVZNTOWYHXUSPAIBRCJ"


class TestEnigmaStudent(unittest.TestCase):
    def test_reference_vectors(self):
        self.assertEqual(make_machine().process_text("AAAAA"), "BDZGO")
        self.assertEqual(make_machine().process_text("HELLOWORLD"), "ILBDAAMTAZ")

    def test_invalid_plugboard_pairs(self):
        for bad in (("AB", "BC"), ("AA",), ("A",), ("ABC",), ("A1",)):
            with self.subTest(pairs=bad):
                with self.assertRaises(ValueError):
                    Plugboard(bad)
        too_many = ("AB", "CD", "EF", "GH", "IJ", "KL", "MN", "OP", "QR", "ST", "UV")
        with self.assertRaises(ValueError):
            Plugboard(too_many)

    def test_rotor_position_validation(self):
        rotor = Rotor("I", ROTOR_I, "Q")
        for bad in ("", "AB", "1", "?", 5, None):
            with self.subTest(value=bad):
                with self.assertRaises(ValueError):
                    rotor.position = bad
        self.assertEqual(rotor.position, "A")  # unchanged after failures

    def test_rotor_forward_backward_inverse(self):
        rotor = Rotor("I", ROTOR_I, "Q")
        for pos in ALPHABET:
            rotor.position = pos
            for x in range(26):
                self.assertEqual(rotor.backward(rotor.forward(x)), x)

    def test_reflector_rejects_bad_wiring(self):
        with self.assertRaises(ValueError):
            Reflector(ALPHABET)              # maps letters to themselves
        with self.assertRaises(ValueError):
            Reflector(ALPHABET[1:] + "A")    # permutation but not reciprocal
        reflector = Reflector(REFLECTOR_B)
        for x in range(26):
            self.assertNotEqual(reflector.reflect(x), x)

    def test_double_stepping(self):
        machine = make_machine(positions="ADU")
        seen = []
        for _ in range(3):
            machine.encipher_letter("A")
            seen.append(machine.positions)
        self.assertEqual(seen, ["ADV", "AEW", "BFX"])

    def test_nonletters_ignored_without_stepping(self):
        machine = make_machine()
        self.assertEqual(machine.process_text("1 2,3!"), "")
        self.assertEqual(machine.positions, "AAA")
        self.assertEqual(make_machine().process_text("hello, world 123!"),
                         make_machine().process_text("HELLOWORLD"))

    def test_round_trip_with_fresh_machines(self):
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"))
        cipher = make_machine(**settings).process_text("ATTACK")
        self.assertEqual(make_machine(**settings).process_text(cipher), "ATTACK")

    def test_no_letter_encrypts_to_itself(self):
        machine = make_machine(positions="QEV", pairs=("AB", "CD"))
        for ch in ALPHABET * 3:
            self.assertNotEqual(machine.encipher_letter(ch), ch)

    def test_set_positions_is_atomic(self):
        machine = make_machine(positions="ADU")
        with self.assertRaises(ValueError):
            machine.set_positions("A?A")
        self.assertEqual(machine.positions, "ADU")


if __name__ == "__main__":
    unittest.main()