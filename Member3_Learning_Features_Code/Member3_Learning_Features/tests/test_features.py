import unittest
from features.learning_content import get_all_topics, get_topic
from features.quiz import get_questions, check_answer
from features.real_world import get_applications
from features.challenges import get_challenges
from features.video_learning import video_search_url

class TestLearningFeatures(unittest.TestCase):
    def test_all_eight_topics_have_content(self):
        self.assertEqual(len(get_all_topics()), 8)
        for topic in get_all_topics():
            self.assertIsNotNone(get_topic(topic))

    def test_quiz_questions_and_answer(self):
        questions = get_questions("Stack")
        self.assertGreaterEqual(len(questions), 5)
        result = check_answer(questions[0], questions[0]["answer"])
        self.assertTrue(result["correct"])

    def test_applications_and_challenges(self):
        self.assertTrue(get_applications("Stack"))
        self.assertTrue(get_challenges("Stack"))

    def test_video_url(self):
        self.assertIn("youtube.com/results", video_search_url("Stack"))

if __name__ == "__main__":
    unittest.main()
