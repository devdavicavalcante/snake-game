# Snake Game em Python 🐍

Um jogo clássico da cobrinha (Snake) desenvolvido em **Python** usando a biblioteca **Pygame**.

---

## 🎮 Funcionalidades

- Cobra verde e maçã vermelha 🍎  
- Score exibido na tela  
- Menu inicial e menu ao morrer  
- Controle por **WASD** ou **Setas**  
- Reinício automático do jogo após morrer  

---

## 🛠 Pré-requisitos

Antes de rodar o jogo, você precisa ter:

- **Python 3** instalado: [Download Python](https://www.python.org/downloads/)
- Biblioteca **Pygame** instalada: [Pygame](https://www.pygame.org/wiki/GettingStarted)
- Para instalar o **Pygame** use no terminal:

```
pip install pygame
```
---
# 🕹 Como jogar
**1**. Inicie o jogo com o comando:
```
python snake.py
```
**2**. No menu inicial, pressione **ENTER** para começar.

**3**. Controles:
| Teclas | Movimento |
| ------ | --------- |
| W / ↑  | Subir     |
| S / ↓  | Descer    |
| A / ←  | Esquerda  |
| D / →  | Direita   |

**4**. Objetivo: Comer a maçã vermelha sem bater nas bordas ou no próprio corpo da cobra.

**5**. Sempre que morrer, o menu será exibido novamente e o score será resetado.

---
# 📸 Imagens do Jogo
### 🎮 Menu do Jogo
![Menu do Snake Game](images/snake_screenshot_menu.png)

### 🐍 Imagem do Jogo
![Gameplay do Snake Game](images/snake_screenshot.png)


---
# 📂 Estrutura do projeto

```
snake/
├─ snake.py             # Código principal do jogo
├─ README.md            # Este arquivo
└─ images/              # Pasta opcional para screenshots
   └─ snake_screenshot_menu.png
   └─ snake_screenshot.png
```
---
# 🚀 Como contribuir
**1**. Faça um Fork deste repositório.

**2**. Crie uma branch para sua feature:
```
git checkout -b minha-feature
```
**3**. Faça suas alterações e commit:
```
git add .
git commit -m "nome-exemplo"
```
**4**. Envie para o seu repositório forked:
```
git push origin minha-feature
```
**5**. Abra um Pull Request neste repositório principal.

---
# 📝 Licença
Este projeto é open-source. Sinta-se à vontade para usar e modificar.