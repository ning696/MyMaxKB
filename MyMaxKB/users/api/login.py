# coding=utf-8
"""
    @project: MaxKB
    @Author：虎虎
    @file： login.py
    @date：2025/4/14 10:30
    @desc:
"""


from common.result import ResultSerializer
from users.serializers.login import LoginResponse, LoginRequest


class ApiLoginResponse(ResultSerializer):
    def get_data(self):
        return LoginResponse()





class LoginAPI:
    @staticmethod
    def get_request():
        return LoginRequest

    @staticmethod
    def get_response():
        return ApiLoginResponse

    # @staticmethod
    # def get_parameters():
    #     return [OpenApiParameter(
    #         name="code",
    #         type=OpenApiTypes.STR,
    #         location=OpenApiParameter.PATH,
    #         required=True,
    #     )]

