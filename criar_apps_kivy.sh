#!/bin/bash

# Pasta modelo que você já tem
MODELO="/home/simei/meuapp_kivy"

# Lista de novos apps que você quer criar
APPS=("meuapp_camera" "meuapp_financas")

# Criar cada novo app
for APP in "${APPS[@]}"; do
    DESTINO="/home/simei/$APP"
    rm -rf "$DESTINO"
    cp -r "$MODELO" "$DESTINO"
    echo "🔁 Recriado: $APP"
done