"""Run: python -m unittest"""
import unittest

from bot import FALLBACK, FAQBot


class TestBot(unittest.TestCase):
    bot = FAQBot()

    def test_every_faq_matches_itself(self):
        for faq in self.bot.faqs:
            self.assertEqual(self.bot.reply(faq["q"])[0], faq["a"])

    def test_reworded_questions(self):
        for question, word in [("how to make strong passwords", "passphrase"),
                               ("is wifi in public safe", "untrusted"),
                               ("my account got hacked", "Change the password")]:
            self.assertIn(word, self.bot.reply(question)[0])

    def test_unrelated_question(self):
        self.assertEqual(self.bot.reply("best biryani in Kochi")[0], FALLBACK)


if __name__ == "__main__":
    unittest.main()
