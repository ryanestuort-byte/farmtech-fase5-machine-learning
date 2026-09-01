# Registro de verificação

Data: 31/08/2026. Execução local com Python 3.12 em macOS ARM64; dependências analíticas fixadas em `requirements.txt`.

## Verificações realizadas

- Notebook reconstruído e executado do início ao fim em kernel novo: **23 células, sendo 10 de código e 13 de markdown; nenhum erro**.
- **15 testes automatizados aprovados** com `python -m pytest -q`.
- Integridade do CSV conferida por SHA-256 e igualdade com o original fornecido.
- 156 linhas, quatro culturas e 39 cenários únicos conferidos.
- Ausência de sobreposição entre os grupos de desenvolvimento, teste e folds verificada por asserções.
- Cinco algoritmos diferentes presentes; escolha do Random Forest por MAE de validação confirmada.
- MAE, RMSE e R² recalculados a partir das previsões salvas do teste.
- Modelo recarregado e previsões comparadas às saídas persistidas.
- Entradas inválidas, cultura desconhecida, valores não finitos e extrapolação testados.
- Aritmética da estimativa AWS validada a partir dos preços registrados.
- Gráficos e capturas da calculadora inspecionados visualmente; totais e premissas no README conferidos.
- Publicação em novo [repositório público no GitHub](https://github.com/ryanestuort-byte/farmtech-fase5-machine-learning), na branch `main`, com 49 arquivos versionados e sem ambiente virtual ou caches.
- Acesso sem login confirmado ao README e à visualização do notebook executado, incluindo resultados e conclusões.
- Cópia do repositório clonada sem credenciais: **15 testes aprovados**, CSV idêntico ao original fornecido e hash SHA-256 preservado.
- Em 01/09/2026, os dois vídeos foram localizados no canal `Ryan pablo Corrêa de paula`, com títulos e durações corretos, visibilidade **Não listado** e reprodução confirmada sem login.

## Limites da verificação

Não houve implantação ou teste de carga em EC2, benchmark em Linux ARM64, medição de latência desde a fazenda, validação das unidades com o fornecedor, experimento físico com ESP32 nem publicação no YouTube. A captura de preços não substitui a conferência da fatura de uma arquitetura real.

Ao mudar dados, código, bibliotecas ou parâmetros, reexecute notebook e testes, atualize a discussão numérica e faça nova revisão **antes do prazo de entrega**.
