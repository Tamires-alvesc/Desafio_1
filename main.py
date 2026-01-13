import pyautogui
import time
import pandas as pd

# Passo 1: Acessar o navegador Chrome
pyautogui.PAUSE = 0.5
pyautogui.press('win')
pyautogui.write('chrome')
pyautogui.press('enter')
pyautogui.click(x=492, y=929)
pyautogui.click(x=1747, y=159)
# Passo 2: Acessar o site do sistema de cadastro de produtos
pyautogui.write('https://dlp.hashtagtreinamentos.com/python/intensivao/login')
pyautogui.press('enter')
time.sleep(3)
# Passo 3: Fazer login no sistema com usuário e senha
pyautogui.click(x=940, y=476)  # Coordenadas do campo de usuário
pyautogui.write('seu_usuario')  # Substitua por seu usuário
pyautogui.press('tab')
pyautogui.write('sua_senha_dificilima')  # Substitua por sua senha
pyautogui.press('tab')
pyautogui.press('enter')
time.sleep(4)
# Passo 4: cadastrar os produtos no sistema a partir de uma base de dados
tabela = pd.read_csv('produtos.csv')  # Supondo que você tenha uma base de dados em CSV

for linha in tabela.index:
    pyautogui.click(x=603, y=321)  # Coordenadas do botão "Cadastrar Produto"
    #pegar o codigo do produto e digitar no sistema
    codigo = tabela.loc[linha, 'codigo']
    pyautogui.write(str(codigo))
    pyautogui.press('tab')
    #pegar a marca do produto e digitar no sistema
    marca = tabela.loc[linha, 'marca']
    pyautogui.write(str(marca))
    pyautogui.press('tab')
    #pegar o tipo do produto e digitar no sistema
    tipo = tabela.loc[linha, 'tipo']
    pyautogui.write(str(tipo))
    pyautogui.press('tab')
    #pegar a categoria do produto e digitar no sistema
    categoria = tabela.loc[linha, 'categoria']  
    pyautogui.write(str(categoria))
    pyautogui.press('tab')
    #pegar o preço unitario do produto e digitar no sistema
    preco_unitario = tabela.loc[linha, 'preco_unitario']
    pyautogui.write(str(preco_unitario))
    pyautogui.press('tab')    
    #pegar o custo do produto e digitar no sistema
    custo = tabela.loc[linha, 'custo']
    pyautogui.write(str(custo))
    pyautogui.press('tab')
    #pegar as observacoes e digitar no sistema
    observacoes = tabela.loc[linha, 'obs']
    if not pd.isna(observacoes):
        pyautogui.write(str(observacoes))
    pyautogui.press('tab')
    pyautogui.press('enter')   

    #voltar ao início da tela para cadastrar um novo produto
    pyautogui.scroll(5000)