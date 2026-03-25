from cantina import calcular_total, validar_pedido

def test_calcular_total():
    assert calcular_total(7,3) == 21

def test_validar_pedido():
    assert validar_pedido("banana", 12, 3) == "Pedido valido"

def test_validar_pedido_item_vazio():
    assert validar_pedido("", 15, 20) == "Pedido inválido"

def test_validar_pedido_quantidade_vazio():
    assert validar_pedido("maça", 0, 10) == "Pedido inválido"

def test_validar_pedido_valor_vazio():
    assert validar_pedido("pera", 30, 0) == "Pedido válido" #erro proposital




