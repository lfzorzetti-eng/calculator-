import tkinter as tk                                                                  #importa o tkinter e nomeia ele como tk para facilitar o uso

janela = tk.Tk()                                                                      #cria a janela
janela.title("Calculadora do Ricardo")                                                #titulo da janela
janela.geometry("320x330")                                                            #tamanho da janela

entrada = tk.Entry(janela, width=20, font=("Arial", 16), justify="right")             #cria a caixa de entrada de texto, define a largura, fonte e alinhamento do texto
entrada.grid(row=0, column=0, columnspan=4, padx=10, pady=10)                         #posiciona a caixa de entrada na grade da janela
 
primeiro = None                                                                       #variaveis globais para armazenar o primeiro numero e o operador
operador = None

def clicar(botao):                                                                    #função chamada quando um botão é clicado
    global primeiro, operador                                                         #usa as variaveis globais
    texto = entrada.get()                                                             #pega o texto atual da entrada

    if botao in ["+", "-", "*", "/"]:                                                 #se o botão clicado for um operador
        try:
            primeiro = float(texto)                                                   #converte o texto para float e armazena como primeiro numero
            operador = botao                                                          #armazena o operador
            entrada.delete(0, tk.END)                                                 #limpa a entrada para o próximo número
        except:                                                                       #em caso de erro na conversão
            entrada.delete(0, tk.END)                                                 #limpa a entrada em caso de erro
            entrada.insert(tk.END, "Erro")                                            #mostra "Erro" na entrada

    elif botao == "=":                                                                #se o botão clicado for "="
        try:                                                                          #tenta calcular o resultado
            segundo = float(texto)                                                    #converte o texto para float como segundo numero
            match operador:                                                           #verifica o operador armazenado
                case "+": resultado = primeiro + segundo                           
                case "-": resultado = primeiro - segundo                              #subtrai os números
                case "*": resultado = primeiro * segundo                              #multiplica os números
                case "/": resultado = "Erro" if segundo == 0 else primeiro / segundo  #divide os números, verifica divisão por zero
                case _: resultado = "Inválido"                                        #caso operador inválido
            entrada.delete(0, tk.END)                                                 #limpa a entrada para mostrar o resultado
            entrada.insert(tk.END, resultado)                                         #mostra o resultado na entrada
        except:                                                                       #em caso de erro durante o cálculo
            entrada.delete(0, tk.END)                                                 #limpa a entrada em caso de erro
            entrada.insert(tk.END, "Erro")                                            #mostra "Erro" na entrada

    elif botao == "C":                                                                #se o botão clicado for "C"
        entrada.delete(0, tk.END)                                                     #limpa a entrada
    else:                                                                             #se for um número
        entrada.insert(tk.END, botao)                                                 #adiciona o número ao final do texto da entrada

                                                                                      
botoes = [                                                                            #lista dos botões da calculadora
    "7", "8", "9", "+",                                          
    "4", "5", "6", "-",
    "1", "2", "3", "*",
    "C", "0", "=", "/"
]

linha = 1                                                                            #inicia a linha e coluna para posicionar os botões
coluna = 0                                                                           #inicia a coluna para posicionar os botões

for b in botoes:                                                                     #cria e posiciona cada botão na grade
    tk.Button(
        janela, text=b, width=5, height=2, font=("Arial", 14),                       #configura o botão
        command=lambda x=b: clicar(x)                                                #define a ação do botão ao ser clicado
    ).grid(row=linha, column=coluna, padx=5, pady=5)                                 #posiciona o botão na grade
    
    coluna += 1                                                                      #avança para a próxima coluna
    if coluna > 3:                                                                   #se a coluna exceder 3, vai para a próxima linha
        coluna = 0
        linha += 1

janela.mainloop()                                                                    #inicia o loop principal da janela
