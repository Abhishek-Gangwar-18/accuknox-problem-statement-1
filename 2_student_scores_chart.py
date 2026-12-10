import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import matplotlib.pyplot as plt
import requests

SAMPLE_SCORES = [
    {"student": "Alice", "score": 88},
    {"student": "Bob", "score": 76},
    {"student": "Charlie", "score": 93},
    {"student": "Diana", "score": 84},
    {"student": "Ethan", "score": 71},
    {"student": "Fiona", "score": 95},
]


class _MockScoresHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        payload = json.dumps(SAMPLE_SCORES).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format: str, *args) -> None:
        pass


def fetch_scores_from_api(api_url: str) -> list[dict]:
    """Fetch student test scores from a REST API endpoint."""
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    return response.json()


def calculate_average(scores: list[dict]) -> float:
    """Calculate the mean test score."""
    if not scores:
        return 0.0
    return sum(item["score"] for item in scores) / len(scores)


def plot_scores(scores: list[dict], average: float, output_path: str = "student_scores_chart.png") -> None:
    """Create and save a bar chart of student test scores with an average line."""
    students = [item["student"] for item in scores]
    values = [item["score"] for item in scores]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(students, values, color="#4C78A8", edgecolor="#2F4B6C")
    plt.axhline(average, color="#E45756", linestyle="--", linewidth=1.8, label=f"Average: {average:.2f}")

    for bar, val in zip(bars, values):
        plt.text(bar.get_x() + bar.get_width() / 2, val + 1, str(val), ha="center", va="bottom", fontsize=9)

    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    print(f"Average score: {average:.2f}")
    print(f"Chart saved to {output_path}")


def main() -> None:
    server = HTTPServer(("127.0.0.1", 0), _MockScoresHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        scores = fetch_scores_from_api(f"http://127.0.0.1:{port}/scores")
    finally:
        server.shutdown()

    average = calculate_average(scores)
    plot_scores(scores, average)


if __name__ == "__main__":
    main()
