class Calculator:
    """
    Uma classe de calculadora simples para realizar operações matemáticas básicas.
    """

    def sum(self, a: float, b: float) -> float:
        """
        Retorna a soma de dois números.
        """
        self._validate_number(a)
        self._validate_number(b)
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """
        Retorna a diferença entre dois números.
        """
        self._validate_number(a)
        self._validate_number(b)
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """
        Retorna o produto de dois números.
        """
        self._validate_number(a)
        self._validate_number(b)
        return a * b

    def divide(self, a: float, b: float) -> float:
        """
        Retorna a divisão do primeiro número pelo segundo.
        Lança ValueError em caso de divisão por zero.
        """
        self._validate_number(a)
        self._validate_number(b)
        if b == 0:
            raise ValueError("Divisão por zero não é permitida.")
        return a / b

    def _validate_number(self, value):
        """
        Valida se o valor fornecido é do tipo int ou float.
        """
        if not isinstance(value, (int, float)):
            raise TypeError("Os argumentos devem ser do tipo numérico (int ou float).")
