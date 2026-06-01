from desafio25 import *
from rich import print
from rich.table import Table

def main():
    distancia = int(input('Insira a distancia em km: '))
    viagem = [Moto(distancia),Caminhao(distancia), Drone(distancia)]

    tabela  = Table(title = 'Viagem',title_style = 'bold black on white',title_justify='center', header_style='bold purple on black')
    tabela.add_column('Distancia', justify='left',style='bold blue on black')
    tabela.add_column('Transporte',style='bold blue on black',no_wrap=True)
    tabela.add_column('Frete',style='bold blue on black',no_wrap=True)
    for veiculo in viagem:
        frete = veiculo.calcular_frete()
        tabela.add_row(f'{str(distancia)}KM',type(veiculo).__name__, str(frete))
    print(tabela)

if __name__ == "__main__":
    main()