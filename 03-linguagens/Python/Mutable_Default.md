```
def __init__(self, x, y, itens=None):
    ...
    self.itens = itens if itens else []
```
Aqui o valor padrão do parâmetro é None (um valor imutável, seguro de compartilhar), e só dentro do __init__ — que roda uma vez por objeto criado — é que se decide: "se itens foi passado, usa ele; senão, cria uma lista nova.

Isso é correto, passar itens=[] como parâmetro é errado!
