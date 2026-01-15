# 💬 WhatsApp Integration - Integração WhatsApp

## Visão Geral

A API pode gerar links de WhatsApp para compartilhar resumos de pedidos com clientes.

---

## 🔗 Como Funciona

### Fluxo Básico

```
1. Cliente cria pedido
   ↓
2. API cria registro no banco
   ↓
3. Cliente solicita link WhatsApp
   ↓
4. API gera link personalizado
   ↓
5. Cliente abre link
   ↓
6. WhatsApp abre com mensagem pré-preenchida
```

---

## 📱 Tipos de Link

### Formato Web
```
https://wa.me/5511987654321?text=Olá
```

### Formatação
- `5511987654321` = Telefone (55 + DDD + número)
- `text=...` = Mensagem codificada URL

---

## 🔌 Implementação

### Serviço WhatsApp

```python
# app/utils/whatsapp.py
from urllib.parse import quote

class WhatsAppService:
    @staticmethod
    def generate_whatsapp_link(
        phone_number: str,
        message: str
    ) -> str:
        """Gera link WhatsApp."""
        
        # Limpar número
        clean_phone = "".join(filter(str.isdigit, phone_number))
        
        # Adicionar código país (Brasil)
        if not clean_phone.startswith("55"):
            clean_phone = f"55{clean_phone}"
        
        # Codificar mensagem para URL
        encoded_message = quote(message)
        
        # Gerar link
        return f"https://wa.me/{clean_phone}?text={encoded_message}"
```

---

## 🛒 Gerar Link para Pedido

### Endpoint

```http
GET /api/orders/{id}/whatsapp
```

### Exemplo

```bash
curl http://localhost:8000/api/orders/1/whatsapp
```

### Resposta

```json
{
  "order_id": 1,
  "customer_phone": "11987654321",
  "whatsapp_link": "https://wa.me/5511987654321?text=🛒%20*RESUMO%20DO%20PEDIDO%20%231*...",
  "message": "🛒 *RESUMO DO PEDIDO #1*\n\n👤 *Cliente:* João Silva\n📞 *Telefone:* 11987654321\n\n*ITENS DO PEDIDO:*\n• iPhone 14 Pro - Qtd: 2 - R$ 11999.98\n• AirPods Pro - Qtd: 1 - R$ 1999.99\n\n💰 *TOTAL:* R$ 13999.97\n📍 *Endereço:* Rua das Flores, 123\n📝 *Status:* pending"
}
```

---

## 📝 Formato da Mensagem

```
🛒 *RESUMO DO PEDIDO #1*

👤 *Cliente:* João Silva
📞 *Telefone:* 11987654321

*ITENS DO PEDIDO:*
• iPhone 14 Pro - Qtd: 2 - R$ 11999.98
• AirPods Pro - Qtd: 1 - R$ 1999.99

💰 *TOTAL:* R$ 13999.97
📍 *Endereço:* Rua das Flores, 123
📝 *Status:* pending
```

---

## 🎯 Casos de Uso

### 1️⃣ Confirmação de Pedido
Enviar link ao cliente após criar pedido

```python
# Criar pedido
order = OrderService.create_order(db, order_data)

# Gerar link WhatsApp
link = WhatsAppService.generate_whatsapp_link(
    order.customer_phone,
    f"Seu pedido #{order.id} foi recebido!"
)

# Compartilhar com cliente
send_link_to_customer(customer_email, link)
```

### 2️⃣ Notificação de Envio
Informar cliente que pedido foi enviado

```python
message = f"Seu pedido #{order.id} foi enviado! Código: ABC123"
link = WhatsAppService.generate_whatsapp_link(
    order.customer_phone,
    message
)
```

### 3️⃣ Catálogo de Produtos
Enviar lista de produtos disponíveis

