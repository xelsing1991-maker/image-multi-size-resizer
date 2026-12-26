# Image Multi Size Resizer

[resize_images.py](resize_images.py) создаёт из одного изображения 13 PNG с именами для WooCommerce. Пример для карточки товара — `woocommerce-placeholder-300x300.png`.

## Установка

Python 3.10+ и [Pillow 9.1+](requirements.txt). Команды для PowerShell в Windows. Если скачали ZIP, распакуйте его и начните с `python -m venv .venv` в папке проекта.

```powershell
git clone https://github.com/xelsing1991-maker/image-multi-size-resizer.git
cd image-multi-size-resizer
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Пример

```powershell
.\.venv\Scripts\python.exe resize_images.py "input.png" "output"
```

Первый аргумент — путь к изображению, которое открывает Pillow. Второй — папка для PNG. Скрипт создаёт её при необходимости. При повторном запуске совпадающие имена **перезаписываются**.

| Варианты | Размеры в пикселях |
| --- | --- |
| Квадратные | 31×31, 71×71, 100×100, 120×120, 150×150, 300×300, 450×450, 600×600, 768×768, 1024×1024 |
| Горизонтальные | 520×387, 1200×450 |
| Вертикальный | 554×675 |

## Как изменить набор

Отредактируйте список `dimensions` в конце [resize_images.py](resize_images.py). Каждая пара задаёт ширину и высоту. Скрипт берёт исходник для каждого размера, применяет `Image.Resampling.LANCZOS` и сохраняет PNG с `optimize=True`.

Изображение растягивается до точного размера без обрезки и полей. Например, круг на квадратном исходнике станет овалом в варианте 1200×450. Для баннера с сохранением пропорций подготовьте отдельный исходник и оставьте в списке только нужный размер.
