from dataclasses import dataclass
from typing import Literal

DifficultyLevel = Literal['beginner', 'intermediate', 'advanced']


@dataclass(frozen=True)
class TopicDefinition:
    order: int
    slug: str
    title: str
    description: str
    level: DifficultyLevel
    total_problems: int = 5


OOP_TOPICS: tuple[TopicDefinition, ...] = (
    TopicDefinition(
        order=1,
        slug='classes-and-objects',
        title='Classes and Objects',
        description='Model real-world entities with clean Python classes and object instances.',
        level='beginner',
    ),
    TopicDefinition(
        order=2,
        slug='constructors',
        title='Constructors',
        description='Initialize object state reliably using __init__ and validation rules.',
        level='beginner',
    ),
    TopicDefinition(
        order=3,
        slug='instance-attributes-and-methods',
        title='Instance Attributes and Methods',
        description='Manage per-instance state and implement focused object behaviour.',
        level='beginner',
    ),
    TopicDefinition(
        order=4,
        slug='class-attributes-and-methods',
        title='Class Attributes and Methods',
        description='Share class-level state and build alternative constructors and helpers.',
        level='beginner',
    ),
    TopicDefinition(
        order=5,
        slug='encapsulation',
        title='Encapsulation',
        description='Protect invariants using private conventions and Python properties.',
        level='intermediate',
    ),
    TopicDefinition(
        order=6,
        slug='inheritance',
        title='Inheritance',
        description='Extend base classes cleanly using super() and specialized subclasses.',
        level='intermediate',
    ),
    TopicDefinition(
        order=7,
        slug='polymorphism',
        title='Polymorphism',
        description='Design interchangeable objects that share clean behavioural contracts.',
        level='intermediate',
    ),
    TopicDefinition(
        order=8,
        slug='abstraction',
        title='Abstraction',
        description='Define clear interfaces using abstract base classes and protocols.',
        level='intermediate',
    ),
    TopicDefinition(
        order=9,
        slug='composition',
        title='Composition',
        description='Assemble flexible systems by combining focused collaborating objects.',
        level='advanced',
    ),
    TopicDefinition(
        order=10,
        slug='special-methods',
        title='Special Methods',
        description='Implement dunder methods for equality, representation, ordering, and containers.',
        level='advanced',
    ),
    TopicDefinition(
        order=11,
        slug='object-oriented-design-challenges',
        title='Object-Oriented Design Challenges',
        description='Architect multi-class systems combining every core OOP principle.',
        level='advanced',
    ),
)

DIFFICULTY_TOTALS: tuple[tuple[DifficultyLevel, int], ...] = (
    ('beginner', 20),
    ('intermediate', 20),
    ('advanced', 15),
)
