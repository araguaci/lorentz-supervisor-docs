---
date: "1"
title: "Navegação e Controles"
---

Padrão de telas, menus, botões e comandos disponíveis do sistema.

![](../images/funcionariolist.jpeg)

## Barra de Ferramentas

<div class="prev-boxes-list">
    <a href="#barra-de-ferramentas" class="prev-box toolbar">
      <img src="/images/toolbar-1.jpg">
      <h5>HOME</h5>
      <p>Página principal do sistema com totais de chamadas e acesso aos relatórios</p>
    </a>
    <a href="#monitoramento-de-ramal" class="prev-box toolbar">
      <img src="/images/toolbar-2.jpg">
      <h5>Monitoramento</h5>
      <p> Monitoramento de ramais em tempo real</p>
    </a>
    <a href="#barra-de-ferramentas" class="prev-box toolbar">
      <img src="/images/toolbar-3.jpg">
      <h5>Painel</h5>
      <p> Painel com totais de chamadas e tempos de ramal por agente</p>
    </a>
    <a href="#barra-de-ferramentas" class="prev-box toolbar">
      <img src="/images/toolbar-4.jpg">
      <h5>Logados</h5>
      <p> Mostra estado do ramal e agentes logados</p>
    </a>
    <a href="#barra-de-ferramentas" class="prev-box toolbar">
      <img src="/images/toolbar-5.jpg">
      <h5>Filtros</h5>
      <p> Configura opções de filtro, ativo somente para telas de relatórios</p>
    </a>
    <a href="#barra-de-ferramentas" class="prev-box toolbar">
      <img src="/images/toolbar-6.jpg">
      <h5>Kanban</h5>
      <p> Quadro de anotações e lembretes por estação de usuário (não armazena em banco de dados)</p>
    </a>
    <a href="#barra-de-ferramentas" class="prev-box toolbar">
      <img src="/images/toolbar-7.jpg">
      <h5>Configurações</h5>
      <p> Diversas opções de configuração de funcionamento do sistema, integrações e parâmetros do Call Center</p>
    </a>
  </div>

## Menu Principal

![](../images/menu.jpeg)

```mermaid
graph TD
  A[Lorentz] --> B(Campanha)
  A --> C(Agenda)
  A --> D(Cliente)
  A --> E(Cliente/Contato)
  A --> F(Administração)
  A --> G(Relatórios)
```

## Controles e Opções de Tela
 
  <div class="prev-boxes-list">
    <a href="#controles-e-opcoes-de-tela" class="prev-box">
      <h5>Impressão amigável</h5>
      <p><img src="/images/comandos_0.png"> Mostra listagem de resultados em tela limpa para impressão</p>
    </a>
    <a href="#controles-e-opcoes-de-tela" class="prev-box">
      <h5>Exportar para Excel</h5>
      <p><img src="/images/comandos_1.png"> Cria um arquivo excel com os registros listados na tela</p>
    </a>
    <a href="#controles-e-opcoes-de-tela" class="prev-box">
      <h5>Exportar para HTML</h5>
      <p><img src="/images/comandos_3.png">Monta um arquivo html com os registros listados na tela</p>
    </a>
    <a href="#controles-e-opcoes-de-tela" class="prev-box">
      <h5>Exportar para XML</h5>
      <p><img src="/images/comandos_4.png">Formata um documento xml com dados listados em tela</p>
    </a> 
    <a href="#controles-e-opcoes-de-tela" class="prev-box">
      <h5>Filtros</h5>
      <p><img src="/images/filtro.jpeg">Operação de filtro de pesquisa, mostra ou esconde filtros de pesquisa</p>
    </a>
  </div>



## Pesquisar Registros

Cada tela tem uma formas e opções diferentes de pesquisa, conforme as propriedades das tabelas</p>

![](../images/pesquisa.jpeg)

