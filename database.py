import csv
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker, Session
from models import Base, Student


class StudentDatabase:
    """Класс для выполнения операций INSERT и SELECT с моделью данных Student."""
    
    def __init__(self, database_url: str = "sqlite:///students.db"):
        """
        Инициализация подключения к базе данных.
        
        Args:
            database_url: URL подключения к базе данных (по умолчанию SQLite)
        """
        self.engine = create_engine(database_url, echo=False)
        self.SessionLocal = sessionmaker(bind=self.engine)
        self.session: Session = None
    
    def create_tables(self):
        """Создание таблиц в базе данных."""
        Base.metadata.create_all(self.engine)
    
    def get_session(self) -> Session:
        """Получение сессии базы данных."""
        if self.session is None:
            self.session = self.SessionLocal()
        return self.session
    
    def close_session(self):
        """Закрытие сессии базы данных."""
        if self.session:
            self.session.close()
            self.session = None
    
    def insert_student(self, last_name: str, first_name: str, faculty: str, 
                      course: str, grade: int) -> Student:
        """
        Метод INSERT для добавления одного студента.
        
        Args:
            last_name: Фамилия студента
            first_name: Имя студента
            faculty: Название факультета
            course: Название курса
            grade: Оценка
            
        Returns:
            Объект Student
        """
        session = self.get_session()
        student = Student(
            last_name=last_name,
            first_name=first_name,
            faculty=faculty,
            course=course,
            grade=grade
        )
        session.add(student)
        session.commit()
        return student
    
    def select_all(self) -> list[Student]:
        """
        Метод SELECT для получения всех записей.
        
        Returns:
            Список всех объектов Student
        """
        session = self.get_session()
        students = session.query(Student).all()
        return students
    
    def load_from_csv(self, csv_file_path: str = "students.csv"):
        """
        Метод для заполнения модели данными из файла students.csv.
        
        Args:
            csv_file_path: Путь к CSV файлу
        """
        session = self.get_session()
        
        try:
            with open(csv_file_path, 'r', encoding='utf-8') as file:
                csv_reader = csv.DictReader(file)
                
                for row in csv_reader:
                    student = Student(
                        last_name=row['Фамилия'],
                        first_name=row['Имя'],
                        faculty=row['Факультет'],
                        course=row['Курс'],
                        grade=int(row['Оценка'])
                    )
                    session.add(student)
            
            session.commit()
            print(f"Данные успешно загружены из {csv_file_path}")
        except FileNotFoundError:
            print(f"Ошибка: файл {csv_file_path} не найден")
            session.rollback()
        except Exception as e:
            print(f"Ошибка при загрузке данных: {e}")
            session.rollback()
    
    def get_students_by_faculty(self, faculty_name: str) -> list[Student]:
        """
        Получение списка студентов по названию факультета.
        
        Args:
            faculty_name: Название факультета
            
        Returns:
            Список объектов Student
        """
        session = self.get_session()
        students = session.query(Student).filter(
            Student.faculty == faculty_name
        ).all()
        return students
    
    def get_unique_courses(self) -> list[str]:
        """
        Получение списка уникальных курсов.
        
        Returns:
            Список уникальных названий курсов
        """
        session = self.get_session()
        courses = session.query(Student.course).distinct().all()
        return [course[0] for course in courses]
    
    def get_average_grade_by_faculty(self, faculty_name: str) -> float:
        """
        Получение среднего балла по факультету.
        
        Args:
            faculty_name: Название факультета
            
        Returns:
            Средний балл (float) или None, если студентов на факультете нет
        """
        session = self.get_session()
        result = session.query(func.avg(Student.grade)).filter(
            Student.faculty == faculty_name
        ).scalar()
        return result if result is not None else 0.0
    
    def get_students_by_course_with_low_grade(self, course_name: str, 
                                              max_grade: int = 30) -> list[Student]:
        """
        Получение списка студентов по выбранному курсу с оценкой ниже указанной.
        
        Args:
            course_name: Название курса
            max_grade: Максимальная оценка (по умолчанию 30)
            
        Returns:
            Список объектов Student с оценкой ниже max_grade
        """
        session = self.get_session()
        students = session.query(Student).filter(
            Student.course == course_name,
            Student.grade < max_grade
        ).all()
        return students

