
def recite(start_verse, end_verse):
    animals = [
        "fly", "spider", "bird", "cat",
        "dog", "goat", "cow", "horse"
    ]

    special_lines = [
        "",
        "It wriggled and jiggled and tickled inside her.",
        "How absurd to swallow a bird!",
        "Imagine that, to swallow a cat!",
        "What a hog, to swallow a dog!",
        "Just opened her throat and swallowed a goat!",
        "I don't know how she swallowed a cow!",
        "She's dead, of course!"
    ]

    result = []

    for verse_number in range(start_verse, end_verse + 1):
        animal = animals[verse_number - 1]

        lines = [
            f"I know an old lady who swallowed a {animal}."
        ]

        if verse_number == 8:
            lines.append("She's dead, of course!")
        else:
            if special_lines[verse_number - 1]:
                lines.append(special_lines[verse_number - 1])

            for i in range(verse_number - 1, 0, -1):
                current = animals[i]
                previous = animals[i - 1]

                if current == "spider":
                    lines.append(
                        "She swallowed the spider to catch the fly."
                    )
                else:
                    catch_phrase = ""

                    if previous == "spider":
                        catch_phrase = (
                            " that wriggled and jiggled "
                            "and tickled inside her"
                        )

                    lines.append(
                        f"She swallowed the {current} to catch "
                        f"the {previous}{catch_phrase}."
                    )

            lines.append(
                "I don't know why she swallowed the fly. Perhaps she'll die."
            )

        if result:
            result.append("")

        result.extend(lines)

    return result