## Edição de Registros

  <div class="prev-boxes-list">
    <a href="#edicao-de-registro-selecionado" class="prev-box">
      <h5>Visulizar</h5>
      <p><img src="/images/edicao_0.png">&nbsp;Mostra informações do registro selecionado</p>
    </a>
    <a href="#edicao-de-registro-selecionado" class="prev-box">
      <h5>Alterar</h5>
      <p><img src="/images/edicao_1.png">&nbsp;Alterar registro selecionado</p>
    </a>
    <a href="#edicao-de-registro-selecionado" class="prev-box">
      <h5>Copiar</h5>
      <p><img src="/images/edicao_2.png">&nbsp;Criar novo registro com base no registro selecionado</p>
    </a>
    <a href="#edicao-de-registro-selecionado" class="prev-box">
      <h5>Excluir</h5>
      <p><img src="/images/edicao_3.png">&nbsp;Excluir registro selecionado</p>
    </a> 
    <a href="#edicao-de-registro-selecionado" class="prev-box">
      <h5>Filtros</h5>
      <p><img src="/images/filtro.jpeg">&nbsp;Operação de filtro de pesquisa, mostra ou esconde filtros de pesquisa</p>
    </a>
  </div> 

## Árvore de Menu

  - [Campanha](../gerenciamento/campanha.md)
  - [Agenda](../gerenciamento/agenda.md)
  - [Cliente](../gerenciamento/cliente.md)

### Cliente/Contato

  - [Cliente](../gerenciamento/cliente.md)
  - [Endereço](../administracao/tabelas-contato/endereco.md)
  - [Pessoa de Contato](../administracao/tabelas-contato/pessoa-contato.md)
  - Tabelas Básicas de Cliente
      - [Classificação](../administracao/tabelas-contato/classificacao.md)
      - [Estado](../administracao/tabelas-contato/estado.md)
      - [Tipo Contato](../administracao/tabelas-contato/tipo-contato.md)
      - [Tipo Cliente](../administracao/tabelas-contato/tipo-cliente.md)
      - [Importar Clientes](../administracao/tabelas-contato/importar-cliente.md)

