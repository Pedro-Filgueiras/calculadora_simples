n1= float(input('Digite um número: '))
n2= float(input('Digite outro número: '))

print('-----------------------------------------------')
print('Você gostaria de fazer qual operação?\nAdição = "+"\nSubtração = "-"\nMultiplicação = "*"\nDivisão = "/"')

decisao = input('Digite aqui: ').strip()#Para evitar espaços em branco
resultado = ''

if decisao == '+':
    resultado = (n1+n2)

elif decisao == '-':
    resultado = (n1-n2)

elif decisao == '*':
        resultado = (n1*n2)
elif decisao == '/':
    if n2 != 0:
        resultado = (n1/n2)
    else:
        print('Erro: divisão por zero')
else:
    print('A tecla não está na lista')


print(f'O resultado da sua operação de {n1} {decisao} {n2} = {resultado}')
