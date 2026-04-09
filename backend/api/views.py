from rest_framework.decorators import api_view
from rest_framework.response import Response
from agents.graph import build_graph
from .models import Conversation

graph = build_graph()

@api_view(["GET", "POST"])
def ask_question(request):

    if request.method == "GET":
        question_filter = request.GET.get("question", None)

        if question_filter:
            conversations = Conversation.objects.filter(
                question__icontains=question_filter
            )
        else:
            conversations = Conversation.objects.all().order_by("-created_at")

        data = [
            {
                "id": convo.id,
                "question": convo.question,
                "answer": convo.answer,
                "created_at": convo.created_at
            }
            for convo in conversations
        ]

        return Response({
            "count": len(data),
            "results": data
        })


    elif request.method == "POST":
        question = request.data.get("question")

        if not question:
            return Response({"error": "Question is required"}, status=400)

        result = graph.invoke({"question": question})

        answer = result.get("research")

        # Save to DB
        Conversation.objects.create(
            question=question,
            answer=answer
        )

        return Response({
            "plan": result.get("plan"),
            "research": result.get("research"),
            "answer": answer
        })