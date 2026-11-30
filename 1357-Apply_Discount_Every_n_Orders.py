class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price = dict(zip(products, prices))
        self.c = 0
    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.c += 1
        total = sum(self.price[p] * a for p, a in zip(product, amount))
        if self.c % self.n == 0:
            total *= (100 - self.discount) / 100
        return total