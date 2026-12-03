# Verificação e entrega da documentação

O arquivo [validacao.yml](validacao.yml) executa as verificações a cada push na `main` e a cada pull request destinado a ela. A execução manual também está disponível na aba Actions.

A esteira confere os documentos obrigatórios, os links locais dos arquivos Markdown, a integridade do arquivo Word, a assinatura básica do PDF e os formatos dos diagramas. Também verifica se os doze diagramas estão presentes em PNG e SVG. A avaliação do conteúdo e da formatação do trabalho continua sendo feita na revisão do documento.

Se as verificações forem aprovadas, os materiais serão reunidos no arquivo `BairroDelivery-documentacao.zip`. O pacote inclui o Word, o PDF, os diagramas, o planejamento, o README e os arquivos de configuração. Ele fica disponível na seção **Artifacts** da execução, por 90 dias.

O resultado pode ser consultado em [GitHub Actions](https://github.com/elens9/BairroDelivery/actions/workflows/validacao.yml).

## Verificação local

Na pasta principal do repositório, executar:

```bash
python3 .github/scripts/validar_documentacao.py
```

O script utiliza apenas a biblioteca padrão do Python 3.

## Ampliação prevista

Durante a implementação, a esteira deverá incluir os testes das regras de negócio, a geração da aplicação e a homologação dos incrementos, conforme o capítulo 5 do documento. A automação atual corresponde à entrega da documentação.
