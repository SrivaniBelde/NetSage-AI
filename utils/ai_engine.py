class AIEngine:

    @staticmethod
    def explanation(result):

        return f"""
AI Diagnosis Report

Root Cause:
{result['Root Cause']}

OSI Layer:
{result['OSI']}

Confidence:
{result['Confidence']}

Evidence:
{result['Evidence']}

Next Command:
{result['Next Command']}

Recommended Fix:
{result['Fix']}
"""