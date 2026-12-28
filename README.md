# Agente de IA con Docker: Hermes Agent

Archivos del video de **Codadry**: [Hermes Agent con Docker: puse una IA a trabajar 24/7 en mi servidor](https://youtu.be/vRPyIKLUrbM)

Instala Hermes Agent con Docker y dale tres trabajos por Telegram:

1. Avisarte cuando se cae tu página web, con un script de Python.
2. Revisar tu servidor y explicarte cómo está.
3. Resumir un Excel y agregarle una gráfica.

## Qué necesitas

- Docker con Docker Compose
- Un bot de Telegram, creado con [@BotFather](https://t.me/BotFather)
- Tu ID numérico de Telegram
- Una clave de [OpenRouter](https://openrouter.ai)

## Archivos

| Archivo | Para qué sirve |
| --- | --- |
| `compose.yaml` | Enciende Hermes Agent y una página de prueba |
| `env-ejemplo.txt` | Ejemplo de tus claves. Cópialo como `.env` |
| `comandos.txt` | Todos los comandos del video, en orden |
| `scripts/vigilante.py` | Revisa tu página y avisa si se cae |
| `ventas-ejemplo.xlsx` | Excel de prueba para el tercer trabajo |

## Instalación

**1. Crea tu archivo de claves**

En Windows:

```
copy env-ejemplo.txt .env
```

En Linux o Mac:

```
cp env-ejemplo.txt .env
```

Abre `.env` y escribe tu token de Telegram, tu ID y tu clave de OpenRouter.

**2. Enciende los contenedores**

```
docker compose up -d
```

**3. Elige el modelo gratuito**

```
docker compose exec -u hermes hermes hermes config set model.provider openrouter
docker compose exec -u hermes hermes hermes config set model.default nvidia/nemotron-3.5-super-vl:free
```

Los modelos gratuitos pueden cambiar o saturarse. En `comandos.txt` hay otra opción.

**4. Crea el vigilante**

```
docker compose exec -u hermes hermes hermes cron create "every 1m" --no-agent --script vigilante.py --deliver telegram --no-wrap-response --name vigilante
```

**5. Prueba la alerta**

```
docker stop mi-web
```

En cerca de un minuto te llega el aviso a Telegram. Para encenderla otra vez:

```
docker start mi-web
```

Para vigilar tu propia página, cambia la dirección en `scripts/vigilante.py`.

## Si algo falla

```
docker compose logs hermes
```

## Seguridad

- **No subas tu archivo `.env`** a GitHub ni lo compartas: contiene tus claves.
- No mandes datos privados a un modelo gratuito.

## Codadry

- YouTube: [Suscríbete](https://bit.ly/3yVlJyd)
- Sitio web: [codadry.com](https://codadry.com)
- Facebook: [codadry](https://www.facebook.com/codadry)

Hermes Agent es un proyecto de [Nous Research](https://github.com/NousResearch/hermes-agent). Este repositorio solo contiene los archivos del video.
