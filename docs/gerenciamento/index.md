---
title: Gerenciamento Lorentz
author: araguaci
date: 2025-02-10
category: Jekyll
layout: post
---

# Gerenciamento Lorentz  

## Software de gestão de call center  

Você tem disponível um produto com qualidade e segurança para aumentar a produtividade do call center através do gerenciamento e da otimização da priorização de tarefas em tempo real para ajudá-lo a resolver problemas e  melhorar a gestão de desempenho, o software de gestão de call center Lorentz fornece informações detalhadas sobre o desempenho dos funcionários quando e  onde sejam mais necessárias. 

Os relatórios emtempo real e histórico por filtros fornecem visibilidade sobre  as atividades informações sobre o desempenho individual e da  equipe, ajudando a tomar decisão para melhorias e identiﬁcar as causas dos problemas. 

As informações sobre a  produtividade exibidas no módulo de supervisão em tempo real também permitem  que haja uma melhor compreensão do desempenho do nível de serviço.  

## Fluxo de Chamadas 

Diagrama representando o fluxo de chamadas e atendimento no sistema de **Lorentz Supervisor** Call Center. Mostra como as chamadas são recebidas, enfileiradas e distribuídas para agentes ou supervisores, com integração de recursos e departamentos específicos.

![](../images/mermaid-diagram-lorentz-fluxo.svg)

### 1. PABX
- **Tipo:** Losango (indicativo de ponto de entrada ou decisão).
- **Função:** Recebe chamadas iniciais e as direciona para a "Fila".
- **Conexão:** Ligado à "Fila" por uma seta rotulada como "chamada".

### 2. Fila
- **Tipo:** Losango (indicativo de espera ou processamento).
- **Função:** Armazena temporariamente as chamadas antes de distribuí-las.
- **Conexão:** Conectada ao PABX (entrada) e aos "Agentes" (Agente 1, Agente 2, Agente 3) e "Lorentz" via "chamada".

### 3. Agentes
- **Tipos:** Três caixas separadas (Agente 1, Agente 2, Agente 3).
- **Função:** Atendem as chamadas distribuídas pela "Fila".
- **Conexão:** Recebem chamadas diretamente da "Fila" via setas rotuladas como "chamada".

### 4. Servidor Lorentz
- **Tipo:** Servidor que executa recebimento e distribuição de chamadas.
- **Função:** Ponto central ou departamento que gerencia chamadas, direcionando-as para "Supervisor" ou "Atendimento".
- **Conexão:** Ligado à "Fila" (entrada), "Supervisor" (via "supervisor") e possivelmente para "atendimento" diretamente.

### 5. Supervisor Lorentz
- **Tipo:** Monitoramento de dados registrados no banco de dados.
- **Função:** Supervisiona o processo emostrando requisições e ações.
- **Conexão:** Recebe de "Lorentz" via "Servidor", e está ligado a "atendimentos" e "chamadas".

## Gerenciamento Lorentz  

![](../images/home_chamadas.jpeg)

Na tela inicial do call center podemos analisar os totais de ligações registradas no dia corrente, possibilitando a intervenção e tomada de decisões em tempo real com ajuda do software de gestão de call center Lorentz.  

## Status Call Center  

### Atendimento Receptivo  

São todas as ligações de entrada recebidas em sua central de atendimento, tratadas e  armazenadas em banco de dados pelo software para posterior análise e tomada de decisões.  

  - **Receptivas**: Quantidade de chamadas receptivas no período ﬁltrado.  
  - **Atendimentos**: Quantidade de chamadas que tiveram atendimento no período.
  - **Qualificada**: Quantidade de atendimentos qualiﬁcados no período. A qualiﬁcação da ligação é feita pelo operador no momento do atendimento, informando os motivos pré-cadastrados pela supervisão do call center. Esses dados facilitam a extração de informações em relatórios.  
  - **Abandonadas Fila**: Quantidade de chamadas abandonadas em ﬁla de espera, quando todos os operadores estão em atendimento e/ou com pausas ativas.
  - **Abandonadas PA**: Quantidade de chamadas abandonadas na PA (Posição de Atendimento), quando os operadores deixaram de ativar pausa e/ou atender a ligação e o cliente desistiu da mesma.
  - **T Atendidas**: Tempo acumulado das chamadas receptivas.  
  - **TM Atendidas**: Tempo médio de chamadas receptivas atendidas.  
  - **TM Espera**: Tempo médio de chamadas em espera aguardando atendimento.  