### Administração

  - [Colaborador](../administracao/funcionario.md)
  - [Grupos](../administracao/grupo.md)
  - [Serviços](../administracao/servico.md)
  - Cadastros Call Center
      - [Agentes](../administracao/call-center/agentes.md)
      - [Fluxo](../administracao/call-center/fluxo.md)
      - [Monitorar Grupo Ramal](../administracao/call-center/gruporamal.md)
      - [Qualificação/Motivo](../administracao/call-center/qualificacao.md)
      - [Qualificação TAGS](../administracao/call-center/qualificacao-tag.md)
      - [Motivo Gravação Áudio](../administracao/call-center/motivogravacao.md)
      - [Motivo Pausa Produtiva](../administracao/call-center/motivopausaprodutiva.md)
      - [Operadoras Telefônicas](../administracao/call-center/operadoras.md)
      - [Ramal](../administracao/call-center/ramal.md)
      - [Script Qualificação/Campanha](../administracao/call-center/script.md)
      - [Auditoria](../administracao/call-center/auditoria.md)
      - [BlackList - Telefones Bloqueados](../administracao/call-center/fone-bloqueio.md)
  - Permissões Lorentz Cliente
      - [Ativo](../administracao/permissoes/ativo.md)
      - [Chat](../administracao/permissoes/chat.md)
      - [Conferência](../administracao/permissoes/conferencia.md)
      - [Gravação](../administracao/permissoes/gravacao.md)
      - [Grupo Agente](../administracao/permissoes/index.md)
      - [Pausa Produtiva](../administracao/permissoes/pausa-produtiva.md)
      - [Receptivo](../administracao/permissoes/receptivo.md)
      - [Níveis de Acesso WEB](../administracao/userlevels.md)
  - Estrutura Funcional
      - [Cargo](../administracao/estrutura-funcional/cargo.md)
      - [Setor Empresa](../administracao/estrutura-funcional/setorempresa.md)
  - Tabelas Básicas Agenda
      - [Tipo de Agenda](../administracao/tabelas-agenda/tipoagenda.md)
      - [Tipo Evento Agenda](../administracao/tabelas-agenda/tipoevento.md)
  - Manutenção
      - [Atualizar Banco de Dados](../administracao/manutencao.md#atualizar-banco-de-dados)
      - [Atualizar Versão](../administracao/manutencao.md#atualizar-versao)
      - [Criar Backup](../administracao/manutencao.md#criar-backup)
      - [Finalizar Fila de Espera](../administracao/manutencao.md#finalizar-fila-de-espera)
      - [Otimizar Banco de Dados](../administracao/manutencao.md#otimizar-banco-de-dados)
      - [Reiniciar Servidor](../administracao/manutencao.md#reiniciar-servidor)
      - [Restaurar Backup](../administracao/manutencao.md#restaurar-backup)

### Relatórios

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
  - [Sincronizar Atendimentos](../relatorios/qualificaconversao.md)
  - [Qualificação por Motivo](../relatorios/qualificasintetico.md)
  - [Qualificação por Agentes](../relatorios/qualificaagentes.md)
  - [Qualificação por Tags](../relatorios/qualificatags.md)
  - [Receptivas](../relatorios/chamadareceptiva.md)
  - [Receptivas Não Qualificadas](../relatorios/receptivanaoqualifica.md)


## Painéis de Monitoramento

### Monitoramento Ramal 

![](../images/monitoramento.jpeg)

  <div class="prev-boxes-list">
    <a href="#monitoramento-de-ramal" class="prev-box">
      <h5>Totais</h5>
      <p>Mostra totais de chamadas correntes e monitora tempo das mesmas a cada 5 segundos</p>
      <ul>
        <li>Fila de Espera</li>
        <li>Agentes Logados</li>
        <li>Estado do Ramal</li>
        <li>Tempos de Estados</li>
      </ul>
    </a>
    <a href="#monitoramento-de-ramal" class="prev-box">
      <h5>Filtros</h5>
      <p>Tempo de atualização de tela</p>
      <ul>
        <li>Tipo de Serviço</li>
        <li>Agentes Logados</li>
        <li>Estado do Ramal</li>
        <li>Tempos de Estados</li>
      </ul>
    </a>
  </div>

### Monitoramento Chamadas

![](../images/painel_chamadas.jpeg)


## Relatórios

<div class="grid cards" markdown>

- :material-thumb-up: __[Qualificação]__ – Relatório com informações de qualiﬁcação de atendimentos com classificação, tags e observação
- :fontawesome-solid-gauge-simple-high: __[Performance]__ – Evolução das chamadas receptivas com volume de ligações e perdas decorrentes de abandonos
- :material-chart-bar: __[Produtividade]__ – Possibilita visualizar a produção real do call center com totais e tempos por agente
- :octicons-sign-out-16: __[Ativo]__ – Relatório detalhado de chamadas executadas do dia corrente
- :octicons-sign-in-16: __[Receptivo]__ – Relatório detalhado de chamadas recebidas do dia corrente
- :fontawesome-solid-comments: __[Atendimento]__ – Atendimentos ativos e receptivos com tempos de chamada
- :octicons-link-external-16: __[Perdas]__ – Chamadas recebidas e não atendidas
- :fontawesome-solid-headphones-simple: __[Agentes]__ – Totais em tempos por agentes
- :material-clock-time-three-outline: __[Pausas]__ – Tempos por agente de acordo com as pausas registradas

</div>

  [Ativo]: ../relatorios/chamadaativa.md
  [Receptivo]: ../relatorios/chamadareceptiva.md
  [Atendimento]: ../relatorios/atendimento.md
  [Perdas]: ../relatorios/perdas.md
  [Performance]: ../relatorios/performance.md
  [Produtividade]: ../relatorios/produtividade.md
  [Qualificação]: ../relatorios/qualificaagentes.md
  [Agentes]: ../relatorios/agentes.md
  [Pausas]: ../relatorios/pausas.md
  

