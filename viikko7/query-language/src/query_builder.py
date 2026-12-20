from matchers import All, And, HasAtLeast, HasFewerThan, Not, Or, PlaysIn


class QueryBuilder:
    def __init__(self, matcher=None):
        self._matcher = matcher or All()

    def plays_in(self, team):
        return QueryBuilder(And(self._matcher, PlaysIn(team)))

    def has_at_least(self, value, attr):
        return QueryBuilder(And(self._matcher, HasAtLeast(value, attr)))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(And(self._matcher, HasFewerThan(value, attr)))

    def negate(self):
        return QueryBuilder(Not(self._matcher))

    def one_of(self, *matchers):
        built_matchers = [
            matcher.build() if isinstance(matcher, QueryBuilder) else matcher
            for matcher in matchers
        ]
        return QueryBuilder(And(self._matcher, Or(*built_matchers)))

    def build(self):
        return self._matcher
