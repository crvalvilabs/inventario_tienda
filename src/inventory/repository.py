class InventoryRepository:
    """
    Repository for managing inventory items.
    Responsible for data access and storage.
    """
    
    def __init__(self) -> None:
        pass


    def get_all_products() -> list:
        pass
    
    def get_product_by_id(product_id: int) -> dict:
        pass

    def get_product_by_name(product_name: str) -> dict:
        pass

    def get_product_by_code(product_code: str) -> dict:
        pass

    def add_product(product: dict) -> None:
        pass

    def update_product(product_id: int, product: dict) -> None:
        pass
    
    def delete_product(product_id: int) -> None:
        pass
    