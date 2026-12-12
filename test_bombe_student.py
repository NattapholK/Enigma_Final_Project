import unittest
from bombe_starter_simplified import (
    crib_alignments, CribMenu, BombeSimulator, CandidateChecker,
)
from enigma import make_machine


class TestBombeStudent(unittest.TestCase):
    def test_invalid_crib_and_offset(self):
        self.assertEqual(crib_alignments('ABCD', 'ABCDE'), [])
        with self.assertRaises(ValueError):
            BombeSimulator('ABCD', '123!')
        with self.assertRaises(ValueError):
            CribMenu('QAXD', 'AB', 1)

    def test_plugboard_contradiction_rejected(self):
        ciphertext = make_machine(positions='ABC', pairs=('AZ', 'BY')).process_text('CRYPTOGRAPHYANDCODING')
        attack = BombeSimulator(ciphertext, 'CRYPTOGRAPHYANDCODING')
        with self.assertRaises(ValueError):
            attack.propagate(attack.menu(0), ('I', 'II', 'III'), 'ABC', 'C', 'X')

    def test_nonunique_candidates_for_short_crib(self):
        ciphertext = make_machine(positions='AAA').process_text('HELLO')
        attack = BombeSimulator(ciphertext, 'H')
        matches = attack.search_no_plugboard(
            orders=[('I', 'II', 'III')],
            offsets=[0],
            positions=['AAA', 'AAB', 'AAC', 'AAD', 'AAE', 'AAF', 'AAG', 'AAH', 'AAI', 'AAJ', 'AAK', 'AAL', 'AAM', 'AAN', 'AAO', 'AAP', 'AAQ', 'AAR', 'AAS', 'AAT', 'AAU', 'AAV', 'AAW', 'AAX', 'AAY', 'AAZ'],
        )
        self.assertIn((('I', 'II', 'III'), 'AAA', 0), matches)
        checker = CandidateChecker(ciphertext, 'H', 0)
        self.assertTrue(checker.check(('I', 'II', 'III'), 'AAA', ())['matches_crib'])


if __name__ == '__main__':
    unittest.main()