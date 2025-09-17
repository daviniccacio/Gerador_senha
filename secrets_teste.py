import secrets

# Gera uma string aleatória de bytes
print(secrets.token_bytes(12))

# Gera uma string aleatória em hexadecimal
print(secrets.token_hex(12))

# Gera uma string de texto aleatória segura para URL
print(secrets.token_urlsafe(12))

# Retorna um int aleatório no intervalo [0, n]
print(secrets.randbelow(100))

# Compara a segurança de duas strings para evitar ataques de tempo
# Aleatório (retorna False):
senha1 = secrets.token_hex(12)
senha2 = secrets.token_hex(13)
print(secrets.compare_digest(senha1, senha2))
# Senhas iguais (retorna True):
senha3 = "123"
senha4 = "123"
print(secrets.compare_digest(senha3, senha4))