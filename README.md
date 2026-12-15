<p align="center">
  <b>🌐 Choose your language · Escolha o idioma</b><br/><br/>
  <img src="https://img.shields.io/badge/✓_Português_–_atual-1F6FEB?style=for-the-badge" alt="Português (atual)"/>
  <a href="README.en.md"><img src="https://img.shields.io/badge/English_–_read_in_English_→-2EA043?style=for-the-badge" alt="Read in English"/></a>
</p>

<p align="center">
  <img width="100%" src="docs/img/hero.svg" alt="Desenho de Paletes com IA"/>
</p>

<p align="center">
  <a href="#-visão-geral"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1200&color=58A6FF&center=true&vCenter=true&width=760&lines=Rede+neural+treinada+com+684+desenhos+reais;Conversa+em+português+com+uma+IA+100%25+local;Cada+correção+vira+regra+escrita+e+exemplo+novo;De+12+minutos+para+1+minuto+e+meio+por+palete" alt="Frases animadas"/></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt="PySide6"/>
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/Ollama-IA_local-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"/>
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest"/>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/PyMuPDF-PDF-B31B1B?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="PyMuPDF"/>
  <img src="https://img.shields.io/badge/CAD-DXF-E34F26?style=for-the-badge&logo=autodesk&logoColor=white" alt="DXF"/>
  <img src="https://img.shields.io/badge/PyInstaller-.exe-4B8BBE?style=for-the-badge&logo=python&logoColor=white" alt="PyInstaller"/>
  <img src="https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows"/>
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git"/>
  <img src="https://img.shields.io/badge/Claude_Code-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude Code"/>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/área-engenharia_e_embalagem-blue?style=flat-square" alt="Área"/>
  <img src="https://img.shields.io/badge/tipo-IA_aplicada_(rede_neural_+_LLM)-purple?style=flat-square" alt="Tipo"/>
  <img src="https://img.shields.io/badge/custo-gratuito_e_100%25_local-success?style=flat-square" alt="Custo"/>
  <img src="https://img.shields.io/badge/testes-pytest_(120)-brightgreen?style=flat-square" alt="Testes"/>
  <img src="https://img.shields.io/badge/idioma-pt--BR-green?style=flat-square" alt="Idioma"/>
  <img src="https://img.shields.io/badge/versão-0.6.19_em_teste-orange?style=flat-square" alt="Versão"/>
</p>

> [!IMPORTANT]
> Propõe o palete de madeira para uma carga de chapas de aço, conversa com quem desenha e entrega a folha A3 pronta, **aprendendo com cada correção**.

<p align="center">
  <b>Programa que propõe o palete de madeira para uma carga de chapas de aço, conversa com quem
  desenha e entrega a folha A3 pronta para a marcenaria — aprendendo com cada correção.</b><br/>
  Rede neural treinada com centenas de desenhos reais, ajustes com um clique, conversa com uma
  IA de linguagem que roda no próprio computador, manual vivo de regras, registro de lições,
  desenho em PDF com vista 3D e palete embalado, revisões e pasta de cada cliente.
</p>

<p align="center">
  <a href="#-visão-geral">Visão Geral</a> •
  <a href="#-em-números">Em números</a> •
  <a href="#-telas">Telas</a> •
  <a href="#-funcionalidades">Funcionalidades</a> •
  <a href="#-a-ia-por-dentro">A IA por dentro</a> •
  <a href="#-como-o-processo-funciona">Como funciona</a> •
  <a href="#️-arquitetura">Arquitetura</a> •
  <a href="#️-como-foi-desenvolvido">Desenvolvimento</a>
</p>

---

<img width="100%" src="docs/img/sec_visao.svg" alt=""/>

## 🎯 Visão Geral

Cada pedido de chapas precisa de um palete próprio: tamanho, quantas madeiras, onde vão os
reforços, quanto pesa, como fica embalado. Esse conhecimento estava só nos desenhos antigos e
na cabeça de quem desenha. O programa transforma esses desenhos em uma **IA que propõe o
palete**, e cada correção feita no dia a dia vira regra escrita e exemplo novo para a IA.

