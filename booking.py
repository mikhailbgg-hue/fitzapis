"""Логика записи на групповые тренировки (серверная часть «ФитЗапись»)."""
from dataclasses import dataclass, field


@dataclass
class Training:
    title: str
    coach: str
    time: str
    capacity: int
    clients: list = field(default_factory=list)

    @property
    def free_places(self) -> int:
        return self.capacity - len(self.clients)

    def book(self, client: str) -> bool:
        """Записывает клиента, если есть свободные места и он ещё не записан."""
        if client in self.clients or self.free_places <= 0:
            return False
        self.clients.append(client)
        return True

    def cancel(self, client: str) -> bool:
        """Отменяет запись клиента."""
        if client not in self.clients:
            return False
        self.clients.remove(client)
        return True


if __name__ == "__main__":
    yoga = Training("Йога", "Иванова А.С.", "Пн 19:00", capacity=2)
    print(yoga.book("client1"), yoga.book("client2"), yoga.book("client3"))
    print("Свободных мест:", yoga.free_places)
