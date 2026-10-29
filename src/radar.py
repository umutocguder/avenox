# Created by 11Hopem
# Copyright (c) 2026 11Hopem. All rights reserved.
# Licensed under 11Hopem Proprietary License.

"""
Avenox Video Radar and Study Engine.
Tracks, categorizes, and manages educational analysis for Avenox AI channel videos.
"""

import json
import os
import sys
from typing import Dict, List, Optional


class VideoRadar:
    """Manages the catalog of Avenox AI video tutorials and agent blueprints."""

    def __init__(self, data_path: Optional[str] = None):
        if data_path is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            data_path = os.path.join(base_dir, "data", "videos.json")
        self.data_path = data_path
        self.videos: List[Dict] = self._load_data()

    def _load_data(self) -> List[Dict]:
        """Loads video catalog from persistent JSON file."""
        if not os.path.exists(self.data_path):
            return []
        try:
            with open(self.data_path, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError) as err:
            print(f"[ERROR] Failed to load video catalog: {err}", file=sys.stderr)
            return []

    def save_data(self) -> bool:
        """Saves current state to persistent JSON file."""
        try:
            os.makedirs(os.path.dirname(self.data_path), exist_ok=True)
            with open(self.data_path, "w", encoding="utf-8") as file:
                json.dump(self.videos, file, ensure_ascii=False, indent=2)
            return True
        except IOError as err:
            print(f"[ERROR] Failed to save video catalog: {err}", file=sys.stderr)
            return False

    def list_videos(self, category: Optional[str] = None, status: Optional[str] = None) -> List[Dict]:
        """Filters and lists videos according to optional category and watch status."""
        results = self.videos
        if category:
            results = [v for v in results if category.lower() in v.get("category", "").lower()]
        if status:
            results = [v for v in results if v.get("status", "").upper() == status.upper()]
        return results

    def search_videos(self, query: str) -> List[Dict]:
        """Searches videos by keyword in title or category."""
        query_lower = query.lower()
        return [
            v for v in self.videos
            if query_lower in v.get("title", "").lower() or query_lower in v.get("category", "").lower()
        ]

    def mark_status(self, video_id: str, new_status: str, notes: Optional[str] = None) -> bool:
        """Updates the status and optional notes of a specific video."""
        for video in self.videos:
            if video.get("id") == video_id:
                video["status"] = new_status.upper()
                if notes:
                    if "takeaways" not in video or not isinstance(video["takeaways"], list):
                        video["takeaways"] = []
                    video["takeaways"].append(notes)
                return self.save_data()
        return False

    def get_metrics(self) -> Dict[str, int]:
        """Computes summary metrics for learning progress."""
        metrics = {
            "total_videos": len(self.videos),
            "queued": 0,
            "highlighted": 0,
            "in_progress": 0,
            "watched": 0,
        }
        for video in self.videos:
            status = video.get("status", "QUEUED").lower()
            if status in metrics:
                metrics[status] += 1
        return metrics

    def export_study_plan(self, output_path: str) -> bool:
        """Exports an organized Markdown study syllabus for Umut."""
        try:
            categories: Dict[str, List[Dict]] = {}
            for video in self.videos:
                cat = video.get("category", "General")
                if cat not in categories:
                    categories[cat] = []
                categories[cat].append(video)

            lines = [
                "# Avenox AI Complete Video Syllabus & Study Plan",
                "",
                f"> Total Videos Tracked: {len(self.videos)} | High Priority: {sum(1 for v in self.videos if v.get('status') == 'HIGHLIGHTED')}",
                "",
            ]

            for cat, v_list in sorted(categories.items()):
                lines.append(f"## {cat} ({len(v_list)} Videos)")
                lines.append("| Status | Title | Duration | URL |")
                lines.append("| :--- | :--- | :--- | :--- |")
                for v in v_list:
                    status_badge = "⭐ HIGHLIGHT" if v.get("status") == "HIGHLIGHTED" else v.get("status", "QUEUED")
                    lines.append(f"| {status_badge} | {v.get('title')} | {v.get('duration')} | [Watch]({v.get('url')}) |")
                lines.append("")

            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as file:
                file.write("\n".join(lines))
            return True
        except IOError as err:
            print(f"[ERROR] Failed to export syllabus: {err}", file=sys.stderr)
            return False


def main():
    radar = VideoRadar()
    if len(sys.argv) < 2:
        print("Usage: python3 -m src.radar [list|metrics|search <query>|export]")
        sys.exit(0)

    cmd = sys.argv[1].lower()
    if cmd == "metrics":
        print(json.dumps(radar.get_metrics(), indent=2))
    elif cmd == "list":
        for v in radar.list_videos()[:15]:
            print(f"[{v.get('status')}] {v.get('title')} ({v.get('duration')}) -> {v.get('url')}")
    elif cmd == "search" and len(sys.argv) > 2:
        query = " ".join(sys.argv[2:])
        results = radar.search_videos(query)
        print(f"Found {len(results)} matches for '{query}':")
        for v in results:
            print(f"- {v.get('title')} [{v.get('category')}] ({v.get('url')})")
    elif cmd == "export":
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        out = os.path.join(base_dir, "SYLLABUS.md")
        radar.export_study_plan(out)
        print(f"Exported study plan to {out}")


if __name__ == "__main__":
    main()
