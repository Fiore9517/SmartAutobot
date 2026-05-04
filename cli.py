"""
smart-autobot / cli.py
Interactive CLI — run automation tasks without starting the server.
Usage:  python cli.py
"""

import json
import sys


def menu():
    print("\n" + "=" * 50)
    print("  Smart Autobot — CLI")
    print("=" * 50)
    print("  1. Generate AI smart reply")
    print("  2. Summarize text")
    print("  3. Analyze sentiment of reviews")
    print("  4. Extract reservation from message")
    print("  5. Generate CSV report")
    print("  0. Exit")
    print("=" * 50)
    return input("Choose an option: ").strip()


def run_smart_reply():
    ctx = input("Business context (e.g. Italian restaurant): ").strip()
    msg = input("Customer message: ").strip()
    from tasks.ai_tasks import smart_reply
    print("\n💬 Generated reply:\n")
    print(smart_reply(msg, ctx))


def run_summarize():
    print("Paste the text to summarize (press Enter twice to finish):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    text = "\n".join(lines)
    max_w = input("Max words (default 80): ").strip()
    from tasks.ai_tasks import summarize_text
    print("\n📝 Summary:\n")
    print(summarize_text(text, int(max_w) if max_w else 80))


def run_sentiment():
    print("Enter reviews one per line (empty line to finish):")
    reviews = []
    while True:
        r = input(f"Review {len(reviews)+1}: ").strip()
        if not r:
            break
        reviews.append(r)
    from tasks.ai_tasks import analyze_sentiment
    result = analyze_sentiment(reviews)
    print("\n📊 Sentiment analysis:")
    print(json.dumps(result, indent=2, ensure_ascii=False))


def run_extract():
    msg = input("WhatsApp reservation message: ").strip()
    from tasks.ai_tasks import extract_reservation
    result = extract_reservation(msg)
    print("\n📅 Extracted reservation:")
    print(json.dumps(result, indent=2, ensure_ascii=False))


def run_csv_report():
    path = input("CSV file path: ").strip()
    out  = input("Output .txt path (leave blank to skip): ").strip() or None
    from tasks.data_tasks import csv_to_report
    try:
        report = csv_to_report(path, out)
        print(f"\n📄 Report for {report['file']} ({report['rows']} rows):")
        for col, stats in report["stats"].items():
            print(f"  {col}: avg={stats['avg']}, min={stats['min']}, max={stats['max']}")
        if out:
            print(f"  Saved to {out}")
    except FileNotFoundError as e:
        print(f"  Error: {e}")


ACTIONS = {
    "1": run_smart_reply,
    "2": run_summarize,
    "3": run_sentiment,
    "4": run_extract,
    "5": run_csv_report,
}

if __name__ == "__main__":
    while True:
        choice = menu()
        if choice == "0":
            print("Bye!")
            sys.exit(0)
        action = ACTIONS.get(choice)
        if action:
            try:
                action()
            except Exception as e:
                print(f"  Error: {e}")
        else:
            print("  Invalid option.")
