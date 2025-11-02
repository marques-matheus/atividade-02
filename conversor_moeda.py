reais = 100.00
taxa_dolar = 5.60
taxa_euro = 6.60

dolares = reais / taxa_dolar
euros = reais / taxa_euro

print("Valor em reais: R$ {:.2f}".format(reais))
print("Convertido para dólares: US$ {:.2f}".format(dolares))
print("Convertido para euros: € {:.2f}".format(euros))