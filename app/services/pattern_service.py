from app.models.models import UserHistory, db
import json

class PatternService:
    @staticmethod
    def log_action(user_id, action_type, details):
        history = UserHistory(user_id=user_id, action_type=action_type, details=json.dumps(details))
        db.session.add(history)
        db.session.commit()

    @staticmethod
    def detect_trends(user_id):
        histories = UserHistory.query.filter_by(user_id=user_id).order_by(UserHistory.timestamp.desc()).limit(20).all()
        organs = {}
        for h in histories:
            details = json.loads(h.details)
            if 'primary_organ' in details:
                o = details['primary_organ']
                organs[o] = organs.get(o, 0) + 1

        trends = []
        for organ, count in organs.items():
            if count > 5:
                trends.append(f"Recurring interest in {organ} toxicity. Suggest reviewing recent pharmacopoeia updates for {organ} inhibitors.")

        return trends
