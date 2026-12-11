import re

from matchers import QueryBuilder


_TOKEN = re.compile(r"\s*(>=|=|<|and\b|or\b|not\b|[A-Za-z_]\w*|\d+)")


class _Parser:
    def __init__(self, query):
        self._tokens = self._tokenize(query)
        self._position = 0

    @staticmethod
    def _tokenize(query):
        tokens = []
        position = 0

        while position < len(query):
            match = _TOKEN.match(query, position)
            if match is None:
                if query[position:].strip() == "":
                    break
                raise ValueError(f"Invalid query syntax near: {query[position:]!r}")
            tokens.append(match.group(1))
            position = match.end()

        return tokens

    def _peek(self):
        if self._position >= len(self._tokens):
            return None
        return self._tokens[self._position]

    def _take(self, expected=None):
        token = self._peek()
        if token is None or (expected is not None and token != expected):
            expectation = f" {expected!r}" if expected is not None else ""
            raise ValueError(f"Expected{expectation}, got {token!r}")
        self._position += 1
        return token

    def parse(self):
        if not self._tokens:
            raise ValueError("Query cannot be empty")

        matcher = self._parse_or()
        if self._peek() is not None:
            raise ValueError(f"Unexpected token: {self._peek()!r}")
        return matcher.build()

    def _parse_or(self):
        matchers = [self._parse_and()]
        while self._peek() == "or":
            self._take("or")
            matchers.append(self._parse_and())

        if len(matchers) == 1:
            return matchers[0]
        return QueryBuilder().one_of(*matchers)

    def _parse_and(self):
        matcher = self._parse_negation()
        while self._peek() == "and":
            self._take("and")
            matcher = matcher.and_with(self._parse_negation())
        return matcher

    def _parse_negation(self):
        if self._peek() == "not":
            self._take("not")
            return self._parse_negation().negate()
        return self._parse_condition()

    def _parse_condition(self):
        attribute = self._take()
        operator = self._take()

        if attribute == "team":
            if operator != "=":
                raise ValueError("The team condition only supports '='")
            team = self._take()
            if not re.fullmatch(r"[A-Za-z_]\w*", team):
                raise ValueError("A team name must be an identifier")
            return QueryBuilder().plays_in(team)

        if operator not in (">=", "<"):
            raise ValueError(f"Unsupported operator: {operator!r}")

        value = self._take()
        if not value.isdigit():
            raise ValueError("A numeric condition requires an integer")
        number = int(value)

        if operator == ">=":
            return QueryBuilder().has_at_least(number, attribute)
        return QueryBuilder().has_fewer_than(number, attribute)


def parse(query):
    """Parse a query string and return its matcher.

    ``not`` binds more tightly than ``and``, which binds more tightly than
    ``or``. Conditions are composed through QueryBuilder so matcher behavior
    remains implemented by the existing matcher classes.
    """
    if not isinstance(query, str):
        raise ValueError("Query must be a string")
    return _Parser(query).parse()