| ❌ Problema | 💡 Solução | ✅ Resultado |
|---|---|---|
| Cada palete é desenhado do zero no CAD. | O programa **propõe o palete** a partir das medidas da chapa e do peso do pedido. | Proposta em segundos, já com lista de corte e peso. |
| O reforço entra sem critério: o palete quebra e só então é refeito. | Uma **rede neural** aprendeu com centenas de desenhos quando há reforço e qual padrão usar. | Reforço sugerido antes de o palete quebrar (**54% → 84%** de acerto). |
| O que se aprende com um problema não fica guardado. | **Manual vivo de regras** e botão **Registrar lição**. | O conhecimento deixa de depender da memória de uma pessoa. |
| Corrigir a proposta exigiria saber programar. | **Conversa com a IA** em português do dia a dia ("está reforçado demais"). | Qualquer pessoa corrige; o palete sai refeito na hora. |
| Desenho, lista de peças e embalagem feitos à mão. | Botão **GERAR DESENHO**: folha A3 no formato da empresa, com prévia. | PDF pronto para a marcenaria, sem abrir o CAD. |
| Desenhos revisados se perdem entre versões. | **Revisão automática**: próxima letra, tabela de revisões mantida, anterior em obsoletos. | Histórico de cada palete organizado na pasta do cliente. |

```mermaid
mindmap
  root((Desenho de Paletes IA))
    Proposta
      Tamanho e pilhas
      Madeiras e reforços
      Peso e lista de corte
    Rede neural
      Centenas de desenhos reais
      Nº de madeiras
      Padrão do reforço
    Conversa com a IA
      Ajustes por frase
      Troca de medidas
      Regra sugerida
    Aprendizado
      Manual de regras
      Registrar lição
      Retreino em segundos
    Desenho A3
      Vistas cotadas e 3D
      Palete embalado
      Revisões e obsoletos
```

### 🎯 Objetivos

| | Objetivo |
|---|---|
| 📐 | Propor o palete certo para cada carga, sem começar do zero. |
| 🪵 | **Não gastar madeira além do necessário** — e não faltar onde o palete quebra. |
| 🧠 | Encontrar o **critério do reforço** que ninguém tinha escrito. |
| 📖 | Guardar cada aprendizado como regra, com o motivo e a data. |
| 🖨️ | Entregar o desenho pronto para a marcenaria e a embalagem, sem CAD. |
| 🔒 | Tudo **gratuito e local**: nenhum dado sai do computador. |

---

<img width="100%" src="docs/img/sec_impacto.svg" alt=""/>

## ⏱️ Impacto: antes × depois

| Tarefa | ⏳ Antes | ⚡ Depois | 📉 Ganho |
|---|---|---|---|
| Analisar e desenhar um palete | 10 a 15 min | 1 a 2 min | ≈ **88%** menos tempo (média de ~12,5 min para ~1,5 min) |

> [!TIP]
> De ~12,5 min para ~1,5 min por palete: **≈ 88% menos tempo**. Tempos em médias estimadas por tarefa.

---

<img width="100%" src="docs/img/sec_numeros.svg" alt=""/>

## 📊 Em números

```mermaid
xychart-beta
    title "Acerto na decisão do reforço (desenhos nunca vistos)"
    x-axis ["Regras escritas", "Rede neural"]
    y-axis "Acerto (%)" 0 --> 100
    bar [54, 84]
```

<table>
<tr><td width="25%"><img src="docs/img/c_desenhos.svg" alt="desenhos"/></td><td width="25%"><img src="docs/img/c_exemplos.svg" alt="exemplos"/></td><td width="25%"><img src="docs/img/c_acerto.svg" alt="acerto"/></td><td width="25%"><img src="docs/img/c_tempo.svg" alt="tempo"/></td></tr>
<tr><td width="25%"><img src="docs/img/c_frases.svg" alt="frases"/></td><td width="25%"><img src="docs/img/c_embalados.svg" alt="embalados"/></td><td width="25%"><img src="docs/img/c_testes.svg" alt="testes"/></td><td width="25%"><img src="docs/img/c_versao.svg" alt="versao"/></td></tr>
</table>

<details>
<summary><b>📋 Ver todos os números com explicação</b></summary>