```python
products = db.query(Product).filter(
    Product.is_active == True
).all()

catalog = "📦 *CATÁLOGO*\n"
for product in products:
    catalog += f"• {product.name} - R$ {product.price}\n"

link = WhatsAppService.generate_whatsapp_link(
    phone,
    catalog
)
```

---

## 🔐 Telefone com Código de País

### Brasil (55)

```
Formato: 55 + DDD + Número

Exemplos:
11987654321  →  5511987654321  (São Paulo)
21987654321  →  5521987654321  (Rio de Janeiro)
85987654321  →  5585987654321  (Ceará)
```

### Outros Países

```
Estados Unidos (1)
34612345678  →  1612345678

Argentina (54)
1198765432   →  541198765432

México (52)
5512345678   →  525512345678
```

---

## 📱 Testando Links

### Opção 1: Copiar Link
```bash
curl http://localhost:8000/api/orders/1/whatsapp | jq '.whatsapp_link'
```

### Opção 2: Abrir Navegador
Copie a URL e abra no navegador

### Opção 3: QR Code (Futuro)
Gerar QR code do link

---

## 🚀 Envio Automático

### Simular Envio

```http
POST /api/orders/{id}/send-whatsapp
```

### Código

```python
@router.post("/{order_id}/send-whatsapp")
def send_order_whatsapp(order_id: int, db: Session = Depends(get_db)):
    """Envia pedido via WhatsApp (simula)."""
    
    order = OrderService.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404)
    
    summary = OrderService.get_order_summary(db, order_id)
    
    notification = WhatsAppService.send_whatsapp_notification(
        order.customer_phone,
        summary["text"]
    )
    
    return {
        "order_id": order_id,
        "status": notification["status"],
        "whatsapp_link": notification["link"]
    }
```

---

## 🔌 Integração com API Oficial (Futuro)

### WhatsApp Business API

Para envio automático (não apenas links):

```python
class WhatsAppBusinessService:
    def __init__(self, phone_number: str, access_token: str):
        self.phone_number = phone_number
        self.access_token = access_token
    
    def send_message(self, to: str, message: str):
        """Envia mensagem via WhatsApp Business API."""
        
        url = f"https://graph.instagram.com/v18.0/{self.phone_number}/messages"
        
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "text",
            "text": {"body": message}
        }
        
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        response = requests.post(url, json=payload, headers=headers)
        return response.json()
```

---

## ⚙️ Configurações

### Número da Loja (padrão)

```python
# app/utils/whatsapp.py
DEFAULT_PHONE = "5511999999999"
```

Customize com seu número!

### Mensagem Personalizada

```python
message = f"""
🛒 *RESUMO DO PEDIDO #{order.id}*

Olá {order.customer_name},

Seu pedido foi recebido! Aqui está o resumo:

{items_text}

💰 *Total:* R$ {order.total_amount:.2f}

Podemos confirmar o envio?

✅ Confirmar
❌ Cancelar
"""
```

---

## 📊 Analytics

Rastrear cliques em links:

```python
# Adicionar utm_source ao link
link_with_utm = f"{base_link}&utm_source=whatsapp&utm_medium=order"
```

---

## 🔒 Segurança

### Validação de Telefone

```python
import re

def validate_phone(phone: str) -> bool:
    # Aceitar apenas números
    pattern = r'^\d{10,20}$'
    return bool(re.match(pattern, phone))
```

### Rate Limiting

```python
from slowapi import Limiter

limiter = Limiter(key_func=get_remote_address)

@router.get("/{order_id}/whatsapp")
@limiter.limit("10/minute")
def get_order_whatsapp(order_id: int, db: Session = Depends(get_db)):
    # Apenas 10 requisições por minuto
    pass
```

---

## 📖 Documentação

- [WhatsApp Web](https://web.whatsapp.com)
- [WhatsApp Business API](https://www.whatsapp.com/business/api)
- [Link Format](https://www.whatsapp.com/business/downloads/faq/)

---

Próximo: [12-VALIDATION.md](12-VALIDATION.md)
