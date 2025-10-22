from art import logo


# funcao que ira criptografar a mensagem
def caesar(original_text, shift_amount, encode_decode):
    # variabel que armazena uma string vazia
    output_text = ""
    
    # condicao caso o usuario queira decodificar o texto
    if encode_decode == "decode":
            shift_amount *= -1

    # Cada letra na lista 'alphabet' ira ser verificada
    for letter in original_text:  
        # Caso a letra nao esteja na lista
        if letter not in alphabet:
             # A varivel recebe esse simbolo ou espaco
             output_text += letter
        # caso contrário, a letra ira pular o numero de vezes que tiver em 'shift_amount'
        else:
            # index() encontra o index atual da nossa letra na lista 'alphabet'
            shifted_letter = alphabet.index(letter) + shift_amount
            # esse codigo permite que, caso exista a letra z por exemplo, volte a contar a partir da letra a em diante
            shifted_letter = shifted_letter % len(alphabet)
            # a variavel recebe a letra que foi pulada
            output_text += alphabet[shifted_letter]
    
    # saida da palavra encriptografada ou decriptografada
    print(f"Here's the {encode_decode}d result: {output_text}")

# print do logo Caesar Cipher
print(logo)

# lista com as letras do alfabeto
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# 'encode' ira encriptografar a mensagem e 'decode' irá descriptografar a mensagem

# variavel para parar o loop while
go_again = True

# enquanto for verdade, faça:
while go_again:

    # o codigo sera encriptografado ou decriptografado?
    direction = input("Type 'encode' to encrypt, type 'decode' to 'decrypt':\n").lower()

    # recebe o texto do usuario
    text = input("Type your message:\n").lower()

    # numero de saltos que cada letra do texto irá receber
    shift = int(input("Type the shift number:\n"))

    # chama a funcao caesar
    caesar(original_text=text, shift_amount=shift, encode_decode=direction)

    # O codigo é reiniciado
    restart = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower()

    # Caso a resposta do usuario seja 'no', o codigo para
    if restart == "no":
         go_again = False
         print("GoodBye")