from qa.models import FAQ


def run():
    data = [
        {
            "question": "What should I do immediately after a car accident in Texas?",
            "answer": "First, make sure you and everyone involved are safe and call 911 to report the accident. Seek medical attention right away, even if you feel fine. Exchange information with the other driver, take photos of the scene, and avoid admitting fault. It’s also important to contact a personal injury attorney before speaking with insurance companies so your rights are protected from the start.",
            "category": "Car Accidents",
        },
        {
            "question": "How long do I have to file a personal injury claim in Texas?",
            "answer": "In most cases, Texas law allows two years from the date of the injury to file a personal injury lawsuit. This time limit is called the statute of limitations. Missing this deadline usually means losing your right to recover compensation, so it’s important to speak with an attorney as soon as possible.",
            "category": "Deadlines",
        },
        {
            "question": "Can I still get compensation if I was partially at fault for the accident?",
            "answer": "Yes, Texas follows a modified comparative negligence rule. This means you can recover damages as long as you are not more than 50% at fault. However, your compensation will be reduced by your percentage of fault. For example, if you are 20% at fault, your final compensation is reduced by 20%.",
            "category": "Liability",
        },
        {
            "question": "What types of damages can I recover in a personal injury case?",
            "answer": "You may be eligible to recover economic damages such as medical bills, lost wages, and property damage. You may also recover non-economic damages like pain and suffering, emotional distress, and loss of enjoyment of life. In rare cases, punitive damages may be awarded if the defendant acted with extreme negligence or misconduct.",
            "category": "Compensation",
        },
        {
            "question": "Do I need to go to court to resolve my personal injury case?",
            "answer": "Most personal injury cases settle outside of court through negotiations with the insurance company. However, if a fair settlement cannot be reached, your attorney may recommend filing a lawsuit and taking the case to trial. Preparing every case as if it will go to trial often leads to stronger settlements.",
            "category": "Legal Process",
        },
        {
            "question": "How much does it cost to hire a personal injury lawyer?",
            "answer": "Personal injury firms like Zinda Law Group typically work on a contingency fee basis. This means you do not pay any upfront legal fees. The attorney only gets paid if they win your case, usually as a percentage of the final settlement or verdict.",
            "category": "Legal Fees",
        },
        {
            "question": "What if the at-fault driver does not have insurance?",
            "answer": "If the at-fault driver is uninsured or underinsured, you may still be able to recover compensation through your own uninsured/underinsured motorist (UM/UIM) coverage. An attorney can also investigate whether other parties may share liability for your injuries.",
            "category": "Insurance",
        },
        {
            "question": "How long does a typical personal injury case take?",
            "answer": "The timeline varies depending on the complexity of the case, the severity of injuries, and whether the case settles or goes to trial. Some cases resolve in a few months, while others may take a year or more. Your attorney can provide a more accurate estimate after reviewing the details of your case.",
            "category": "Timeline",
        },
        {
            "question": "What if my injuries appeared days after the accident?",
            "answer": "Delayed symptoms are very common, especially with soft-tissue injuries, concussions, and back injuries. You should seek medical care as soon as symptoms appear and document everything. Delayed treatment can still be linked to the accident with proper medical evidence and legal support.",
            "category": "Medical",
        },
        {
            "question": "How is the value of my personal injury case determined?",
            "answer": "Case value depends on several factors, including medical expenses, future treatment needs, lost income, impact on daily life, level of pain, and who was at fault. Insurance policy limits and the strength of evidence also play a major role. There is no fixed formula, which is why legal evaluation is critical.",
            "category": "Case Evaluation",
        },
    ]

    for item in data:
        FAQ.objects.get_or_create(
            question=item["question"],
            defaults={
                "answer": item["answer"],
                "category": item["category"],
            },
        )

    print("✅ Texas personal injury FAQs seeded successfully.")