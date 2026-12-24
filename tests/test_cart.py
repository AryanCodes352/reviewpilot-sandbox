def cart_total(items):
    if not items:
        return 0
    return sum(items)


def checkout_total(items, shipping):
    return cart_total(items) + shipping


def test_empty_checkout():
    assert checkout_total([], 5) == 5
