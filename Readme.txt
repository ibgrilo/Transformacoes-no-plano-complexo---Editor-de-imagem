# Transformações no Plano Complexo - Editor de Imagem

Aplicação que visualiza transformações de funções complexas aplicadas a imagens, mostrando como diferentes funções matemáticas distorcem o espaço bidimensional.

## 📋 Descrição

Este projeto aplica transformações do plano complexo a imagens digitais, permitindo visualizar como funções matemáticas complexas "deformam" uma imagem. O resultado é apresentado lado a lado: imagem original e imagem transformada, com grades sobrepostas que mostram a distorção do espaço.

## 🎯 Funcionalidades

- Aplicação de funções complexas a imagens
- Visualização comparativa (antes/depois)
- Grade de referência sobreposta para visualizar distorções
- Interpolação linear para mapeamento de pixels
- Suporte a múltiplas funções matemáticas

## 🚀 Como Usar

### Pré-requisitos

```bash
pip install numpy matplotlib pillow scipy
```

### Execução

1. Coloque sua imagem na pasta `imgs/`
2. Execute o script:

```bash
python main.py
```

## ⚙️ Configurações

### Alterar a Função de Transformação

Na linha 28, modifique a variável `zFuncao`:

```python
# Exemplos:
zFuncao = z**2                    # Quadrática (espiral)
zFuncao = 1/z                     # Inversão
zFuncao = np.exp(z)               # Exponencial
zFuncao = np.log(z + epsilon)     # Logarítmica
zFuncao = np.cos(z)               # Cosseno
zFuncao = np.tan(z)               # Tangente
zFuncao = np.sqrt(z + epsilon)    # Raiz quadrada
```

### Ajustar o Zoom (linhas 21-22)

```python
x = np.linspace(-5, 5, w)    # Zoom out
x = np.linspace(-1, 1, w)    # Zoom in
```

### Configurações Visuais (linhas 8-9)

```python
gerarMalhaSobreposta = True   # Mostrar/ocultar grade
modoComparacaoDireta = False  # Mesma escala nos dois gráficos
```

### Densidade da Grade (linhas 53, 55, 70, 72)

```python
for i in range(0, xGrade.shape[0], 10):  # Grade mais densa
for i in range(0, xGrade.shape[0], 50):  # Grade mais espaçada
```

## 📊 Como Funciona

1. **Carregamento**: A imagem é convertida em matriz RGB
2. **Mapeamento**: Cada pixel é associado a um número complexo (z = x + yi)
3. **Transformação**: Aplica-se a função complexa f(z)
4. **Interpolação**: As cores são remapeadas para as novas posições
5. **Visualização**: Exibe original e transformada com grades de referência

## 📁 Estrutura do Projeto

```
📦 Transformações no Espaço Imagem
├── 📜 main.py              # Script principal
├── 📂 imgs/                # Pasta de imagens
│   └── 🖼️ ravenaInTheBox.jpg
└── 📄 README.md
```

## 🔬 Exemplos de Funções

| Função | Efeito Visual |
|--------|---------------|
| `z**2` | Espiral, duplicação angular |
| `1/z` | Inversão, vira do avesso |
| `exp(z)` | Expansão exponencial |
| `log(z)` | Compressão logarítmica |
| `sin(z)` | Ondulação periódica |
| `tan(z)` | Distorção intensa com polos |

## 🛠️ Tecnologias

- **Python 3.x**
- **NumPy**: Operações com arrays e números complexos
- **Matplotlib**: Visualização gráfica
- **Pillow**: Processamento de imagens
- **SciPy**: Interpolação de dados

## 📝 Notas

- O parâmetro `epsilon` evita divisões por zero em funções como `log(z)` e `1/z`
- A interpolação linear pode gerar artefatos em transformações muito extremas
- Imagens maiores podem demorar mais para processar

## 🤝 Contribuindo

Sinta-se à vontade para experimentar diferentes funções e compartilhar seus resultados!

## 📄 Licença

Projeto de código aberto para fins educacionais.

---

**Autor**: Igor Grilo  
**GitHub**: [@ibgrilo](https://github.com/ibgrilo)