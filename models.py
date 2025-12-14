from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Student(Base):
    """Модель данных для хранения информации о студентах."""
    
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    last_name = Column(String, nullable=False, comment='Фамилия')
    first_name = Column(String, nullable=False, comment='Имя')
    faculty = Column(String, nullable=False, comment='Факультет')
    course = Column(String, nullable=False, comment='Курс')
    grade = Column(Integer, nullable=False, comment='Оценка')
    
    def __repr__(self):
        return f"<Student(id={self.id}, last_name='{self.last_name}', first_name='{self.first_name}', faculty='{self.faculty}', course='{self.course}', grade={self.grade})>"

