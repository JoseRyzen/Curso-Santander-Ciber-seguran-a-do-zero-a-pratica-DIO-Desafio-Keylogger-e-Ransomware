from cryptography.fernet import Fernet
import os

EXTENSAO = ".encrypted"

def carregar_chave():
    with open("chave.key", "rb") as f:
        return f.read()

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as arq:
        dados = arq.read()
    limpo = f.decrypt(dados)
    destino = arquivo[:-len(EXTENSAO)]
    with open(destino, "wb") as arq:
        arq.write(limpo)
    os.remove(arquivo)

def encontrar_arquivos(diretorio):
    return [
        os.path.join(raiz, nome)
        for raiz, _, arquivos in os.walk(diretorio)
        for nome in arquivos
        if nome.endswith(EXTENSAO)
    ]

def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")
    if not arquivos:
        print("Nada a fazer: nenhum arquivo .encrypted encontrado.")
        return
    ok = falhas = 0
    for arquivo in arquivos:
        try:
            descriptografar_arquivo(arquivo, chave)
            ok += 1
        except Exception as e:
            falhas += 1
            print(f"Falhou: {arquivo} -> {type(e).__name__}")
    print(f"Restaurados: {ok} | Falhas: {falhas}")

if __name__ == "__main__":
    main()