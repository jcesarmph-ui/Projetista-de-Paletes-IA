<p align="center">
  <b>🌐 Choose your language · Escolha o idioma</b><br/><br/>
  <img src="https://img.shields.io/badge/✓_English-current-1F6FEB?style=for-the-badge" alt="English (current)"/>
  <a href="README.md"><img src="https://img.shields.io/badge/Português-clique_para_ler_→-2EA043?style=for-the-badge" alt="Ler em português"/></a>
</p>

<p align="center">
  <img width="100%" src="docs/img/hero_en.svg" alt="Pallet Design with AI"/>
</p>

<p align="center">
  <a href="#-overview"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1200&color=58A6FF&center=true&vCenter=true&width=760&lines=Neural+network+trained+on+684+real+drawings;Chat+in+plain+English+with+a+100%25+local+AI;Every+correction+becomes+a+written+rule+and+a+new+example;From+12+minutes+to+1.5+minutes+per+pallet" alt="Animated phrases"/></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt="PySide6"/>
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/Ollama-local_AI-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"/>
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
  <img src="https://img.shields.io/badge/area-engineering_and_packaging-blue?style=flat-square" alt="Area"/>
  <img src="https://img.shields.io/badge/type-applied_AI_(neural_network_+_LLM)-purple?style=flat-square" alt="Type"/>
  <img src="https://img.shields.io/badge/cost-free_and_100%25_local-success?style=flat-square" alt="Cost"/>
  <img src="https://img.shields.io/badge/tests-pytest_(120)-brightgreen?style=flat-square" alt="Tests"/>
  <img src="https://img.shields.io/badge/language-English-green?style=flat-square" alt="Language"/>
  <img src="https://img.shields.io/badge/version-0.6.19_in_testing-orange?style=flat-square" alt="Version"/>
</p>

> [!IMPORTANT]
> Proposes the wooden pallet for a load of steel plates, chats with the designer and delivers the A3 sheet ready, **learning from every correction**.

<p align="center">
  <b>A program that proposes the wooden pallet for a load of steel plates, chats with the
  designer and delivers the A3 sheet ready for the carpentry shop — learning from every correction.</b><br/>
  Neural network trained on hundreds of real drawings, one-click adjustments, conversation with a
  language AI that runs on the computer itself, living rulebook, lessons log,
  PDF drawing with 3D view and packed pallet, revisions and a folder for each customer.
</p>

<p align="center">
  <a href="#-overview">Overview</a> •
  <a href="#-in-numbers">In numbers</a> •
  <a href="#-screens">Screens</a> •
  <a href="#-features">Features</a> •
  <a href="#-the-ai-inside">The AI inside</a> •
  <a href="#-how-the-process-works">How it works</a> •
  <a href="#️-architecture">Architecture</a> •
  <a href="#️-how-it-was-built">Development</a>
</p>

---

<img width="100%" src="docs/img/sec_visao_en.svg" alt=""/>

## 🎯 Overview

Every order of plates needs its own pallet: size, how many timber pieces, where the
reinforcements go, how much it weighs, how it is packed. That knowledge lived only in old drawings and
in the heads of the people who draw. The program turns those drawings into an **AI that proposes the
pallet**, and every correction made day to day becomes a written rule and a new example for the AI.

| ❌ Problem | 💡 Solution | ✅ Result |
|---|---|---|
| Every pallet is drawn from scratch in CAD. | The program **proposes the pallet** from the plate dimensions and the order weight. | Proposal in seconds, already with cutting list and weight. |
| Reinforcement is added without criteria: the pallet breaks and only then is redone. | A **neural network** learned from hundreds of drawings when reinforcement is needed and which pattern to use. | Reinforcement suggested before the pallet breaks (**54% → 84%** accuracy). |
| What is learned from a problem is not kept. | **Living rulebook** and **Log lesson** button. | Knowledge no longer depends on one person's memory. |
| Correcting the proposal would require knowing how to program. | **Conversation with the AI** in everyday language ("it is over-reinforced"). | Anyone can correct; the pallet is redone on the spot. |
| Drawing, parts list and packing done by hand. | **GENERATE DRAWING** button: A3 sheet in the company format, with preview. | PDF ready for the carpentry shop, without opening CAD. |
| Revised drawings get lost between versions. | **Automatic revision**: next letter, revision table kept up to date, previous one moved to obsolete. | History of each pallet organized in the customer folder. |

