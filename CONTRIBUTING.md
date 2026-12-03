# Padrões de Contribuição – BairroDelivery

## Controle de versão

O projeto utiliza Git para controle de versão e GitHub para hospedagem do repositório. A branch `main` reúne as versões revisadas da documentação e, futuramente, da aplicação.

## Padrão de commits

As mensagens de commit devem descrever alterações pequenas e utilizar os seguintes prefixos:

- `feat`: adição de funcionalidades;
- `fix`: correções;
- `docs`: alterações na documentação;
- `refactor`: reorganização do código;
- `test`: alterações relacionadas a testes;
- `chore`: configurações e manutenção.

Formato: `tipo: descrição da alteração`.

Quando a alteração estiver relacionada a uma história, o ID deverá aparecer na descrição. Exemplos:

- `docs: atualizar o planejamento das Sprints`;
- `feat: US01 incluir validação do cadastro`;
- `fix: US08 corrigir confirmação do pagamento`.

Os exemplos de funcionalidades e correções indicam o padrão a ser utilizado durante a implementação.

## Estratégia de branches

- `main`: versão revisada do projeto;
- `docs/descricao`: alterações na documentação;
- `feature/US01-cadastro-cliente`: desenvolvimento de uma funcionalidade;
- `fix/descricao`: correções.

As alterações deverão ser feitas em uma branch própria e integradas à `main` por meio de um pull request. Antes da integração, deverão ser conferidos os arquivos alterados, a coerência com os requisitos e o resultado das verificações automáticas.

No estágio atual, a esteira verifica e empacota a documentação. Os testes da aplicação serão acrescentados durante a implementação.

## Atualização da documentação e da baseline

O Word é o arquivo editável do trabalho. Sempre que ele for alterado, o PDF também deverá ser atualizado e conferido. Os diagramas nas pastas do repositório deverão acompanhar as figuras do documento.

Mudanças na baseline deverão ser registradas com data, motivo, requisitos ou histórias afetadas e impacto nas Sprints. O [registro de alterações](planejamento/registro_alteracoes.md), o [planejamento](planejamento/README.md) e os cartões do [Trello](https://trello.com/b/wVcyKLm7/bairrodelivery) deverão permanecer coerentes.

O histórico do Git preservará as versões anteriores. Senhas, tokens e chaves de acesso deverão ficar fora dos arquivos versionados.
