from urllib.parse import quote
from typing import Optional


class WhatsAppService:
    """Serviço para gerar links de WhatsApp para pedidos"""

    # Número de WhatsApp padrão da loja (substitua pelo seu)
    DEFAULT_PHONE = "5511999999999"  # Formato: 55 (código país) + DDD + número

    @staticmethod
    def generate_whatsapp_link(
        phone_number: str,
        message: str,
        api_url: bool = False,
    ) -> str:
        """
        Gera um link para enviar uma mensagem via WhatsApp

        Args:
            phone_number: Número de telefone (com código país, sem símbolos)
            message: Mensagem a ser enviada
            api_url: Se True, usa o endpoint de API do WhatsApp

        Returns:
            URL de redirecionamento do WhatsApp
        """
        # Remove caracteres especiais do telefone
        clean_phone = "".join(filter(str.isdigit, phone_number))

        # Garante que possui código do país (55 para Brasil)
        if not clean_phone.startswith("55"):
            clean_phone = f"55{clean_phone}"

        # Codifica a mensagem para URL
        encoded_message = quote(message)

        # Gera o link
        if api_url:
            return f"https://api.whatsapp.com/send?phone={clean_phone}&text={encoded_message}"
        else:
            return f"https://wa.me/{clean_phone}?text={encoded_message}"

    @staticmethod
    def format_order_message(
        order_id: int,
        customer_name: str,
        items_text: str,
        total_amount: float,
        delivery_address: Optional[str] = None,
    ) -> str:
        """
        Formata uma mensagem de pedido para WhatsApp

        Args:
            order_id: ID do pedido
            customer_name: Nome do cliente
            items_text: Texto formatado dos itens
            total_amount: Valor total do pedido
            delivery_address: Endereço de entrega

        Returns:
            Mensagem formatada
        """
        message = f"""
🛒 *RESUMO DO PEDIDO #{order_id}*

Olá {customer_name},

Seu pedido foi recebido! Aqui está o resumo:

{items_text}

💰 *Total:* R$ {total_amount:.2f}

"""
        if delivery_address:
            message += f"📍 *Endereço de Entrega:* {delivery_address}\n"

        message += """
Podemos confirmar o envio da sua compra?

✅ Confirmar
❌ Cancelar
"""
        return message

    @staticmethod
    def send_whatsapp_notification(phone_number: str, message: str) -> dict:
        """
        Simula envio de notificação via WhatsApp
        (Para integração real, seria necessário usar a API oficial do WhatsApp)

        Args:
            phone_number: Número do cliente
            message: Mensagem a enviar

        Returns:
            Dicionário com status do envio
        """
        return {
            "status": "success",
            "message": "Mensagem agendada para envio via WhatsApp",
            "phone": phone_number,
            "link": WhatsAppService.generate_whatsapp_link(phone_number, message),
        }

    @staticmethod
    def generate_catalog_message(products: list) -> str:
        """Gera uma mensagem de catálogo para WhatsApp"""
        message = "📦 *CATÁLOGO DE PRODUTOS*\n\n"

        for product in products:
            message += f"• {product.get('name', 'Produto')} - R$ {product.get('price', 0):.2f}\n"

        return message