```mermaid
mindmap
  root((Pallet Design AI))
    Proposal
      Size and stacks
      Timber and reinforcements
      Weight and cutting list
    Neural network
      Hundreds of real drawings
      Number of timber pieces
      Reinforcement pattern
    Conversation with the AI
      Adjustments by sentence
      Dimension changes
      Suggested rule
    Learning
      Rulebook
      Log lesson
      Retraining in seconds
    A3 drawing
      Dimensioned and 3D views
      Packed pallet
      Revisions and obsolete
```

### 🎯 Goals

| | Goal |
|---|---|
| 📐 | Propose the right pallet for each load, without starting from scratch. |
| 🪵 | **Not use more timber than needed** — and not fall short where the pallet breaks. |
| 🧠 | Find the **reinforcement criterion** that nobody had written down. |
| 📖 | Keep every lesson as a rule, with the reason and the date. |
| 🖨️ | Deliver the drawing ready for the carpentry shop and packing, without CAD. |
| 🔒 | Everything **free and local**: no data leaves the computer. |

---

<img width="100%" src="docs/img/sec_impacto_en.svg" alt=""/>

## ⏱️ Impact: Before × After

| Task | ⏳ Before | ⚡ After | 📉 Gain |
|---|---|---|---|
| Analysing and drawing one pallet | 10 to 15 min | 1 to 2 min | ≈ **88%** less time (average ~12.5 min down to ~1.5 min) |

> [!TIP]
> From ~12.5 min to ~1.5 min per pallet: **≈ 88% less time**. Times are estimated averages per task.

---

<img width="100%" src="docs/img/sec_numeros_en.svg" alt=""/>

## 📊 In numbers

```mermaid
xychart-beta
    title "Reinforcement decision accuracy (unseen drawings)"
    x-axis ["Written rules", "Neural network"]
    y-axis "Accuracy (%)" 0 --> 100
    bar [54, 84]
```

<table>
<tr><td width="25%"><img src="docs/img/c_desenhos_en.svg" alt="desenhos"/></td><td width="25%"><img src="docs/img/c_exemplos_en.svg" alt="exemplos"/></td><td width="25%"><img src="docs/img/c_acerto_en.svg" alt="acerto"/></td><td width="25%"><img src="docs/img/c_tempo_en.svg" alt="tempo"/></td></tr>
<tr><td width="25%"><img src="docs/img/c_frases_en.svg" alt="frases"/></td><td width="25%"><img src="docs/img/c_embalados_en.svg" alt="embalados"/></td><td width="25%"><img src="docs/img/c_testes_en.svg" alt="testes"/></td><td width="25%"><img src="docs/img/c_versao_en.svg" alt="versao"/></td></tr>
</table>

<details>
<summary><b>📋 See all numbers with explanations</b></summary>

| | Number | What it means |
|---|---|---|
| 📄 | **684 drawings read** | Pallet PDFs read by the program (title block, dimensions, parts list via OCR). |
| 🧪 | **403 examples** of material → pallet | Training base of the neural network, plus the pallets approved in use. |
| 🎯 | **Reinforcement: 54% → 84%** | Accuracy of the written rules × neural network, on drawings it has never seen. |
| 💬 | **8 of 8 sentences** in ~20 s | Language AI chosen by testing, on a laptop without a graphics card. |
| 📦 | **79 examples** of packed pallet | Separated line by line from the engineering CAD file. |
| ✅ | **120 automated tests** | Reading, rules, network, drawing and screens tested with fictitious data. |
| 🐍 | **~6,200 lines** of code + **~1,800** of tests | Python in independent layers. |
| 🏷️ | **Version `v0.6.19`** | In testing with the people who draw the pallets. |

</details>

<img width="100%" src="docs/img/sec_telas_en.svg" alt=""/>

## 📸 Screens

> [!NOTE]
> All images use **100% fictitious** data (invented orders, rules and drawing numbers).