| | Número | O que significa |
|---|---|---|
| 📄 | **684 desenhos lidos** | PDFs de paletes lidos pelo programa (carimbo, cotas, lista de peças por OCR). |
| 🧪 | **403 exemplos** de material → palete | Base de treino da rede neural, mais os paletes aprovados no uso. |
| 🎯 | **Reforço: 54% → 84%** | Acerto das regras escritas × rede neural, em desenhos que ela nunca viu. |
| 💬 | **8 de 8 frases** em ~20 s | IA de linguagem escolhida por teste, num notebook sem placa de vídeo. |
| 📦 | **79 exemplos** de palete embalado | Separados traço a traço do arquivo de CAD da engenharia. |
| ✅ | **120 testes automáticos** | Leitura, regras, rede, desenho e telas testados com dados fictícios. |
| 🐍 | **~6.200 linhas** de código + **~1.800** de testes | Python em camadas independentes. |
| 🏷️ | **Versão `v0.6.19`** | Em teste com quem desenha os paletes. |

</details>

<img width="100%" src="docs/img/sec_telas.svg" alt=""/>

## 📸 Telas

> [!NOTE]
> Todas as imagens usam dados **100% fictícios** (pedidos, regras e números de desenho inventados).

<p align="center">
  <img width="100%" src="docs/img/tela_1.svg" alt="Proposta"/><br/>
  <img width="100%" src="docs/telas/01_proposta_escuro.png" alt="Proposta"/><br/>
  <sub><i>O pedido à esquerda, o palete em escala no meio (reforço hachurado) e, à direita, tamanho, pilhas, peso, chance de reforço, lista de corte e os ajustes.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_2.svg" alt="Conversa com a IA"/><br/>
  <img width="100%" src="docs/telas/04_conversa_ia.png" alt="Conversa com a IA"/><br/>
  <sub><i>Resposta real do modelo local: "troque o comprimento de 1300 para 1200" refaz o palete; "está reforçado demais" tira reforço; frase com cara de regra vira regra sugerida, que só entra no manual se a pessoa aprovar.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_3.svg" alt="Folha A3"/><br/>
  <img width="100%" src="docs/telas/06_desenho_a3.png" alt="Folha A3"/><br/>
  <sub><i>Vista de cima cotada, lateral com cava, 3D com as peças, palete embalado, embalagem, revisões e carimbo.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_4.svg" alt="Prévia antes de salvar"/><br/>
  <img width="100%" src="docs/telas/05_previa.png" alt="Prévia antes de salvar"/><br/>
  <sub><i>"SALVAR NA PASTA" grava na pasta do cliente e ensina a rede; "Voltar e corrigir" não grava nada.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_5.svg" alt="Manual de regras"/><br/>
  <img width="100%" src="docs/telas/07_manual_de_regras.png" alt="Manual de regras"/><br/>
  <sub><i>Lista com pesquisa e a ficha da regra: o quê, por quê, exemplo, origem, versão e quem salvou.</i></sub>
</p>

<details>
<summary><b>🖼️ Mais 4 telas em tamanho grande</b></summary>

<p align="center">
  <img width="100%" src="docs/img/tela_6.svg" alt="Ajustes no limite"/><br/>
  <img width="100%" src="docs/telas/03_ajustes_no_limite.png" alt="Ajustes no limite"/><br/>
  <sub><i>"+ reforço" desligado quando todos os vãos já têm reforço.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_7.svg" alt="Palete embalado"/><br/>
  <img width="100%" src="docs/telas/09_palete_fechado.png" alt="Palete embalado"/><br/>
  <sub><i>Mesmas madeiras do proposto: fitas de arqueamento (comprimento pela conta), cantoneiras e protetores.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_8.svg" alt="Registrar lição"/><br/>
  <img width="100%" src="docs/telas/08_registrar_licao.png" alt="Registrar lição"/><br/>
  <sub><i>Palete que quebrou, fez barriga ou saiu reforçado demais vira regra e exemplo de correção.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_9.svg" alt="Quatro pilhas, modo claro"/><br/>
  <img width="100%" src="docs/telas/02_quatro_pilhas_claro.png" alt="Quatro pilhas, modo claro"/><br/>
  <sub><i>Grade 2 × 2, com a madeira do meio centrada na divisa.</i></sub>
</p>

