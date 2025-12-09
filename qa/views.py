from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import FAQ, Interaction
from .serializers import FAQSerializer, InteractionSerializer
from .utils import retrieve_top_faqs, generate_ai_answer


@api_view(['GET'])
def list_faqs(request):
    faqs = FAQ.objects.all().order_by('id')
    serializer = FAQSerializer(faqs, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def list_interactions(request):
    interactions = Interaction.objects.all().order_by('-created_at')[:50]
    serializer = InteractionSerializer(interactions, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def ask_question(request):
    user_question = request.data.get('question', '').strip()

    if not user_question:
        return Response(
            {"error": "Question is required."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Retrieve top FAQs
    top_faqs = retrieve_top_faqs(user_question, top_k=2)

    # Generate AI answer
    ai_answer = generate_ai_answer(user_question, top_faqs)

    # Prepare retrieved FAQ data for logging + response
    top_faqs_serialized = FAQSerializer(top_faqs, many=True).data

    # Log the interaction
    interaction = Interaction.objects.create(
        user_question=user_question,
        retrieved_faqs=top_faqs_serialized,
        ai_answer=ai_answer
    )

    return Response(
        {
            "answer": ai_answer,
            "faqs": top_faqs_serialized,
            "interaction_id": interaction.id,
        },
        status=status.HTTP_200_OK
    )