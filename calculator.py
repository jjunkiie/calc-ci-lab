class Calculator:
    def add(self, a: float, b: float) -> float:
        return a + b
    def subtract(self, a: float, b: float) -> float:
           return a - b  # исправлено: был порядок b - a
    def multiply(self, a: float, b: float) -> float:
        return a * b  # исправлено: было захардкоженное 4.0

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Деление на ноль невозможно")  # исправлено: вместо return 0.0
        return a / b
