---
abertura: Avisa a Meta (Facebook e Instagram) de que uma venda aconteceu. Com isso, ela consegue ligar a venda aos anúncios.
---

## Quando usar {faixa}

Depois do 1º pagamento do pedido, em até 7 dias. Passou disso, não dá mais para enviar.

O envio é de um pedido por vez, e você confere tudo antes.

## Antes do primeiro envio {faixa indice}

- [ ] O certificado tem os dados da Meta. Se não souber, pergunte a quem entregou o arquivo
- [ ] A planilha está compartilhada como **Editor** com a conta do certificado
- [ ] A planilha tem as colunas **Pedido**, **Meta Status** e **Meta Dt Envio**

Veja [o que a planilha precisa ter](conectar.html#o-que-a-planilha-precisa-ter).

## Como enviar

### 1. Menu > Meta

![Menu com Meta em destaque](meta-1-menu.png)

### 2. Número do pedido > Buscar

![Número do pedido e botão Buscar](meta-2-search.png)

### 3. Confira a situação e os dados

A faixa colorida diz se dá para enviar. Veja [o que cada situação quer dizer](#o-que-a-situação-quer-dizer).

![Situação do pedido](meta-3-check.png)

### 4. Enviar para a Meta

![Botão Enviar para a Meta](meta-4-send.png)

### 5. Pronto

A faixa mostra a data do envio, e o resultado fica anotado na planilha.

![Pedido enviado](meta-5-sent.png)

## O que a situação quer dizer

| Na tela | O que significa |
|---|---|
| (ok) **Pronto para enviar** | Está tudo certo |
| (alerta) **Pode ser enviado, com dados incompletos** | Pode enviar, mas a Meta terá menos chance de reconhecer o cliente |
| (ok) **Já enviado para a Meta** | Não precisa fazer nada |
| (parado) **Fora do prazo da Meta** | Passaram mais de 7 dias do 1º pagamento. Não dá mais para enviar |
| (alerta) **Sem telefone e sem e-mail** | Preencha pelo menos um dos dois na planilha |
| (alerta) **Sem data do 1º pagamento** | Preencha a data na planilha |
| (alerta) **A Meta recusou este pedido** | Veja [como tentar de novo](#a-meta-recusou-e-agora) |
| (parado) **Marcado para não enviar** | Alguém escreveu "Ignorado" na planilha |

Pedido com valor total zerado também não é enviado.

## O que aparece na coluna Meta Status

| Valor | Quem escreve | O que significa |
|---|---|---|
| **Enviado** | O app | A Meta recebeu a venda |
| **Negado** | O app | A Meta recusou a venda |
| **Teste** | O app | Foi um envio de teste e não conta como venda |
| **Ignorado** | Você | Impede que esse pedido seja enviado |

## A Meta recusou, e agora? {ao-lado}

1. Corrija os dados do pedido na planilha.
2. Apague o que está em **Meta Status** nesse pedido.
3. Busque o pedido de novo no app e envie.

!!! alerta "Cuidado"
    Confira a data do 1º pagamento antes de enviar: o app não barra uma data no futuro.

## Não funcionou?

Apareceu outra mensagem? Veja [problemas com a Meta](erros.html#meta).
