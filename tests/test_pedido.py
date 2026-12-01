import pytest

from src.pedido import calcular_total, calcular_taxa_entrega


def test_calcula_total_de_varios_itens():
    # Arrange
    itens = [
        {"preco": 20, "quantidade": 2},
        {"preco": 10, "quantidade": 1},
    ]

    # Act
    total = calcular_total(itens)

    # Assert
    assert total == 50


def test_retorna_zero_quando_lista_esta_vazia():
    # Arrange
    itens = []

    # Act
    total = calcular_total(itens)

    # Assert
    assert total == 0


def test_rejeita_item_com_preco_zero():
    itens = [{"preco": 0, "quantidade": 1}]

    with pytest.raises(ValueError, match="preco"):
        calcular_total(itens)


def test_rejeita_item_com_quantidade_zero():
    itens = [{"preco": 20, "quantidade": 0}]

    with pytest.raises(ValueError, match="quantidade"):
        calcular_total(itens)

def test_calcular_taxa_entrega_3km():
    taxa = calcular_taxa_entrega(2, 50)
    
    assert taxa == 5


def test_calcular_taxa_entrega_acima_de_3km():
    taxa = calcular_taxa_entrega(4, 50)

    assert taxa == 7


def test_calcular_taxa_entrega_a_partir_de_100():
    taxa = calcular_taxa_entrega(5, 100)

    assert taxa == 0


def test_distancia_negativa_rejeitada():
    with pytest.raises(ValueError):
        calcular_taxa_entrega(-1, 50)