<p align="center">
  <img width="100%" src="docs/img/tela_1_en.svg" alt="Proposal"/><br/>
  <img width="100%" src="docs/telas/01_proposta_escuro.png" alt="Proposal"/><br/>
  <sub><i>The order on the left, the pallet to scale in the middle (hatched reinforcement) and, on the right, size, stacks, weight, reinforcement chance, cutting list and the adjustments.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_2_en.svg" alt="Conversation with the AI"/><br/>
  <img width="100%" src="docs/telas/04_conversa_ia.png" alt="Conversation with the AI"/><br/>
  <sub><i>Real answer from the local model: "change the length from 1300 to 1200" redoes the pallet; "too reinforced" removes reinforcement; a rule-like sentence becomes a suggested rule that only enters the rulebook if the person approves.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_3_en.svg" alt="A3 sheet"/><br/>
  <img width="100%" src="docs/telas/06_desenho_a3.png" alt="A3 sheet"/><br/>
  <sub><i>Dimensioned top view, side view with notch, 3D with the parts, packed pallet, packaging, revisions and title block.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_4_en.svg" alt="Preview before saving"/><br/>
  <img width="100%" src="docs/telas/05_previa.png" alt="Preview before saving"/><br/>
  <sub><i>"SAVE TO FOLDER" writes to the customer folder and teaches the network; "Go back and fix" saves nothing.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_5_en.svg" alt="Rulebook"/><br/>
  <img width="100%" src="docs/telas/07_manual_de_regras.png" alt="Rulebook"/><br/>
  <sub><i>List with search and the rule sheet: what, why, example, origin, version and who saved it.</i></sub>
</p>

<details>
<summary><b>🖼️ 4 more screens in large size</b></summary>

<p align="center">
  <img width="100%" src="docs/img/tela_6_en.svg" alt="Adjustments at the limit"/><br/>
  <img width="100%" src="docs/telas/03_ajustes_no_limite.png" alt="Adjustments at the limit"/><br/>
  <sub><i>"+ reinforcement" is switched off when every span already has reinforcement.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_7_en.svg" alt="Packed pallet"/><br/>
  <img width="100%" src="docs/telas/09_palete_fechado.png" alt="Packed pallet"/><br/>
  <sub><i>Same timbers as the proposed one: strapping bands (length from the calculation), corner angles and protectors.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_8_en.svg" alt="Register a lesson"/><br/>
  <img width="100%" src="docs/telas/08_registrar_licao.png" alt="Register a lesson"/><br/>
  <sub><i>A pallet that broke, sagged or came out over-reinforced becomes a rule and a correction example.</i></sub>
</p>


<p align="center">
  <img width="100%" src="docs/img/tela_9_en.svg" alt="Four stacks, light mode"/><br/>
  <img width="100%" src="docs/telas/02_quatro_pilhas_claro.png" alt="Four stacks, light mode"/><br/>
  <sub><i>2 × 2 grid, with the middle timber centred on the boundary.</i></sub>
</p>

</details>

<img width="100%" src="docs/img/sec_func_en.svg" alt=""/>

## ✨ Features

> [!TIP]
> Click each title to open the details.

<details open>
<summary><b>📐 Pallet proposal</b></summary>

| Function | What it does |
|---|---|
| Order | Thickness, width and length of the plate, total order weight, number of pallets and of stacks. |
| Stack grid | Stacks side by side in a grid (2 → doubles the width; 4 → 2 × 2), the closest to square. |
| Calculations | Weight of each plate (steel 7.85 g/cm³), plates per stack, load height, pallet weight from the timber and weight per pallet. |
| Timber | Number of top and bottom timber pieces chosen by the neural network; with several stacks, **one timber in the middle, centered on the boundary**. |
| Reinforcement | Reinforcement pattern chosen by the network (full span in the middle, blocks at the ends), with the **chance of needing it** shown. |
| Limits | Pallet up to 3000 mm (a larger plate is centered, with the overhang on each side flagged); warning above 4 t. |
| Cutting list | "N × length — top / bottom / reinforcement timber", ready for the carpentry shop. |

</details>

<details>
<summary><b>🎛️ Adjustments and learning</b></summary>

