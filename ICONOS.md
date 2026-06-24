**Guia de Ícones (pt-br)**

Objetivo: padronizar o uso de ícones na documentação para consistência, acessibilidade e manutenção.

- **Padrão recomendado:** use ícones do Material (prefixo :material-...:) para elementos de interface (botões, ações, seções). Use FontAwesome apenas para **brands** (ex.: redes sociais) com o prefixo :fontawesome-...:.
- **Por que Material?** O tema principal é o MkDocs Material — usar ícones Material garante melhor integração, estilos consistentes e SVGs otimizados.
- **Acessibilidade:** sempre acompanhar ícones com texto legível; ícones são decorativos, não a única informação.
- **Tamanho e estilo:** prefira classes CSS do tema (`.lg`, `.middle`) quando precisar de variações visuais. Exemplo: `:material-clock-fast:{ .lg .middle }`.
- **Sintaxe:** mantenha o token diretamente no Markdown: `:material-cog:` ou `:fontawesome-brands-github:`.
- **Marcas/Redes:** manter `:fontawesome-brands-...` para GitHub, Twitter, Instagram, etc.

Procedimento sugerido para padronizar

1. Rodar a auditoria (`python tools/icon_audit.py`) — gera relatório com os tokens encontrados e arquivos.
2. Revisar manualmente as ocorrências mais incomuns (ícones Material que não existem, ou tokens FontAwesome usados para ações).
3. Se desejar auto-substituir, preparar um mapa manual de equivalências e aplicar com um script (não automático por padrão).

Exemplo de uso rápido (apenas leitura):

```
python tools/icon_audit.py --report icons_report.csv
```

Quer que eu aplique substituições automáticas após a auditoria? Se sim, informe a preferência: `material` (padrão) ou `fontawesome`.
