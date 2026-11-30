class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_factor = (100 - discount) / 100.0
        self.price_map = dict(zip(products, prices))
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        subtotal = sum(self.price_map[prod] * qty for prod, qty in zip(product, amount))
        
        if self.customer_count % self.n == 0:
            return subtotal * self.discount_factor
        return float(subtotal)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)