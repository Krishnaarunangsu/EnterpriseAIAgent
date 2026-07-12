class IntentClassifier:
    def __init__(self):
        """
        IntentClassifier class
        """
        self.text=""

    def classify(self,prompt ):
        """

        Parameters
        ----------
        prompt

        Returns
        -------

        """
        self.text = prompt.lower()
        if "outage" in self.text:
            return {
                "intent": "GenerateReport",
                "goal": "Generate Outage Report",
                "tools": ["SQL", "LLM", "PowerPoint", "Email"],
                "confidence": 0.97
            }

        if "weather" in self.text:
            return {
                "intent": "WeatherLookup",
                "goal": "Retrieve Weather",
                "tools": ["WeatherAPI"],
                "confidence": 0.95
            }

        return {
            "intent": "GeneralQuestion",
            "goal": "Answer User Query",
            "tools": ["LLM"],
            "confidence": 0.75
        }