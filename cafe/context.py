from .models import MenuItem

def cart_count(request):
    cart = request.session.get('cart', {})
    count = sum(cart.values()) if isinstance(cart, dict) else 0

    items = []
    total = 0

    if isinstance(cart, dict) and cart:
        for item_id_str, qty in cart.items():
            try:
                item_id = int(item_id_str)
            except (ValueError, TypeError):
                continue
            try:
                menu_item = MenuItem.objects.get(id=item_id)
            except MenuItem.DoesNotExist:
                continue

            try:
                quantity = int(qty)
            except (ValueError, TypeError):
                quantity = 0

            subtotal = menu_item.price * quantity
            total += subtotal

            items.append({
                'id': menu_item.id,
                'title': menu_item.title,
                'price': menu_item.price,
                'qty': quantity,
                'subtotal': subtotal,
                'image_url': menu_item.image.url if menu_item.image else '',
            })

    return {
        'cart_count': count,
        'cart_items': items,
        'cart_total': total,
    }
