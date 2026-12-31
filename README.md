# Maria Cacau — App

[![Version](https://img.shields.io/badge/version-6.0.0-orange)](https://github.com/Maria-Cacau/Maria-Cacau-App/releases/tag/6.0.0)
[![CI](https://img.shields.io/github/actions/workflow/status/Maria-Cacau/Maria-Cacau-App/app-distribution.yml?branch=main&event=push&label=CI)](https://github.com/Maria-Cacau/Maria-Cacau-App/actions/workflows/app-distribution.yml?query=branch%3Amain)
![Windows](https://img.shields.io/badge/Windows-0078D6?logo=windows&logoColor=white)
![Python](https://img.shields.io/badge/python-3.13+-blue?logo=python)
[![Documentation](https://img.shields.io/badge/GitHub_Pages-documentation-8250df?logo=githubpages&logoColor=white)](https://maria-cacau.github.io/Maria-Cacau-App/)
[![License](https://img.shields.io/badge/license-CC%20BY--NC%204.0-brightgreen)](./LICENSE)

App da Maria Cacau que lê a planilha de pedidos, mostra quanto produzir e as entregas do dia, e envia
vendas para a Meta.

<p align="center"><img width="97%" src=".github/assets/demo.gif" alt="Uso do app: resumo de produtos, entregas do dia e configurações"/></p>

<details>
<summary>Índice</summary>

- [Instalar](#instalar)
- [Rodar o código](#rodar-o-código)
- [Documentação](#documentação)
- [Autor](#autor)

</details>

## Instalar

Baixe o instalador na [última release](https://github.com/Maria-Cacau/Maria-Cacau-App/releases/latest). Só para Windows.

## Rodar o código

| Requisito | Versão |
|---|---|
| Python | 3.13 |
| Sistema | Windows, a referência de layout. O macOS serve para desenvolver |

```bash
# macOS
./scripts/build.sh
# Abra um terminal novo na pasta do projeto
python -m maria_cacau

# Windows
scripts\build.bat
venv\Scripts\activate.bat
python -m maria_cacau
```

## Documentação

- [Ajuda do app](https://maria-cacau.github.io/Maria-Cacau-App/): instalar, configurar e usar
- [Maria-Cacau-Docs](https://github.com/Maria-Cacau/Maria-Cacau-Docs): arquitetura, padrões e release

## Autor

<table>
    <tr>
        <td align="center">
            <a href="https://github.com/Gui25Reis">
                <img src="https://avatars1.githubusercontent.com/u/48360732" width="100px;" alt="Foto do Gui Reis no GitHub"/><br>
                <sub>
                    <b>Gui Reis</b>
                </sub>
            </a>
        </td>
    </tr>
</table>
