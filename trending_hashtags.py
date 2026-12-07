from collections import Counter
from datetime import datetime, timedelta
import re


class TrendingHashtagDetector:
    def __init__(self, window_minutes=60, top_n=5):
        self.window = timedelta(minutes=window_minutes)
        self.top_n = top_n
        # Each item stores a timestamp and the hashtags in that post.
        self.posts = []

    def add_post(self, text, timestamp):
        """Add a post and return the top hashtags in the current time window.

        Posts should be entered in non-decreasing timestamp order.
        """
        hashtags = re.findall(r"#\w+", text.lower())
        self.posts.append((timestamp, hashtags))

        # Keep posts from the last 60 minutes, including the cutoff time.
        cutoff = timestamp - self.window
        self.posts = [
            (post_time, tags)
            for post_time, tags in self.posts
            if cutoff <= post_time <= timestamp
        ]

        counts = Counter()
        for _, tags in self.posts:
            counts.update(tags)

        return counts.most_common(self.top_n)


def main():
    detector = TrendingHashtagDetector()

    print("Trending Hashtag Detection (60-minute window)")
    print("Enter 'exit' as the post text to stop.")

    while True:
        text = input("\nEnter social media post: ").strip()
        if text.lower() == "exit":
            break

        timestamp_text = input("Enter timestamp (YYYY-MM-DD HH:MM): ").strip()

        try:
            timestamp = datetime.strptime(timestamp_text, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Invalid timestamp. Use YYYY-MM-DD HH:MM.")
            continue

        trending = detector.add_post(text, timestamp)

        print("\nTop 5 Trending Hashtags:")
        if not trending:
            print("No hashtags found in the current 60-minute window.")
        else:
            for tag, frequency in trending:
                print(f"{tag}: {frequency}")


if __name__ == "__main__":
    main()
