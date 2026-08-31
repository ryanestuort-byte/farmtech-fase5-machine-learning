# Vídeo 2 — Comparação AWS

**Duração alvo: 4min30s; limite: 5 minutos.** Deixe a calculadora aberta no formulário de EC2. Faça a demonstração real das opções; as capturas salvas são apoio. Não clique em criar recursos na conta AWS. Valores abaixo correspondem à consulta de 31/08/2026; se os preços mudarem, confira e atualize a entrega antes do prazo.

## 0:00–0:25 — Objetivo

“Somos Ryan Pablo Correa de Paula e Matheus Kauã da Silva. Nesta entrega comparamos uma máquina Linux na Virgínia e em São Paulo, com duas vCPUs, um GiB de RAM, rede de até cinco Gbps e cinquenta GB de armazenamento, usando On-Demand durante cem por cento do mês.”

## 0:25–1:10 — Máquina e pagamento

Mostrar região Virgínia, Linux, instâncias compartilhadas, quantidade 1 e t4g.micro.

“Selecionamos t4g.micro, que atende à configuração. Ela usa ARM64 e exige dependências compatíveis. A t3a.micro é uma alternativa x86 mais cara. Marcamos Sob demanda, não Savings Plans, com cem por cento de uso mensal. A calculadora considera setecentas e trinta horas. Isso não significa CPU em cem por cento: essa família usa créditos.”

## 1:10–1:55 — Virgínia com HD

Mostrar On-Demand, uso 100, cálculos e EBS Magnético 50 GB.

“Para atender literalmente a HD, usamos disco magnético de geração anterior. O custo da máquina é 0,0084 dólar por hora, ou 6,132 dólares por mês. O disco custa 2,50 dólares. O subtotal exibido é 8,63 dólares. A interface não incluiu I/O magnético, tráfego ou outros adicionais.”

## 1:55–2:35 — São Paulo

Mudar apenas região e confirmar configurações mantidas; mostrar cálculo.

“Em São Paulo, a hora custa 0,0134 dólar. A máquina fica em 9,782 dólares e o disco em seis dólares. O subtotal é 15,78 dólares. Assim, a Virgínia custa 7,15 dólares a menos por mês, aproximadamente quarenta e cinco por cento menos nesse subtotal.”

## 2:35–3:20 — Justificativa da escolha

Mostrar conclusão do README.

“Mesmo com custo maior, escolhemos São Paulo quando o cenário proíbe armazenamento no exterior. Dados, backups e logs precisam permanecer na região escolhida, com controles de acesso e sem replicação internacional. A proximidade também pode reduzir a latência, mas deve ser medida na conexão da fazenda. Não estamos afirmando que a LGPD proíbe toda transferência internacional; seguimos a restrição específica da atividade.”

## 3:20–4:00 — Alternativa SSD

Na calculadora, trocar armazenamento para gp3, 50 GB, 3.000 IOPS, 125 MBps.

“Para consultas rápidas, propomos SSD gp3 como alternativa explícita, caso o termo HD aceite armazenamento genérico. Em São Paulo, EC2 mais SSD fica em 17,38 dólares. Não chamamos SSD de HDD. Os tipos HDD atuais st1 e sc1 não aceitam cinquenta GB e não são disco de inicialização.”

## 4:00–4:30 — Adicionais e conclusão

“Os subtotais não são uma fatura completa: faltam impostos, rede, backups e eventuais créditos excedentes. Um IPv4 público acrescenta 3,65 dólares por mês. A configuração mínima precisa de teste de memória e carga; treinaríamos o modelo fora dela. O README apresenta todas as premissas, fontes e evidências. Nenhuma infraestrutura paga foi criada.”

Após gravar: conferir duração e áudio; publicar como **Não listado**, testar o link sem login e substituir a pendência de Vídeo 2 no README. Este vídeo é separado da demonstração de ML.