### Atendimento Ativo

São todas as ligações realizadas em seu call center, tratadas e armazenadas em  banco de dados pelo software de gestão de call center Lorentz para posterior análise  e tomada de decisões.  

  - **Ativas**: Quantidade de chamadas ativas no período ﬁltrado.  
  - **Atendidas**: Quantidade de chamadas que tiveram atendimento no  período (completadas com o cliente).  
  - **Qualificada**: Quantidade de atendimentos qualiﬁcados no período.  A qualiﬁcação da ligação é feita pelo operador no momento do atendimento,  informando os motivos pré-cadastrados pela supervisão do call center. Esses dados  facilitam a extração de informações em relatórios.  
  - **Não Completadas**: Quantidade de chamadas não completadas  (ocupada ou não atendida).  
  - **Média Atendidas**: Tempo médio de chamadas ativas atendidas.  

### Agentes Logados  

Exibe em tempo real a quantidade total de agentes em operação no call center Lorentz.  
  
  - Total de agentes logados no software.  

### Detalhamento Agentes Logados

Este tela mostra agentes logados, totais de chamadas e tempos de atendimento, bem como login administrativos com endereço de rede e horário de entrada.

![](../images/agentes-logados.jpeg)

### Monitorar Status Ramais

Mostra o estado dos ramais logados.

![](../images/agentes-logados-monitor.jpeg)

### Detalhamento Listagens

Normalmente existe uma imagem com link para mais detalhes nas telas com informações de totais por tipo de chamada, ao clicar na imagem ![](../images/exportar-listagem.jpeg). Este link abre mais detalhes destas informações com detalhemanto relativo ao tipo de chamada.

## Histórico de Chamadas

Mostra totais de chamadas nos últimos 15 dias a partir da data corrente ou do período informado em filtro. Na parte inferior do gráfico é feito um calculo do percentual relativo ao tipo de contagem com o total do período selecionado. 

![](../images/home_chamadas_historico.jpeg)

## Relatórios Gerenciais  

![](../images/home_relatorios.jpeg)

  - [Agentes](../relatorios/agentes.md)
  - [Atendimento](../relatorios/atendimento.md)
  - [Atendimento Grupo/Setor](../relatorios/atendimentosetor.md)
  - [Ativas](../relatorios/chamadaativa.md)
  - [Ativas Não Qualificadas](../relatorios/ativanaoqualifica.md)
  - [Gerencial Atendimento](../relatorios/gerencialatendimento.md)
  - [Gestão de Agendamento](../relatorios/agendaatendimento.md)
  - [Pausas](../relatorios/pausas.md)
  - [Perdas](../relatorios/perdas.md)
  - [Performance](../relatorios/performance.md)
  - [Pesquisa de Satisfação](../relatorios/satisfacao.md)
  - [Produtividade](../relatorios/produtividade.md)
  - [Qualificação Agentes](../relatorios/qualificaagentes.md)
  - [Qualificação Contagem](../relatorios/qualificaconversao.md)
  - [Qualificação Sintéticoo](../relatorios/qualificasintetico.md)
  - [Qualificação Tags](../relatorios/qualificatags.md)
  - [Receptivas](../relatorios/chamadareceptiva.md)
  - [Receptivas Não Qualificadas](../relatorios/receptivanaoqualifica.md)

## Opções de Filtros

É possível realizar ﬁltros através do campo de pesquisa possibilitando localizar algum telefone especíﬁco da listagem.  

![](../images/home_filtros.jpeg)

### Mais Opções de Filtro

![](../images/home_filtro_montar.jpeg)

## Listagens de Registros

### Navegação

A maioria das listagens possuem opções de pesquisa no canto superior esquerdo mostrar a quantidade de registros da listagem e opções de exportação de dados ![](../images/exportar.jpeg).

### Exportar 

A maioria das telas possuem botões no cando superior direito para exportação da listagem, basta selecionar alguma das opções disponíveis clicando nos botões desejados:

![](../images/comandos.jpeg)

  - **Copiar**: enviará para a área de transferência, possibilitando colar em outros softwares.  
  - **CSV**: possibilita salvar em arquivos CSV para posterior leitura em aplicativos compatíveis com este padrão.  
  - **Excel**: abrirá a listagem em um arquivo Excel.  
  - **PDF**: salva um arquivo no formato PDF.  
  - **Imprimir**: encaminhará para impressora conﬁgurada em seu computador.  