</details>

<img width="100%" src="docs/img/sec_func.svg" alt=""/>

## ✨ Funcionalidades

> [!TIP]
> Clique em cada título para abrir os detalhes.

<details open>
<summary><b>📐 Proposta do palete</b></summary>

| Função | O que faz |
|---|---|
| Pedido | Espessura, largura e comprimento da chapa, peso total do pedido, nº de paletes e de pilhas. |
| Grade de pilhas | Pilhas lado a lado em grade (2 → dobra a largura; 4 → 2 × 2), a mais perto de quadrada. |
| Contas | Peso de cada chapa (aço 7,85 g/cm³), chapas por pilha, altura da carga, peso do palete pela madeira e peso por palete. |
| Madeiras | Nº de madeiras de cima e de baixo escolhido pela rede neural; com várias pilhas, **uma madeira no meio, centrada na divisa**. |
| Reforço | Padrão do reforço escolhido pela rede (vão inteiro no meio, tocos nas pontas), com a **chance de precisar** mostrada. |
| Limites | Palete até 3000 mm (chapa maior fica centralizada, com a sobra de cada lado avisada); aviso acima de 4 t. |
| Lista de corte | "N × comprimento — madeira de cima / de baixo / reforço", pronta para a marcenaria. |

</details>

<details>
<summary><b>🎛️ Ajustes e aprendizado</b></summary>

| Função | O que faz |
|---|---|
| + / − madeira | Mais ou menos madeiras; o palete é redesenhado na hora. |
| + / − reforço | Próximo padrão que gasta mais (ou menos) madeira naquele palete — nunca mais que o necessário. |
| Duas madeiras juntas | Entre pilhas, quando uma madeira só no meio não aguenta. |
| Botões no limite | Desligam sozinhos quando não há mais o que mudar, com a dica do porquê. |
| Retreino | Ao salvar o desenho, o palete aprovado vira exemplo (vale mais que um desenho antigo) e a rede é retreinada em segundos. |
| Registrar lição | Quebrou / Fez barriga / Reforçado demais / Outro problema → regra no manual + correção como exemplo + retreino. |

</details>

<details>
<summary><b>💬 Conversa com a IA</b></summary>

| Função | O que faz |
|---|---|
| Frase do dia a dia | "coloca outra encostada", "gastou madeira à toa", "usa duas juntas no meio" viram os mesmos ajustes dos botões. |
| Troca de medidas | "o comprimento é 1200" muda o pedido e o palete sai refeito, mantendo os ajustes já feitos. |
| Conferência | Uma linha do programa mostra o que mudou de verdade ("nada mudou no palete" quando a IA diz que fez e não fez). |
| Regra sugerida | Frase com cara de regra ("sempre", "toda", "acima de") vira regra escrita, que a pessoa **aprova ou descarta**. |
| Rodinha | Mostra que a IA está pensando; a tela não trava. |
| Local e gratuita | Modelo aberto rodando no próprio computador: nada sai da empresa. |

</details>

<details>
<summary><b>📖 Manual vivo de regras</b></summary>

| Função | O que faz |
|---|---|
| Ficha da regra | Título, regra (o quê), por quê, exemplo, origem, ativa ou não. |
| Histórico | Versão, quem salvou e quando; aviso se outra pessoa salvou a mesma regra antes. |
| Lixeira | Excluir manda para a Lixeira, de onde se restaura ou exclui de vez. |
| Pesquisa | Busca no título, no texto e no motivo. |

</details>

<details>
<summary><b>🖨️ Desenho A3 em PDF</b></summary>

| Parte da folha | O que mostra |
|---|---|
| Vista de cima | Madeiras e reforços em escala, **reforço hachurado**, cotas encadeadas na horizontal e na vertical. |
| Vista lateral | Madeira de cima de lado e a ponta das madeiras de baixo com a **cava**. |
| Vista 3D | Palete montado, cava na ponta, reforço hachurado e setas "N PEÇAS COM X mm". |
| Palete embalado | Exemplo real de carga fechada **com as mesmas madeiras** do proposto (contadas pelas cavas do desenho), ou desenhado a partir da proposta. |
| Embalagem | Pilhas, chapas, altura, filme plástico e peso máximo da embalagem completa. |
| Revisões e carimbo | Tabela de revisões, material, tolerância, número do desenho e do produto, peso calculado; **Des.: IA** e quem aprovou. |
| Prévia | A folha inteira na tela antes de salvar. |

