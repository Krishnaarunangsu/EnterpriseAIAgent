class DepartmentClassifier:
    def __init__(self):
        """

        """

    def classify(self, intent):
        """

        Parameters
        ----------
        intent

        Returns
        -------

        """
        mapping = {

            "GenerateReport": "Operations",

            "WeatherLookup": "Operations",

            "Procurement": "Supply Chain",

            "Invoice": "Finance"

        }

        return mapping.get(intent["intent"], "General")