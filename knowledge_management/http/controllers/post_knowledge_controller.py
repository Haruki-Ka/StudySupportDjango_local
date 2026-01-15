import logging

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError
from ..resources.post_knowledge_resource import PostKnowledgeResource
from ..usecases.post_knowledge_usecase import PostKnowledgeUseCase


logger = logging.getLogger(__name__)


class PostKnowledgeController(APIView):

    def post(self, request):
        try:
            # Get request data
            title = request.data.get("title", "")

            # Validate title is non-empty
            if not str(title).strip():
                return Response(
                    {"error": "title is required and cannot be empty."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Check if both 'content' and 'body' are provided
            if "content" in request.data and "body" in request.data:
                return Response(
                    {
                        "error": (
                            "Provide only one of 'content' or 'body'. "
                            "'content' is preferred; 'body' is supported for backward compatibility."
                        )
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )
            content = request.data.get("content", request.data.get("body", ""))

            # Require at least one of content/body to be non-empty
            if not str(content).strip():
                return Response(
                    {"error": "Either 'content' or 'body' is required and cannot be empty."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Check if both 'tag_ids' and 'tags' are provided
            # Note: 'tags' is deprecated but kept for backward compatibility.
            # The OpenAPI spec documents both fields; 'tag_ids' is the canonical parameter.
            if "tag_ids" in request.data and "tags" in request.data:
                return Response(
                    {"error": "Cannot specify both 'tag_ids' and 'tags'. Use 'tag_ids'."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            tag_ids = request.data.get("tag_ids", request.data.get("tags", []))

            # Execute use case
            usecase = PostKnowledgeUseCase()
            post_id = usecase.execute(request.user, title, content, tag_ids)

            # Return response
            resource = PostKnowledgeResource()
            response = resource.parse_response(post_id)

            return Response({"response": response}, status=status.HTTP_200_OK)
        except ValueError as exc:
            return Response({"error": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError as exc:
            return Response({"error": f"Database conflict: {str(exc)}"}, status=status.HTTP_409_CONFLICT)
        except Exception as exc:
            logger.error(
                "Error creating knowledge post",
                exc_info=True,
                extra={"error_type": type(exc).__name__}
            )
            return Response(
                {"error": str(exc)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
