<p align="center">
  <a href="#sobre">Sobre</a> •
  <a href="#tecnologias">Tecnologias</a> •
  <a href="#como-usar">Como usar</a> •
  <a href="#ideias-futuras">Ideias futuras</a>
</p>

---

#### ***Archive_Organizer***
**Feito para organizar pastas automaticamente, configurável e feito para os diretórios caóticos!**

<a id="sobre">#__Sobre__</a>
<p>Com base em bibliotecas nativas do python, pensadas para automação, esse projeto é uma breve apresentação 
  do poder de algo tão simples quanto uma organização bem feita. A ideia é simples: </p> 
1. Analisa os documentos da pasta solicitada para organizar  <br>
2. Compara com as extensões previamente configuradas (na versão padrão, pelo arquivo "config.json"  
3. Envia cada arquivo a sua respectiva pasta (conforme também a configuração) 
4. Registra tudo num arquivo .csv ("register.csv")


<br><a id="tecnologias">#__Tecnologias__</a>

##__Principal: Python__
  - **argparse**: Analisa os parâmetros mandado junto com a execução (melhor explicado depois)
  * **shutil**: responsável por mover os arquivos diretamente
  * **csv**: Arquivo automaticamente escrito quando se faz alguma mudança no diretório dos arquivos. Diz qual arquivo foi movido, para onde e quando.
  * **collections**: Ajuda a construir uma espécie de relatório após a execução, te dizendo quantos arquivos existem em cada nova pasta

  <a id="como-usar">#__Como usar__</a>

  No geral, existem as seguintes "funções" (___flags___)
  | Nome | Função | Observação | Exemplo |
  | --- | --- | --- | --- |
  |--input | Denomina a pasta/diretório alvo da organização | Deve-se colocar o caminho absoluto da pasta | ```python organizador.py --input C:\Users\-\Pasta_X  ``` |
  |--config | Denomina a formatação que deve ser seguida | Deve-se usar um arquivo .json para realmente funcionar | ```python organizador.py --input C:\Users\-\Pasta_X  --config C:\Users\-\Arquivo.json```|
  |--dry-run | Simula a organização, mas não tira nada do lugar | Mesmo assim, ele cria as pastas por padrão, mesmo que não coloque nada dentro | ```python organizador.py --input C:\Users\-\Pasta_X  --dry-run ``` |
  |--undo | Refaz a última ação, voltando tudo para o lugar | Apenas a __última__ ação |  ```python organizador.py --input C:\Users\-\Pasta_X  --undo ``` |

  > A função undo, por enquanto, não faz com que, uma vez rodado o programa, os arquivos voltem exatamente onde ele estava! Ele apenas reproduz o que estava definido pelo register.csv em sua última modificação.

<a id="ideias-futuras">#__Ideias futuras__</a>
<p>Este é o primeiro de vários projetos envolvendo automação e usos práticos de Python para estudo de devs! Além disso, esse organizador em si promete ter outras features como:</p> 

1. Resolver bugs que venham a acontecer
2. Tratar erros das funções, deixando instruções claras para quem estiver usando puder resolver ele mesmo
3. Automatizar ainda mais, como uma espécie de assistente que te ajuda a organizar apenas ao colocar um arquivo dentro do diretório assistido (biblioteca: watchdogs)
