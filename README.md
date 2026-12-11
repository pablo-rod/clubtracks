🎚️ Club Tracks
Aplicação em desenvolvimento voltada para reprodução, mixagem e controle de faixas multitrack em tempo real.

📌 Sobre o Projeto
O Club Tracks tem como objetivo oferecer uma solução leve e responsiva para gerenciamento e reprodução de múltiplas faixas de áudio (multitracks), ideal para ensaios, apresentações ao vivo e estudos musicais.
Atualmente, o projeto encontra-se em fase experimental (Proof of Concept), com foco na validação dos mecanismos centrais de processamento e reprodução de áudio.

🧪 Funcionalidades Testadas (PoC em Python)
Os testes iniciais foram desenvolvidos em Python, explorando manipulação numérica de sinais e saída de áudio de baixa latência:
 - Importação de áudio: Carregamento e leitura de arquivos de áudio em memória para manipulação.
 - Mixagem multifaixa: Soma de sinais e reprodução simultânea de diversas faixas sincronizadas.
 - Controles multitrack: Prototipagem das funções essenciais de transporte e roteamento por canal:

  ▶️ Reproduzir (Play): Execução sincronizada das faixas carregadas.

  🔇 Mutar (Mute): Silenciamento individual de faixas em tempo real.

  🎧 Solar (Solo): Isolamento de uma ou mais faixas específicas durante a reprodução.


🛠️ Stack Experimental
 - Python: Linguagem base utilizada na prototipagem rápida.
 - NumPy: Manipulação eficiente de arrays de áudio, ganho e mixagem de canais.
 - sounddevice: Interface de entrada/saída de áudio para reprodução em tempo real.


🗺️ Roadmap
[x] Validação de leitura e reprodução de áudio com sounddevice
[x] Mixagem básica de múltiplas faixas via numpy
[x] Implementação experimental de Play, Mute e Solo
[ ] Controle individual de volume (faders) e pan por faixa
[ ] Suporte a múltiplos formatos de áudio (WAV, MP3, FLAC)
[ ] Definição da arquitetura definitiva e interface gráfica (UI)

📝 Nota
Este repositório reflete um estágio inicial de experimentação. A estrutura de pastas, bibliotecas e arquitetura podem passar por refatorações significativas à medida que o projeto evolui.
