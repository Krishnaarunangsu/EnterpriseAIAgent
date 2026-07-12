from goal.intent_classifier import IntentClassifier
from goal.entity_extractor import EntityExtractor
from goal.priority_classifier import PriorityClassifier
from goal.department_classifier import DepartmentClassifier
from goal.goal_models import Goal

class GoalInterpreter:
    def __init__(self):
        """
        Constructor
        """
        self.intent = IntentClassifier()

        self.entity = EntityExtractor()

        self.priority = PriorityClassifier()

        self.department = DepartmentClassifier()

    def paese(self, prompt:  str):
        """

        Parameters
        ----------
        prompt

        Returns
        -------

        """
        intent = self.intent.classify(prompt)

        entities = self.entity.extract(prompt)

        priority = self.priority.classify(prompt)

        department = self.department.classify(intent)

        return Goal(
            user_request=prompt,
            business_goal=intent["goal"],
            intent=intent["intent"],
            department=department,
            priority=priority,
            entities=entities,
            required_tools=intent["tools"],
            confidence=intent["confidence"]
        )
