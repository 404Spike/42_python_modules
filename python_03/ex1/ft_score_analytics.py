import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    argc = len(sys.argv)
    if argc == 1:
        print(
            "No scores provided. "
            "Usage: python3 ft_score_analytics.py <score1> <score2> ..."
        )
    else:
        scores = sys.argv[1:]
        try:
            i = 0
            while i < len(scores):
                scores[i] = int(scores[i])
                i += 1
            print(f"Scores processed: {scores}")
            print(f"Total players: {len(scores)}")
            print(f"Total score: {sum(scores)}")
            print(f"Average score: {sum(scores) / len(scores)}")
            print(f"High score: {max(scores)}")
            print(f"Low score: {min(scores)}")
            print(f"Score range: {max(scores) - min(scores)}")
        except ValueError:
            print(f"'{scores[i]}' doesn't seem like a valid score")