</details>

<details>
<summary><b>🔁 Revisões e pastas</b></summary>

| Função | O que faz |
|---|---|
| Número do desenho | Sai sozinho do código do produto. |
| Pasta do cliente | O PDF vai para a pasta do cliente pelo código (clientes menores numa pasta de diversos). |
| Corrigir palete existente | Abre o desenho antigo, lê medidas e tabela de revisões por **OCR**, a pessoa confere, e sai a próxima revisão. |
| Obsoletos | A revisão anterior vai para a pasta de obsoletos, sem apagar nada. |
| DXF | O desenho também sai em DXF para o CAD, como extra. |

</details>

<details>
<summary><b>🌗 Visual e uso em rede</b></summary>

| Função | O que faz |
|---|---|
| "Prancheta azul" | Fonte Consolas, quadriculado de desenho técnico, modo escuro e claro (botão sol/lua). |
| Tela cheia | Abre sempre ocupando a tela inteira. |
| Pasta da rede | Lançador copia o programa para o PC uma vez por versão; regras, rede treinada e desenhos ficam na rede, iguais para todos. |
| Banco seguro em rede | SQLite em modo de diário tradicional, transações curtas e cópia de segurança diária. |

</details>

<img width="100%" src="docs/img/sec_ia.svg" alt=""/>

## 🧠 A IA por dentro

O programa usa **duas IAs diferentes**, cada uma no que faz melhor:

| | Rede neural (scikit-learn) | IA de linguagem (Ollama) |
|---|---|---|
| Para quê | Decidir **o palete**: nº de madeiras e padrão do reforço. | Entender **o que a pessoa escreveu**. |
| Aprende com | Os desenhos reais e cada palete aprovado. | Já vem treinada; recebe as regras do manual. |
| Saída | Números que o programa transforma em palete. | Ajustes, medidas e regra sugerida, num formulário fixo conferido pelo programa. |
| Tempo | Instantâneo; retreino em segundos. | ~20 s por resposta num notebook sem placa de vídeo. |

### Rede neural: corrigir as regras, não substituí-las

```mermaid
flowchart LR
    subgraph E["Entrada"]
        E1[Medidas da chapa]
        E2[Espessura e peso]
        E3[Resposta das regras]
    end
    subgraph O["Camada oculta (16 neurônios)"]
        O1((n))
        O2((n))
        O3((n))
    end
    subgraph S["Saída"]
        S1[Madeiras de cima]
        S2[Madeiras de baixo]
        S3[Tem reforço?]
        S4[Padrão do reforço]
    end
    E1 & E2 & E3 --> O1 & O2 & O3
    O1 & O2 & O3 --> S1 & S2 & S3 & S4
```

A rede recebe as medidas **e a resposta das regras escritas**, e aprende onde as regras erram.
Ela foi medida em **validação cruzada separada por item** (revisões do mesmo item nunca ficam
uma no treino e outra na prova), em desenhos que ela nunca viu:

| O que decide | Só as regras | Rede neural |
|---|---|---|
| Madeiras de cima | 68% | **72%** |
| Madeiras de baixo | 79% | **82%** |
| Tem reforço | 54% | **84%** |
| Padrão do reforço (13 padrões) | 28% (o mais comum) | **58%** |

<details>
<summary><b>De onde vieram os exemplos</b></summary>

| Origem | O que forneceu |
|---|---|
| Desenhos em PDF | Carimbo, medidas do item, cotas e peso do palete. |
| Lista de peças (OCR local) | "N PEÇAS COM X mm": madeiras e reforços. |
| Arquivo de CAD (DXF) | Cotas exatas pela geometria; hachura = reforço; exemplos de palete embalado. |
| Uso do programa | Cada palete aprovado e cada lição registrada. |
| Gerador pelas regras | Exemplos fictícios para os testes. |

</details>

<details>
<summary><b>Como a IA de linguagem foi escolhida</b></summary>

Dois modelos abertos e pequenos foram testados com 8 frases do dia a dia, escritas de um jeito
diferente dos exemplos dados à IA:

