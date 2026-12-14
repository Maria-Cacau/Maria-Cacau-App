# Site de ajuda

Ajuda para quem usa o MC Consultas. Os textos ficam em `docs/`, e `tools/docs_site` monta as páginas.
Nada disso entra no pacote nem no executável.

## Montar

```bash
pip install -e ".[docs]"
python -m tools.docs_site    # gera em build/docs-site/site
```

Abrir `build/docs-site/site/index.html` no navegador: funciona sem servidor.

## Onde fica cada coisa

| Pasta | O que é |
|---|---|
| `docs/site.yml` | Páginas do site, com título e resumo, e os textos da página inicial |
| `docs/erros.yml` | Mensagens de erro e o que fazer. Código novo no app sem entrada aqui reprova os testes |
| [Wiki do repositório](https://github.com/Maria-Cacau/Maria-Cacau-App/wiki), em `images/` | Prints, para não encher o repositório de arquivos |
| `tools/docs_site/templates/` | HTML das páginas, igual ao protótipo aprovado |
| `tools/docs_site/theme/` | Estilo, letra e comportamento (menu e busca) |

O Zensical recebe as páginas prontas e gera o site. O visual é todo nosso: o tema dele não é usado.

## Imagem nova ou trocada

A imagem vai na wiki junto com o PR: branch `pr-<número do PR>` da wiki
(`Maria-Cacau-App.wiki.git`), dentro de `images/`. O `wiki-sync` publica e apaga a branch no merge.

```bash
DOCS_WIKI=<pasta da wiki> python -m tools.docs_site    # monta com as imagens ainda não publicadas
```

## O que a montagem confere

- **Arquivo vazio ou pela metade:** o Zensical pode terminar com sucesso sem gravar tudo. A montagem
  tenta de novo e falha se não completar.
- **Link quebrado:** página, imagem ou âncora que não existe interrompe a montagem.
- **Página ainda não escrita:** fica em `pendentes`, no `docs/site.yml`, e só gera um aviso. Ao
  escrever a página, tirar o nome dela dessa lista.
