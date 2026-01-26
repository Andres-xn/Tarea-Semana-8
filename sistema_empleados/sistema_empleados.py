

from abc import ABC, abstractmethod


class Empleado(ABC):
 


    def __init__(self, nombre: str, salario_base: float):
        self.__nombre = nombre
        self.salario_base = salario_base  # usa el setter para validar

    # Encapsulación: getters / setters con property
    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def salario_base(self) -> float:
        return self.__salario_base

    @salario_base.setter
    def salario_base(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("El salario base no puede ser negativo.")
        self.__salario_base = valor

    def mostrar_info(self) -> str:
        """Método común (no abstracto)."""
        return f"Empleado: {self.nombre} | Salario base: ${self.salario_base:.2f}"

    @abstractmethod
    def calcular_pago(self) -> float:
        """
        Método abstracto.
        Polimorfismo: cada clase hija lo implementa a su manera.
        """
        pass


class EmpleadoTiempoCompleto(Empleado):
    


    def __init__(self, nombre: str, salario_base: float, bono: float):
        super().__init__(nombre, salario_base)
        self.bono = bono  # setter con validación

    @property
    def bono(self) -> float:
        return self.__bono

    @bono.setter
    def bono(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("El bono no puede ser negativo.")
        self.__bono = valor

    def calcular_pago(self) -> float:
        """Pago mensual = salario_base + bono"""
        return self.salario_base + self.bono

    def mostrar_info(self) -> str:
        """Sobrescritura (opcional) para mostrar más datos."""
        return f"{super().mostrar_info()} | Bono: ${self.bono:.2f}"


class EmpleadoPorHoras(Empleado):
    """
    Clase derivada (hereda de Empleado).
    Conceptos:
    - Encapsulación: atributo privado __horas_trabajadas
    - Polimorfismo: sobrescribe calcular_pago()
    """

    def __init__(self, nombre: str, tarifa_hora: float, horas_trabajadas: int):
        # Usamos salario_base como "tarifa por hora" en este caso
        super().__init__(nombre, tarifa_hora)
        self.horas_trabajadas = horas_trabajadas

    @property
    def horas_trabajadas(self) -> int:
        return self.__horas_trabajadas

    @horas_trabajadas.setter
    def horas_trabajadas(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("Las horas trabajadas no pueden ser negativas.")
        self.__horas_trabajadas = valor

    def calcular_pago(self) -> float:
        """Pago = tarifa_hora * horas_trabajadas"""
        return self.salario_base * self.horas_trabajadas

    def mostrar_info(self) -> str:
        return f"{super().mostrar_info()} | Horas: {self.horas_trabajadas}"


def imprimir_pago(empleado: Empleado) -> None:
    """
    Ejemplo extra de polimorfismo:
    Esta función recibe cualquier objeto que sea Empleado (o hijo de Empleado)
    y llama a calcular_pago() sin importar la clase concreta.
    """
    print(empleado.mostrar_info())
    print(f"Pago calculado: ${empleado.calcular_pago():.2f}")
    print("-" * 50)


def main():
    # Creación de objetos (instancias)
    e1 = EmpleadoTiempoCompleto(nombre="Ana", salario_base=800, bono=150)
    e2 = EmpleadoPorHoras(nombre="Carlos", tarifa_hora=5, horas_trabajadas=160)

    # Lista con objetos de diferentes clases (polimorfismo)
    empleados = [e1, e2]

    print("=== Sistema de Empleados (POO) ===")
    for emp in empleados:
        imprimir_pago(emp)

    # Demostración de encapsulación (uso de setter con validación)
    # Descomenta para probar el error:
    # e1.bono = -10  # ValueError


if __name__ == "__main__":
    main()
