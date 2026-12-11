import pytest

from money import Money
from rates import CachedRates, FixedRates, RateProvider

TABLE = {("USD", "UAH"): 40, ("EUR", "UAH"): 44.5}


def client(provider):
    """Клієнтський код: однаковий для будь-якого провайдера."""
    return [Money(10, "USD").convert("UAH", provider),
            Money(2, "EUR").convert("UAH", provider)]


def test_fixed_rates():
    assert client(FixedRates(TABLE)) == [Money(400, "UAH"),
                                         Money(89, "UAH")]


def test_client_code_is_unchanged_with_cached_provider():
    fixed = FixedRates(TABLE)
    assert client(CachedRates(fixed)) == client(fixed)


def test_cache_counts_source_calls():
    cached = CachedRates(FixedRates(TABLE))
    for _ in range(3):
        Money(1, "USD").convert("UAH", cached)
    assert cached.source_calls == 1
    Money(1, "EUR").convert("UAH", cached)
    assert cached.source_calls == 2


def test_same_currency_and_zero_amount():
    assert Money(5, "UAH").convert("UAH", FixedRates({})) == Money(5, "UAH")
    assert Money(0, "USD").convert("UAH", FixedRates(TABLE)).amount == 0


def test_unknown_rate_and_wrong_provider():
    with pytest.raises(KeyError):
        Money(1, "USD").convert("PLN", FixedRates(TABLE))
    with pytest.raises(TypeError):
        Money(1, "USD").convert("UAH", {"USD": 40})


def test_any_other_provider_plugs_in():
    class Double(RateProvider):
        def rate(self, source, target):
            return 2

    assert Money(3, "USD").convert("UAH", Double()) == Money(6, "UAH")
    with pytest.raises(TypeError):
        CachedRates("не провайдер")
