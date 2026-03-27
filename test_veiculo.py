from codigo.veiculo import *

def test_associar_marca():
    veiculo = Veiculo()
    veiculo.set_marca("Mitsubishi")
    assert veiculo.get_marca() == "Mitsubishi"

def test_associar_modelo():
    veiculo = Veiculo()
    veiculo.set_modelo("Eclipse")
    assert veiculo.get_modelo() == "Eclipse"

def test_associar_ano():
    veiculo = Veiculo()
    veiculo.set_ano(2015)
    assert veiculo.get_ano() == 2015

def test_associar_velocidade_atual():
    veiculo = Veiculo()
    veiculo.set_velocidade_atual(80)
    assert veiculo.get_velocidade_atual() == 80

def test_deve_acelerar():
    veiculo = Veiculo()
    veiculo.set_velocidade_atual(50)
    veiculo.acelerar(60)
    assert veiculo.get_velocidade_atual() == 110

def test_deve_frear():
    veiculo = Veiculo()
    veiculo.set_velocidade_atual(50)
    veiculo.frear(30)
    assert veiculo.get_velocidade_atual() == 20

def test_nao_deve_ter_velocidade_negativa():
    veiculo = Veiculo()
    veiculo.set_velocidade_atual(50)
    veiculo.frear(51)
    assert veiculo.get_velocidade_atual() == 0

def test_ligar_carro_desligado():
    veiculo = Veiculo()
    veiculo.set_ligado(False)
    veiculo.ligar_carro()
    assert veiculo.get_ligado() == True

def test_ligar_carro_ligado():
    veiculo = Veiculo()
    veiculo.set_ligado(True)
    veiculo.ligar_carro()
    assert veiculo.get_ligado() == True


def test_desligar_carro_ligado():
    veiculo = Veiculo()
    veiculo.set_ligado(True)
    veiculo.desligar_carro()
    assert veiculo.get_ligado() == False


def test_desligar_carro_desligado():
    veiculo = Veiculo()
    veiculo.set_ligado(False)
    veiculo.desligar_carro()
    assert veiculo.get_ligado() == False

def test_zerar_velocidade_quando_desligado():
    veiculo = Veiculo()
    veiculo.set_ligado(True)
    veiculo.desligar_carro()
    assert veiculo.get_velocidade_atual() == 0