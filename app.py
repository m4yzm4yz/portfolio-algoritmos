import streamlit as st
import json
import requests
from tabulate import tabulate # Usado para formatar a matriz de dados
import time # Usado para simular o cálculo de Big O

# --- Variáveis Globais (Vetor e Arquivo em Disco) ---
BIBLIOTECA = [] 
ARQUIVO_DADOS = "biblioteca_data.json" 

# --- FUNÇÕES DE ARQUIVO EM DISCO E REGISTROS (Adaptadas para Streamlit) ---

def criar_registro_livro(titulo, autor, ano):
    """Cria um REGISTRO (dicionário) para um novo livro."""
    # Conceito de Registro (estrutura de dados)
    return {
        "titulo": titulo,
        "autor": autor,
        "ano": int(ano) 
    }

def carregar_dados():
    """
    Carrega os dados da biblioteca do ARQUIVO EM DISCO (JSON).
    Como o Streamlit Cloud não mantém o sistema de arquivos, 
    usamos esta função para demonstrar o conceito e carregar dados iniciais.
    """
    global BIBLIOTECA
    try:
        # CONCEITO ARQUIVOS EM DISCO: Tentativa de ler um arquivo real (simulação)
        with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
            BIBLIOTECA = json.load(f)
        st.sidebar.success("✅ Dados de demonstração carregados.")
    except FileNotFoundError:
        # Se não houver arquivo, inicia com alguns dados de exemplo (Vetor de Registros)
        BIBLIOTECA.extend([
            {"titulo": "O Senhor dos Anéis", "autor": "J.R.R. Tolkien", "ano": 1954},
            {"titulo": "1984", "autor": "George Orwell", "ano": 1949},
            {"titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899}
        ])
        st.sidebar.warning("ℹ️ Dados de demonstração criados.")
    except json.JSONDecodeError:
        st.sidebar.error("⚠️ Erro ao ler dados JSON. Usando dados de demonstração.")

# Funcao de salvar e ignorada no Streamlit Cloud, mas mantida para demonstrar o conceito.
def salvar_dados():
    """Demonstra o conceito de salvar dados no ARQUIVO EM DISCO (JSON)."""
    pass

# --- FUNÇÕES DE LÓGICA (RECURSIVIDADE, BIG O) ---

def calcular_fatorial_recursivo(n):
    """Calcula o fatorial de n usando RECURSIVIDADE."""
    if n < 0:
        return "Número deve ser não negativo"
    if n == 0 or n == 1:
        return 1 # Caso base (condição de parada)
    # Chamada Recursiva: a função chama a si mesma
    return n * calcular_fatorial_recursivo(n - 1)

def buscar_livros(termo):
    """
    Busca livros por título ou autor. COMPLEXIDADE DE TEMPO: O(n).
    A busca percorre todo o vetor no pior caso (REPETIÇÃO).
    """
    resultados = []
    # REPETIÇÃO (for)
    for livro in BIBLIOTECA:
        # DECISÃO (if)
        if termo.lower() in livro['titulo'].lower() or termo.lower() in livro['autor'].lower():
            resultados.append(livro)
    return resultados

# --- FUNÇÕES DE API EXTERNA (Projetos de Aula OBRIGATÓRIOS) ---

def consultar_cotacao_dolar():
    """Projeto 1: Consulta a cotação do Dólar usando API Externa."""
    st.subheader("💵 Consulta Cotação Dólar (API Externa)")
    try:
        response = requests.get("https://economia.awesomeapi.com.br/json/last/USD-BRL")
        response.raise_for_status() 
        dados = response.json()
        
        if 'USDBRL' in dados:
            cotacao = dados['USDBRL']['bid']
            st.success(f"Cotação Atual do Dólar (USD-BRL): **R$ {cotacao}**")
        else:
            st.error("Não foi possível obter a cotação do Dólar.")
            
    except requests.RequestException as e:
        st.error(f"Erro de conexão com a API: {e}")
        st.caption("Verifique sua conexão ou o status da API Awesome.")

def consultar_cep_endereco(cep):
    """Projeto 2: Consulta endereço através do CEP usando a API ViaCEP."""
    st.subheader("🏠 Consulta Endereço por CEP (API Externa)")
    
    # DECISÃO: Valida se tem 8 dígitos e é numérico
    if not (cep.isdigit() and len(cep) == 8):
        st.warning("CEP inválido. Digite 8 dígitos numéricos.")
        return

    try:
        url = f"https://viacep.com.br/ws/{cep}/json/"
        response = requests.get(url)
        response.raise_for_status() 
        dados = response.json()
        
        # DECISÃO: Verifica se a API retornou um erro
        if 'erro' in dados and dados['erro']:
            st.error(f"CEP {cep} não encontrado.")
            return

        st.markdown("**✅ Endereço Encontrado:**")
        # Exibe o Registro retornado pela API
        st.json(dados)
        
    except requests.RequestException as e:
        st.error(f"Erro de conexão com a API ViaCEP: {e}")

# --- FUNÇÕES DE SIMULAÇÃO (Projetos de Aula Complexos) ---

def simular_monitoramento_onibus():
    """
    Projeto 3: Simulação de Monitoramento da Frota de Ônibus.
    Demonstra a necessidade de REPETIÇÃO (loop de atualização) e REGISTROS (dados do ônibus).
    """
    st.subheader("🚌 Simulação: Monitoramento da Frota de Ônibus")
    st.markdown("Este projeto demonstraria o uso de uma **API Geográfica** e a **Repetição (loop)** para atualizar a posição de cada ônibus (Registro) em tempo real em um mapa.")
    
    # Demonstração do Registro de um ônibus
    registro_onibus = {
        "id": "A402",
        "linha": "Centro - Bairro A",
        "status": "Em Movimento",
        "latitude": "-23.5505",
        "longitude": "-46.6333",
        "velocidade": "35 km/h"
    }
    st.json(registro_onibus)
    st.info("Para este portfólio, é apresentada a estrutura do Registro e a lógica de consumo de API/Repetição (refresh) necessária.")

def simular_bot_telegram():
    """
    Projeto 4: Simulação de Bot no Telegram.
    Demonstra o uso de API para envio/recebimento de mensagens e Funções.
    """
    st.subheader("🤖 Simulação: Bot no Telegram")
    st.markdown("O Bot Telegram utiliza uma API específica para responder a comandos. Aqui, demonstramos o uso de uma **Função** que processaria o comando.")
    
    comando = st.selectbox("Simular Comando Recebido:", ["/ajuda", "/status_sistema", "/clima"])
    
    if comando == "/ajuda":
        resposta = "Olá! Eu sou o bot da biblioteca. Use /status_sistema para checar a API ou /clima para uma previsão simulada."
    elif comando == "/status_sistema":
        resposta = "✅ Status: Todas as APIs da biblioteca estão online."
    elif comando == "/clima":
        resposta = "☁️ Previsão Simulada: Céu nublado com 25°C."
        
    st.code(f"Comando recebido: {comando}\nResposta do Bot (Função): {resposta}", language="python")
    st.info("A API do Telegram exige um token e um ambiente de backend; o conceito de Funções e Decisão para processar comandos é demonstrado acima.")

# ----------------- LAYOUT PRINCIPAL DO STREAMLIT -----------------

def main():
    st.set_page_config(layout="wide", page_title="Portfólio de Algoritmos")
    
    # Título Principal
    st.title("📚 Portfólio: Sistema de Gestão de Biblioteca (Implementação Streamlit)")
    st.markdown("---")

    # Carrega dados ao iniciar
    carregar_dados()

    # Sidebar para o Menu de Navegação (FUNÇÕES)
    st.sidebar.title("Menu de Funcionalidades")
    
    # Criando as abas de navegação
    opcoes = [
        "1. Vetores e Matrizes (Visualização)", 
        "2. Registros e Decisão (Adicionar Livro)", 
        "3. Recursividade e Big O (Análise)", 
        "4. APIs Externas (Projetos de Aula)"
    ]
    escolha = st.sidebar.radio("Selecione um Tema:", opcoes)
    st.sidebar.markdown("---")
    st.sidebar.success("Este projeto demonstra todos os 10 requisitos da ementa.")

    # --- Tema 1: Visualização (Vetor & Matriz) ---
    if escolha == "1. Vetores e Matrizes (Visualização)":
        st.header("1. Visualização de Dados (Vetores e Matrizes)")
        
        st.subheader("Livros Cadastrados (VETOR de REGISTROS)")
        # Uso de DECISÃO para verificar se a lista não está vazia
        if BIBLIOTECA:
            st.write(f"Total de livros: **{len(BIBLIOTECA)}**")
            
            # Exibe o Vetor como uma tabela do Streamlit (REPETIÇÃO implícita)
            st.dataframe(BIBLIOTECA, use_container_width=True)

            # Exibição como Matriz (Explicando o conceito)
            st.subheader("Exibição em Formato Matriz")
            st.markdown("Os dados são formatados em uma **Matriz** (lista de listas) e exibidos de forma organizada usando a biblioteca `tabulate`.")
            
            # Cria a Matriz (lista de listas)
            matriz_dados = [["TÍTULO", "AUTOR", "ANO"]] 
            for livro in BIBLIOTECA: # REPETIÇÃO
                matriz_dados.append([livro['titulo'], livro['autor'], str(livro['ano'])])
                
            # Usa tabulate
            st.code(tabulate(matriz_dados, headers="firstrow", tablefmt="grid"), language="text")
        else:
            st.warning("Nenhum livro cadastrado. Adicione um na aba '2. Registros e Decisão'.")

    # --- Tema 2: Adicionar Livro (Registro) ---
    elif escolha == "2. Registros e Decisão (Adicionar Livro)":
        st.header("2. Adicionar Livro (Registros e Decisão)")
        
        with st.form("form_adicionar_livro"):
            st.markdown("**Adicionar Novo Registro (Livro)**")
            novo_titulo = st.text_input("Título:")
            novo_autor = st.text_input("Autor:")
            novo_ano = st.text_input("Ano de Publicação (4 dígitos):")
            
            submitted = st.form_submit_button("Adicionar Livro")
            
            # DECISÃO: Lógica de submissão do formulário
            if submitted:
                # DECISÃO: Validação do ano
                if novo_titulo and novo_autor and novo_ano.isdigit() and len(novo_ano) == 4:
                    livro = criar_registro_livro(novo_titulo, novo_autor, novo_ano)
                    BIBLIOTECA.append(livro) # Adiciona ao Vetor
                    st.success(f"✅ Livro '{novo_titulo}' adicionado! (Salvo no vetor de sessão)")
                    salvar_dados() # Demonstração do conceito de Arquivo em Disco
                else:
                    st.error("Por favor, preencha todos os campos e use um ano válido (4 dígitos).")

    # --- Tema 3: Recursividade & Big O ---
    elif escolha == "3. Recursividade e Big O (Análise)":
        st.header("3. Recursividade e Análise de Complexidade (Big O)")

        # Recursividade
        st.subheader("Cálculo de Fatorial (RECURSIVIDADE)")
        n_recursivo = st.slider("Escolha um número para calcular o Fatorial:", 0, 10, 5)
        resultado_fatorial = calcular_fatorial_recursivo(n_recursivo)
        st.info(f"O Fatorial de **{n_recursivo}** é: **{resultado_fatorial}**")
        st.code("""
def calcular_fatorial_recursivo(n):
    if n == 0 or n == 1:
        return 1 # Caso base (condição de parada)
    return n * calcular_fatorial_recursivo(n - 1) # Chamada Recursiva
        """, language="python")

        # Big O (O(n))
        st.subheader("Busca de Livros (Complexidade O(n))")
        termo_busca = st.text_input("Digite um termo para buscar (Título ou Autor):")
        
        if termo_busca:
            start_time = time.time()
            resultados = buscar_livros(termo_busca) # Função com Complexidade O(n)
            end_time = time.time()
            
            st.success(f"Encontrados **{len(resultados)}** resultados.")
            st.info(f"Tempo de execução (O(n)): **{end_time - start_time:.6f} segundos**")
            
            if resultados:
                st.dataframe(resultados, use_container_width=True)
            
            st.markdown("A busca é **O(n)** (linear), pois o algoritmo percorre todo o vetor (`n` itens) no pior caso, independentemente do termo buscado.")
            st.markdown("[Image of Big O notation linear complexity O(n) graph]")


    # --- Tema 4: APIs Externas (Projetos de Aula) ---
    elif escolha == "4. APIs Externas (Projetos de Aula)":
        st.header("4. Consumo de APIs Externas (Projetos de Aula)")
        st.markdown("---")
        
        # Projeto 1 e 2 (API)
        col1, col2 = st.columns(2)
        with col1:
            consultar_cotacao_dolar()
        
        with col2:
            cep_input = st.text_input("Digite o CEP para consulta (8 dígitos):", max_chars=8)
            if st.button("Consultar CEP"):
                consultar_cep_endereco(cep_input.strip())
        
        st.markdown("---")

        # Projeto 3 (Simulação)
        simular_monitoramento_onibus()
        
        st.markdown("---")
        
        # Projeto 4 (Simulação)
        simular_bot_telegram()


# Ponto de entrada do programa Streamlit
if __name__ == "__main__":
    main()