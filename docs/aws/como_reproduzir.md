# Reproduzir a cotação AWS

Cotação observada em **31/08/2026**. Interface em português. Não exige criar recursos nem informar cartão.

1. Abra [AWS Pricing Calculator](https://calculator.aws/) e escolha **Criar estimativa**.
2. Pesquise **Amazon EC2** e clique em **Configurar**.
3. Em região, selecione **Leste dos EUA (N. da Virgínia)** (`us-east-1`).
4. Use **Instâncias compartilhadas**, sistema **Linux**, **Uso constante**, quantidade **1**.
5. Pesquise `t4g.micro`. Confirme **2 vCPUs**, **1 GiB**, **Up to 5 Gigabit** e armazenamento **EBS only**. Se a tradução chamar a coluna de vCPUs de “Preço do armazenamento de backup”, confira a especificação também no cabeçalho da instância; é uma inconsistência da tradução observada.
6. Selecione **Sob demanda**. A opção inicial da tela pode ser Savings Plans: não a deixe marcada. Configure **Uso = 100**, tipo **Utilization percent per month**.
7. Expanda **Mostrar cálculos**: `1 × 0.0084 × 730 = 6.132 USD`.
8. Expanda **Amazon Elastic Block Store (EBS)**, escolha **Magnético (geração anterior)** e informe **50 GB**, sem snapshots.
9. Expanda os cálculos do EBS: `50 × 0.05 = 2.50 USD`; subtotal exibido **8.63 USD**. O cálculo não inclui I/O legado ou rede.
10. Mude somente a região para **América do Sul (São Paulo)** (`sa-east-1`) e confira que Linux, instância, On-Demand 100% e 50 GB foram preservados.
11. Confirme `0.0134 × 730 = 9.782 USD`, disco `50 × 0.12 = 6.00 USD`, subtotal **15.78 USD**.
12. Para a alternativa de SSD, troque o disco para **gp3**, mantendo **50 GB**, **3.000 IOPS**, **125 MBps** e sem snapshots. Total São Paulo **17.38 USD**; Virgínia **10.13 USD**.

Para comparar processadores, pesquise `.micro` na tabela e confira os preços de t4g.micro, t3a.micro e t3.micro. Ignore o custo potencial com Savings Plans: a coluna relevante é **Custo por hora sob demanda**. A t2.micro não atende às duas vCPUs.

## Capturas disponíveis

| Região / cenário | Resumo e região | Tabela de instâncias | Disco |
|---|---|---|---|
| Virgínia magnético | [Resumo](01_virginia_magnetico.png) | [Instâncias](01b_virginia_instancias.png) | [Disco](01c_virginia_disco.png) |
| São Paulo magnético | [Resumo](02_saopaulo_magnetico.png) | [Instâncias](02b_saopaulo_instancias.png) | [Disco](02c_saopaulo_disco.png) |
| Virgínia gp3 | [Resumo](04_virginia_gp3.png) | Mesma t4g.micro | [Configuração](04b_virginia_gp3_detalhes.png) |
| São Paulo gp3 | [Resumo](03_saopaulo_gp3.png) | Mesma t4g.micro | 50 GB, 3.000 IOPS, 125 MBps |

São capturas de telas reais e não montagens. Os dados em `precos_verificados.json` foram transcritos da interface. Os valores sem arredondamento estão preservados para auditar os cálculos; os totais em tela usam duas casas decimais. O gráfico pode ser recriado com `python scripts/cloud_chart.py` na raiz.

Não criamos conta, infraestrutura, assinatura nem link público de compartilhamento. Se quiser salvar um link de estimativa antes da entrega, use a opção de compartilhamento da calculadora após revisar que não há informações privadas. Os cenários são **alternativas**, portanto não interpretar a soma dos dois como custo de uma única máquina.
