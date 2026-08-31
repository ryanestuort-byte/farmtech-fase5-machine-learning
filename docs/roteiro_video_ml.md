# Vídeo 1 — Machine Learning

**Duração alvo: 4min30s; limite: 5 minutos.** Grave a tela com o notebook já executado. Teste o microfone e aumente o zoom para permitir a leitura. Não altere resultados para a gravação. Sugestão de divisão: Ryan apresenta problema e exploração; Matheus apresenta modelos e conclusão. Qualquer um pode narrar tudo, se necessário.

## 0:00–0:25 — Identificação

Mostrar título e integrantes.

“Somos Ryan Pablo Correa de Paula, RM570587, e Matheus Kauã da Silva, RM569379. Esta é a entrega da Fase 5 da FarmTech Solutions. Analisamos o rendimento de quatro culturas e comparamos cinco modelos de regressão.”

## 0:25–1:05 — Dados e divisão

Mostrar auditoria e tabela de partições.

“O arquivo tem 156 linhas, mas somente 39 cenários climáticos, repetidos nas quatro culturas. Por isso, a divisão é por cenário: 31 no desenvolvimento e oito no teste. O mesmo cenário não aparece nos dois. As escalas de chuva e rendimento precisam de confirmação, então mantivemos as unidades originais e não inventamos uma conversão para toneladas por hectare.”

## 1:05–1:50 — Exploração e clusterização

Mostrar boxplot, silhouette e matriz de produtividade relativa.

“Os rendimentos variam muito entre culturas. Agrupamos somente o clima, sem usar a cultura ou o rendimento, e selecionamos cinco clusters pela silhouette, aproximadamente 0,352. Depois comparamos o rendimento dentro de cada cultura. No cluster 3, por exemplo, arroz fica acima da própria média e borracha abaixo. Isso mostra associação, não causalidade.”

Mostrar gráfico de outliers.

“Isolation Forest apontou três cenários climáticos atípicos, e a regra IQR por cultura marcou um rendimento de cacau. Mantivemos os registros porque ser atípico não comprova erro.”

## 1:50–2:40 — Cinco modelos e validação

Mostrar tabela de CV e hiperparâmetros.

“Comparamos regressão linear, KNN, SVR, árvore e Random Forest. Padronização e codificação são ajustadas dentro dos folds, evitando vazamento. Usamos cinco folds agrupados, MAE como critério principal e também RMSE e R². Acrescentamos duas referências, média global e média por cultura. Random Forest foi escolhido pelo menor MAE de validação, antes de abrir o teste.”

## 2:40–3:30 — Resultados e limitações

Mostrar tabela do teste e tabela por cultura.

“O modelo selecionado obteve MAE de 3.338,56, RMSE de 4.781,44 e R² global de 0,9953. Reduziu o MAE em 18,12% frente à média por cultura. Mas esse R² não é acurácia: parte dele vem das diferenças entre culturas. No cacau, o modelo não melhorou o MAE. KNN teve MAE de teste um pouco menor, mas não mudamos a escolha usando o teste.”

## 3:30–4:10 — Funcionamento

Executar a célula de inferência e mostrar o resultado. A célula usa uma linha conhecida do teste; explicar isso.

“O pipeline é salvo e recarregado, e a previsão permanece igual. A função valida os campos, recusa cultura desconhecida e sinaliza valores fora da faixa de treino. Aqui é uma demonstração com uma linha do teste, não uma medição de sensor.”

## 4:10–4:30 — Encerramento

“O projeto é reproduzível e tem testes automatizados. Antes de uso na fazenda, precisamos confirmar unidades, obter datas e talhões, coletar novas safras e validar a generalização. O notebook reúne os resultados e limitações, e o README contém a comparação AWS.”

Após gravar: conferir duração e áudio; publicar como **Não listado**, abrir o link sem login e substituir a pendência de Vídeo 1 no README. Não usar o vídeo da entrega anterior.
