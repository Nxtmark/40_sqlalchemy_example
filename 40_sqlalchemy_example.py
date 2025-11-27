from sqlalchemy import create_engine,Column,Integer,String
from sqlalchemy.orm import declarative_base,sessionmaker
Base=declarative_base()
class User(Base):
    __tablename__='users'
    id=Column(Integer,primary_key=True)
    name=Column(String)
engine=create_engine('sqlite:///db.sqlite')
Base.metadata.create_all(engine)
Session=sessionmaker(bind=engine)
s=Session()
s.add(User(name='abc'))
s.commit()
print(list(s.query(User)))