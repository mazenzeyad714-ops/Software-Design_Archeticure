# ================================================
#   Notification Management System
#   Design Patterns: Singleton, Observer, Factory
# ================================================

# --------- FACTORY PATTERN ---------
# Creates different types of notifications without exposing creation logic

class Notification:
    """Base class for all notification types."""
    def send(self, recipient: str, message: str):
        raise NotImplementedError


class EmailNotification(Notification):
    def send(self, recipient: str, message: str):
        print(f"[EMAIL] To: {recipient} | Message: {message}")


class SMSNotification(Notification):
    def send(self, recipient: str, message: str):
        print(f"[SMS]   To: {recipient} | Message: {message}")


class PushNotification(Notification):
    def send(self, recipient: str, message: str):
        print(f"[PUSH]  To: {recipient} | Message: {message}")


class NotificationFactory:
    """Factory that creates the correct notification object based on type."""
    @staticmethod
    def create(notification_type: str) -> Notification:
        types = {
            "email": EmailNotification,
            "sms":   SMSNotification,
            "push":  PushNotification,
        }
        if notification_type not in types:
            raise ValueError(f"Unknown notification type: '{notification_type}'")
        return types[notification_type]()


# --------- OBSERVER PATTERN ---------
# Users subscribe to events; when an event fires, all subscribers are notified

class Observer:
    """Represents a user who can receive notifications."""
    def __init__(self, name: str, preferred_channel: str):
        self.name = name
        self.preferred_channel = preferred_channel  # email / sms / push

    def update(self, event_name: str, message: str):
        notification = NotificationFactory.create(self.preferred_channel)
        notification.send(self.name, f"[{event_name}] {message}")


class EventSubject:
    """Holds a list of subscribers and notifies them when an event occurs."""
    def __init__(self, event_name: str):
        self.event_name = event_name
        self._observers: list[Observer] = []

    def subscribe(self, observer: Observer):
        self._observers.append(observer)
        print(f"  >> {observer.name} subscribed to '{self.event_name}'")

    def unsubscribe(self, observer: Observer):
        self._observers.remove(observer)
        print(f"  >> {observer.name} unsubscribed from '{self.event_name}'")

    def notify(self, message: str):
        print(f"\n[EVENT: {self.event_name}] Broadcasting to {len(self._observers)} subscriber(s)...")
        for observer in self._observers:
            observer.update(self.event_name, message)


# --------- SINGLETON PATTERN ---------
# Ensures only ONE NotificationManager exists throughout the entire application

class NotificationManager:
    """
    Central manager for all events in the system.
    Only one instance is ever created (Singleton).
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("[Singleton] Creating NotificationManager — first and only instance.")
            cls._instance = super().__new__(cls)
            cls._instance._events: dict[str, EventSubject] = {}
        return cls._instance

    def create_event(self, event_name: str) -> EventSubject:
        if event_name not in self._events:
            self._events[event_name] = EventSubject(event_name)
            print(f"[Manager] Event '{event_name}' created.")
        return self._events[event_name]

    def trigger_event(self, event_name: str, message: str):
        if event_name not in self._events:
            print(f"[Manager] Event '{event_name}' not found.")
            return
        self._events[event_name].notify(message)


# --------- MAIN DEMO ---------

if __name__ == "__main__":

    print("=" * 55)
    print("   Notification Management System — Demo")
    print("=" * 55)

    # --- Singleton: only one manager exists ---
    manager_a = NotificationManager()
    manager_b = NotificationManager()
    print(f"\n[Singleton Check] manager_a is manager_b → {manager_a is manager_b}\n")

    # --- Factory + Observer: create events and users ---
    flash_sale  = manager_a.create_event("Flash Sale")
    new_product = manager_a.create_event("New Product Launch")

    # Users with different preferred channels
    ahmed  = Observer("Ahmed",  "email")
    sara   = Observer("Sara",   "sms")
    khaled = Observer("Khaled", "push")
    nour   = Observer("Nour",   "email")

    print()
    flash_sale.subscribe(ahmed)
    flash_sale.subscribe(sara)
    flash_sale.subscribe(khaled)

    new_product.subscribe(khaled)
    new_product.subscribe(nour)

    # --- Trigger events ---
    manager_a.trigger_event("Flash Sale",          "50% OFF on all items — today only!")
    manager_a.trigger_event("New Product Launch",  "Introducing our brand-new AirPods Pro Max!")

    # --- Unsubscribe demo ---
    print()
    flash_sale.unsubscribe(sara)
    manager_b.trigger_event("Flash Sale", "Extra 10% OFF for the next hour!")

    print("\n" + "=" * 55)
    print("   End of Demo")
    print("=" * 55)