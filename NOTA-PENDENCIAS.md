# 2UNI — revisão e pendências para a responsável

Esta cópia local foi revisada sem publicação, commit ou envio à branch remota. A versão atual preserva a identidade visual e os arquivos de imagem existentes, mas não deve ser tratada como um catálogo ou canal de pedidos ativo.

## O que foi deliberadamente removido ou evitado

- Depoimentos com nomes e citações sem confirmação.
- Histórias, descrições de produtos e categorias específicas não verificadas.
- Promessas de ingredientes, disponibilidade, preços, horários, entrega, prazos ou área atendida.
- Número/link de WhatsApp, formulários e botões que aparentem enviar pedido sem um serviço real.
- Links sociais vazios e destinos fictícios.

A página informa que não recebe pedidos e que catálogo e atendimento aguardam confirmação. Isso não afirma se a operação está ativa ou inativa.

## Confirmações necessárias da Luciana antes de preencher conteúdo comercial

1. Nome/descrição oficial da marca e texto de apresentação que ela autoriza publicar.
2. Se a marca está atendendo atualmente e quais produtos ou categorias podem ser anunciados.
3. Catálogo vigente, nomes, descrições, fotos autorizadas, preços e como/por quanto tempo cada informação é válida.
4. Como pedidos são realmente recebidos (por exemplo, WhatsApp ou outro canal), número/URL oficial e consentimento para exibi-lo.
5. Região atendida, opções e custos de entrega/retirada, prazos e horários — somente os que se aplicam de fato.
6. Política para alergênicos, ingredientes e conservação, caso esses dados venham a ser publicados.
7. Depoimentos: autorização explícita para publicar texto, nome/imagem e contexto; caso contrário, não usar.
8. Canais sociais oficiais. O HTML anterior continha `@2uni.docesmagicos` no Instagram, mas titularidade e atividade não foram verificadas. Luciana deve confirmar o perfil e autorizar o link antes de recolocá-lo. Facebook/Pinterest do HTML anterior tinham links sem destino e foram retirados.
9. Imagens e identidade visual: confirmar que há autorização para uso público contínuo e quais artes representam produtos atuais.
10. Revisar o texto final, dados de contato e requisitos legais aplicáveis antes de publicar.

## Como configurar após receber confirmações

- Atualize `index.html` apenas com informações verificadas e aprovadas; mantenha fora do site quaisquer itens ainda pendentes.
- Para exibir contato, use endereço/URL efetivo e validado, rótulo acessível que explique o destino e teste o link. Não invente número, formulário ou comportamento.
- Se for adicionado formulário, conecte-o a um serviço real com consentimento, aviso de privacidade, validação e confirmação de envio; até isso existir, não simule envio no front-end.
- Antes de publicar, revise cada link, texto, preço, imagem, política e canal em celular e desktop; peça aprovação final da Luciana.
- O workflow em `.github/workflows/deploy.yml` publica alterações do branch configurado. Portanto, esta tarefa não fez commit nem push. Não mescle nem envie esta cópia até a revisão independente e autorização de publicação.

## Testes locais

Requer Python 3 e Node.js (ambos sem dependências de terceiros):

```sh
python3 -m unittest discover -s tests -v
node --test tests/test_menu.cjs
```

Os testes Python verificam estrutura HTML, destinos internos, controles do menu móvel, estados ARIA, foco visível, movimento reduzido, imagens preservadas e a ausência de conteúdo demonstrativo não verificado. Os testes Node exercitam o menu com DOM simulado: alternância, Escape com retorno de foco, clique fora, seleção de link e mudança para desktop. Eles não substituem teste manual em navegador/leitor de tela nem a validação de conteúdo pela Luciana.
