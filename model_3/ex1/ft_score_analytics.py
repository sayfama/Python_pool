import sys

print("=== Player Score Analytics ===")

if len(sys.argv) == 1:
    print("No scores provided. Usage: python3 "
          "ft_score_analytics.py <score1> <score2> ...")
else:
    scoure = []

    for arg in sys.argv[1:]:
        try:
            num = int(arg)
            scoure.append(num)
        except ValueError:
            print(f"Invalid parameter: '{arg}'")

    if scoure:
        print(f"Scores processed: {scoure}")
        print(f"Total players: {len(scoure)}")
        print(f"Total score: {sum(scoure)}")
        print(f"Average score: {sum(scoure) / len(scoure)}")
        print(f"High score: {max(scoure)}")
        print(f"Low score: {min(scoure)}")
        print(f"Score range: {max(scoure) - min(scoure)}")
    else:
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")
