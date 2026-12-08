
class Scale:
    SHARP_KEYS = [
        "G", "D", "A", "E", "B", "F#", "C",
        "e", "b", "f#", "c#", "g#", "d#", "a"
    ]

    FLAT_KEYS = [
        "F", "Bb", "Eb", "Ab", "Db", "Gb",
        "d", "g", "c", "f", "bb", "eb"
    ]

    SHARPS = [
        "A", "A#", "B", "C", "C#", "D",
        "D#", "E", "F", "F#", "G", "G#"
    ]

    FLATS = [
        "A", "Bb", "B", "C", "Db", "D",
        "Eb", "E", "F", "Gb", "G", "Ab"
    ]

    def __init__(self, tonic):
        self.tonic = tonic
        self.tonic_upper = tonic.capitalize()

        if tonic in self.SHARP_KEYS:
            self.notes = self.SHARPS
        elif tonic in self.FLAT_KEYS:
            self.notes = self.FLATS
        else:
            self.notes = self.SHARPS

    def chromatic(self):
        start = self.notes.index(self.tonic_upper)

        return [
            self.notes[(start + i) % 12]
            for i in range(12)
        ]

    def interval(self, intervals):
        scale = [self.tonic_upper]

        current_index = self.notes.index(self.tonic_upper)

        for step in intervals:
            if step == "m":
                current_index += 1
            elif step == "M":
                current_index += 2
            elif step == "A":
                current_index += 3

            scale.append(self.notes[current_index % 12])

        return scale
