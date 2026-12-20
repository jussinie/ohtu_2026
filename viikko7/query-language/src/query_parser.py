import re

from query_builder import QueryBuilder


_TEAM_CONDITION = re.compile(r"team\s*=\s*([A-Za-z0-9_-]+)")
_AT_LEAST_CONDITION = re.compile(
    r"([A-Za-z_][A-Za-z0-9_]*)\s*>=\s*(-?\d+)"
)
_FEWER_THAN_CONDITION = re.compile(
    r"([A-Za-z_][A-Za-z0-9_]*)\s*<\s*(-?\d+)"
)
_NEGATION_PREFIX = re.compile(r"not\s+")
_AND_OPERATOR = re.compile(r"\s+and\s+")
_OR_OPERATOR = re.compile(r"\s+or\s+")


def parse(query):
    if not isinstance(query, str):
        raise ValueError(f"Invalid query: {query!r}")

    condition = query.strip()
    alternatives = _OR_OPERATOR.split(condition)
    if len(alternatives) > 1:
        builders = [_parse_conjunction(part, query) for part in alternatives]
        return QueryBuilder().one_of(*builders).build()

    return _parse_conjunction(condition, query).build()


def _parse_conjunction(expression, query):
    conditions = _AND_OPERATOR.split(expression)
    builders = [_parse_atom(condition, query) for condition in conditions]
    builder = builders[0]
    for next_builder in builders[1:]:
        builder = QueryBuilder(builder.build()).one_of(next_builder)
    return builder


def _parse_atom(condition, query):
    condition = condition.strip()
    negated = False
    prefix = _NEGATION_PREFIX.match(condition)
    if prefix:
        negated = True
        condition = condition[prefix.end():]

    team_match = _TEAM_CONDITION.fullmatch(condition)
    at_least_match = _AT_LEAST_CONDITION.fullmatch(condition)
    fewer_than_match = _FEWER_THAN_CONDITION.fullmatch(condition)

    if team_match:
        builder = QueryBuilder().plays_in(team_match.group(1))
    elif at_least_match:
        attr, value = at_least_match.groups()
        builder = QueryBuilder().has_at_least(int(value), attr)
    elif fewer_than_match:
        attr, value = fewer_than_match.groups()
        builder = QueryBuilder().has_fewer_than(int(value), attr)
    else:
        raise ValueError(f"Invalid query: {query!r}")

    if negated:
        builder = builder.negate()

    return builder
