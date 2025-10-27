"""
Консольное приложение для анализа файла с новостями
"""

import csv
from collections import defaultdict
from typing import List, Dict, Tuple
from datetime import datetime


class NewsAnalyzer:
    """Класс для анализа новостных данных из CSV-файла"""

    def __init__(self, filepath: str):
        """
        Инициализация анализатора

        Args:
            filepath: path to CSV-file
        """
        self.filepath = filepath
        self.news_data = []

    def read_csv(self) -> bool:
        """Чтение данных из CSV-файла"""
        try:
            with open(self.filepath, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)

                required_columns = {'id', 'title', 'category', 'views', 'publication_date'}
                if not required_columns.issubset(set(reader.fieldnames)):
                    print(f"❌ Ошибка: CSV-файл должен содержать колонки: {required_columns}")
                    return False

                for row in reader:
                    try:
                        news_item = {
                            'id': row['id'].strip(),
                            'title': row['title'].strip(),
                            'category': row['category'].strip(),
                            'views': int(row['views']),
                            'publication_date': datetime.strptime(row['publication_date'].strip(), '%Y-%m-%d')
                        }
                        self.news_data.append(news_item)
                    except ValueError as e:
                        print(f"⚠️  Предупреждение: Пропущена строка с некорректными данными: {e}")
                        continue

            return True

        except FileNotFoundError:
            print(f"❌ Ошибка: Файл '{self.filepath}' не найден")
            return False
        except Exception as e:
            print(f"❌ Ошибка при чтении файла: {e}")
            return False

    def get_total_count(self) -> int:
        """Получить общее количество новостей"""
        return len(self.news_data)

    def get_most_viewed_news(self) -> Tuple[str, int]:
        """Найти новость с максимальным количеством просмотров"""
        if not self.news_data:
            return "Нет данных", 0

        max_news = max(self.news_data, key=lambda x: x['views'])
        return max_news['title'], max_news['views']

    def get_category_statistics(self) -> List[Tuple[str, int]]:
        """Получить статистику по категориям"""
        category_count = defaultdict(int)

        for news in self.news_data:
            category_count[news['category']] += 1

        sorted_categories = sorted(category_count.items(), key=lambda x: x[1], reverse=True)
        return sorted_categories

    def get_average_views(self) -> float:
        """Вычислить среднее количество просмотров"""
        if not self.news_data:
            return 0.0

        total_views = sum(news['views'] for news in self.news_data)
        return total_views / len(self.news_data)

    def generate_report(self) -> str:
        """Сгенерировать полный текстовый отчет"""
        report_lines = ["=" * 80, "📊 ОТЧЕТ ПО АНАЛИЗУ НОВОСТЕЙ", "=" * 80, ""]

        # 1. Общее количество новостей
        total_count = self.get_total_count()
        report_lines.append(f"📰 Общее количество новостей: {total_count}")
        report_lines.append("")

        if total_count == 0:
            report_lines.append("⚠️  Нет данных для анализа")
            return "\n".join(report_lines)

        # 2. Новость с максимальным количеством просмотров
        most_viewed_title, most_viewed_count = self.get_most_viewed_news()
        report_lines.append("🔥 Новость с максимальным количеством просмотров:")
        report_lines.append(f"   Заголовок: {most_viewed_title}")
        report_lines.append(f"   Просмотров: {most_viewed_count:,}")
        report_lines.append("")

        # 3. Количество новостей по категориям
        category_stats = self.get_category_statistics()
        report_lines.append("📂 Количество новостей по категориям (отсортировано по убыванию):")
        for i, (category, count) in enumerate(category_stats, 1):
            percentage = (count / total_count) * 100
            report_lines.append(f"   {i}. {category:.<40} {count:>5} ({percentage:>5.1f}%)")
        report_lines.append("")

        # 4. Среднее количество просмотров
        avg_views = self.get_average_views()
        report_lines.append(f"📈 Среднее количество просмотров на новость: {avg_views:,.2f}")
        report_lines.append("")

        report_lines.append("=" * 80)
        report_lines.append(f"✅ Анализ завершен успешно")
        report_lines.append("=" * 80)

        return "\n".join(report_lines)
