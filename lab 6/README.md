# Прогнозування ціни будинку (Ames Housing)

Потрібен Python 3.11 або новіший. Усі команди виконуються з каталогу проєкту.

## Встановлення

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Для Windows: `.venv\Scripts\activate`.

## Дані

Якщо є файл `data/train.csv` (Kaggle, House Prices), використовується він. Інакше набір `house_prices` завантажується з OpenML.

## Навчання

```bash
python -m src.pipeline.trainer
```

Артефакти зберігаються в `artifacts/v1/`, графіки в `docs/`. Після навчання артефакти перевіряються в окремому процесі.

## Аналіз даних

Відкрийте `notebooks/01_eda.ipynb` у Jupyter або VS Code.

## Запуск сервісу

```bash
uvicorn src.api.app:app --reload
```

Документація: http://127.0.0.1:8000/docs

## Тестування

Спочатку навчіть модель, потім:

```bash
pytest
```

## Додавання нової моделі або масштабування

1. Створіть новий файл з класом-нащадком `ModelStrategy` або `ScalingStrategy` і реалізуйте метод `build`.
2. Додайте запис у `models` або `scalers` у `configs/config.yaml`.
3. Додайте експеримент у `extra_experiments`.

Наприклад, файл `src/models/lasso.py`:

```python
from sklearn.linear_model import Lasso

from src.models.base import ModelStrategy


class LassoModel(ModelStrategy):
    def build(self):
        return Lasso(**self.params)
```

Записи в `configs/config.yaml`:

```yaml
models:
  lasso:
    class: src.models.lasso.LassoModel
    params: {alpha: 10.0}

extra_experiments:
  - {name: lasso, model: lasso, scaler: standard, k: 15, derived: true}
```
