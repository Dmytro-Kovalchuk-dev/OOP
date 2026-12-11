"""Задача 6.2: система сповіщень."""
from validators import require_text

SMS_LIMIT = 20


class Notifier:
    """Відправник сповіщень; send() перевіряє дані, формат задає нащадок."""

    def send(self, to, text):
        """Надіслати text адресату to; повертає надіслане повідомлення."""
        recipient = require_text(to, "to").strip()
        return self._compose(recipient, require_text(text, "text"))

    def _compose(self, to, text):
        """Сформувати повідомлення; реалізує нащадок."""
        raise NotImplementedError("_compose() має реалізувати нащадок")


class EmailNotifier(Notifier):
    """Лист: текст надсилається повністю."""

    def _compose(self, to, text):
        """Повідомлення електронною поштою."""
        return f"[email] {to}: {text}"


class SmsNotifier(Notifier):
    """SMS: текст обрізається до 20 символів."""

    def _compose(self, to, text):
        """SMS з обрізаним текстом."""
        return f"[sms] {to}: {text[:SMS_LIMIT]}"


class PushNotifier(Notifier):
    """Push-сповіщення: текст надсилається повністю."""

    def _compose(self, to, text):
        """Push-повідомлення."""
        return f"[push] {to}: {text}"


def broadcast(notifiers, to, text):
    """Надіслати повідомлення всіма відправниками; список результатів."""
    return [notifier.send(to, text) for notifier in notifiers]


if __name__ == "__main__":
    channels = [EmailNotifier(), SmsNotifier(), PushNotifier()]
    text = "Ваше замовлення №12345 вже в дорозі"
    for message in broadcast(channels, "ivan", text):
        print(message)
