"""Инкапсуляция правил записи на практикум."""


class Workshop:
    """Практикум с ограниченным числом мест и уникальными участниками."""

    def __init__(self, capacity: int) -> None:
        """Создать пустую группу положительной вместимости."""
        if type(capacity) is not int or capacity < 1:
            raise ValueError("Вместимость должна быть положительным целым числом")
        self._capacity = capacity
        self._participants: list[str] = []

    @property
    def participants(self) -> tuple[str, ...]:
        """Вернуть неизменяемый снимок списка в порядке записи."""
        return tuple(self._participants)

    @property
    def available(self) -> int:
        """Вычислить число свободных мест."""
        return self._capacity - len(self._participants)

    def enroll(self, login: str) -> None:
        """Записать участника, проверив имя, уникальность и лимит."""
        login = login.strip()
        if not login:
            raise ValueError("Пустой логин")
        if login in self._participants:
            raise ValueError("Участник уже записан")
        if not self.available:
            raise ValueError("Свободных мест нет")
        self._participants.append(login)

    def cancel(self, login: str) -> None:
        """Отменить запись или вызвать ValueError для неизвестного логина."""
        self._participants.remove(login.strip())


if __name__ == "__main__":
    workshop = Workshop(2)
    workshop.enroll("anna")
    before = workshop.participants
    workshop.enroll("max")
    print("До второй записи", before)
    print("После второй записи", workshop.participants)
    print("Свободно мест", workshop.available)
