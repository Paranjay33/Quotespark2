from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import random

quotes = [
    "Your future is created by what you do today, not tomorrow.",
    "Success doesnt come from what you do occasionally, it comes from what you do consistently.",
    "Dont watch the clock; do what it does. Keep going.",
    "The harder you work for something, the greater you'll feel when you achieve it.",
    "Small progress is still progress.",
    "Opportunities don't happen, you create them.",
    "Do something today that your future self will thank you for.",
    "Believe you can and you're halfway there.",
    "Difficult roads often lead to beautiful destinations.",
    "Success usually comes to those who are too busy to be looking for it."
]

class ActionGiveQuote(Action):

    def name(self) -> Text:
        return "action_give_quote"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        quote = random.choice(quotes)
        dispatcher.utter_message(text=quote)

        return []