| Modelo | Acertos | Tempo por resposta |
|---|---|---|
| gemma3:4b | 6 de 8 | ~34 s |
| **qwen3:4b** | **8 de 8** | **~18 s** |

A resposta vem num formulário fixo (JSON Schema) e é conferida antes de mexer na proposta. Cada
medida vai com o nome ("LARGURA da chapa", "COMPRIMENTO da chapa") para não haver confusão; a
parte fixa das instruções fica guardada entre perguntas e o modelo é carregado ao abrir o
programa, o que levou a resposta de 1–1,5 min para ~20 s.

</details>

<img width="100%" src="docs/img/sec_fluxo.svg" alt=""/>

## 🔁 Como o processo funciona

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#1f6feb','primaryTextColor':'#ffffff','primaryBorderColor':'#0b1d3a','lineColor':'#d4a373','secondaryColor':'#8957e5','tertiaryColor':'#2ea043','fontSize':'15px'}}}%%
flowchart LR
    A[Pedido: chapa + peso] --> B[Regras + rede neural]
    B --> C[Proposta de palete]
    C --> D{Pessoa avalia}
    D -- "botões ou conversa" --> E[Ajuste: + madeira, − reforço,<br/>nova medida...]
    E --> C
    D -- "deu problema" --> L[Registrar lição]
    L --> R[(Manual de regras)]
    R --> B
    D -- "GERAR DESENHO" --> P[Prévia A3]
    P -- "Voltar e corrigir" --> C
    P -- "SALVAR NA PASTA" --> F[PDF na pasta do cliente]
    F --> X[(Palete aprovado vira exemplo)]
    X -- "retreino em segundos" --> B
```

```mermaid
flowchart LR
    A["Nº do produto"] --> B["Nº do desenho<br/>sai sozinho"]
    B --> C[Pasta do cliente]
    C --> D{Já existe?}
    D -- "não" --> E[Emissão inicial: rev A]
    D -- "sim" --> F[Próxima revisão]
    F --> G[Anterior vai para OBSOLETO]
```

| Cor | Significado |
|---|---|
| 🔴 Vermelho | Só o botão principal (PROPOR PALETE, SALVAR) e erros. |
| 🟡 Amarelo | Avisos e a regra sugerida pela IA, esperando aprovação. |
| 🟢 Verde | Deu certo (✔ salvou) e as respostas da IA na conversa. |
| 🔵 Azul | O que a pessoa escreveu e o destaque da "Prancheta azul". |

<img width="100%" src="docs/img/sec_arq.svg" alt=""/>

## 🏗️ Arquitetura

```mermaid
flowchart TB
    subgraph I["interface (PySide6)"]
        I1[Proposta e conversa]
        I2[Manual de regras]
        I3[Lição, prévia, revisões]
    end
    subgraph S["servicos"]
        S1[proposta]
        S2[conversa com a IA]
        S3[aprendizado e lição]
        S4[embalagem, revisão, pasta]
    end
    subgraph N["rede + base"]
        N1[rede neural MLP]
        N2[base de exemplos e gerador]
    end
    subgraph D["desenho + leitura"]
        D1[gerar PDF e DXF]
        D2[leitores de PDF, OCR e DXF]
    end
    subgraph G["dados"]
        G1[(SQLite: regras)]
        G2[(exemplos e aprovados)]
    end
    I --> S
    S --> N
    S --> D
    S --> G
    S2 -. "localhost" .-> O[Ollama no próprio PC]
