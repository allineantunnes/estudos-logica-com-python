aprov={}
gols=[]
jog=[]
t=0
while True:
    aprov['nome']=str(input('Nome: '))
    aprov['jogos']=int(input('Partidas jogadas: '))
    for c in range (0,aprov['jogos']):
        gols.append(int(input(f'Quantos gols ele fez na partida {c+1}? ')))
    aprov['gols']=gols[:]
    for c in range (0, len(gols)):
        t+=gols[c]
    aprov['total']=t
    jog.append(aprov.copy())
    gols.clear()
    t=0
    while True:
        r=str(input('Deseja continuar? [S/N] ')).upper().strip()[0]
        if r=='S' or r=='N':
            break
        else:
            print('Resposta inválida. Tente novamente.')
    if r=='N':
        break
    print('-='*15)
print()
print('-='*15)
print(f'{'cod.':<5}{'nome':<12}{'Gols':>6}')
print('-='*15)
for c in range (0,len(jog)):
    print(f'{c:<5}{jog[c]['nome']:<12}{jog[c]['total']:>6}')
print('-='*15)
print()
while True:
    d=int(input('Mostrar dados de qual jogador? (999 encerra) '))
    if d==999:
        break
    elif d>=len(jog):
        print('Jogador inválido. Tente novamente.')
    else:
        print()
        print('-='*15)
        print(f'{'Detalhado':^30}')
        print('-='*15)
        print(f'{jog[d]["nome"]:^30}')
        print('-='*15)
        print(f'Jogos em campo: {jog[d]["jogos"]}')
        for c in range (0,len(jog[d]['gols'])):
            print(f'    =>Partida {c+1}: {jog[d]['gols'][c]} gols.')
        print('-='*15)
        print(f'Total de {jog[d]["total"]} gols.')
        print('-='*15)
        print()
