from django.shortcuts import render
from django.http import JsonResponse, Http404
from rest_framework.response import Response
from .models import studentsDetail
from .serializers import studentSerializers
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView
from employeeDetails.models import EmployeeInfo
from .serializers import employeeSerializers
from rest_framework import mixins,generics
from rest_framework import viewsets
from AuthorApp.serializers import QuoteSerializer,AuthorSerializer
from AuthorApp.models import Author,Quote
from .pagination import MyCustomPagination,MyCustomLimitOffsetPagination
from .filters import EmployeeFilter
from rest_framework.filters import SearchFilter,OrderingFilter
# Create your views here.

"""
@api_view(["GET","POST"])
def studentApi(request):
   if request.method == "GET":
       student = studentsDetail.objects.all()
       serializer = studentSerializers(student,many=True)
       return Response(serializer.data, status = status.HTTP_200_OK)
   elif request.method == "POST":
       serializer = studentSerializers(data = request.data)
       if serializer.is_valid():
           serializer.save()
           return Response(serializer.data, status=status.HTTP_201_CREATED)
       else:
           return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



@api_view(["GET","PUT","DELETE"])
def studentApiLogic(request,pk):
    try:
        student = studentsDetail.objects.get(pk=pk)
    except:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = studentSerializers(student)
        return Response(serializer.data, status = status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = studentSerializers(student, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status= status.HTTP_200_OK)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        student.delete()
        return Response(status=status.HTTP_200_OK)

"""

"""

class EmployeeViewDetail(APIView):
    def get(self,request):
        employee = EmployeeInfo.objects.all()
        serializer = employeeSerializers(employee, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self,request):
        serializer = employeeSerializers(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)

class EmployeeMoreInfoView(APIView):
      def get_object(self,pk):
          try:
                employeeData =  EmployeeInfo.objects.get(pk=pk)
                return employeeData
          except EmployeeInfo.DoesNOTExist:
                 raise Http404

      def get(self,request,pk):
          employee = self.get_object(pk)
          serializer = employeeSerializers(employee)
          return Response(serializer.data, status = status.HTTP_200_OK)

      def put(self,request,pk):
          employee = self.get_object(pk)
          serializer = employeeSerializers(employee,data=request.data)
          if serializer.is_valid():
              serializer.save()
              return Response(serializer.data,status=status.HTTP_200_OK)
          return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


      def delete(self,request,pk):
          employee = self.get_object(pk)
          employee.delete()
          return Response(status=status.HTTP_200_OK)

"""


# class EmployeeViewDetail(mixins.ListModelMixin, mixins.CreateModelMixin,generics.GenericAPIView):
#       queryset = EmployeeInfo.objects.all()
#       serializer_class = employeeSerializers
#       def get(self,request):
#           return self.list(request)
#
#
#       def post(self,request):
#           return self.create(request)


#
# class EmployeeMoreInfoView(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,generics.GenericAPIView):
#     queryset = EmployeeInfo.objects.all()
#     serializer_class = employeeSerializers
#
#     def get(self,request,pk):
#         return self.retrieve(request,pk)
#
#     def put(self,request,pk):
#         return self.update(request,pk)


#
# class EmployeeViewDetail(generics.ListAPIView,generics.CreateAPIView):
#      queryset = EmployeeInfo.objects.all()
#      serializer_class = employeeSerializers

#
# class EmployeeViewDetail(generics.ListCreateAPIView):
#      queryset = EmployeeInfo.objects.all()
#      serializer_class = employeeSerializers
#
#
# class EmployeeMoreInfoView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = EmployeeInfo.objects.all()
#     serializer_class = employeeSerializers
#     lookup_field = "pk"


#
# class EmployeeViewSetInfo(viewsets.ViewSet):
#
#     def list(self,request):
#         queryset = EmployeeInfo.objects.all()
#         serializer = employeeSerializers(queryset, many=True)
#         return Response(serializer.data)
#
#     def create(self,request):
#         serializer = employeeSerializers(data = request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         return Response(serializer.errors)
#
#     def retrieve(self,request,pk):
#         queryset = EmployeeInfo.objects.get(pk=pk)
#         serializer = employeeSerializers(queryset)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#
#


class EmployeeViewSetInfo(viewsets.ModelViewSet):
    queryset = EmployeeInfo.objects.all()
    serializer_class = employeeSerializers
    pagination_class = MyCustomLimitOffsetPagination
    filterset_class = EmployeeFilter



class AuthorView(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    serializer_class = AuthorSerializer
    # pagination_class = MyCustomPagination
    filter_backends = [SearchFilter,OrderingFilter]
    search_fields = ["authorName","About"]
    ordering_fields = ["id"]


class QuoteView(generics.ListCreateAPIView):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer



class AuthorModelView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    lookup_field = "pk"


class QuoteModelView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer
    lookup_field = "pk"
























