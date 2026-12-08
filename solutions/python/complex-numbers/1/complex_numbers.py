
import math


class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __eq__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        if not isinstance(other, ComplexNumber):
            return NotImplemented

        return (
            self.real == other.real
            and self.imaginary == other.imaginary
        )

    def __add__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        return ComplexNumber(
            self.real + other.real,
            self.imaginary + other.imaginary
        )

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        return ComplexNumber(
            self.real - other.real,
            self.imaginary - other.imaginary
        )

    def __rsub__(self, other):
        return ComplexNumber(other, 0) - self

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        real = (
            self.real * other.real
            - self.imaginary * other.imaginary
        )

        imaginary = (
            self.real * other.imaginary
            + self.imaginary * other.real
        )

        return ComplexNumber(real, imaginary)

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        denominator = (
            other.real ** 2 + other.imaginary ** 2
        )

        if denominator == 0:
            raise ZeroDivisionError("Cannot divide by zero")

        real = (
            self.real * other.real
            + self.imaginary * other.imaginary
        ) / denominator

        imaginary = (
            self.imaginary * other.real
            - self.real * other.imaginary
        ) / denominator

        return ComplexNumber(real, imaginary)

    def __rtruediv__(self, other):
        return ComplexNumber(other, 0) / self

    def __abs__(self):
        return math.sqrt(
            self.real ** 2 + self.imaginary ** 2
        )

    def conjugate(self):
        return ComplexNumber(
            self.real,
            -self.imaginary
        )

    def exp(self):
        real = math.exp(self.real) * math.cos(self.imaginary)
        imaginary = math.exp(self.real) * math.sin(self.imaginary)

        return ComplexNumber(real, imaginary)
