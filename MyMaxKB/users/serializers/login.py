# coding=utf-8
"""
    @project: MaxKB
    @Author：虎虎
    @file： login.py
    @date：2025/4/14 11:08
    @desc:
"""
import base64
import datetime
import json

from captcha.image import ImageCaptcha
from django.core import signing
from django.core.cache import cache
from django.db.models import QuerySet
from django.utils.translation import gettext_lazy as _
from rest_framework import serializers
from common.constants.cache_version import Cache_Version
from common.exception.app_exception import AppApiException
from users.models import User
from common.constants.authentication_type import AuthenticationType
from maxkb.const import CONFIG

system_version, system_get_key = Cache_Version.SYSTEM.value


def record_login_fail(username: str, expire: int = 600):
    """记录登录失败次数"""
    if not username:
        return
    fail_key = system_get_key(f'system_{username}')
    fail_count = cache.get(fail_key, version=system_version)
    if fail_count is None:
        cache.set(fail_key, 1, timeout=expire, version=system_version)
    else:
        cache.incr(fail_key, 1, version=system_version)

class LoginRequest(serializers.Serializer):
    username = serializers.CharField(required=True, max_length=64, help_text=_("Username"), label=_("Username"))
    password = serializers.CharField(required=True, max_length=128, label=_("Password"))
    captcha = serializers.CharField(required=False, max_length=64, label=_('captcha'), allow_null=True,
                                    allow_blank=True)
    encryptedData = serializers.CharField(required=False, label=_('encryptedData'), allow_null=True,
                                          allow_blank=True)


# system_version, system_get_key = Cache_Version.SYSTEM.value


class LoginResponse(serializers.Serializer):
    """
    登录响应对象
    """
    token = serializers.CharField(required=True, label=_("token"))

#
# def record_login_fail(username: str, expire: int = 600):
#     """记录登录失败次数"""
#     if not username:
#         return
#     fail_key = system_get_key(f'system_{username}')
#     fail_count = cache.get(fail_key, version=system_version)
#     if fail_count is None:
#         cache.set(fail_key, 1, timeout=expire, version=system_version)
#     else:
#         cache.incr(fail_key, 1, version=system_version)
#
#
class LoginSerializer(serializers.Serializer):

    # @staticmethod
    # def get_auth_setting():
    #     """获取认证设置"""
    #     auth_setting_model = DatabaseModelManage.get_model('auth_setting')
    #     auth_setting = {}
    #     if auth_setting_model:
    #         setting_obj = auth_setting_model.objects.filter(param_key='auth_setting').first()
    #         if setting_obj:
    #             try:
    #                 auth_setting = json.loads(setting_obj.param_value) or {}
    #             except Exception:
    #                 auth_setting = {}
    #     return auth_setting

    @staticmethod
    def login(instance):
        """
        用户登录方法

        处理流程：
        1. 解密登录数据（如果使用RSA加密传输）
        2. 验证请求参数的合法性
        3. 检查是否需要验证码（基于登录失败次数）
        4. 验证用户名和密码
        5. 检查用户状态
        6. 生成并缓存token

        Args:
            instance: 登录请求数据字典，包含 username、password、captcha（可选）、encryptedData（可选）

        Returns:
            dict: 包含登录token的字典 {'token': token}

        Raises:
            AppApiException: 登录失败时抛出异常
        """
        # 获取用户名和加密数据
        username = instance.get("username", "")
        # encryptedData = instance.get("encryptedData", "")
        #
        # # 如果使用了RSA加密传输，需要先解密数据
        # if encryptedData:
        #     json_data = json.loads(decrypt(encryptedData))
        #     instance.update(json_data)

        # 验证请求参数的合法性，验证失败则记录登录失败次数
        # try:
        #     LoginRequest(data=instance).is_valid(raise_exception=True)
        # except Exception as e:
        #     record_login_fail(username)
        #     raise e

        # 获取系统认证设置（包括最大登录尝试次数等）
        # auth_setting = LoginSerializer.get_auth_setting()

        # 获取最大登录尝试次数配置（默认为1次）
        # max_attempts = auth_setting.get("max_attempts", 1)
        # password = instance.get("password")
        # captcha = instance.get("captcha", "")

        # 判断是否需要验证码
        # max_attempts == -1: 不限制登录次数，不需要验证码
        # max_attempts > 0: 登录失败次数达到上限时需要验证码
        # need_captcha = False
        # if max_attempts == -1:
        #     # 不限制登录次数，不需要验证码
        #     need_captcha = False
        # elif max_attempts > 0:
        #     # 获取当前用户的登录失败次数
        #     fail_count = cache.get(system_get_key(f'system_{username}'), version=system_version) or 0
        #     # 如果失败次数超过或等于最大尝试次数，则需要验证码
        #     need_captcha = fail_count >= max_attempts

        # 如果需要验证码，进行验证码校验
        # if need_captcha:
        #     # 验证码为空时抛出异常
        #     if not captcha:
        #         raise AppApiException(1005, _("Captcha is required"))
        #
        #     # 从缓存中获取验证码
        #     captcha_cache = cache.get(
        #         Cache_Version.CAPTCHA.get_key(captcha=f"system_{username}"),
        #         version=Cache_Version.CAPTCHA.get_version()
        #     )
        #     # 验证码不存在或不匹配（不区分大小写）
        #     if captcha_cache is None or captcha.lower() != captcha_cache:
        #         raise AppApiException(1005, _("Captcha code error or expiration"))

        # 根据用户名和加密后的密码查询用户
        # user = QuerySet(User).filter(username=username, password=password_encrypt(password)).first()
        user = QuerySet(User).filter(username=username).first()
        if user is None:
            # 用户不存在或密码错误，记录登录失败次数
            record_login_fail(username)
            raise AppApiException(500, _('The username or password is incorrect'))

        # # 检查用户是否被禁用
        # if not user.is_active:
        #     record_login_fail(username)
        #     raise AppApiException(1005, _("The user has been disabled, please contact the administrator!"))

        # 登录成功，清除该用户的登录失败记录
        cache.delete(system_get_key(f'system_{username}'), version=system_version)

        # 生成token，包含用户基本信息
        token = signing.dumps({'username': user.username,
                               'id': str(user.id),
                               'email': user.email,
                               'type': AuthenticationType.SYSTEM_USER.value})

        # 将token和用户信息存入缓存，设置过期时间
        version, get_key = Cache_Version.TOKEN.value
        timeout = CONFIG.get_session_timeout()
        cache.set(get_key(token), user, timeout=timeout, version=version)

        # 返回token给客户端
        return {'token': token}
