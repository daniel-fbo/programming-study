### Mudar Tamanho Png

Usando no terminal mesmo, para mudar o tamanho de um png, há 3 formas principais:

— ```magick sky.png 800x300 resultado.png```
Ele mantém a proporção, sem esticar, calculando o maior tamanho possível que caiba na nova caixa.

— ```magick sky.png -resize 800x300! resultado.png```
O ! ignora a proporção original, distorcendo.

— ```magick sky.png -resize 800x300^ -gravity center -extent 800x300 resultado.png```
O ^ redimensiona para cobrir a área, e o -extent corta o excesso.