| Function | What it does |
|---|---|
| + / − timber | More or fewer timber pieces; the pallet is redrawn on the spot. |
| + / − reinforcement | Next pattern that uses more (or less) timber on that pallet — never more than needed. |
| Two timbers together | Between stacks, when a single timber in the middle cannot hold. |
| Buttons at the limit | Switch off by themselves when there is nothing left to change, with a tip explaining why. |
| Retraining | When the drawing is saved, the approved pallet becomes an example (worth more than an old drawing) and the network is retrained in seconds. |
| Log lesson | Broke / Sagged / Over-reinforced / Other problem → rule in the rulebook + correction as an example + retraining. |

</details>

<details>
<summary><b>💬 Conversation with the AI</b></summary>

| Function | What it does |
|---|---|
| Everyday sentence | "put another one alongside", "wasted timber for nothing", "use two together in the middle" become the same adjustments as the buttons. |
| Dimension changes | "the length is 1200" changes the order and the pallet is redone, keeping the adjustments already made. |
| Verification | A line from the program shows what really changed ("nothing changed in the pallet" when the AI says it did and did not). |
| Suggested rule | A sentence that looks like a rule ("always", "every", "above") becomes a written rule, which the person **approves or discards**. |
| Spinner | Shows that the AI is thinking; the screen does not freeze. |
| Local and free | Open model running on the computer itself: nothing leaves the company. |

</details>

<details>
<summary><b>📖 Living rulebook</b></summary>

| Function | What it does |
|---|---|
| Rule card | Title, rule (what), why, example, origin, active or not. |
| History | Version, who saved and when; warning if someone else saved the same rule before. |
| Recycle bin | Deleting sends to the Recycle bin, from where it is restored or deleted for good. |
| Search | Searches the title, the text and the reason. |

</details>

<details>
<summary><b>🖨️ A3 drawing in PDF</b></summary>

| Part of the sheet | What it shows |
|---|---|
| Top view | Timber and reinforcements to scale, **hatched reinforcement**, chained dimensions horizontally and vertically. |
| Side view | Top timber seen from the side and the end of the bottom timber with the **notch**. |
| 3D view | Assembled pallet, notch at the end, hatched reinforcement and arrows "N PIECES WITH X mm". |
| Packed pallet | Real example of a closed load **with the same timber** as the proposed one (counted from the notches in the drawing), or drawn from the proposal. |
| Packaging | Stacks, plates, height, plastic film and maximum weight of the complete package. |
| Revisions and title block | Revision table, material, tolerance, drawing and product number, calculated weight; **Drawn by: AI** and who approved. |
| Preview | The whole sheet on screen before saving. |

</details>

<details>
<summary><b>🔁 Revisions and folders</b></summary>

| Function | What it does |
|---|---|
| Drawing number | Comes out by itself from the product code. |
| Customer folder | The PDF goes to the customer folder by code (smaller customers in a folder of miscellaneous). |
| Correct existing pallet | Opens the old drawing, reads dimensions and revision table by **OCR**, the person checks, and the next revision comes out. |
| Obsolete | The previous revision goes to the obsolete folder, nothing is deleted. |
| DXF | The drawing also comes out as DXF for CAD, as an extra. |

</details>

<details>
<summary><b>🌗 Look and network use</b></summary>

| Function | What it does |
|---|---|
| "Blue drafting board" | Consolas font, technical-drawing grid, dark and light mode (sun/moon button). |
| Full screen | Always opens occupying the whole screen. |
| Network folder | Launcher copies the program to the PC once per version; rules, trained network and drawings stay on the network, the same for everyone. |
| Safe network database | SQLite in traditional journal mode, short transactions and daily backup. |

</details>

<img width="100%" src="docs/img/sec_ia_en.svg" alt=""/>

## 🧠 The AI inside

The program uses **two different AIs**, each doing what it does best:

| | Neural network (scikit-learn) | Language AI (Ollama) |
|---|---|---|
| What for | Deciding **the pallet**: number of timber pieces and reinforcement pattern. | Understanding **what the person wrote**. |
| Learns from | The real drawings and every approved pallet. | Comes already trained; receives the rules from the rulebook. |
| Output | Numbers that the program turns into a pallet. | Adjustments, dimensions and suggested rule, in a fixed form checked by the program. |
| Time | Instant; retraining in seconds. | ~20 s per answer on a laptop without a graphics card. |

### Neural network: correcting the rules, not replacing them

