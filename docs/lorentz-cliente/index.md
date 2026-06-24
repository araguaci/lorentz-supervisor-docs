---
title: Lorentz Cliente
description: Guia de usuário do aplicativo desktop para operadores de call center
hide:
  - toc
---

# Lorentz Cliente — Guia de Usuário

Aplicativo desktop usado pelos operadores (agentes) de call center para atender e realizar chamadas telefônicas, com softphone SIP integrado.

```
┌──────────────────────────────────────────────────────────┐
│                   Lorentz Cliente                         │
│                                                          │
│  ┌────────────┐   ┌──────────────┐   ┌───────────────┐  │
│  │   Login    │──►│ Tela do      │──►│  CRM / ERP    │  │
│  │            │   │ Operador     │   │  (navegador)  │  │
│  └────────────┘   └──────┬───────┘   └───────────────┘  │
│                          │                               │
│        ┌─────────────────┼─────────────────┐             │
│        │                 │                 │             │
│   ┌────▼────┐     ┌──────▼──────┐    ┌─────▼─────┐      │
│   │ Servidor│     │  Central    │    │ Gravação  │      │
│   │ CTI     │     │ Telefônica  │    │ de Áudio  │      │
│   │ (TCP)   │     │ (SIP)      │    │           │      │
│   └─────────┘     └─────────────┘    └───────────┘      │
└──────────────────────────────────────────────────────────┘
```

## Documentação

| Documento | Conteúdo |
|-----------|----------|
| [Visão Geral e Arquitetura](01-visao-geral-arquitetura.md) | Telas, áreas funcionais e fluxo de trabalho do operador |
| [Discador Preditivo com URA e 3CX](02-discador-preditivo-ura-3cx.md) | Fluxo de campanha, URA, CPF e screen pop |
| [Configuração](03-configuracao-ini.md) | Parâmetros de configuração local do aplicativo |
| [Gravação de Chamadas Internas](04-gravacao-chamadas-internas.md) | Gravação de chamadas entre ramais (ramal a ramal) |

## Compatibilidade

| Central telefônica | Modo |
|-------------------|------|
| 3CX | SIP com registro automático |
| Asterisk / Issabel | SIP padrão + AMI |
| Intelbras Impacta | CSTA/ASN.1 |

## Requisitos

- Windows 7 ou superior
- .NET Framework 4.8
- Headset USB ou placa de som
- Conexão de rede ao servidor CTI
