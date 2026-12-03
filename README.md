# BairroDelivery

## Sobre o projeto

O BairroDelivery é uma proposta de plataforma de delivery regional, desenvolvida com o objetivo de conectar clientes, pequenos restaurantes e entregadores de uma mesma região.

A plataforma busca oferecer uma alternativa aos grandes aplicativos de delivery, com taxas reduzidas para os estabelecimentos, valorizando o comércio local e facilitando o acesso aos serviços de entrega.

O projeto está sendo desenvolvido individualmente.

## Documentação e acompanhamento

- [Documento acadêmico em PDF](documentos/BairroDelivery_ABNT.pdf);
- [Documento editável em Word](documentos/BairroDelivery_ABNT.docx);
- [Diagramas revisados](diagramas/README.md);
- [Backlog e planejamento das Sprints](planejamento/README.md);
- [Quadro no Trello](https://trello.com/b/wVcyKLm7/bairrodelivery);
- [Verificações e pacote de documentação](https://github.com/elens9/BairroDelivery/actions/workflows/validacao.yml).

## Objetivo

Desenvolver uma solução que permita aos clientes consultar restaurantes próximos, realizar pedidos e acompanhar suas entregas, enquanto os restaurantes podem gerenciar seus produtos e pedidos e os entregadores recebem solicitações de entrega pela plataforma.

## Funcionalidades previstas

- Cadastro de clientes, restaurantes e entregadores;
- Gerenciamento e aprovação de cadastros de parceiros;
- Consulta de restaurantes em um raio de até 5 km;
- Visualização de cardápios e realização de pedidos;
- Gerenciamento de produtos e pedidos;
- Pagamentos por Pix, cartão ou dinheiro;
- Distribuição e acompanhamento de entregas;
- Histórico de pedidos e entregas;
- Avaliação de restaurantes e entregadores.

## Estrutura do repositório

- `documentos/`: documentação geral do projeto;
- `diagramas/`: diagramas e representações visuais;
- `planejamento/`: backlog, baseline, cronograma e demais artefatos de planejamento;
- `.github/`: configurações de automação e integração contínua;
- `CONTRIBUTING.md`: padrões de commits, branches e revisão das alterações.

## Ferramentas e práticas

- **Git:** controle de versão;
- **GitHub:** hospedagem e gerenciamento do repositório;
- **GitHub Actions:** automação de verificações;
- **Trello:** organização e acompanhamento das atividades.

## Verificação e entrega da documentação

O GitHub Actions verifica os arquivos obrigatórios, os links internos dos textos, a estrutura do Word e os arquivos dos diagramas. Após a validação, reúne os materiais no pacote `BairroDelivery-documentacao`, disponível na execução correspondente, na aba Actions.

A verificação também pode ser executada localmente com Python 3:

```bash
python3 .github/scripts/validar_documentacao.py
```

Os padrões de versionamento estão em [CONTRIBUTING.md](CONTRIBUTING.md).

## Status do projeto

Projeto acadêmico em fase de planejamento e documentação. O repositório, a esteira de documentação e o quadro do Trello estão configurados. As 12 histórias de usuário somam 63 Story Points e estão distribuídas em quatro Sprints previstas.

A implementação da aplicação, os testes das funcionalidades e a publicação do sistema permanecem previstos para uma etapa futura.