```

As camadas não se conhecem para cima: as regras e a rede não sabem nada da tela, e a tela não
fala com o banco direto. Isso permite testar tudo com dados fictícios e trocar a interface ou o
modelo de IA sem mexer no resto.

<img width="100%" src="docs/img/sec_tec.svg" alt=""/>

## 🛠️ Tecnologias

| Tecnologia | Aplicação no projeto |
|---|---|
| **Python 3.12** | Linguagem de todo o projeto. |
| **PySide6** | Interface: proposta, conversa, manual, lição e prévia. |
| **scikit-learn** (MLP) | Rede neural que escolhe madeiras e reforço. |
| **Ollama** (qwen3:4b) | IA de linguagem local para a conversa. |
| **PyMuPDF** | Ler os desenhos antigos e gerar a folha A3 em vetor. |
| **RapidOCR** | Ler a lista de peças e a tabela de revisões, no próprio PC. |
| **ezdxf** | Ler o arquivo de CAD e gerar o desenho em DXF. |
| **SQLite** | Manual de regras, preparado para pasta de rede. |
| **PyInstaller** | Programa com lançador para a pasta da rede. |
| **pytest** + **ruff** | 120 testes automáticos e padrão de código. |
| **Claude Code** | Desenvolvimento assistido por IA. |

<img width="100%" src="docs/img/sec_dev.svg" alt=""/>

## 🛠️ Como foi desenvolvido

> [!WARNING]
> Desenhos e regras **reais nunca vão para o GitHub**: testes e imagens usam dados fictícios.

- Antes de criar uma IA nova, foi testado o que já existia pronto (bibliotecas e modelos abertos).
- Cada etapa numa branch com Pull Request e versão própria (versionamento semântico).
- Cada regra de negócio confirmada com quem desenha os paletes antes de virar código.
- Desenvolvido com **Claude Code** como par de programação, com testes a cada etapa.

### 🗺️ Roteiro

```mermaid
timeline
    title Evolução do projeto
    0.1 : Leitura dos desenhos e inventário
    0.2 : Manual vivo de regras
    0.3 : Base de exemplos por OCR e CAD
    0.4 : Rede neural e tela de proposta
    0.5 : Desenho A3 em PDF e DXF
    0.6 : Conversa com a IA, lições, palete embalado
    1.0.0 : Em uso na empresa (próximo)
```

- [x] **0.1** — Ler os desenhos existentes (carimbo, medidas, cotas) e montar o inventário
- [x] **0.2** — Manual vivo de regras (tela + SQLite, Lixeira, aviso de conflito)
- [x] **0.3** — Base de exemplos: lista de peças por OCR, desenhos do CAD pela geometria, gerador fictício
- [x] **0.4** — Rede neural que propõe madeiras e reforço; tela de proposta
- [x] **0.5** — Desenho gerado: DXF e folha A3 em PDF, revisão de palete existente
- [x] **0.6** — Ajustes, retreino, lições, conversa com a IA, palete embalado, prévia, pasta do cliente
- [x] Programa na pasta da rede para o teste com quem desenha os paletes
- [ ] **1.0.0** — Ajustes pedidos no teste; desenhos direto na pasta da marcenaria
- [ ] Paletes para trapézios
- [ ] Pedidos chegando por e-mail já viram proposta de palete

<details>
<summary>📁 Estrutura do repositório</summary>

```
src/desenho_paletes/
├── leitura/     leitores de PDF, OCR da lista de peças, DXF e paletes embalados
├── base/        base de exemplos e gerador pelas regras
├── rede/        rede neural (treino, validação, proposta)
├── servicos/    proposta, conversa com a IA, aprendizado, lição, embalagem, revisão
├── desenho/     folha A3 em PDF e desenho em DXF
├── dados/       repositório do manual de regras (SQLite)
├── interface/   telas PySide6, estilo "Prancheta azul", ícones
└── lancador.py  lançador do .exe na pasta da rede
tests/           testes automáticos (dados fictícios)
docs/telas/      imagens do README (dados fictícios)
```
</details>

<img width="100%" src="docs/img/sec_comp.svg" alt=""/>

## 🧠 Competências demonstradas

| Área | Competências |
|---|---|
| Inteligência artificial | Rede neural (MLP), validação cruzada por grupo, IA de linguagem local com saída estruturada, aprendizado contínuo com o uso |
| Dados | Extração de PDF e CAD, OCR, montagem de base de treino, limpeza e conferência |
| Engenharia | Regras de palete e embalagem, desenho técnico gerado por código (cotas, vistas, 3D) |
| Desenvolvimento | Python em camadas, PySide6, SQLite em rede, testes automáticos, empacotamento |

---

<div align="center">

**Cada palete que quebrava virava só um desenho novo. Agora vira conhecimento — e a próxima proposta já sai melhor.**

<img width="100%" src="docs/img/rodape.svg" alt=""/>

</div>
