[app]

# Nome do aplicativo
title = MeuAppCamera

# Nome do pacote (sem espaços)
package.name = meuappcamera

# Nome do domínio reverso (único)
package.domain = org.simei

# Versão do app
version = 0.1

# Arquivo principal
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
source.exclude_dirs = bin,.buildozer

# Arquivo de entrada
main.py = main.py

# Ícone (opcional)
# icon.filename = %(source.dir)s/icon.png

# Orientação da tela
orientation = portrait

# Permissões necessárias
android.permissions = CAMERA,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# Requisitos de dependência
requirements = python3,kivy

# Modo de janela (True = app com bordas no desktop)
fullscreen = 1

# Modo de depuração
log_level = 2

# Arcos suportados
android.archs = armeabi-v7a, arm64-v8a

# Tema visual do Android
android.apptheme = @android:style/Theme.NoTitleBar

# Ativar AndroidX (recomendado)
android.enable_androidx = True

# Ativar armazenamento externo
android.allow_backup = True

# Ativar suporte a câmera
android.minapi = 21
android.sdk = 31
android.ndk = 25b

# Desativar verificação de setup.py
ignore_setup_py = True