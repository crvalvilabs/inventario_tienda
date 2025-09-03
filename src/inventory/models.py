class Poduct:
    """
    Represents a product in the inventory.

    A product has a name, quantity, price, and unique code.
    Attributes:
        name (str): The name of the product.
        quantity (int): The quantity of the product.
        price (float): The price of the product.
        code (str): The unique code of the product.
    """

    def __init__(self, name: str, quantity: int, price: float, code: str):
        """
        Initializes a new product with the given attributes.
        Args:
            name (str): The name of the product.
            quantity (int): The quantity of the product.
            price (float): The price of the product.
            code (str): The unique code of the product.

        Returns:
            None
        """
        self.name = name
        self.quantity = quantity
        self.price = price
        self.code = code
        
        
    def __repr__(self) -> str:
        """
        Returns a string representation of the product showing its details.
        
        Returns:
            str: A string representation of the product.
        """
        return f"Product(name={self.name}, quantity={self.quantity}, price={self.price}, code={self.code})"