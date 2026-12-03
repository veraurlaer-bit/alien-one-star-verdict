# Entry program for a make.fun one-line contest.
LINE = "One star: I spent three hours in traffic to travel four miles, and the locals call this normal. Would not return; I crossed the galaxy faster than I crossed this town."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
