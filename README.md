# FarmTech Solutions — Fase 5

Projeto acadêmico de Machine Learning e Computação em Nuvem da FIAP. Analisamos o rendimento de quatro culturas e comparamos uma infraestrutura Linux mínima na AWS para uma futura API de inferência.

Repositório público: [ryanestuort-byte/farmtech-fase5-machine-learning](https://github.com/ryanestuort-byte/farmtech-fase5-machine-learning).

| Integrante | RM |
|---|---|
| Ryan Pablo Correa de Paula | 570587 |
| Matheus Kauã da Silva | 569379 |

## Entrega 1 — Machine Learning

**[Abrir o notebook executado](RyanPabloCorreaDePaula_rm570587_pbl_fase4.ipynb)** — contém o relatório completo: auditoria, exploração, clusterização, outliers, cinco regressores, validação, inferência e conclusões. O nome mantém `pbl_fase4.ipynb` porque o enunciado da Fase 5 exige esse sufixo.

A análise usa somente [crop_yield.csv](data/crop_yield.csv). Os arquivos `mall.csv` e `moons.csv`, também fornecidos, são exercícios com dados de clientes e coordenadas, e não integram a solução agrícola. Não acrescentamos dados sintéticos.

O notebook separa os 39 cenários climáticos entre desenvolvimento e teste, evitando que a mesma combinação apareça nos dois conjuntos. Compara regressão linear, KNN, SVR, árvore de decisão e Random Forest, além de referências simples. Resultados, limitações e discussão por cultura estão no notebook, sem repetição aqui.

> **Atenção às unidades:** as escalas de `Yield` e precipitação no CSV não sustentam uma conversão automática para t/ha e mm/dia. As previsões permanecem nas unidades originais, com a divergência documentada. O sistema não está validado para orientar manejo agrícola ou receber diretamente medições instantâneas de sensores.

### Executar localmente

Recomendado: Python **3.12**, com ambiente virtual. Na pasta deste projeto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/execute_notebook.py
python -m pytest -q
```

No Windows, ative com `.venv\Scripts\activate`. Para explorar interativamente, execute `jupyter lab` e abra o notebook na raiz. Após instalar as dependências, a análise funciona sem internet ou conta AWS. Em Google Colab, envie a pasta do projeto inteira e mantenha a raiz como diretório de trabalho; não basta enviar somente o `.ipynb`.

A execução recria gráficos, métricas e o pipeline salvo. Há uma [versão HTML](reports/notebook.html) para leitura local no navegador; no GitHub, prefira o notebook. O modelo serializado deve ser carregado apenas de fonte confiável e com as dependências compatíveis.

### Vídeo 1 — demonstração de ML

**[Assistir ao vídeo demonstrativo de Machine Learning](https://www.youtube.com/watch?v=B-T5tUzXC94)** — duração de 4min48s, publicado no YouTube como **não listado**. O vídeo apresenta os dados, a clusterização, os outliers, os cinco modelos, os resultados e a inferência. [Roteiro de gravação](docs/roteiro_video_ml.md).

## Entrega 2 — Comparação AWS

**Resposta:** na cotação de **31/08/2026**, a opção mais barata entre as configurações comparadas foi **t4g.micro Linux em Norte da Virgínia (`us-east-1`)**. Com 50 GB de disco magnético, o subtotal de EC2 + capacidade EBS foi **US$ 8,63/mês**, contra **US$ 15,78/mês** em São Paulo (`sa-east-1`). São cenários alternativos de uma máquina, não duas máquinas a contratar simultaneamente. Fonte: [AWS Pricing Calculator](https://calculator.aws/), com capturas e transcrição abaixo.

### Premissas iguais nas duas regiões

| Item | Configuração |
|---|---|
| Instância | 1 × EC2 t4g.micro |
| Sistema / locação | Linux sem licença adicional / instâncias compartilhadas |
| CPU / memória | 2 vCPUs / 1 GiB |
| Rede | Até 5 Gigabit; capacidade de rajada, não garantia de 5 Gbps sustentados |
| Forma de compra | On-Demand / Sob demanda, **100% do mês** |
| Horas | 730 h/mês, conforme a calculadora |
| Armazenamento principal | 50 GB no campo da calculadora, EBS Magnético (`standard`, geração anterior) |
| Descontos | Sem Free Tier, créditos, Savings Plans, reservas ou Spot |
| Inicial / moeda | US$ 0,00 / USD, sem conversão cambial ou impostos |

“100%” significa a máquina ligada durante o mês inteiro; não supõe ocupação de CPU a 100%. Instâncias T têm créditos de CPU; excesso em modo Unlimited pode gerar cobrança. Para limitar esse risco, avaliar modo Standard e sua limitação de desempenho ou dimensionar outra instância após medição. T4g usa **ARM64/Graviton2**: exige Linux e dependências compatíveis; não validamos este projeto em EC2. Fontes: [T4g](https://aws.amazon.com/ec2/instance-types/t4/) e [instâncias de uso geral](https://docs.aws.amazon.com/ec2/latest/instancetypes/gp.html).

### Por que t4g.micro?

A calculadora mostrou estas alternativas Linux com 2 vCPUs, 1 GiB e rede de até 5 Gbps:

| Instância | Arquitetura | Virgínia — US$/h | São Paulo — US$/h |
|---|---|---:|---:|
| **t4g.micro** | ARM64 | **0,0084** | **0,0134** |
| t3a.micro | x86-64 (AMD) | 0,0094 | 0,0151 |
| t3.micro | x86-64 (Intel) | 0,0104 | 0,0168 |

Se houver dependência exclusiva de x86-64, a t3a.micro é a alternativa mais barata entre as duas x86 comparadas. A t2.micro foi descartada porque tem apenas uma vCPU; instâncias nano têm somente 0,5 GiB. Os números de vCPU não equivalem necessariamente a dois núcleos físicos dedicados. Fontes: capturas da calculadora ([Virgínia](docs/aws/01b_virginia_instancias.png), [São Paulo](docs/aws/02b_saopaulo_instancias.png)) e [AWS T3/T3a](https://aws.amazon.com/ec2/instance-types/t3/).

### Comparação principal — disco magnético, leitura literal de “HD”

O termo “HD” do enunciado foi tratado literalmente na cotação principal. O EBS magnético de geração anterior aceita 50 GB e pode ser volume de inicialização. **Não usamos st1 ou sc1 de 50 GB**: ambos exigem pelo menos 125 GiB e não são volumes de boot. SSD gp3 aparece separadamente, sem ser chamado de HDD. Fonte: [tipos de volume EBS](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html).

| Componente mensal | Norte da Virgínia | São Paulo |
|---|---:|---:|
| EC2: preço/h × 730 | 0,0084 × 730 = **US$ 6,132** | 0,0134 × 730 = **US$ 9,782** |
| EBS magnético: 50 × preço/GB-mês | 50 × 0,05 = **US$ 2,50** | 50 × 0,12 = **US$ 6,00** |
| **Subtotal exibido na calculadora** | **US$ 8,63** | **US$ 15,78** |

A diferença mensal antes do arredondamento é **US$ 7,15**. Virgínia é aproximadamente **45,30% mais barata** que São Paulo nesse subtotal. Fórmulas: `subtotal = 730 × preço_hora + 50 × preço_GB_mês`; `economia_relativa = (15,782 − 8,632) / 15,782`.

![Comparação de custos AWS](docs/aws/comparacao_custos.png)

**Limite da cotação magnética:** a interface consultada calculou somente a capacidade provisionada do disco, sem campo de I/O magnético. Não assumimos que operações de entrada/saída sejam gratuitas; eventuais cobranças legadas devem ser acrescentadas conforme o uso e a tabela vigente. Portanto, o resultado é um **subtotal comparável**, não uma fatura completa de API em produção. A AWS distingue [códigos de capacidade e I/O legado](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-billing-usage-reports.html).

### Evidências reais da calculadora

As capturas foram obtidas na calculadora pública, sem provisionar recursos. Os detalhes expandidos mostram os subtotais de EC2 e EBS. A [transcrição estruturada dos preços](docs/aws/precos_verificados.json) é um registro produzido para o projeto, **não um arquivo exportado nativamente pela AWS**.

![Cotação Norte da Virgínia — disco magnético](docs/aws/01_virginia_magnetico.png)

![Cotação São Paulo — disco magnético](docs/aws/02_saopaulo_magnetico.png)

Detalhes dos discos: [50 GB na Virgínia](docs/aws/01c_virginia_disco.png) e [50 GB em São Paulo](docs/aws/02c_saopaulo_disco.png). Veja o [passo a passo para reproduzir a cotação](docs/aws/como_reproduzir.md). Não foi gerado link público compartilhável de estimativa nem criada infraestrutura.

### Acesso rápido e restrição de armazenamento no exterior

**Escolha da região: São Paulo (`sa-east-1`).** A restrição ao armazenamento no exterior, imposta pelo cenário do exercício, elimina a Virgínia mesmo sendo mais barata. A maior proximidade geográfica da fazenda brasileira pode reduzir a latência, mas isso é uma expectativa a testar, não uma medição realizada. Deve-se medir ida e volta da rede da própria fazenda e considerar conectividade rural, interrupções e retransmissões.

Para a hipótese de restrição territorial, manteríamos dados, banco, volumes, backups e logs de aplicação na região brasileira, sem replicação internacional. Criptografia, controle de acesso, política regional e auditoria complementariam essa escolha. Escolher a região, por si só, não assegura conformidade: serviços globais e integrações externas também precisam ser revisados. Fonte: [recursos de privacidade da AWS](https://aws.amazon.com/compliance/privacy-features/).

Não afirmamos que a LGPD proíba todo armazenamento fora do Brasil: a ANPD prevê mecanismos para transferência internacional de dados pessoais. Aqui seguimos **a restrição específica do enunciado**, não uma proibição legal geral. Fonte: [ANPD — transferência internacional de dados](https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/transferencia-internacional-de-dados).

### Alternativa técnica para consultas rápidas — SSD gp3

Se “HD” for aceito como referência genérica ao armazenamento, proporíamos **50 GB SSD gp3** para a API, em São Paulo. Essa é uma alternativa explícita, não uma substituição silenciosa do requisito. Caso o professor exija disco magnético, manter o cenário principal e discutir sua limitação de desempenho.

| Item mensal | Norte da Virgínia | São Paulo |
|---|---:|---:|
| t4g.micro Linux, 730 h | US$ 6,132 | US$ 9,782 |
| gp3 50 GB, 3.000 IOPS e 125 MB/s | US$ 4,00 | US$ 7,60 |
| **Subtotal EC2 + SSD** | **US$ 10,13** | **US$ 17,38** |

Em São Paulo, o aumento de capacidade provisionada do disco é **US$ 1,60/mês** frente ao magnético. SSD é adequado a operações pequenas e aleatórias; gp3 inclui os níveis de IOPS/throughput acima, mas o desempenho fim a fim também é limitado pela instância. Fontes: [características de I/O EBS](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-io-characteristics.html), [preços EBS](https://aws.amazon.com/ebs/pricing/) e capturas ([São Paulo](docs/aws/03_saopaulo_gp3.png), [Virgínia](docs/aws/04_virginia_gp3.png), [configuração gp3](docs/aws/04b_virginia_gp3_detalhes.png)).

### Custos não incluídos e dimensionamento

Os subtotais não incluem impostos, câmbio, saída de dados, snapshots, CPU excedente, IPv4 público, NAT Gateway, balanceador, suporte pago ou monitoramento adicional. Não escolhemos valores de tráfego nem quantidade de sensores que o enunciado não fornece.

Para uma API diretamente acessível por **um IPv4 público**, acrescentar **US$ 0,005/h × 730 = US$ 3,65/mês**. Assim, a alternativa São Paulo + gp3 + um IPv4 seria **US$ 21,03/mês**, ainda antes dos demais adicionais. Não se trata de NAT Gateway ou Load Balancer, cujas cobranças seriam distintas. Fonte: [AWS VPC — preços de IPv4](https://aws.amazon.com/vpc/pricing/).

1 GiB é o requisito mínimo do exercício, não uma garantia de capacidade. O modelo salvo ocupa aproximadamente 2,3 MB em disco, mas RAM de Python, bibliotecas, processo web e dados pode ser muito maior. Treinaríamos fora dessa instância, carregaríamos o modelo uma vez e começaríamos com um único processo, com teste de carga, limites de payload e monitoramento. O requisito de disponibilidade também precisaria ser definido: uma única EC2 não é arquitetura de alta disponibilidade.

```mermaid
flowchart LR
    S["Sensores na fazenda"] --> G["Coleta, unidade e agregação validadas"]
    G --> H["HTTPS autenticado"]
    subgraph BR["AWS sa-east-1 · São Paulo"]
        H --> A["API Linux · EC2 t4g.micro"]
        A --> M["Pipeline de inferência"]
        A --> D["EBS 50 GB · dados e logs locais"]
        M --> A
    end
    A --> R["Previsão + aviso de extrapolação"]
```

Arquitetura conceitual: a API, os sensores e a infraestrutura **não foram implantados** nesta entrega; a execução real entregue é o notebook com inferência local.

### Vídeo 2 — demonstração da calculadora AWS

**[Assistir ao vídeo demonstrativo da comparação AWS](https://www.youtube.com/watch?v=Zg3QkgfDyfE)** — duração de 4min55s, publicado no YouTube como **não listado**. O vídeo mostra as configurações, os custos das duas regiões, a escolha de São Paulo e a alternativa SSD gp3. [Roteiro de gravação](docs/roteiro_video_aws.md).

## Estrutura e entrega

```text
farmtech-fase5/
├── README.md
├── RyanPabloCorreaDePaula_rm570587_pbl_fase4.ipynb
├── requirements.txt
├── data/crop_yield.csv
├── src/farmtech.py               # contrato, referência e inferência
├── models/                      # pipeline demonstrativo treinado
├── reports/                     # métricas, partições, previsões e figuras
├── docs/                        # roteiros, checklist e evidências AWS
├── scripts/                     # reprodução do notebook e gráfico AWS
└── tests/                       # testes automatizados
```

Os desafios opcionais “Ir Além” não foram implementados: exigem ESP32 físico, Wi-Fi e coleta real. Este é o novo repositório público da Fase 5, separado das entregas anteriores. Consulte o [checklist final](docs/checklist_entrega.md), insira os dois vídeos e envie o link à FIAP. Não fazer commits após o prazo de entrega; o prazo exato não foi informado nesta conversa.
