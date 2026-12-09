

from cryptography.fernet import Fernet, InvalidToken

# 1. Gera uma chave nova (aleatoria a cada execucao)
chave = Fernet.generate_key()
print("Chave gerada:", chave.decode())

# 2. Cria o objeto que sabe cifrar e decifrar com essa chave
fernet = Fernet(chave)

# 3. Texto de exemplo. O prefixo b converte o texto em bytes,
#    porque a criptografia trabalha com bytes, e nao com texto.
texto_claro = b"Mensagem ficticia para o laboratorio."
print("\nTexto claro:", texto_claro.decode())

# 4. Cifra
token = fernet.encrypt(texto_claro)
print("\nTexto cifrado:", token.decode())

# 5. Decifra com a chave certa
recuperado = fernet.decrypt(token)
print("\nDecifrado com a chave correta:", recuperado.decode())

# 6. Tenta decifrar com uma chave ERRADA
chave_errada = Fernet.generate_key()
try:
    Fernet(chave_errada).decrypt(token)
except InvalidToken:
    print("\nChave errada: falhou (InvalidToken). Sem a chave certa, nao ha acesso.")