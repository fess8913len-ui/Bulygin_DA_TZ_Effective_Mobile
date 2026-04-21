# Effective Mobile DevOps Тестовое задание

## Описание проекта

Проект представляет собой веб-приложение с обратным проксированием. Backend на Python обрабатывает запросы, а Nginx выступает в роли reverse proxy, маршрутизируя трафик между клиентом и бэкендом. Проверка работы Nginx вынесена на отдельный порт.

### Запуск проекта.
1. Склонировать репоpиторий.
```bash
git clone git@github.com:fess8913len-ui/Bulygin_DA_TZ_Effective_Mobile.git
cd Bulygin_DA_TZ_Effective_Mobile
```
2. Настроить окружение

```bash
cp .env.example .env
```
Отредактируйте .env при необходимости:


Основные параметры:

NGINX_BACKEND_PORT - порт, на котором приложение будет доступно (по умолчанию: 80)
NGINX_HEALTH_PORT - порт для сбора статистики и проверки работы Nginx
NGINX_IMAGE - версия образа Nginx
PYTHON_IMAGE - версия образа Python
BACKEND_PORT - внутренний порт бэкенда (не менять без изменения app.py)

3. Запуск проекта

```bash
docker compose up -d
```


4. Проверка работоспособности 
Проверка основного эндпоинта
```bash
curl http://localhost
```
Ожидаемый ответ Hello from Effective Mobile!

Проверка healthcheck эндпоинта
```bash
curl http://localhost/health
```
Ожидаемый ответ: {"status": "healthy"}

Проверка работы Nginx (healthcheck)
```bash
curl -o /dev/null -s -w "%{http_code}\n" http://192.168.30.153:8083/nginx_health
```
Ожидаемый ответ 200.
И получение статуса
```bash
curl http://192.168.30.153:8083/nginx_status
```
4. Структура проекта

Bulygin_DA_TZ_Effective_Mobile/
├── backend/
│   ├── Dockerfile          # Сборка Python бэкенда
│   └── app.py              # HTTP сервер на Python
├── nginx/
│   ├── nginx.conf          # Основной конфиг Nginx
│   └── conf.d/
│       └── myapp.conf    # Конфиг проксирования
├── .env.example            # Шаблон переменных окружения
├── .env                    # Реальные переменные (не в git)
├── .gitignore              # Игнорируемые файлы
├── docker-compose.yml      # Docker Compose конфигурация
└── README.md               # Документация

5. Принцип работы
Docker слушает порты, указанные в .env, и перенаправляет их в контейнер с Nginx. Nginx в зависимости от порта либо обслуживает сам два эндпоинта (статистику и проверку работы), либо проксирует их через внутреннюю сеть Docker в контейнер с веб-приложением.