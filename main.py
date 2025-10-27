from news_analyzer import *
import sys
import argparse


def main():
    """Главная функция приложения"""

    parser = argparse.ArgumentParser(
        description='Анализ CSV-файла с новостями и генерация отчета',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        'filepath',
        type=str
    )

    args = parser.parse_args()

    analyzer = NewsAnalyzer(args.filepath)

    print(f"\n🔍 Чтение файла: {args.filepath}")

    if not analyzer.read_csv():
        sys.exit(1)

    print(f"✅ Файл успешно прочитан\n")

    report = analyzer.generate_report()
    print(report)


if __name__ == "__main__":
    main()
