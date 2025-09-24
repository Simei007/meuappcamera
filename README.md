# MeuAppCamera 📸

Aplicativo Android desenvolvido com [Kivy](https://kivy.org/) para capturar imagens usando a câmera do dispositivo. Ideal para testes de integração com hardware, aprendizado de desenvolvimento mobile com Python, ou como base para apps mais avançados.

---

## ✨ Funcionalidades

- Visualização da câmera em tempo real
- Botão para capturar imagem
- Salvamento automático como `captura.png` na raiz do app

---

## ⚙️ Requisitos

- Python 3.12
- Kivy
- Buildozer (usado via Docker)
- Android com câmera funcional

---

## 🐳 Compilação com Docker

Use a imagem que ignora permissões de root no Buildozer:

```bash
docker run --rm -v $PWD:/home/user/app -w /home/user/app qiruizheng/buildozer buildozer android debug

O APK será gerado na pasta bin/.

📲 Instalação no Android
- Transfira o APK gerado da pasta bin/ para o celular
- Ative Fontes desconhecidas nas configurações do Android
- Instale o APK
- Permita acesso à câmera e armazenamento ao abrir o app

🧪 Testes
- Verifique se a câmera abre corretamente
- Pressione o botão “Capturar”
- Confirme se o arquivo captura.png foi gerado

📁 Estrutura do projeto
meuapp_kivy/
├── main.py               # Código principal do app
├── buildozer.spec        # Configurações de build
├── .gitignore            # Arquivos ignorados pelo Git
├── README.md             # Este arquivo
├── bin/                  # APK gerado
├── .buildozer/           # Cache do Buildozer



🧑‍💻 Autor
Feito com por SIMEI007
GitHub: github.com/Simei007

📜 Licença
Este projeto está sob a licença MIT. Sinta-se livre para usar, modificar e distribuir.

---

Se quiser, posso te ajudar a adicionar imagens, GIFs de demonstração, ou até criar uma versão em inglês para alcance internacional. Quer que eu gere uma versão com imagens ou instruções visuais também?



---

Se quiser, posso te ajudar a adicionar imagens, GIFs de demonstração, ou até criar uma versão em inglês para alcance internacional. Quer que eu gere uma versão com imagens ou instruções visuais também?
