@echo off
title BC Tech Support - WhatsApp Tunnel (ngrok)
echo Starting ngrok HTTPS tunnel to port 5050...
echo Copy the https://....ngrok-free.app URL below and add /webhook
echo Paste it into Meta Developer Portal -> WhatsApp -> Configuration -> Webhook
echo.
ngrok http 5050
pause
