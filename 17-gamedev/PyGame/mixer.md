## Sons

*pygame.mixer.music* é para músicas de fundo, um único arquivo longo tocando por vez (trilha sonora). Ele faz streaming do arquivo em vez de carregar tudo na memória, então é ideal pra músicas que duram minutos. 
```
pygame.mixer.music.load("assets/audio/musica_masmorra.ogg")
pygame.mixer.music.play(loops=-1)  # -1 = loop infinito
pygame.mixer.music.set_volume(0.5)  # 0.0 a 1.0
pygame.mixer.music.stop()
```

*pygame.mixer.Sound* é para efeitos sonoros, sons curtos que podem tocar várias vezes, inclusive simultaneamente. O som inteiro é carregado na memória.
```
som_moeda = pygame.mixer.Sound("assets/audio/moeda.wav")
som_moeda.set_volume(0.8)

# em algum ponto do gameplay:
som_moeda.play()
```

**Atenção sobre pygbag/assincronidade**
Carregar arquivos de áudio (e imagens) em um navegador é uma operação que pode ser assíncrona por baixo dos panos, e o pygbag lida com isso de um jeito meio peculiar, geralmente funciona melhor se você:
— Carregar os sons/músicas antes de entrar no loop principal (numa fase de "loading"), evitando load() chamado no meio do jogo a cada  troca de fase.
— Evitar depender de callbacks de término de música de forma síncrona, já que no navegador o timing pode variar.
