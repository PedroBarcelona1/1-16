from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from .models import ErrorReport
from .serializers import ErrorSerializer, StatusSerializer


# SERVER STATUS
@api_view(['GET'])
def get_server_status(request):
    return Response(
        StatusSerializer({
            'status': 'running',
            'date': datetime.now()
        }).data
    )

@api_view(['GET'])
def get_errors(request):
    errors = ErrorReport.objects.all()
    serializer = ErrorSerializer(errors, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_error(request):
    serializer = ErrorSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_error(request, id):
    try:
        error = ErrorReport.objects.get(id=id)
    except ErrorReport.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    serializer = ErrorSerializer(error, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_error(request, id):
    try:
        error = ErrorReport.objects.get(id=id)
    except ErrorReport.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    error.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
