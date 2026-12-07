import os
from PIL import Image, ImageFilter

def resize_and_save_images(input_path, output_path, dimensions):
    # Загрузка исходного изображения
    try:
        image = Image.open(input_path)
    except Exception as e:
        print(f"Ошибка при загрузке изображения: {e}")
        return

    # Проверка существования выходной директории
    os.makedirs(output_path, exist_ok=True)

    # Цикл по каждому размеру и сохранение измененного изображения
    for width, height in dimensions:
        try:
            resized_image = image.resize((width, height), Image.Resampling.LANCZOS)
            filename = f'woocommerce-placeholder-{width}x{height}.png'
            output_file_path = os.path.join(output_path, filename)
            resized_image.save(output_file_path, format='PNG', optimize=True)
            print(f"Сохранено: {output_file_path}")
        except Exception as e:
            print(f"Ошибка при изменении размера {width}x{height}: {e}")

# Основной блок
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description='Создание PNG заданных размеров')
    parser.add_argument('input_path')
    parser.add_argument('output_path')
    args = parser.parse_args()
    input_path = args.input_path
    output_path = args.output_path

    # Список размеров
    dimensions = [
        (31, 31), (71, 71), (100, 100), (120, 120), (150, 150),
        (300, 300), (450, 450), (520, 387), (554, 675), (600, 600),
        (768, 768), (1024, 1024), (1200, 450)
    ]

    # Вызов функции для изменения размера и сохранения изображений
    resize_and_save_images(input_path, output_path, dimensions)
