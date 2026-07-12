class PriorityClassifier:
    def __init__(self):
        """

        """
        self.text = ""

    def classify(self,prompt):
        """

        Parameters
        ----------
        prompt

        Returns
        -------

        """
        self.text = prompt.lower()
        if "urgent" in self.text:
            return "Critical"

        if "today" in self.text:
            return "High"

        if "tomorrow" in self.text:
            return "Medium"

        return "Normal"