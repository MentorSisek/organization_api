Инструкция по установке:

Перед установкой необходимо заполнить .env файл.

```bash
cp env.example .env
```

Генерация API ключа
```bash
make generate_api_key
```

## Провести миграцию
```bash
make migrateup
```

## Запустить сервер
```bash
make up
```

## Мок данные в БД
```bash
make mock
```
