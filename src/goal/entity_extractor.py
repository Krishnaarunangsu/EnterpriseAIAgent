import re


class EntityExtractor:
    def __init__(self):
        """

        """
        def extract(self, prompt):
            """

            Parameters
            ----------
            self
            prompt

            Returns
            -------

            """
            entities =[]
            unit_match=re.findall(r"Unit[- ]?\d+", prompt)
            entities.extend(unit_match)
            return entities