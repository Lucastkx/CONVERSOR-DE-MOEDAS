valor = float(input("Digite o valor para conversao: R$"))

moeda = input("Converter para USD ou EUR ?  ").upper()

if moeda == "USD":
    dollar = valor / 4.98
    print("Com  R${:.2f}, voce pode comprar US${:.2f} dolares".format(valor,dollar))

elif moeda == "EUR":
    euro = valor / 5.86
    print("Com  R${:.2f}, voce pode comprar  €{:.2f} euros".format(valor,euro))

else: 
    print("Opcao invalida, digite USD ou EUR para continuar.")
