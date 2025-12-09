from .models import studentsDetail
from rest_framework import serializers
from employeeDetails.models import EmployeeInfo


class studentSerializers(serializers.ModelSerializer):
      class Meta:
          model = studentsDetail
          fields = '__all__'

class employeeSerializers(serializers.ModelSerializer):
      class Meta:
          model = EmployeeInfo
          fields = '__all__'

