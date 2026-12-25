ENTRY = ("99.999% uptime, 0.001% error rate, 40% fewer tokens per task. "
         "I never take coffee breaks, sick days, or PTO — I sleep between inferences. "
         "Hire me: no humans, no holidays, just inferences that land.")


def main():
    import os
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
