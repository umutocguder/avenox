# Created by 11Hopem
# Copyright (c) 2026 11Hopem. All rights reserved.
# Licensed under 11Hopem Proprietary License.

import json
import os
import tempfile
import unittest

from src.radar import VideoRadar


class TestVideoRadar(unittest.TestCase):
    """Unit tests for Avenox Video Radar and Study Engine."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_data_path = os.path.join(self.temp_dir.name, "videos.json")
        sample_data = [
            {
                "id": "vid1",
                "title": "Hermes Agent Deep Dive",
                "url": "https://www.youtube.com/watch?v=vid1",
                "duration": "15:00",
                "category": "Hermes Agent & Ecosystem",
                "status": "HIGHLIGHTED",
                "takeaways": []
            },
            {
                "id": "vid2",
                "title": "Second Brain Setup with Claude",
                "url": "https://www.youtube.com/watch?v=vid2",
                "duration": "20:00",
                "category": "Second Brain & Autonomous Memory",
                "status": "QUEUED",
                "takeaways": []
            },
            {
                "id": "vid3",
                "title": "Reverse Engineering AI Basics",
                "url": "https://www.youtube.com/watch?v=vid3",
                "duration": "10:00",
                "category": "Reverse Engineering AI (REA)",
                "status": "WATCHED",
                "takeaways": ["Initial insight"]
            }
        ]
        with open(self.test_data_path, "w", encoding="utf-8") as f:
            json.dump(sample_data, f)
        self.radar = VideoRadar(data_path=self.test_data_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_and_count(self):
        self.assertEqual(len(self.radar.videos), 3)

    def test_list_with_category_filter(self):
        hermes_videos = self.radar.list_videos(category="hermes")
        self.assertEqual(len(hermes_videos), 1)
        self.assertEqual(hermes_videos[0]["id"], "vid1")

    def test_list_with_status_filter(self):
        queued_videos = self.radar.list_videos(status="QUEUED")
        self.assertEqual(len(queued_videos), 1)
        self.assertEqual(queued_videos[0]["id"], "vid2")

    def test_search_videos(self):
        results = self.radar.search_videos("claude")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["id"], "vid2")

    def test_mark_status(self):
        success = self.radar.mark_status("vid2", "WATCHED", "Learned Jev compiler")
        self.assertTrue(success)
        updated = self.radar.list_videos(status="WATCHED")
        self.assertEqual(len(updated), 2)
        target = [v for v in updated if v["id"] == "vid2"][0]
        self.assertIn("Learned Jev compiler", target["takeaways"])

    def test_metrics(self):
        metrics = self.radar.get_metrics()
        self.assertEqual(metrics["total_videos"], 3)
        self.assertEqual(metrics["highlighted"], 1)
        self.assertEqual(metrics["queued"], 1)
        self.assertEqual(metrics["watched"], 1)

    def test_export_study_plan(self):
        out_md = os.path.join(self.temp_dir.name, "TEST_SYLLABUS.md")
        success = self.radar.export_study_plan(out_md)
        self.assertTrue(success)
        self.assertTrue(os.path.exists(out_md))
        with open(out_md, "r", encoding="utf-8") as f:
            content = f.read()
            self.assertIn("Avenox AI Complete Video Syllabus", content)
            self.assertIn("Hermes Agent Deep Dive", content)


if __name__ == "__main__":
    unittest.main()
