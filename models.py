from database import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import ForeignKey
from sqlalchemy import String,Date,DateTime,DECIMAL
from datetime import datetime,date
from typing_extensions import List


class User(Base):
    __tablename__ = 'users'
    
    id:Mapped[int] = mapped_column(primary_key=True)
    fullname:Mapped[str] = mapped_column(String(100))
    username:Mapped[str] = mapped_column(String(100),unique=True)
    password:Mapped[str] = mapped_column(String(400))
    address:Mapped[str] = mapped_column(String(155),nullable=True)
    email:Mapped[str] = mapped_column(String(100),unique=True)
    birth_date:Mapped[date] = mapped_column(Date,nullable=True)
    
    created_at:Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)
    updated_at:Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
    
    profile:Mapped[List['Profile']] = relationship(back_populates='user')

class Profile(Base):
    
    __tablename__ = 'profile'
    
    id:Mapped[int] = mapped_column(primary_key=True)
    bio:Mapped[str] = mapped_column(String(500))
    address:Mapped[str] = mapped_column(String(100))
    
    user_id:Mapped[int] = mapped_column(ForeignKey('users.id'),unique=True)
    user:Mapped['User'] = relationship(back_populates='profile')
    
    books:Mapped[List['Book']] = relationship(back_populates='profile')


class Book(Base):
    
    __tablename__ = 'books'
    
    id:Mapped[int] = mapped_column(primary_key=True)
    title:Mapped[str] = mapped_column(String(100))
    description:Mapped[str] = mapped_column(String(500))
    
    is_active:Mapped[bool] = mapped_column()
    created_at:Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)
    updated_at:Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow,
                                                onupdate=datetime.utcnow)
    
    profile_id:Mapped[int] = mapped_column(ForeignKey('profile.id'))
    profile:Mapped['Profile'] = relationship(back_populates='books')


    
class Category(Base):
    __tablename__ = 'category'
    
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(String(100))
    is_active:Mapped[bool] = mapped_column(default=True)
    
    products:Mapped[List['Product']] = relationship(back_populates='category')



class Product(Base):
    
    __tablename__ = 'products'
    
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(String(100))
    description:Mapped[str] = mapped_column(String(1000))
    price:Mapped[int] = mapped_column()
    is_active:Mapped[bool] = mapped_column()
    created_at:Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)
    updated_at:Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow,
                                                onupdate=datetime.utcnow)
    
    
    category_id:Mapped[int] = mapped_column(ForeignKey('category.id'))
    category:Mapped['Category'] = relationship(back_populates='products')
    
    
    
    
# class Student(Base):
    
#     __tablename__ = 'student'
    
#     id:Mapped[int] = mapped_column(primary_key=True)
#     fullname:Mapped[str] = mapped_column(String(100))
#     birth_date:Mapped[date] = mapped_column(Date,nullable=True)
    
#     courses:Mapped['Student_Course'] = relationship(back_populates='student')
    
# class Course(Base):
    
#     __tablename__ = 'course'
    
#     id:Mapped[int] = mapped_column(primary_key=True)
#     name:Mapped[str] = mapped_column(String(100))
#     price:Mapped[int] = mapped_column(DECIMAL(10, 2))
    
#     students:Mapped['Student_Course'] = relationship(back_populates='course')
    
    
# class Student_Course(Base):
    
#     __tablename__ = "student_course"
    
#     id:Mapped[int] = mapped_column(primary_key=True)
#     student_id:Mapped[int] = mapped_column(ForeignKey('student.id'),primary_key=True)
#     course_id:Mapped[int] = mapped_column(ForeignKey('course.id'),primary_key=True)

#     student:Mapped['Student'] = relationship(back_populates='courses')
#     course:Mapped['Course'] = relationship(back_populates='student')


    
    
    
    
    
    