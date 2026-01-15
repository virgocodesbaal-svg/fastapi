"""
Exemplos de uso da API E-Commerce
"""
import requests
import json

BASE_URL = "http://localhost:8000"

# ============ EXEMPLOS DE PRODUTOS ============


def example_create_product():
    """Exemplo: Criar um novo produto"""
    url = f"{BASE_URL}/api/products"
    product = {
        "name": "Produto Premium",
        "description": "Um produto de alta qualidade",
        "price": 199.99,
        "category": "Premium",
        "stock": 20,
        "image_url": "https://via.placeholder.com/300",
        "is_active": True,
    }
    response = requests.post(url, json=product)
    print("CREATE PRODUCT:")
    print(json.dumps(response.json(), indent=2))
    return response.json().get("id")


def example_list_products(category=None, search=None):
    """Exemplo: Listar produtos"""
    url = f"{BASE_URL}/api/products"
    params = {}
    if category:
        params["category"] = category
    if search:
        params["search"] = search

    response = requests.get(url, params=params)
    print("\nLIST PRODUCTS:")
    print(json.dumps(response.json(), indent=2, default=str))


def example_get_product(product_id):
    """Exemplo: Buscar um produto específico"""
    url = f"{BASE_URL}/api/products/{product_id}"
    response = requests.get(url)
    print(f"\nGET PRODUCT {product_id}:")
    print(json.dumps(response.json(), indent=2, default=str))


def example_update_product(product_id):
    """Exemplo: Atualizar um produto"""
    url = f"{BASE_URL}/api/products/{product_id}"
    update_data = {"price": 149.99, "stock": 15}
    response = requests.put(url, json=update_data)
    print(f"\nUPDATE PRODUCT {product_id}:")
    print(json.dumps(response.json(), indent=2, default=str))


def example_get_categories():
    """Exemplo: Obter categorias"""
    url = f"{BASE_URL}/api/products/categories/list"
    response = requests.get(url)
    print("\nGET CATEGORIES:")
    print(json.dumps(response.json(), indent=2))


# ============ EXEMPLOS DE PEDIDOS ============


def example_create_order():
    """Exemplo: Criar um novo pedido"""
    url = f"{BASE_URL}/api/orders"
    order = {
        "customer_name": "Maria Silva",
        "customer_phone": "11987654321",
        "customer_email": "maria@example.com",
        "payment_method": "credit_card",
        "delivery_address": "Avenida Principal, 1000, São Paulo - SP",
        "notes": "Entregar entre 14h e 18h",
        "items": [
            {"product_id": 1, "quantity": 2},
            {"product_id": 2, "quantity": 1},
        ],
    }
    response = requests.post(url, json=order)
    print("\nCREATE ORDER:")
    print(json.dumps(response.json(), indent=2, default=str))
    return response.json().get("id") if response.status_code == 200 else None


def example_list_orders(status=None):
    """Exemplo: Listar pedidos"""
    url = f"{BASE_URL}/api/orders"
    params = {}
    if status:
        params["status"] = status

    response = requests.get(url, params=params)
    print("\nLIST ORDERS:")
    print(json.dumps(response.json(), indent=2, default=str))


def example_get_order(order_id):
    """Exemplo: Buscar um pedido específico"""
    url = f"{BASE_URL}/api/orders/{order_id}"
    response = requests.get(url)
    print(f"\nGET ORDER {order_id}:")
    print(json.dumps(response.json(), indent=2, default=str))


def example_get_order_whatsapp(order_id):
    """Exemplo: Obter link WhatsApp do pedido"""
    url = f"{BASE_URL}/api/orders/{order_id}/whatsapp"
    response = requests.get(url)
    print(f"\nGET ORDER WHATSAPP LINK {order_id}:")
    data = response.json()
    print(f"WhatsApp Link: {data['whatsapp_link']}")
    print(f"Message Preview:\n{data['message']}")


def example_send_order_whatsapp(order_id):
    """Exemplo: Enviar pedido via WhatsApp"""
    url = f"{BASE_URL}/api/orders/{order_id}/send-whatsapp"
    response = requests.post(url)
    print(f"\nSEND ORDER VIA WHATSAPP {order_id}:")
    print(json.dumps(response.json(), indent=2))


def example_update_order(order_id):
    """Exemplo: Atualizar status do pedido"""
    url = f"{BASE_URL}/api/orders/{order_id}"
    update_data = {"status": "confirmed"}
    response = requests.put(url, json=update_data)
    print(f"\nUPDATE ORDER {order_id}:")
    print(json.dumps(response.json(), indent=2, default=str))


def example_cancel_order(order_id):
    """Exemplo: Cancelar um pedido"""
    url = f"{BASE_URL}/api/orders/{order_id}/cancel"
    response = requests.post(url)
    print(f"\nCANCEL ORDER {order_id}:")
    print(json.dumps(response.json(), indent=2))


def example_get_order_stats():
    """Exemplo: Obter estatísticas de pedidos"""
    url = f"{BASE_URL}/api/orders/stats/summary"
    response = requests.get(url)
    print("\nORDER STATISTICS:")
    print(json.dumps(response.json(), indent=2))


# ============ EXECUTAR EXEMPLOS ============


if __name__ == "__main__":
    print("=" * 50)
    print("EXEMPLOS DE USO - E-COMMERCE API")
    print("=" * 50)

    # Produtos
    print("\n" + "=" * 50)
    print("GERENCIAMENTO DE PRODUTOS")
    print("=" * 50)

    product_id = example_create_product()
    example_list_products(category="Premium")
    example_get_categories()

    if product_id:
        example_get_product(product_id)
        example_update_product(product_id)

    # Pedidos
    print("\n" + "=" * 50)
    print("GERENCIAMENTO DE PEDIDOS")
    print("=" * 50)

    order_id = example_create_order()

    if order_id:
        example_get_order(order_id)
        example_get_order_whatsapp(order_id)
        example_update_order(order_id)
        example_send_order_whatsapp(order_id)

    example_list_orders(status="pending")
    example_get_order_stats()

    print("\n" + "=" * 50)
    print("EXEMPLOS CONCLUÍDOS!")
    print("=" * 50)