```mermaid
flowchart LR
    subgraph E["Input"]
        E1[Plate dimensions]
        E2[Thickness and weight]
        E3[Answer from the rules]
    end
    subgraph O["Hidden layer (16 neurons)"]
        O1((n))
        O2((n))
        O3((n))
    end
    subgraph S["Output"]
        S1[Top timber]
        S2[Bottom timber]
        S3[Has reinforcement?]
        S4[Reinforcement pattern]
    end
    E1 & E2 & E3 --> O1 & O2 & O3
    O1 & O2 & O3 --> S1 & S2 & S3 & S4
```

The network receives the dimensions **and the answer from the written rules**, and learns where the rules are wrong.
It was measured with **cross-validation separated by item** (revisions of the same item never end up
one in training and another in the test), on drawings it has never seen:

| What it decides | Rules only | Neural network |
|---|---|---|
| Top timber | 68% | **72%** |
| Bottom timber | 79% | **82%** |
| Has reinforcement | 54% | **84%** |
| Reinforcement pattern (13 patterns) | 28% (the most common) | **58%** |

<details>
<summary><b>Where the examples came from</b></summary>

| Source | What it provided |
|---|---|
| PDF drawings | Title block, item dimensions, dimension lines and pallet weight. |
| Parts list (local OCR) | "N PIECES WITH X mm": timber and reinforcements. |
| CAD file (DXF) | Exact dimensions from the geometry; hatching = reinforcement; packed pallet examples. |
| Use of the program | Every approved pallet and every lesson logged. |
| Generator from the rules | Fictitious examples for the tests. |

</details>

<details>
<summary><b>How the language AI was chosen</b></summary>

Two small open models were tested with 8 everyday sentences, written differently
from the examples given to the AI:

| Model | Correct | Time per answer |
|---|---|---|
| gemma3:4b | 6 of 8 | ~34 s |
| **qwen3:4b** | **8 of 8** | **~18 s** |

The answer comes in a fixed form (JSON Schema) and is checked before touching the proposal. Each
dimension goes with its name ("plate WIDTH", "plate LENGTH") to avoid confusion; the
fixed part of the instructions is kept between questions and the model is loaded when the
program opens, which brought the answer down from 1–1.5 min to ~20 s.

</details>

<img width="100%" src="docs/img/sec_fluxo_en.svg" alt=""/>

## 🔁 How the process works

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#1f6feb','primaryTextColor':'#ffffff','primaryBorderColor':'#0b1d3a','lineColor':'#d4a373','secondaryColor':'#8957e5','tertiaryColor':'#2ea043','fontSize':'15px'}}}%%
flowchart LR
    A[Order: plate + weight] --> B[Rules + neural network]
    B --> C[Pallet proposal]
    C --> D{Person reviews}
    D -- "buttons or conversation" --> E[Adjustment: + timber, − reinforcement,<br/>new dimension...]
    E --> C
    D -- "problem occurred" --> L[Log lesson]
    L --> R[(Rulebook)]
    R --> B
    D -- "GENERATE DRAWING" --> P[A3 preview]
    P -- "Go back and correct" --> C
    P -- "SAVE TO FOLDER" --> F[PDF in the customer folder]
    F --> X[(Approved pallet becomes an example)]
    X -- "retraining in seconds" --> B
```

```mermaid
flowchart LR
    A["Product no."] --> B["Drawing no.<br/>comes out by itself"]
    B --> C[Customer folder]
    C --> D{Already exists?}
    D -- "no" --> E[Initial issue: rev A]
    D -- "yes" --> F[Next revision]
    F --> G[Previous goes to OBSOLETE]
```

| Color | Meaning |
|---|---|
| 🔴 Red | Only the main button (PROPOSE PALLET, SAVE) and errors. |
| 🟡 Yellow | Warnings and the rule suggested by the AI, awaiting approval. |
| 🟢 Green | It worked (✔ saved) and the AI's answers in the conversation. |
| 🔵 Blue | What the person wrote and the highlight of the "Blue drafting board". |

<img width="100%" src="docs/img/sec_arq_en.svg" alt=""/>

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph I["interface (PySide6)"]
        I1[Proposal and conversation]
        I2[Rulebook]
        I3[Lesson, preview, revisions]
    end
    subgraph S["servicos"]
        S1[proposal]
        S2[conversation with the AI]
        S3[learning and lesson]
        S4[packaging, revision, folder]
    end
    subgraph N["network + base"]
        N1[MLP neural network]
        N2[example base and generator]
    end
    subgraph D["drawing + reading"]
        D1[generate PDF and DXF]
        D2[PDF, OCR and DXF readers]
    end
    subgraph G["data"]
        G1[(SQLite: rules)]
        G2[(examples and approved)]
    end
    I --> S
    S --> N
    S --> D
    S --> G
    S2 -. "localhost" .-> O[Ollama on the PC itself]
```

