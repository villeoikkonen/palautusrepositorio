class Builder:
    class And:
        def __init__(self, *matchers):
            self._matchers = matchers

        def test(self, player):
            for matcher in self._matchers:
                if not matcher.test(player):
                    return False
            return True

    class PlaysIn:
        def __init__(self, team):
            self._team = team
        def test(self, player):
            return player.team == self._team

    class HasAtLeast:
        def __init__(self, value, attr):
            self._value = value
            self._attr = attr

        def test(self, player):
            player_value = getattr(player, self._attr)
            return player_value >= self._value

    class All:
        def __init__(self):
            pass

        def test(self, player):
            return True

    class Not:
        def __init__(self, matcher):
            self._matcher = matcher

        def test(self, player):
            return not self._matcher.test(player)
        
    class HasFewerThan:
        def __init__(self, value, attr):
            self._value = value
            self._attr = attr

        def test(self, player):
            player_value = getattr(player, self._attr)

            return player_value < self._value

    class Or:
        def __init__(self, *matchers):
            self._matchers = matchers

        def test(self, player):
            for matcher in self._matchers:
                if matcher.test(player):
                    return True

            return False

class QueryBuilder:
    def __init__(self, matcher=None):
        self._matcher = matcher or Builder.All()

    def build(self):
        return self._matcher
    
    def plays_in(self, team):
        matcher = Builder.And(self._matcher, Builder.PlaysIn(team))
        return QueryBuilder(matcher)

    def has_at_least(self, value, attr):
        matcher = Builder.And(self._matcher, Builder.HasAtLeast(value, attr))
        return QueryBuilder(matcher)

    def has_fewer_than(self, value, attr):
        matcher = Builder.And(self._matcher, Builder.HasFewerThan(value, attr))
        return QueryBuilder(matcher)

    def and_with(self, *matchers):
        built_matchers = [self._matcher]
        built_matchers.extend(
            matcher.build() if isinstance(matcher, QueryBuilder) else matcher
            for matcher in matchers
        )
        return QueryBuilder(Builder.And(*built_matchers))

    def negate(self):
        return QueryBuilder(Builder.Not(self._matcher))

    def one_of(self, *matchers):
        built_matchers = [
            matcher.build() if isinstance(matcher, QueryBuilder) else matcher
            for matcher in matchers
        ]
        return QueryBuilder(Builder.Or(*built_matchers))
