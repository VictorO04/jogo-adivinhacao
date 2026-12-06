import random
import sys

def jogo(secreto, nJogador):
    if nJogador < secreto:
        return 'O número secreto é maior'
    elif nJogador > secreto:
        return 'O número secreto é menor'
    else:
        return 'Vitória'

def main():
    secreto = random.randint(0, 1000)
    rodada = 1

    print('-- Jogo de descobrir o número de 0 até 1000 --\n')

    while True:
        try:
            print(f'Rodada {rodada}')
            nJogador = int(input('> '))
            print()

            msg = jogo(secreto, nJogador)

            if msg == 'Vitória':
                print(f'{msg} em {rodada} rodadas')
                break

            if (rodada == 10):
                print(f'Acabou suas tentativas. O número secreto era {secreto}')
                break

            print(f'{msg}\n')

            rodada += 1
        except ValueError:
            print('\nDigite apenas números inteiros\n')
        except KeyboardInterrupt:
            print('\n\nJogo encerrado pelo usuário')
            sys.exit()

main()