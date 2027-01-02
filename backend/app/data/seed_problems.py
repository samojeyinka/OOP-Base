from app.models.problem import ProblemRecord
from app.schemas.problem import HiddenTestCase, ProblemExample, ValidationConfig

SEED_PROBLEMS: tuple[ProblemRecord, ...] = (
    ProblemRecord(
        id='prob-001',
        slug='library-book-model',
        title='Library Book Model',
        topic_slug='classes-and-objects',
        topic_title='Classes and Objects',
        difficulty='beginner',
        concepts=('class', 'object', 'state', 'methods'),
        summary='Create a Book class that tracks checkout availability and formats a readable summary.',
        description=(
            'Build a Book class for a library catalog. Each book tracks its title, author, '
            'and whether it is currently checked out. Implement methods to check out, return, '
            'and display the current status of the book.'
        ),
        requirements=(
            'Define a Book class accepting title and author on creation.',
            'Initialize is_checked_out to False by default.',
            'Implement checkout() to mark the book checked out; raise ValueError if already checked out.',
            'Implement return_book() to mark the book available again.',
            'Implement summary() returning "<title> by <author> (Available|Checked Out)".',
        ),
        starter_code=(
            'class Book:\n'
            '    def __init__(self, title: str, author: str) -> None:\n'
            '        pass\n\n'
            '    def checkout(self) -> None:\n'
            '        pass\n\n'
            '    def return_book(self) -> None:\n'
            '        pass\n\n'
            '    def summary(self) -> str:\n'
            '        pass\n'
        ),
        expected_behavior=(
            'New Book instances start available.',
            'Calling checkout() twice raises ValueError.',
            'Calling return_book() makes the book available again.',
        ),
        examples=(
            ProblemExample(
                input='book = Book("Clean Code", "Robert Martin"); book.summary()',
                output='"Clean Code by Robert Martin (Available)"',
                explanation='Newly created books are available until checked out.',
            ),
            ProblemExample(
                input='book.checkout(); book.summary()',
                output='"Clean Code by Robert Martin (Checked Out)"',
                explanation='After checkout, summary reflects the updated state.',
            ),
        ),
        hints=(
            'Store the checkout state as a boolean attribute on self.',
            'Check self.is_checked_out before updating it inside checkout().',
        ),
        estimated_minutes=10,
        validation_config=ValidationConfig(
            strategy='hybrid',
            required_classes=['Book'],
            required_methods={'Book': ['__init__', 'checkout', 'return_book', 'summary']},
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_book_lifecycle',
                test_code='b = Book("Dune", "Frank Herbert"); assert not b.is_checked_out; b.checkout(); assert b.is_checked_out; b.return_book(); assert not b.is_checked_out',
            ),
        ),
    ),
    ProblemRecord(
        id='prob-002',
        slug='validated-user-profile',
        title='Validated User Profile',
        topic_slug='constructors',
        topic_title='Constructors',
        difficulty='beginner',
        concepts=('__init__', 'validation', 'defaults'),
        summary='Validate username, email, and role inside the UserProfile constructor.',
        description=(
            'Implement a UserProfile class that enforces valid input inside __init__. '
            'Normalize string fields and assign sensible defaults when optional arguments are omitted.'
        ),
        requirements=(
            'Accept username, email, and optional role (default "student").',
            'Strip whitespace from username and lowercase email.',
            'Raise ValueError if username is shorter than 3 characters or email lacks "@".',
            'Restrict role to "student", "instructor", or "admin".',
        ),
        starter_code=(
            'class UserProfile:\n'
            '    def __init__(self, username: str, email: str, role: str = "student") -> None:\n'
            '        pass\n'
        ),
        expected_behavior=(
            'Valid inputs produce a normalized UserProfile instance.',
            'Invalid username, email, or role raises ValueError.',
        ),
        examples=(
            ProblemExample(
                input='u = UserProfile("  ada  ", "ADA@Example.COM"); (u.username, u.email, u.role)',
                output='("ada", "ada@example.com", "student")',
                explanation='Fields are trimmed and normalized, and role defaults to student.',
            ),
        ),
        hints=(
            'Normalize inputs before running length and membership checks.',
            'Define a tuple or set of allowed roles to validate against.',
        ),
        estimated_minutes=12,
        validation_config=ValidationConfig(
            strategy='behavioural',
            required_classes=['UserProfile'],
            required_methods={'UserProfile': ['__init__']},
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_invalid_role_raises',
                test_code='import pytest; pytest.raises(ValueError, UserProfile, "ada", "ada@test.com", "guest")',
            ),
        ),
    ),
    ProblemRecord(
        id='prob-003',
        slug='bank-account-ledger',
        title='Bank Account Ledger',
        topic_slug='instance-attributes-and-methods',
        topic_title='Instance Attributes and Methods',
        difficulty='beginner',
        concepts=('instance attributes', 'methods', 'state'),
        summary='Track deposits, withdrawals, and an independent transaction history per account.',
        description=(
            'Implement a BankAccount class where each instance maintains its own balance '
            'and transaction list without sharing mutable state across accounts.'
        ),
        requirements=(
            'Accept owner and optional initial_balance (default 0.0).',
            'Implement deposit(amount) and withdraw(amount) raising ValueError for non-positive amounts or overdrafts.',
            'Record each operation as a tuple (action, amount) in self.transactions.',
        ),
        starter_code=(
            'class BankAccount:\n'
            '    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:\n'
            '        pass\n\n'
            '    def deposit(self, amount: float) -> float:\n'
            '        pass\n\n'
            '    def withdraw(self, amount: float) -> float:\n'
            '        pass\n'
        ),
        expected_behavior=(
            'Two accounts never share transaction lists.',
            'Overdrafts and non-positive amounts raise ValueError without mutating balance.',
        ),
        examples=(
            ProblemExample(
                input='acc = BankAccount("Sam", 100); acc.deposit(50); acc.withdraw(25)',
                output='125',
                explanation='Methods return the updated balance after each valid transaction.',
            ),
        ),
        hints=(
            'Initialize self.transactions = [] inside __init__, never at class scope.',
        ),
        estimated_minutes=15,
        validation_config=ValidationConfig(
            strategy='hybrid',
            required_classes=['BankAccount'],
            required_methods={'BankAccount': ['__init__', 'deposit', 'withdraw']},
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_isolated_transactions',
                test_code='a = BankAccount("A"); b = BankAccount("B"); a.deposit(10); assert len(b.transactions) == 0',
            ),
        ),
    ),
    ProblemRecord(
        id='prob-004',
        slug='currency-converter-service',
        title='Currency Converter Service',
        topic_slug='class-attributes-and-methods',
        topic_title='Class Attributes and Methods',
        difficulty='beginner',
        concepts=('class attribute', 'classmethod', 'staticmethod'),
        summary='Use class attributes, class methods, and static helpers to convert currencies.',
        description=(
            'Create a CurrencyConverter class storing USD exchange rates at the class level, '
            'with a class method to update rates and a static helper to round amounts.'
        ),
        requirements=(
            'Store rates in a class attribute dict keyed by uppercase currency code.',
            'Provide @classmethod set_rate(cls, code, rate) raising ValueError if rate <= 0.',
            'Provide @staticmethod round_amount(amount) rounding to 2 decimal places.',
            'Provide convert(self, amount, from_code, to_code) using USD as the base unit.',
        ),
        starter_code=(
            'class CurrencyConverter:\n'
            '    rates: dict[str, float] = {"USD": 1.0, "EUR": 0.92, "GBP": 0.79}\n\n'
            '    @classmethod\n'
            '    def set_rate(cls, code: str, rate: float) -> None:\n'
            '        pass\n\n'
            '    @staticmethod\n'
            '    def round_amount(amount: float) -> float:\n'
            '        pass\n\n'
            '    def convert(self, amount: float, from_code: str, to_code: str) -> float:\n'
            '        pass\n'
        ),
        expected_behavior=(
            'Updating a rate via set_rate affects all instances.',
            'Unknown currency codes raise KeyError or ValueError.',
        ),
        examples=(
            ProblemExample(
                input='CurrencyConverter().convert(100, "USD", "EUR")',
                output='92.0',
                explanation='Converts USD directly to EUR using class rates.',
            ),
        ),
        hints=(
            'Convert the source amount to USD first, then multiply by the target rate.',
        ),
        estimated_minutes=15,
        validation_config=ValidationConfig(
            strategy='hybrid',
            required_classes=['CurrencyConverter'],
            required_methods={'CurrencyConverter': ['set_rate', 'round_amount', 'convert']},
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_round_amount',
                test_code='assert CurrencyConverter.round_amount(12.3456) == 12.35',
            ),
        ),
    ),
    ProblemRecord(
        id='prob-005',
        slug='thermostat-controller',
        title='Thermostat Controller',
        topic_slug='encapsulation',
        topic_title='Encapsulation',
        difficulty='intermediate',
        concepts=('encapsulation', 'property', 'setter', 'invariants'),
        summary='Protect temperature bounds using private attributes and property setters.',
        description=(
            'Design a Thermostat class that keeps its internal target temperature within '
            'safe operating limits (10 to 30 degrees Celsius) using @property accessors.'
        ),
        requirements=(
            'Store temperature in a non-public attribute such as _temperature.',
            'Expose target_celsius via @property and @target_celsius.setter.',
            'Raise ValueError when attempting to set a temperature below 10 or above 30.',
            'Expose read-only property target_fahrenheit converted from target_celsius.',
        ),
        starter_code=(
            'class Thermostat:\n'
            '    def __init__(self, target_celsius: float = 20.0) -> None:\n'
            '        pass\n\n'
            '    @property\n'
            '    def target_celsius(self) -> float:\n'
            '        pass\n\n'
            '    @target_celsius.setter\n'
            '    def target_celsius(self, value: float) -> None:\n'
            '        pass\n\n'
            '    @property\n'
            '    def target_fahrenheit(self) -> float:\n'
            '        pass\n'
        ),
        expected_behavior=(
            'Assigning self.target_celsius in __init__ reuses setter validation.',
            'target_fahrenheit cannot be assigned directly.',
        ),
        examples=(
            ProblemExample(
                input='t = Thermostat(25); t.target_fahrenheit',
                output='77.0',
                explanation='25C converts to 77F dynamically via the read-only property.',
            ),
        ),
        hints=(
            'Formula: fahrenheit = (celsius * 9 / 5) + 32.',
        ),
        estimated_minutes=15,
        validation_config=ValidationConfig(
            strategy='hybrid',
            required_classes=['Thermostat'],
            required_methods={'Thermostat': ['__init__', 'target_celsius', 'target_fahrenheit']},
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_readonly_fahrenheit',
                test_code='import pytest; t = Thermostat(20); pytest.raises(AttributeError, setattr, t, "target_fahrenheit", 80)',
            ),
        ),
    ),
    ProblemRecord(
        id='prob-006',
        slug='vehicle-fleet-hierarchy',
        title='Vehicle Fleet Hierarchy',
        topic_slug='inheritance',
        topic_title='Inheritance',
        difficulty='intermediate',
        concepts=('inheritance', 'super()', 'method overriding'),
        summary='Build a Vehicle base class extended by Car and Motorcycle subclasses.',
        description=(
            'Model a fleet hierarchy with a shared Vehicle base class and specialized '
            'Car and Motorcycle subclasses reusing base initialization through super().'
        ),
        requirements=(
            'Define Vehicle(brand, model, year) with describe() method.',
            'Define Car(brand, model, year, doors) inheriting from Vehicle.',
            'Define Motorcycle(brand, model, year, has_sidecar=False) inheriting from Vehicle.',
            'Override describe() in each subclass while calling super().describe().',
        ),
        starter_code=(
            'class Vehicle:\n'
            '    def __init__(self, brand: str, model: str, year: int) -> None:\n'
            '        pass\n\n'
            '    def describe(self) -> str:\n'
            '        pass\n\n'
            'class Car(Vehicle):\n'
            '    pass\n\n'
            'class Motorcycle(Vehicle):\n'
            '    pass\n'
        ),
        expected_behavior=(
            'Both Car and Motorcycle satisfy isinstance(obj, Vehicle).',
            'Subclass describe() includes base description plus subclass-specific details.',
        ),
        examples=(
            ProblemExample(
                input='Car("Toyota", "Corolla", 2024, 4).describe()',
                output='"2024 Toyota Corolla (4 doors)"',
                explanation='Car extends Vehicle description with door count.',
            ),
        ),
        hints=(
            'Always delegate shared attributes to super().__init__(brand, model, year).',
        ),
        estimated_minutes=18,
        validation_config=ValidationConfig(
            strategy='structural',
            required_classes=['Vehicle', 'Car', 'Motorcycle'],
            required_methods={
                'Vehicle': ['__init__', 'describe'],
                'Car': ['__init__', 'describe'],
                'Motorcycle': ['__init__', 'describe'],
            },
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_inheritance_tree',
                test_code='assert issubclass(Car, Vehicle) and issubclass(Motorcycle, Vehicle)',
                is_structural=True,
            ),
        ),
    ),
    ProblemRecord(
        id='prob-007',
        slug='notification-dispatcher',
        title='Notification Dispatcher',
        topic_slug='polymorphism',
        topic_title='Polymorphism',
        difficulty='intermediate',
        concepts=('polymorphism', 'duck typing', 'dispatch'),
        summary='Send messages through interchangeable notification channels without type branching.',
        description=(
            'Implement EmailNotifier, SmsNotifier, and PushNotifier sharing a send(recipient, message) '
            'interface, then write a dispatch_all function that notifies every channel polymorphically.'
        ),
        requirements=(
            'Each notifier implements send(recipient, message) returning a formatted delivery string.',
            'Write dispatch_all(notifiers, recipient, message) returning the list of results.',
            'Do not use isinstance or if/elif type checks inside dispatch_all.',
        ),
        starter_code=(
            'class EmailNotifier:\n'
            '    def send(self, recipient: str, message: str) -> str:\n'
            '        pass\n\n'
            'class SmsNotifier:\n'
            '    def send(self, recipient: str, message: str) -> str:\n'
            '        pass\n\n'
            'class PushNotifier:\n'
            '    def send(self, recipient: str, message: str) -> str:\n'
            '        pass\n\n'
            'def dispatch_all(notifiers: list[object], recipient: str, message: str) -> list[str]:\n'
            '    pass\n'
        ),
        expected_behavior=(
            'dispatch_all works with any custom object that exposes send(recipient, message).',
        ),
        examples=(
            ProblemExample(
                input='dispatch_all([EmailNotifier(), SmsNotifier()], "ada", "Hello")',
                output='["EMAIL to ada: Hello", "SMS to ada: Hello"]',
                explanation='Each notifier formats the delivery using its own send implementation.',
            ),
        ),
        hints=(
            'Use a list comprehension calling notifier.send(recipient, message).',
        ),
        estimated_minutes=15,
        validation_config=ValidationConfig(
            strategy='behavioural',
            required_classes=['EmailNotifier', 'SmsNotifier', 'PushNotifier'],
            required_methods={
                'EmailNotifier': ['send'],
                'SmsNotifier': ['send'],
                'PushNotifier': ['send'],
            },
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_custom_duck_type',
                test_code='class Custom: send = lambda self, r, m: f"CUSTOM:{r}:{m}"; assert dispatch_all([Custom()], "a", "b") == ["CUSTOM:a:b"]',
            ),
        ),
    ),
    ProblemRecord(
        id='prob-008',
        slug='payment-processor-abc',
        title='Payment Processor Interface',
        topic_slug='abstraction',
        topic_title='Abstraction',
        difficulty='intermediate',
        concepts=('ABC', 'abstractmethod', 'interface'),
        summary='Enforce a payment contract using Python abstract base classes.',
        description=(
            'Define an abstract PaymentProcessor base class requiring subclasses to implement '
            'charge(amount) and refund(transaction_id), then implement CardProcessor and WalletProcessor.'
        ),
        requirements=(
            'PaymentProcessor must inherit from abc.ABC and declare abstract methods charge and refund.',
            'Instantiating PaymentProcessor directly must raise TypeError.',
            'Implement concrete CardProcessor and WalletProcessor classes.',
        ),
        starter_code=(
            'from abc import ABC, abstractmethod\n\n'
            'class PaymentProcessor(ABC):\n'
            '    @abstractmethod\n'
            '    def charge(self, amount: float) -> str:\n'
            '        pass\n\n'
            '    @abstractmethod\n'
            '    def refund(self, transaction_id: str) -> bool:\n'
            '        pass\n\n'
            'class CardProcessor(PaymentProcessor):\n'
            '    pass\n\n'
            'class WalletProcessor(PaymentProcessor):\n'
            '    pass\n'
        ),
        expected_behavior=(
            'Incomplete subclasses cannot be instantiated.',
            'Concrete processors return a string transaction ID from charge().',
        ),
        examples=(
            ProblemExample(
                input='CardProcessor().charge(49.99)',
                output='"card_tx_..."',
                explanation='Concrete processor returns a non-empty transaction identifier.',
            ),
        ),
        hints=(
            'Verify amount > 0 inside charge() and raise ValueError otherwise.',
        ),
        estimated_minutes=20,
        validation_config=ValidationConfig(
            strategy='hybrid',
            required_classes=['PaymentProcessor', 'CardProcessor', 'WalletProcessor'],
            required_methods={
                'PaymentProcessor': ['charge', 'refund'],
                'CardProcessor': ['charge', 'refund'],
                'WalletProcessor': ['charge', 'refund'],
            },
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_abc_cannot_instantiate',
                test_code='import pytest; pytest.raises(TypeError, PaymentProcessor)',
                is_structural=True,
            ),
        ),
    ),
    ProblemRecord(
        id='prob-009',
        slug='order-pricing-composition',
        title='Order Pricing with Composition',
        topic_slug='composition',
        topic_title='Composition',
        difficulty='advanced',
        concepts=('composition', 'delegation', 'collaborators'),
        summary='Compose Order objects from line items and pluggable discount strategies.',
        description=(
            'Build an Order class that calculates totals by collaborating with LineItem objects '
            'and an optional discount strategy object rather than using deep inheritance.'
        ),
        requirements=(
            'Implement LineItem(name, unit_price, quantity) with subtotal() method.',
            'Implement PercentageDiscount(percent) and FixedDiscount(amount) with apply(total).',
            'Implement Order(discount=None) with add_item(item) and total() never returning below 0.',
        ),
        starter_code=(
            'class LineItem:\n'
            '    def __init__(self, name: str, unit_price: float, quantity: int) -> None:\n'
            '        pass\n\n'
            '    def subtotal(self) -> float:\n'
            '        pass\n\n'
            'class Order:\n'
            '    def __init__(self, discount: object | None = None) -> None:\n'
            '        pass\n\n'
            '    def add_item(self, item: LineItem) -> None:\n'
            '        pass\n\n'
            '    def total(self) -> float:\n'
            '        pass\n'
        ),
        expected_behavior=(
            'Discounts can be swapped at initialization without subclassing Order.',
            'Order.total() clamps negative discounted totals to 0.0.',
        ),
        examples=(
            ProblemExample(
                input='o = Order(FixedDiscount(15)); o.add_item(LineItem("Book", 20, 2)); o.total()',
                output='25.0',
                explanation='Line items sum to 40.0 and FixedDiscount subtracts 15.0.',
            ),
        ),
        hints=(
            'Keep discount logic completely inside each discount strategy class.',
        ),
        estimated_minutes=25,
        validation_config=ValidationConfig(
            strategy='hybrid',
            required_classes=['LineItem', 'Order'],
            required_methods={
                'LineItem': ['__init__', 'subtotal'],
                'Order': ['__init__', 'add_item', 'total'],
            },
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_discount_floor_zero',
                test_code='o = Order(FixedDiscount(100)); o.add_item(LineItem("Pen", 5, 1)); assert o.total() == 0.0',
            ),
        ),
    ),
    ProblemRecord(
        id='prob-010',
        slug='money-value-object',
        title='Money Value Object',
        topic_slug='special-methods',
        topic_title='Special Methods',
        difficulty='advanced',
        concepts=('__eq__', '__add__', '__lt__', '__repr__'),
        summary='Implement rich comparison, arithmetic, and representation dunder methods.',
        description=(
            'Create an immutable-style Money value object supporting addition, equality, '
            'ordering, and clear string representation while guarding against currency mismatches.'
        ),
        requirements=(
            'Implement __repr__, __str__, __eq__, __lt__, and __add__.',
            'Raise ValueError when adding or ordering Money instances with different currencies.',
            'Return NotImplemented when comparing or adding with unsupported types.',
        ),
        starter_code=(
            'class Money:\n'
            '    def __init__(self, amount: float, currency: str) -> None:\n'
            '        pass\n\n'
            '    def __repr__(self) -> str:\n'
            '        pass\n\n'
            '    def __eq__(self, other: object) -> bool:\n'
            '        pass\n\n'
            '    def __lt__(self, other: object) -> bool:\n'
            '        pass\n\n'
            '    def __add__(self, other: object) -> "Money":\n'
            '        pass\n'
        ),
        expected_behavior=(
            'Money(10, "USD") + Money(5, "USD") == Money(15, "USD").',
            'Adding different currencies raises ValueError.',
        ),
        examples=(
            ProblemExample(
                input='str(Money(12.5, "USD") + Money(7.5, "USD"))',
                output='"USD 20.00"',
                explanation='__add__ returns a new Money instance formatted by __str__.',
            ),
        ),
        hints=(
            'Round stored amounts carefully to avoid floating-point comparison issues.',
        ),
        estimated_minutes=25,
        validation_config=ValidationConfig(
            strategy='behavioural',
            required_classes=['Money'],
            required_methods={'Money': ['__repr__', '__eq__', '__lt__', '__add__']},
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_currency_mismatch',
                test_code='import pytest; pytest.raises(ValueError, lambda: Money(5, "USD") + Money(5, "EUR"))',
            ),
        ),
    ),
    ProblemRecord(
        id='prob-011',
        slug='parking-lot-system',
        title='Parking Lot System',
        topic_slug='object-oriented-design-challenges',
        topic_title='Object-Oriented Design Challenges',
        difficulty='advanced',
        concepts=('OOD', 'composition', 'encapsulation', 'polymorphism'),
        summary='Architect a multi-spot parking lot supporting vehicle sizes, tickets, and capacity.',
        description=(
            'Design a ParkingLot system composed of typed ParkingSpot objects, Vehicle entries, '
            'and issued ParkingTicket receipts with clean park and unpark workflows.'
        ),
        requirements=(
            'Support compact, regular, and large spot types.',
            'Assign the smallest available compatible spot when parking a vehicle.',
            'Return a ParkingTicket from park(vehicle) and free the spot on unpark(ticket_id).',
            'Raise ValueError when the lot is full or when unparking an unknown ticket ID.',
        ),
        starter_code=(
            'class ParkingLot:\n'
            '    def __init__(self, compact: int, regular: int, large: int) -> None:\n'
            '        pass\n\n'
            '    def park(self, plate: str, vehicle_type: str) -> str:\n'
            '        pass\n\n'
            '    def unpark(self, ticket_id: str) -> None:\n'
            '        pass\n\n'
            '    def available_spots(self) -> int:\n'
            '        pass\n'
        ),
        expected_behavior=(
            'Capacity decreases on park() and increases on unpark().',
            'Incompatible vehicles cannot occupy smaller spots.',
        ),
        examples=(
            ProblemExample(
                input='lot = ParkingLot(1, 1, 1); t = lot.park("ABC-123", "compact"); lot.available_spots()',
                output='2',
                explanation='Parking one vehicle reduces available capacity from 3 to 2.',
            ),
        ),
        hints=(
            'Keep spot allocation logic in a dedicated helper method for clarity.',
        ),
        estimated_minutes=40,
        validation_config=ValidationConfig(
            strategy='hybrid',
            required_classes=['ParkingLot'],
            required_methods={'ParkingLot': ['__init__', 'park', 'unpark', 'available_spots']},
        ),
        hidden_tests=(
            HiddenTestCase(
                name='test_full_lot_raises',
                test_code='import pytest; lot = ParkingLot(1, 0, 0); lot.park("A", "compact"); pytest.raises(ValueError, lot.park, "B", "compact")',
            ),
        ),
    ),
)
