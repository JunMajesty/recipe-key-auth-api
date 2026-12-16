from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Item(db.Model):
    __tablename__ = "resources"
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column("key", db.String(120), nullable=False)
    def to_dict(self):
        return {"key": self.key, "id": self.id}
