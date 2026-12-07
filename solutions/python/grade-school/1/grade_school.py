
class School:
    def __init__(self):
        self.students = {}
        self.added_status = []

    def add_student(self, name, grade):
        # Check whether student already exists in any grade
        already_exists = any(
            name in student_list
            for student_list in self.students.values()
        )

        if already_exists:
            self.added_status.append(False)
            return

        if grade not in self.students:
            self.students[grade] = []

        self.students[grade].append(name)
        self.added_status.append(True)

    def roster(self):
        result = []
        for grade in sorted(self.students):
            result.extend(sorted(self.students[grade]))
        return result

    def grade(self, grade_number):
        return sorted(self.students.get(grade_number, []))

    def added(self):
        return self.added_status
