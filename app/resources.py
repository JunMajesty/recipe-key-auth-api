"""Resources. Paths match upstream; pagination + validation added."""
from flask import request
from flask_restful import Resource
from .db import db, Item

def payload():
    d = request.get_json(silent=True) or {}
    return d if isinstance(d, dict) else {}

class ItemCountResource(Resource):
    def get(self): return {"count": db.session.query(Item).count()}, 200

class ItemListResource(Resource):
    def get(self):
        try:
            limit = int(request.args.get("limit", 100)); offset = int(request.args.get("offset", 0))
        except ValueError:
            return {"message": "invalid pagination"}, 422
        if limit < 1 or limit > 1000 or offset < 0:
            return {"message": "invalid pagination"}, 422
        rows = db.session.query(Item).order_by(Item.id.desc()).limit(limit).offset(offset).all()
        return [r.to_dict() for r in rows], 200
    def post(self):
        d = payload()
        if not d: return {"message": "empty payload"}, 422
        obj = Item(**{k: v for k, v in d.items() if k != "id"})
        db.session.add(obj); db.session.commit()
        return obj.to_dict(), 201

class ItemResource(Resource):
    def get(self, id):
        o = db.session.get(Item, id)
        return (o.to_dict(), 200) if o else ({"message": "Not found"}, 404)
    def put(self, id):
        o = db.session.get(Item, id)
        if not o: return {"message": "Not found"}, 404
        for k, v in payload().items():
            if k != "id" and hasattr(o, k): setattr(o, k, v)
        db.session.commit(); return o.to_dict(), 200
    def delete(self, id):
        o = db.session.get(Item, id)
        if not o: return {"message": "Not found"}, 404
        db.session.delete(o); db.session.commit(); return {}, 204
