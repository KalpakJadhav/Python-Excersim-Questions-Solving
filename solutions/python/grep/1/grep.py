
def grep(pattern, flags, files):
    results = []

    show_line_number = "-n" in flags
    show_filename_only = "-l" in flags
    ignore_case = "-i" in flags
    invert_match = "-v" in flags
    exact_match = "-x" in flags

    search_pattern = pattern.lower() if ignore_case else pattern

    multiple_files = len(files) > 1

    for filename in files:
        matched_file = False

        with open(filename, "r") as file:
            lines = file.readlines()

        for line_number, line in enumerate(lines, start=1):
            content = line.rstrip("\n")

            compare_line = content.lower() if ignore_case else content

            if exact_match:
                matches = compare_line == search_pattern
            else:
                matches = search_pattern in compare_line

            if invert_match:
                matches = not matches

            if matches:
                matched_file = True

                if show_filename_only:
                    continue

                output = ""

                if multiple_files:
                    output += filename + ":"

                if show_line_number:
                    output += str(line_number) + ":"

                output += content
                results.append(output)

        if show_filename_only and matched_file:
            results.append(filename)

    # Return one string instead of a list
    if not results:
        return ""

    return "\n".join(results) + "\n"
