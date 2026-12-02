
class LatinDropAgent:
    def __init__(self):
        self.name = "LATINEDROP AI"
        self.language = "ar"
        self.active = True

    def respond(self, message):
        message = message.strip()

        if not message:
            return "مرحباً! كيف يمكنني مساعدتك؟"

        if any(word in message for word in ["مرحبا", "السلام", "أهلا"]):
            return "مرحباً بك في LATINEDROP AI! كيف يمكنني مساعدتك؟"

        if "طلب" in message:
            return "يمكنني مساعدتك في متابعة الطلبات وإدارتها."

        if "محفظة" in message or "رصيد" in message:
            return "يمكنني مساعدتك في الاستفسارات المتعلقة بالمحفظة."

        if "مساعدة" in message:
            return "أنا مساعدك الذكي في LATINEDROP. أخبرني بما تحتاج."

        return "شكراً لتواصلك مع LATINEDROP AI. كيف يمكنني مساعدتك؟"


if __name__ == "__main__":
    agent = LatinDropAgent()
    print("LATINEDROP AI is ready!")
    while True:
        message = input("أنت: ")
        if message.lower() in ["exit", "quit"]:
            break
        print("LATINEDROP AI:", agent.respond(message))
