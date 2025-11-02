# coding=utf-8
"""
    @project: MaxKB
    @Author：虎虎
    @file： api.py
    @date：2025/4/14 15:20
    @desc:
"""
from django.utils.translation import gettext_lazy as _
from rest_framework import serializers




class ResultSerializer(serializers.Serializer):
    """
    响应结果
    """
    code = serializers.IntegerField(required=True, help_text=_('response code'), label=_('response code'))
    message = serializers.CharField(required=False, default="success", help_text=_('error prompt'),
                                    label=_('error prompt'))

    def get_data(self):
        pass

    def __init__(self, **kwargs):
        self.fields['data'] = self.get_data()
        super().__init__(**kwargs)

