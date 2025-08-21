from peewee import SqliteDatabase, Model, CharField, FloatField, DateField, IntegerField

db = SqliteDatabase('db.db')

class Weather(Model):
    city = CharField(max_length=15)
    date = CharField(max_length=15)
    pressure = FloatField()
    humidity = IntegerField()
    temp = FloatField()
    icon = CharField(max_length=10)
    description = CharField(max_length=20)
    
    class Meta:
        database = db
        db_table = 'weather'
        
Weather.create_table()