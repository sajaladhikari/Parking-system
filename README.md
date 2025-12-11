# Django Starter Project with `uv`
## Sync uv packages / Update packages

```bash
uv sync
```
## Activate Virtual env
### For Mac/Linux
```bash
source .venv/bin/activate
```

### For windows

```bash
.venv\Scripts\activate
```


## To startproject

```bash
python manage.py runserver
```
if you want to run server in specific port and run in network run
```bash
python manage.py runserver 0.0.0.0:8001
```

>>> Note: run migrations file if migrations file doesn't exists
## Command
```bash
# for makemigrations
python manage.py makemigrations

# for migrate migrations
python manage.py migrate

```


