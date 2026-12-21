"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    text = text.strip()
    parts = text.split()
    
    if len(parts) != 2 :
        raise ValueError(f"Dòng sản phẩm sai dạng: {text}")
    
    sku = parts[0].upper()
    quantity_text = parts[1]
    
    if not 4 <= len(sku) <= 10 or not sku.isalnum():    
        raise ValueError(f"Dòng sản phẩm sai dạng: {text}")
    
    if not quantity_text.startswith("x"):
        raise ValueError(f"Dòng sản phẩm sai dạng: {text}")
    
    quantity_text = quantity_text[1:]
    
    if not quantity_text.isdigit():
        raise ValueError(f"Dòng sản phẩm sai dạng: {text}")
    
    try :
        quantity = int(quantity_text)
        
    except (ValueError , TypeError):
        raise ValueError(f"Dòng sản phẩm sai dạng: {text}")
    
    if not 1 <= quantity <= 50 :
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
    
    return (sku , quantity)
    
    
    
def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku , quantity = parse_line(text)
    old_quantity = cart.get(sku, 0)
    new_quantity = old_quantity + quantity
    
    if new_quantity > 50 :
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
    
    cart[sku] = new_quantity
    
    return (sku , new_quantity)


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    
    if sku not in cart :
        raise ValueError(f"Giỏ không có {sku}")
    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    lines = pasted.split(";")
    temp_cart = cart.copy()
    
    for line in lines :
        add_item(temp_cart , line)
        
    cart.update(temp_cart)
    
    return len(lines)
    

def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    result = []
    
    for n in sizes :
        skus = []
        
        for i in range(n):
            sku = f'HS{i:06d}'
            
            skus.append(sku)
            
        set_skus = set(skus)
        dict_skus = {}

        for sku in skus:
            dict_skus[sku] = 1
            
        byte_list = sys.getsizeof(skus)
        byte_set = sys.getsizeof(set_skus)
        byte_dict = sys.getsizeof(dict_skus)
        
        result.append((n , byte_list , byte_set , byte_dict))
        
    return result