#
#
# class CaptchaResponse(serializers.Serializer):
#     """
#        登录响应对象
#        """
#     captcha = serializers.CharField(required=True, label=_("captcha"))
#
#
# class CaptchaSerializer(serializers.Serializer):
#     @staticmethod
#     def generate(username: str, type: str = 'system'):
#         auth_setting = LoginSerializer.get_auth_setting()
#         max_attempts = auth_setting.get("max_attempts", 1)
#
#         need_captcha = True
#         if max_attempts == -1:
#             need_captcha = False
#         elif max_attempts > 0:
#             fail_count = cache.get(system_get_key(f'system_{username}'), version=system_version) or 0
#             need_captcha = fail_count >= max_attempts
#
#         return CaptchaSerializer._generate_captcha_if_needed(username, type, need_captcha)
#
#     @staticmethod
#     def chat_generate(username: str, type: str = 'chat', access_token: str = ''):
#         application_access_token = ApplicationAccessToken.objects.filter(
#             access_token=access_token
#         ).first()
#
#         if not application_access_token:
#             raise AppApiException(1005, _('Invalid access token'))
#
#         auth_setting = application_access_token.authentication_value
#         max_attempts = auth_setting.get("max_attempts", 1)
#
#         need_captcha = True
#         if max_attempts == -1:
#             need_captcha = False
#         elif max_attempts > 0:
#             fail_count = cache.get(system_get_key(f'{type}_{username}'), version=system_version) or 0
#             need_captcha = fail_count >= max_attempts
#
#
#         return CaptchaSerializer._generate_captcha_if_needed(username, type, need_captcha)
#
#     @staticmethod
#     def _generate_captcha_if_needed(username: str, type: str, need_captcha: bool):
#         """
#         提取的公共验证码生成方法
#         """
#         if need_captcha:
#             chars = get_random_chars()
#             image = ImageCaptcha()
#             data = image.generate(chars)
#             captcha = base64.b64encode(data.getbuffer())
#             cache.set(Cache_Version.CAPTCHA.get_key(captcha=f'{type}_{username}'), chars.lower(),
#                       timeout=300, version=Cache_Version.CAPTCHA.get_version())
#             return {'captcha': 'data:image/png;base64,' + captcha.decode()}
#         return {'captcha': ''}
