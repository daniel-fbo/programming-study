Um pygame.Rect é só um retângulo definido por posição + tamanho: (x, y, largura, altura). Ele tem várias propriedades derivadas que você pode ler/escrever: .x, .y, .left, .right, .top, .bottom, .center, .topleft, etc. — todas elas são "views" diferentes do mesmo retângulo.

```
novo_rect = rect.clamp(outro_rect)   # retorna um NOVO Rect, não modifica o original
rect.clamp_ip(outro_rect)             # modifica o próprio rect "in place", retorna None
```
