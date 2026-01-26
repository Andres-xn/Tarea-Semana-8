"""
Sistema de Reservas (POO)
- Modela un hotel con habitaciones y reservas
- Demuestra interacción entre objetos: Hotel, Habitacion, Cliente, Reserva
"""

from datetime import date


class Cliente:
    """Representa a un cliente que puede realizar reservas."""

    def __init__(self, cedula: str, nombre: str):
        self.cedula = cedula
        self.nombre = nombre

    def __str__(self):
        return f"{self.nombre} (CI: {self.cedula})"


class Habitacion:
    """Representa una habitación del hotel."""

    def __init__(self, numero: int, tipo: str, precio_noche: float):
        self.numero = numero
        self.tipo = tipo
        self.precio_noche = precio_noche
        self.ocupada = False  # Estado de disponibilidad

    def marcar_ocupada(self):
        self.ocupada = True

    def marcar_disponible(self):
        self.ocupada = False

    def __str__(self):
        estado = "Ocupada" if self.ocupada else "Disponible"
        return f"Habitación {self.numero} ({self.tipo}) - ${self.precio_noche}/noche - {estado}"


class Reserva:
    """Representa una reserva realizada por un cliente para una habitación."""

    def __init__(self, cliente: Cliente, habitacion: Habitacion, fecha_entrada: date, noches: int):
        self.cliente = cliente
        self.habitacion = habitacion
        self.fecha_entrada = fecha_entrada
        self.noches = noches

    def calcular_total(self) -> float:
        """Calcula el costo total de la reserva."""
        return self.noches * self.habitacion.precio_noche

    def __str__(self):
        return (f"Reserva -> Cliente: {self.cliente}, Habitación: {self.habitacion.numero}, "
                f"Entrada: {self.fecha_entrada}, Noches: {self.noches}, Total: ${self.calcular_total():.2f}")


class Hotel:
    """Administra habitaciones y reservas."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.habitaciones = []
        self.reservas = []

    def agregar_habitacion(self, habitacion: Habitacion):
        """Añade una habitación al hotel."""
        self.habitaciones.append(habitacion)

    def listar_habitaciones(self):
        """Muestra todas las habitaciones."""
        print(f"\nHabitaciones en {self.nombre}:")
        for hab in self.habitaciones:
            print(" -", hab)

    def buscar_habitacion_disponible(self, tipo: str):
        """Devuelve la primera habitación disponible de un tipo."""
        for hab in self.habitaciones:
            if hab.tipo.lower() == tipo.lower() and not hab.ocupada:
                return hab
        return None

    def crear_reserva(self, cliente: Cliente, tipo_habitacion: str, fecha_entrada: date, noches: int):
        """
        Crea una reserva si hay disponibilidad.
        - Interacción entre objetos: Cliente + Habitacion -> Reserva
        """
        habitacion = self.buscar_habitacion_disponible(tipo_habitacion)

        if habitacion is None:
            print(f"\nNo hay habitaciones disponibles del tipo: {tipo_habitacion}")
            return None

        # Se reserva la habitación
        habitacion.marcar_ocupada()
        reserva = Reserva(cliente, habitacion, fecha_entrada, noches)
        self.reservas.append(reserva)

        print("\n Reserva creada con éxito:")
        print(reserva)
        return reserva

    def cancelar_reserva(self, reserva: Reserva):
        """Cancela una reserva y libera la habitación."""
        if reserva in self.reservas:
            reserva.habitacion.marcar_disponible()
            self.reservas.remove(reserva)
            print("\n Reserva cancelada. Habitación liberada.")
        else:
            print("\n No se encontró esa reserva.")

    def listar_reservas(self):
        """Muestra todas las reservas."""
        print(f"\nReservas en {self.nombre}:")
        if not self.reservas:
            print(" - No hay reservas registradas.")
            return
        for r in self.reservas:
            print(" -", r)


def main():
    # Crear hotel (objeto Hotel)
    hotel = Hotel("Hotel Amazónico")

    # Agregar habitaciones (objetos Habitacion)
    hotel.agregar_habitacion(Habitacion(101, "Simple", 25.0))
    hotel.agregar_habitacion(Habitacion(102, "Simple", 25.0))
    hotel.agregar_habitacion(Habitacion(201, "Doble", 40.0))
    hotel.agregar_habitacion(Habitacion(301, "Suite", 65.0))

    # Crear cliente (objeto Cliente)
    cliente1 = Cliente("1102345678", "Andrés Andachi")

    # Ver habitaciones
    hotel.listar_habitaciones()

    # Crear reserva (interacción de objetos)
    reserva1 = hotel.crear_reserva(cliente1, "Simple", date.today(), 3)

    # Listar reservas
    hotel.listar_reservas()

    # Ver estado de habitaciones
    hotel.listar_habitaciones()

    # Cancelar la reserva (si existe)
    if reserva1:
        hotel.cancelar_reserva(reserva1)

    # Listar reservas y habitaciones otra vez
    hotel.listar_reservas()
    hotel.listar_habitaciones()


if __name__ == "__main__":
    main()
