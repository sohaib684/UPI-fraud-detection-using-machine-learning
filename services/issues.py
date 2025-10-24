from services.feedback import Feedback
class Issues:
    @staticmethod
    def reportIssues():
        username = input("Username: ")
        issues_data = input("If you have an issues face to give a report\nReporting...\n")
        Feedback.feedbackMessage(issues_data,username)
    