The layers do not know about each other upwards: the rules and the network know nothing about the screen, and the screen does not
talk to the database directly. This allows testing everything with fictitious data and swapping the interface or the
AI model without touching the rest.

<img width="100%" src="docs/img/sec_tec_en.svg" alt=""/>

## 🛠️ Technologies

| Technology | Application in the project |
|---|---|
| **Python 3.12** | Language of the whole project. |
| **PySide6** | Interface: proposal, conversation, rulebook, lesson and preview. |
| **scikit-learn** (MLP) | Neural network that chooses timber and reinforcement. |
| **Ollama** (qwen3:4b) | Local language AI for the conversation. |
| **PyMuPDF** | Reading the old drawings and generating the A3 sheet as vectors. |
| **RapidOCR** | Reading the parts list and the revision table, on the PC itself. |
| **ezdxf** | Reading the CAD file and generating the DXF drawing. |
| **SQLite** | Rulebook, prepared for a network folder. |
| **PyInstaller** | Program with launcher for the network folder. |
| **pytest** + **ruff** | 120 automated tests and code standard. |
| **Claude Code** | AI-assisted development. |

<img width="100%" src="docs/img/sec_dev_en.svg" alt=""/>

## 🛠️ How it was built

> [!WARNING]
> Real drawings and rules **never go to GitHub**: tests and images use fictitious data.

- Before creating a new AI, what already existed ready-made (libraries and open models) was tested.
- Each step in a branch with a Pull Request and its own version (semantic versioning).
- Each business rule confirmed with the people who draw the pallets before becoming code.
- Developed with **Claude Code** as a pair-programming partner, with tests at every step.

### 🗺️ Roadmap

```mermaid
timeline
    title Project evolution
    0.1 : Reading the drawings and inventory
    0.2 : Living rulebook
    0.3 : Example base by OCR and CAD
    0.4 : Neural network and proposal screen
    0.5 : A3 drawing in PDF and DXF
    0.6 : AI conversation, lessons, packed pallet
    1.0.0 : In use at the company (next)
```

- [x] **0.1** — Read the existing drawings (title block, dimensions, dimension lines) and build the inventory
- [x] **0.2** — Living rulebook (screen + SQLite, Recycle bin, conflict warning)
- [x] **0.3** — Example base: parts list by OCR, CAD drawings by geometry, fictitious generator
- [x] **0.4** — Neural network that proposes timber and reinforcement; proposal screen
- [x] **0.5** — Generated drawing: DXF and A3 sheet in PDF, revision of an existing pallet
- [x] **0.6** — Adjustments, retraining, lessons, conversation with the AI, packed pallet, preview, customer folder
- [x] Program in the network folder for testing with the people who draw the pallets
- [ ] **1.0.0** — Adjustments requested in testing; drawings straight to the carpentry shop folder
- [ ] Pallets for trapezoids
- [ ] Orders arriving by e-mail already turn into a pallet proposal

<details>
<summary>📁 Repository structure</summary>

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

<img width="100%" src="docs/img/sec_comp_en.svg" alt=""/>

## 🧠 Demonstrated skills

| Area | Skills |
|---|---|
| Artificial intelligence | Neural network (MLP), group cross-validation, local language AI with structured output, continuous learning from use |
| Data | PDF and CAD extraction, OCR, building a training base, cleaning and checking |
| Engineering | Pallet and packaging rules, technical drawing generated by code (dimensions, views, 3D) |
| Development | Layered Python, PySide6, SQLite on a network, automated tests, packaging |

---

<div align="center">

**Every pallet that broke used to become just a new drawing. Now it becomes knowledge — and the next proposal already comes out better.**


<img width="100%" src="docs/img/rodape_en.svg" alt=""/>

</div>
