"""
Пример использования класса StudentDatabase для работы с данными студентов.
"""

from database import StudentDatabase


def main():
    """Основная функция для демонстрации функциональности."""
    
    # Создание экземпляра базы данных
    db = StudentDatabase()
    
    # Создание таблиц
    print("Создание таблиц в базе данных...")
    db.create_tables()
    print("Таблицы созданы успешно.\n")
    
    # Загрузка данных из CSV файла
    print("Загрузка данных из students.csv...")
    db.load_from_csv("students.csv")
    print()
    
    # Получение всех записей
    print("=" * 60)
    print("1. Получение всех записей (первые 5):")
    print("=" * 60)
    all_students = db.select_all()
    for student in all_students[:5]:
        print(f"  {student}")
    print(f"  ... всего записей: {len(all_students)}\n")
    
    # Получение списка студентов по названию факультета
    print("=" * 60)
    print("2. Получение списка студентов по факультету 'АВТФ':")
    print("=" * 60)
    students_avtf = db.get_students_by_faculty("АВТФ")
    print(f"  Найдено студентов: {len(students_avtf)}")
    for student in students_avtf[:5]:
        print(f"  {student.last_name} {student.first_name}, {student.course}, оценка: {student.grade}")
    if len(students_avtf) > 5:
        print(f"  ... и еще {len(students_avtf) - 5} записей\n")
    else:
        print()
    
    # Получение списка уникальных курсов
    print("=" * 60)
    print("3. Получение списка уникальных курсов:")
    print("=" * 60)
    unique_courses = db.get_unique_courses()
    print(f"  Найдено уникальных курсов: {len(unique_courses)}")
    for course in sorted(unique_courses):
        print(f"  - {course}")
    print()
    
    # Получение среднего балла по факультету
    print("=" * 60)
    print("4. Получение среднего балла по факультету:")
    print("=" * 60)
    faculties = ["АВТФ", "ФПМИ", "ФЛА", "РЭФ", "ФТФ"]
    for faculty in faculties:
        avg_grade = db.get_average_grade_by_faculty(faculty)
        print(f"  {faculty}: {avg_grade:.2f}")
    print()
    
    # Опциональное задание: получение студентов по курсу с оценкой ниже 30
    print("=" * 60)
    print("5. Получение студентов по курсу 'Мат. Анализ' с оценкой ниже 30:")
    print("=" * 60)
    low_grade_students = db.get_students_by_course_with_low_grade("Мат. Анализ", 30)
    print(f"  Найдено студентов: {len(low_grade_students)}")
    for student in low_grade_students:
        print(f"  {student.last_name} {student.first_name}, факультет: {student.faculty}, оценка: {student.grade}")
    print()
    
    # Закрытие сессии
    db.close_session()
    print("Работа с базой данных завершена.")


if __name__ == "__main__":
    main()

