# -*- coding: utf8 -*-
# Copyright (c) 2017-2025 Tencent. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import warnings

from tencentcloud.common.abstract_model import AbstractModel


class APIKeyInfo(AbstractModel):
    r"""API密钥简略信息

    """

    def __init__(self):
        r"""
        :param _Name: <p>API密钥名称</p>
        :type Name: str
        :param _KeyId: <p>API密钥ID</p>
        :type KeyId: str
        :param _Status: <p>密钥状态。可以为API_KEY_STATUS_ACTIVE，或API_KEY_STATUS_INACTIVE</p>
        :type Status: str
        :param _MaskedKey: <p>隐藏部分字符的API密钥，方便用户辨认</p>
        :type MaskedKey: str
        :param _CreatedAt: <p>API密钥创建时间</p>
        :type CreatedAt: str
        :param _LastUsedAt: <p>API密钥最后使用时间</p><p>参数格式：遵循RFC3339规范的UTC时间格式，例如2025-09-12T09:05:00Z</p><p>密钥从未使用过时不返回该字段；使用时间异步聚合更新，存在分钟级延迟。</p>
        :type LastUsedAt: str
        """
        self._Name = None
        self._KeyId = None
        self._Status = None
        self._MaskedKey = None
        self._CreatedAt = None
        self._LastUsedAt = None

    @property
    def Name(self):
        r"""<p>API密钥名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def KeyId(self):
        r"""<p>API密钥ID</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Status(self):
        r"""<p>密钥状态。可以为API_KEY_STATUS_ACTIVE，或API_KEY_STATUS_INACTIVE</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def MaskedKey(self):
        r"""<p>隐藏部分字符的API密钥，方便用户辨认</p>
        :rtype: str
        """
        return self._MaskedKey

    @MaskedKey.setter
    def MaskedKey(self, MaskedKey):
        self._MaskedKey = MaskedKey

    @property
    def CreatedAt(self):
        r"""<p>API密钥创建时间</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def LastUsedAt(self):
        r"""<p>API密钥最后使用时间</p><p>参数格式：遵循RFC3339规范的UTC时间格式，例如2025-09-12T09:05:00Z</p><p>密钥从未使用过时不返回该字段；使用时间异步聚合更新，存在分钟级延迟。</p>
        :rtype: str
        """
        return self._LastUsedAt

    @LastUsedAt.setter
    def LastUsedAt(self, LastUsedAt):
        self._LastUsedAt = LastUsedAt


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._KeyId = params.get("KeyId")
        self._Status = params.get("Status")
        self._MaskedKey = params.get("MaskedKey")
        self._CreatedAt = params.get("CreatedAt")
        self._LastUsedAt = params.get("LastUsedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AccountQuotaOverview(AbstractModel):
    r"""主账号配额总览

    """

    def __init__(self):
        r"""
        :param _Quota: <p>主账号各资源维度的配额上限</p>
        :type Quota: :class:`tencentcloud.ags.v20250920.models.QuotaResourceInfo`
        :param _Usage: <p>主账号各资源维度的当前用量</p>
        :type Usage: :class:`tencentcloud.ags.v20250920.models.QuotaResourceInfo`
        """
        self._Quota = None
        self._Usage = None

    @property
    def Quota(self):
        r"""<p>主账号各资源维度的配额上限</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.QuotaResourceInfo`
        """
        return self._Quota

    @Quota.setter
    def Quota(self, Quota):
        self._Quota = Quota

    @property
    def Usage(self):
        r"""<p>主账号各资源维度的当前用量</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.QuotaResourceInfo`
        """
        return self._Usage

    @Usage.setter
    def Usage(self, Usage):
        self._Usage = Usage


    def _deserialize(self, params):
        if params.get("Quota") is not None:
            self._Quota = QuotaResourceInfo()
            self._Quota._deserialize(params.get("Quota"))
        if params.get("Usage") is not None:
            self._Usage = QuotaResourceInfo()
            self._Usage._deserialize(params.get("Usage"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AcquireDeploymentTokenRequest(AbstractModel):
    r"""AcquireDeploymentToken请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>目标 ACTIVE Deployment 的稳定 ID。</p>
        :type DeploymentId: str
        """
        self._DeploymentId = None

    @property
    def DeploymentId(self):
        r"""<p>目标 ACTIVE Deployment 的稳定 ID。</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AcquireDeploymentTokenResponse(AbstractModel):
    r"""AcquireDeploymentToken返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Token: <p>只用于目标 Deployment 数据面入口的短期 bearer Token，格式为 dpt_ 加非空、无 padding 的 Base64URL opaque 后缀。</p>
        :type Token: str
        :param _ExpiresAt: <p>Token 的绝对过期时间，UTC、秒精度 RFC3339 格式。</p>
        :type ExpiresAt: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Token = None
        self._ExpiresAt = None
        self._RequestId = None

    @property
    def Token(self):
        r"""<p>只用于目标 Deployment 数据面入口的短期 bearer Token，格式为 dpt_ 加非空、无 padding 的 Base64URL opaque 后缀。</p>
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token

    @property
    def ExpiresAt(self):
        r"""<p>Token 的绝对过期时间，UTC、秒精度 RFC3339 格式。</p>
        :rtype: str
        """
        return self._ExpiresAt

    @ExpiresAt.setter
    def ExpiresAt(self, ExpiresAt):
        self._ExpiresAt = ExpiresAt

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Token = params.get("Token")
        self._ExpiresAt = params.get("ExpiresAt")
        self._RequestId = params.get("RequestId")


class AcquireSandboxInstanceTokenRequest(AbstractModel):
    r"""AcquireSandboxInstanceToken请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>沙箱实例ID，生成的访问Token将仅可用于访问此沙箱实例</p>
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""<p>沙箱实例ID，生成的访问Token将仅可用于访问此沙箱实例</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AcquireSandboxInstanceTokenResponse(AbstractModel):
    r"""AcquireSandboxInstanceToken返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Token: <p>访问Token</p>
        :type Token: str
        :param _ExpiresAt: <p>过期时间</p>
        :type ExpiresAt: str
        :param _TrafficToken: <p>除管控面envd端口(49983)以外端口的访问Token</p>
        :type TrafficToken: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Token = None
        self._ExpiresAt = None
        self._TrafficToken = None
        self._RequestId = None

    @property
    def Token(self):
        r"""<p>访问Token</p>
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token

    @property
    def ExpiresAt(self):
        r"""<p>过期时间</p>
        :rtype: str
        """
        return self._ExpiresAt

    @ExpiresAt.setter
    def ExpiresAt(self, ExpiresAt):
        self._ExpiresAt = ExpiresAt

    @property
    def TrafficToken(self):
        r"""<p>除管控面envd端口(49983)以外端口的访问Token</p>
        :rtype: str
        """
        return self._TrafficToken

    @TrafficToken.setter
    def TrafficToken(self, TrafficToken):
        self._TrafficToken = TrafficToken

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Token = params.get("Token")
        self._ExpiresAt = params.get("ExpiresAt")
        self._TrafficToken = params.get("TrafficToken")
        self._RequestId = params.get("RequestId")


class AffinityConfiguration(AbstractModel):
    r"""Deployment 对 Sandbox Instance 的亲和配置。

    """

    def __init__(self):
        r"""
        :param _Mode: <p>Affinity 模式。</p><p>枚举值：</p><ul><li>BEST_EFFORT：优先复用原 Instance，不可用时允许改选。</li><li>STRICT：只复用原 Instance，不可用时失败且不改选。</li><li>EXCLUSIVE：一个 Affinity ID 独占一个 Instance，不能迁移。</li></ul><p>缺失或空字符串表示关闭 Affinity。</p>
        :type Mode: str
        :param _HeaderName: <p>请求和响应使用的 Affinity Header 名称。必须符合 HTTP field-name token 语法，长度为 1..128 个 ASCII 字节，且不能使用平台保留 Header。</p>
        :type HeaderName: str
        """
        self._Mode = None
        self._HeaderName = None

    @property
    def Mode(self):
        r"""<p>Affinity 模式。</p><p>枚举值：</p><ul><li>BEST_EFFORT：优先复用原 Instance，不可用时允许改选。</li><li>STRICT：只复用原 Instance，不可用时失败且不改选。</li><li>EXCLUSIVE：一个 Affinity ID 独占一个 Instance，不能迁移。</li></ul><p>缺失或空字符串表示关闭 Affinity。</p>
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def HeaderName(self):
        r"""<p>请求和响应使用的 Affinity Header 名称。必须符合 HTTP field-name token 语法，长度为 1..128 个 ASCII 字节，且不能使用平台保留 Header。</p>
        :rtype: str
        """
        return self._HeaderName

    @HeaderName.setter
    def HeaderName(self, HeaderName):
        self._HeaderName = HeaderName


    def _deserialize(self, params):
        self._Mode = params.get("Mode")
        self._HeaderName = params.get("HeaderName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentBucketStorageSource(AbstractModel):
    r"""用于记录 Agent Bucket 的 Storage Source

    """

    def __init__(self):
        r"""
        :param _LibraryId: <p>用于传入 AgentBucket 的 LibraryID</p>
        :type LibraryId: str
        :param _SpaceId: <p>用于传入 AgentBucket 的 spaceId</p>
        :type SpaceId: str
        :param _AccessDomain: <p>用于传入 AgentBucket 的 AccessDomain</p>
        :type AccessDomain: str
        """
        self._LibraryId = None
        self._SpaceId = None
        self._AccessDomain = None

    @property
    def LibraryId(self):
        r"""<p>用于传入 AgentBucket 的 LibraryID</p>
        :rtype: str
        """
        return self._LibraryId

    @LibraryId.setter
    def LibraryId(self, LibraryId):
        self._LibraryId = LibraryId

    @property
    def SpaceId(self):
        r"""<p>用于传入 AgentBucket 的 spaceId</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def AccessDomain(self):
        r"""<p>用于传入 AgentBucket 的 AccessDomain</p>
        :rtype: str
        """
        return self._AccessDomain

    @AccessDomain.setter
    def AccessDomain(self, AccessDomain):
        self._AccessDomain = AccessDomain


    def _deserialize(self, params):
        self._LibraryId = params.get("LibraryId")
        self._SpaceId = params.get("SpaceId")
        self._AccessDomain = params.get("AccessDomain")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentCbsSource(AbstractModel):
    r"""AgentCbs 配置

    """

    def __init__(self):
        r"""
        :param _Capacity: <p>AgentCbs 数据盘容量</p>
        :type Capacity: str
        """
        self._Capacity = None

    @property
    def Capacity(self):
        r"""<p>AgentCbs 数据盘容量</p>
        :rtype: str
        """
        return self._Capacity

    @Capacity.setter
    def Capacity(self, Capacity):
        self._Capacity = Capacity


    def _deserialize(self, params):
        self._Capacity = params.get("Capacity")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentCbsSpec(AbstractModel):
    r"""AgentCbs 配置

    """

    def __init__(self):
        r"""
        :param _Capacity: <p>AgentCBS 数据盘容量。</p><p>参数格式：无前导零的正整数加 Gi 后缀。</p><p>入参限制：容量须符合支持的容量档位；新建模板时不得超过账号在当前地域的生效上限。</p>
        :type Capacity: str
        """
        self._Capacity = None

    @property
    def Capacity(self):
        r"""<p>AgentCBS 数据盘容量。</p><p>参数格式：无前导零的正整数加 Gi 后缀。</p><p>入参限制：容量须符合支持的容量档位；新建模板时不得超过账号在当前地域的生效上限。</p>
        :rtype: str
        """
        return self._Capacity

    @Capacity.setter
    def Capacity(self, Capacity):
        self._Capacity = Capacity


    def _deserialize(self, params):
        self._Capacity = params.get("Capacity")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AppendEventRequest(AbstractModel):
    r"""AppendEvent请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>会话所属空间 ID。</p>
        :type SpaceId: str
        :param _UserId: <p>用户 ID。可通过调用方业务系统接口获取。</p>
        :type UserId: str
        :param _SessionId: <p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :type SessionId: str
        :param _Event: <p>事件内容。</p>
        :type Event: :class:`tencentcloud.ags.v20250920.models.EventInfo`
        :param _AgentId: <p>Agent ID。可选。</p>
        :type AgentId: str
        """
        self._SpaceId = None
        self._UserId = None
        self._SessionId = None
        self._Event = None
        self._AgentId = None

    @property
    def SpaceId(self):
        r"""<p>会话所属空间 ID。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def UserId(self):
        r"""<p>用户 ID。可通过调用方业务系统接口获取。</p>
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId

    @property
    def SessionId(self):
        r"""<p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def Event(self):
        r"""<p>事件内容。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.EventInfo`
        """
        return self._Event

    @Event.setter
    def Event(self, Event):
        self._Event = Event

    @property
    def AgentId(self):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        r"""<p>Agent ID。可选。</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        self._AgentId = AgentId


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._UserId = params.get("UserId")
        self._SessionId = params.get("SessionId")
        if params.get("Event") is not None:
            self._Event = EventInfo()
            self._Event._deserialize(params.get("Event"))
        self._AgentId = params.get("AgentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AppendEventResponse(AbstractModel):
    r"""AppendEvent返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Event: <p>事件信息。</p>
        :type Event: :class:`tencentcloud.ags.v20250920.models.EventInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Event = None
        self._RequestId = None

    @property
    def Event(self):
        r"""<p>事件信息。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.EventInfo`
        """
        return self._Event

    @Event.setter
    def Event(self, Event):
        self._Event = Event

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Event") is not None:
            self._Event = EventInfo()
            self._Event._deserialize(params.get("Event"))
        self._RequestId = params.get("RequestId")


class ApproveRegistryRecordRequest(AbstractModel):
    r"""ApproveRegistryRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _VersionId: <p>Version ID。</p>
        :type VersionId: str
        :param _Comment: <p>动作留言；非空。</p>
        :type Comment: str
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None
        self._Comment = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>Version ID。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Comment(self):
        r"""<p>动作留言；非空。</p>
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        self._Comment = params.get("Comment")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApproveRegistryRecordResponse(AbstractModel):
    r"""ApproveRegistryRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Version: <p>更新后的 Version。</p>
        :type Version: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Version = None
        self._RequestId = None

    @property
    def Version(self):
        r"""<p>更新后的 Version。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Version") is not None:
            self._Version = CloudRecordVersion()
            self._Version._deserialize(params.get("Version"))
        self._RequestId = params.get("RequestId")


class AsyncTask(AbstractModel):
    r"""异步任务

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务 ID。变配任务的 ID 由 ResizeSandboxInstance 接口返回。</p>
        :type TaskId: str
        :param _TaskType: <p>异步任务类型。SANDBOX_INSTANCE_RESIZE 表示沙箱实例变配。</p>
        :type TaskType: str
        :param _ResourceId: <p>任务关联的资源 ID。变配任务中为沙箱实例 ID。</p>
        :type ResourceId: str
        :param _CreateTime: <p>任务创建时间，采用 RFC 3339 格式，使用 UTC 时间。</p>
        :type CreateTime: str
        :param _FinishTime: <p>任务结束时间，采用 RFC 3339 格式，使用 UTC 时间。任务尚未结束时不返回。</p>
        :type FinishTime: str
        :param _Error: <p>任务失败时返回的错误码和错误描述。</p>
        :type Error: :class:`tencentcloud.ags.v20250920.models.AsyncTaskError`
        :param _Details: <p>与任务类型对应的执行详情。沙箱实例变配任务可查看 Resize 字段。</p>
        :type Details: :class:`tencentcloud.ags.v20250920.models.AsyncTaskDetails`
        """
        self._TaskId = None
        self._TaskType = None
        self._ResourceId = None
        self._CreateTime = None
        self._FinishTime = None
        self._Error = None
        self._Details = None

    @property
    def TaskId(self):
        r"""<p>异步任务 ID。变配任务的 ID 由 ResizeSandboxInstance 接口返回。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskType(self):
        r"""<p>异步任务类型。SANDBOX_INSTANCE_RESIZE 表示沙箱实例变配。</p>
        :rtype: str
        """
        return self._TaskType

    @TaskType.setter
    def TaskType(self, TaskType):
        self._TaskType = TaskType

    @property
    def ResourceId(self):
        r"""<p>任务关联的资源 ID。变配任务中为沙箱实例 ID。</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def CreateTime(self):
        r"""<p>任务创建时间，采用 RFC 3339 格式，使用 UTC 时间。</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def FinishTime(self):
        r"""<p>任务结束时间，采用 RFC 3339 格式，使用 UTC 时间。任务尚未结束时不返回。</p>
        :rtype: str
        """
        return self._FinishTime

    @FinishTime.setter
    def FinishTime(self, FinishTime):
        self._FinishTime = FinishTime

    @property
    def Error(self):
        r"""<p>任务失败时返回的错误码和错误描述。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AsyncTaskError`
        """
        return self._Error

    @Error.setter
    def Error(self, Error):
        self._Error = Error

    @property
    def Details(self):
        r"""<p>与任务类型对应的执行详情。沙箱实例变配任务可查看 Resize 字段。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AsyncTaskDetails`
        """
        return self._Details

    @Details.setter
    def Details(self, Details):
        self._Details = Details


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._TaskType = params.get("TaskType")
        self._ResourceId = params.get("ResourceId")
        self._CreateTime = params.get("CreateTime")
        self._FinishTime = params.get("FinishTime")
        if params.get("Error") is not None:
            self._Error = AsyncTaskError()
            self._Error._deserialize(params.get("Error"))
        if params.get("Details") is not None:
            self._Details = AsyncTaskDetails()
            self._Details._deserialize(params.get("Details"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AsyncTaskDetails(AbstractModel):
    r"""异步任务详情

    """

    def __init__(self):
        r"""
        :param _Resize: <p>沙箱实例变配任务详情，包含原规格、目标规格及是否保留内存。</p>
        :type Resize: :class:`tencentcloud.ags.v20250920.models.AsyncTaskResizeDetails`
        """
        self._Resize = None

    @property
    def Resize(self):
        r"""<p>沙箱实例变配任务详情，包含原规格、目标规格及是否保留内存。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AsyncTaskResizeDetails`
        """
        return self._Resize

    @Resize.setter
    def Resize(self, Resize):
        self._Resize = Resize


    def _deserialize(self, params):
        if params.get("Resize") is not None:
            self._Resize = AsyncTaskResizeDetails()
            self._Resize._deserialize(params.get("Resize"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AsyncTaskError(AbstractModel):
    r"""异步任务错误信息

    """

    def __init__(self):
        r"""
        :param _Code: <p>任务失败的错误码。FailedOperation.ResizeRolledBack 表示变配失败，实例已回退至原规格。</p>
        :type Code: str
        :param _Message: <p>任务失败的原因，可结合错误码判断是否需要检查实例状态后再重试。</p>
        :type Message: str
        """
        self._Code = None
        self._Message = None

    @property
    def Code(self):
        r"""<p>任务失败的错误码。FailedOperation.ResizeRolledBack 表示变配失败，实例已回退至原规格。</p>
        :rtype: str
        """
        return self._Code

    @Code.setter
    def Code(self, Code):
        self._Code = Code

    @property
    def Message(self):
        r"""<p>任务失败的原因，可结合错误码判断是否需要检查实例状态后再重试。</p>
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message


    def _deserialize(self, params):
        self._Code = params.get("Code")
        self._Message = params.get("Message")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AsyncTaskResizeDetails(AbstractModel):
    r"""变配异步任务详情

    """

    def __init__(self):
        r"""
        :param _PreserveMemory: <p>是否保留进程内存。当前仅支持 false，恢复后需重新启动业务进程。</p>
        :type PreserveMemory: bool
        :param _SourceResources: <p>本次变配前的主容器规格。</p>
        :type SourceResources: :class:`tencentcloud.ags.v20250920.models.ResizeResources`
        :param _TargetResources: <p>本次变配请求指定的主容器目标规格。</p>
        :type TargetResources: :class:`tencentcloud.ags.v20250920.models.ResizeResources`
        """
        self._PreserveMemory = None
        self._SourceResources = None
        self._TargetResources = None

    @property
    def PreserveMemory(self):
        r"""<p>是否保留进程内存。当前仅支持 false，恢复后需重新启动业务进程。</p>
        :rtype: bool
        """
        return self._PreserveMemory

    @PreserveMemory.setter
    def PreserveMemory(self, PreserveMemory):
        self._PreserveMemory = PreserveMemory

    @property
    def SourceResources(self):
        r"""<p>本次变配前的主容器规格。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ResizeResources`
        """
        return self._SourceResources

    @SourceResources.setter
    def SourceResources(self, SourceResources):
        self._SourceResources = SourceResources

    @property
    def TargetResources(self):
        r"""<p>本次变配请求指定的主容器目标规格。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ResizeResources`
        """
        return self._TargetResources

    @TargetResources.setter
    def TargetResources(self, TargetResources):
        self._TargetResources = TargetResources


    def _deserialize(self, params):
        self._PreserveMemory = params.get("PreserveMemory")
        if params.get("SourceResources") is not None:
            self._SourceResources = ResizeResources()
            self._SourceResources._deserialize(params.get("SourceResources"))
        if params.get("TargetResources") is not None:
            self._TargetResources = ResizeResources()
            self._TargetResources._deserialize(params.get("TargetResources"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CLSConfig(AbstractModel):
    r"""沙箱工具日志推送CLS相关配置

    """

    def __init__(self):
        r"""
        :param _TopicId: 沙箱工具日志推送所使用的CLS日志主题ID
        :type TopicId: str
        """
        self._TopicId = None

    @property
    def TopicId(self):
        r"""沙箱工具日志推送所使用的CLS日志主题ID
        :rtype: str
        """
        return self._TopicId

    @TopicId.setter
    def TopicId(self, TopicId):
        self._TopicId = TopicId


    def _deserialize(self, params):
        self._TopicId = params.get("TopicId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CancelRegistryRecordRequest(AbstractModel):
    r"""CancelRegistryRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _VersionId: <p>Version ID。</p>
        :type VersionId: str
        :param _Comment: <p>动作留言；非空。</p>
        :type Comment: str
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None
        self._Comment = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>Version ID。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Comment(self):
        r"""<p>动作留言；非空。</p>
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        self._Comment = params.get("Comment")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CancelRegistryRecordResponse(AbstractModel):
    r"""CancelRegistryRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Version: <p>更新后的 Version。</p>
        :type Version: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Version = None
        self._RequestId = None

    @property
    def Version(self):
        r"""<p>更新后的 Version。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Version") is not None:
            self._Version = CloudRecordVersion()
            self._Version._deserialize(params.get("Version"))
        self._RequestId = params.get("RequestId")


class Capabilities(AbstractModel):
    r"""可以添加到正在运行的容器中或从中移除的 POSIX POSIX capabilities。

    """

    def __init__(self):
        r"""
        :param _Add: <p>要添加的capabilities</p><p>取值参考：[&quot;SYS_ADMIN&quot;]</p>
        :type Add: list of str
        :param _Drop: <p>要移除的capabilities</p><p>取值参考：[&quot;ALL&quot;]</p>
        :type Drop: list of str
        """
        self._Add = None
        self._Drop = None

    @property
    def Add(self):
        r"""<p>要添加的capabilities</p><p>取值参考：[&quot;SYS_ADMIN&quot;]</p>
        :rtype: list of str
        """
        return self._Add

    @Add.setter
    def Add(self, Add):
        self._Add = Add

    @property
    def Drop(self):
        r"""<p>要移除的capabilities</p><p>取值参考：[&quot;ALL&quot;]</p>
        :rtype: list of str
        """
        return self._Drop

    @Drop.setter
    def Drop(self, Drop):
        self._Drop = Drop


    def _deserialize(self, params):
        self._Add = params.get("Add")
        self._Drop = params.get("Drop")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CfsSource(AbstractModel):
    r"""CFS 存储源配置

    """

    def __init__(self):
        r"""
        :param _FileSystemId: CFS 文件系统 ID
注意：此字段可能返回 null，表示取不到有效值。
        :type FileSystemId: str
        :param _Path: 已固化的 CFS 路径，不包含模板变量
注意：此字段可能返回 null，表示取不到有效值。
        :type Path: str
        """
        self._FileSystemId = None
        self._Path = None

    @property
    def FileSystemId(self):
        r"""CFS 文件系统 ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FileSystemId

    @FileSystemId.setter
    def FileSystemId(self, FileSystemId):
        self._FileSystemId = FileSystemId

    @property
    def Path(self):
        r"""已固化的 CFS 路径，不包含模板变量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path


    def _deserialize(self, params):
        self._FileSystemId = params.get("FileSystemId")
        self._Path = params.get("Path")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CfsSpec(AbstractModel):
    r"""CFS 存储模板；PathPattern 表达派生规则

    """

    def __init__(self):
        r"""
        :param _FileSystemId: <p>CFS 或 Agent CFS 文件系统 ID。</p><p>参数格式：以 cfs- 开头。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FileSystemId: str
        :param _PathPattern: <p>CFS 文件系统内的路径模板。</p><p>参数格式：支持 ${reuse_key} 变量，派生时替换为实际复用键。</p><p>入参限制：新建存储模板时必须包含 ${reuse_key}。</p><p>历史固定路径模板仍兼容。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PathPattern: str
        """
        self._FileSystemId = None
        self._PathPattern = None

    @property
    def FileSystemId(self):
        r"""<p>CFS 或 Agent CFS 文件系统 ID。</p><p>参数格式：以 cfs- 开头。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FileSystemId

    @FileSystemId.setter
    def FileSystemId(self, FileSystemId):
        self._FileSystemId = FileSystemId

    @property
    def PathPattern(self):
        r"""<p>CFS 文件系统内的路径模板。</p><p>参数格式：支持 ${reuse_key} 变量，派生时替换为实际复用键。</p><p>入参限制：新建存储模板时必须包含 ${reuse_key}。</p><p>历史固定路径模板仍兼容。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PathPattern

    @PathPattern.setter
    def PathPattern(self, PathPattern):
        self._PathPattern = PathPattern


    def _deserialize(self, params):
        self._FileSystemId = params.get("FileSystemId")
        self._PathPattern = params.get("PathPattern")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CfsStorageSource(AbstractModel):
    r"""文件存储配置

    """

    def __init__(self):
        r"""
        :param _FileSystemId: CFS资源ID
        :type FileSystemId: str
        :param _Path: CFS挂载路径
        :type Path: str
        """
        self._FileSystemId = None
        self._Path = None

    @property
    def FileSystemId(self):
        r"""CFS资源ID
        :rtype: str
        """
        return self._FileSystemId

    @FileSystemId.setter
    def FileSystemId(self, FileSystemId):
        self._FileSystemId = FileSystemId

    @property
    def Path(self):
        r"""CFS挂载路径
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path


    def _deserialize(self, params):
        self._FileSystemId = params.get("FileSystemId")
        self._Path = params.get("Path")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudAgentSourceInput(AbstractModel):
    r"""Agent Record 内容来源。Type 判别 MANUAL 与 URL_IMPORT。

    """

    def __init__(self):
        r"""
        :param _Type: <p>来源类型。MANUAL：直接提交 Agent Descriptors JSON 文本；URL_IMPORT：从远端 Agent Card / AGUI 端点导入。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Descriptors: <p>Type=MANUAL 时必填；值为通用 JSON object 文本；A2A 标准校验或 AGUI/CUSTOM 规则由后端执行。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Descriptors: str
        :param _EndpointURL: <p>A2A：Agent Card URL；AGUI：Runtime Endpoint URL。Type=URL_IMPORT 时必填，HTTPS。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EndpointURL: str
        """
        self._Type = None
        self._Descriptors = None
        self._EndpointURL = None

    @property
    def Type(self):
        r"""<p>来源类型。MANUAL：直接提交 Agent Descriptors JSON 文本；URL_IMPORT：从远端 Agent Card / AGUI 端点导入。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Descriptors(self):
        r"""<p>Type=MANUAL 时必填；值为通用 JSON object 文本；A2A 标准校验或 AGUI/CUSTOM 规则由后端执行。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Descriptors

    @Descriptors.setter
    def Descriptors(self, Descriptors):
        self._Descriptors = Descriptors

    @property
    def EndpointURL(self):
        r"""<p>A2A：Agent Card URL；AGUI：Runtime Endpoint URL。Type=URL_IMPORT 时必填，HTTPS。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EndpointURL

    @EndpointURL.setter
    def EndpointURL(self, EndpointURL):
        self._EndpointURL = EndpointURL


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Descriptors = params.get("Descriptors")
        self._EndpointURL = params.get("EndpointURL")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudAuditLog(AbstractModel):
    r"""审计日志条目。记录 Registry / Record / Version 维度的动作。

    """

    def __init__(self):
        r"""
        :param _AuditLogId: <p>审计日志 ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AuditLogId: str
        :param _RegistryId: <p>所属 Registry ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RegistryId: str
        :param _Actor: <p>动作发起者（主账号 UIN 或子账号 UIN）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Actor: str
        :param _Action: <p>Action 名称，等同 X-TC-Action。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Action: str
        :param _Details: <p>动作脱敏摘要对象；使用云 API 字段命名，字段随 Action 而变；不包含凭据、预签名 URL 或完整 Descriptor。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Details: str
        :param _CreateTime: <p>动作发生时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _RecordId: <p>关联 Record ID；仅 Record / Version 相关动作。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RecordId: str
        :param _VersionId: <p>关联 Version ID；仅 Version 相关动作。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionId: str
        """
        self._AuditLogId = None
        self._RegistryId = None
        self._Actor = None
        self._Action = None
        self._Details = None
        self._CreateTime = None
        self._RecordId = None
        self._VersionId = None

    @property
    def AuditLogId(self):
        r"""<p>审计日志 ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AuditLogId

    @AuditLogId.setter
    def AuditLogId(self, AuditLogId):
        self._AuditLogId = AuditLogId

    @property
    def RegistryId(self):
        r"""<p>所属 Registry ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def Actor(self):
        r"""<p>动作发起者（主账号 UIN 或子账号 UIN）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Actor

    @Actor.setter
    def Actor(self, Actor):
        self._Actor = Actor

    @property
    def Action(self):
        r"""<p>Action 名称，等同 X-TC-Action。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Action

    @Action.setter
    def Action(self, Action):
        self._Action = Action

    @property
    def Details(self):
        r"""<p>动作脱敏摘要对象；使用云 API 字段命名，字段随 Action 而变；不包含凭据、预签名 URL 或完整 Descriptor。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Details

    @Details.setter
    def Details(self, Details):
        self._Details = Details

    @property
    def CreateTime(self):
        r"""<p>动作发生时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def RecordId(self):
        r"""<p>关联 Record ID；仅 Record / Version 相关动作。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>关联 Version ID；仅 Version 相关动作。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId


    def _deserialize(self, params):
        self._AuditLogId = params.get("AuditLogId")
        self._RegistryId = params.get("RegistryId")
        self._Actor = params.get("Actor")
        self._Action = params.get("Action")
        self._Details = params.get("Details")
        self._CreateTime = params.get("CreateTime")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFileSourceInput(AbstractModel):
    r"""通用文件来源。FILE 用于 Plugin 原始文件上传，SizeBytes 必填，SHA256 可选；VERSION 仅用于 UpdateRegistryRecord 复用同一 Record 的 READY 文件版本，仅填写 SourceVersionId。与其他来源互斥，不校验插件格式或语义。

    """

    def __init__(self):
        r"""
        :param _Type: <p>通用文件来源类型，区分大小写。</p><p>枚举值：</p><ul><li>FILE： 创建 Plugin 文件版本，必须填写 SizeBytes，SHA256 可选；随后通过预签名 PUT 链接上传原始文件。</li><li>VERSION： 仅 UpdateRegistryRecord 支持，复用同一 Skill 或 Plugin Record 的 READY 文件版本，仅填写 SourceVersionId。</li></ul><p>Registry 不做 Plugin 文件内容格式或语义校验，由运行端解析加载。VERSION 不继承来源版本的 Metadata 和 SupportedHarnessVersions。</p>
        :type Type: str
        :param _SizeBytes: <p>待上传 Plugin 文件的原始字节数。FILE 时必填，VERSION 时禁止填写。</p><p>取值范围：[1, 54525952]</p><p>单位：字节</p><p>上限 52 MiB，服务端校验实际上传文件的字节数；不推断文件格式。</p>
        :type SizeBytes: int
        :param _SHA256: <p>期望的文件 SHA-256 摘要。FILE 时可选，VERSION 时禁止填写。</p><p>参数格式：64 位小写十六进制字符串。</p><p>提供时服务端计算实际文件摘要并比对；省略时仍计算摘要并在 READY 版本的 ContentSHA256 中返回。</p>
        :type SHA256: str
        :param _SourceVersionId: <p>用于复用文件内容的来源 Version ID。</p><p>参数格式：rv- 前缀的 Version ID。</p><p>入参限制：VERSION 时必填，FILE 时禁止填写。只能在 UpdateRegistryRecord 中引用同一 Record 下未删除、内容 READY 且存在可用制品的 Skill 或 Plugin 文件版本。</p><p>只复用文件，不继承来源版本的 Metadata 和 SupportedHarnessVersions；不能跨 Record 或跨 Registry 复用。</p>
        :type SourceVersionId: str
        """
        self._Type = None
        self._SizeBytes = None
        self._SHA256 = None
        self._SourceVersionId = None

    @property
    def Type(self):
        r"""<p>通用文件来源类型，区分大小写。</p><p>枚举值：</p><ul><li>FILE： 创建 Plugin 文件版本，必须填写 SizeBytes，SHA256 可选；随后通过预签名 PUT 链接上传原始文件。</li><li>VERSION： 仅 UpdateRegistryRecord 支持，复用同一 Skill 或 Plugin Record 的 READY 文件版本，仅填写 SourceVersionId。</li></ul><p>Registry 不做 Plugin 文件内容格式或语义校验，由运行端解析加载。VERSION 不继承来源版本的 Metadata 和 SupportedHarnessVersions。</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def SizeBytes(self):
        r"""<p>待上传 Plugin 文件的原始字节数。FILE 时必填，VERSION 时禁止填写。</p><p>取值范围：[1, 54525952]</p><p>单位：字节</p><p>上限 52 MiB，服务端校验实际上传文件的字节数；不推断文件格式。</p>
        :rtype: int
        """
        return self._SizeBytes

    @SizeBytes.setter
    def SizeBytes(self, SizeBytes):
        self._SizeBytes = SizeBytes

    @property
    def SHA256(self):
        r"""<p>期望的文件 SHA-256 摘要。FILE 时可选，VERSION 时禁止填写。</p><p>参数格式：64 位小写十六进制字符串。</p><p>提供时服务端计算实际文件摘要并比对；省略时仍计算摘要并在 READY 版本的 ContentSHA256 中返回。</p>
        :rtype: str
        """
        return self._SHA256

    @SHA256.setter
    def SHA256(self, SHA256):
        self._SHA256 = SHA256

    @property
    def SourceVersionId(self):
        r"""<p>用于复用文件内容的来源 Version ID。</p><p>参数格式：rv- 前缀的 Version ID。</p><p>入参限制：VERSION 时必填，FILE 时禁止填写。只能在 UpdateRegistryRecord 中引用同一 Record 下未删除、内容 READY 且存在可用制品的 Skill 或 Plugin 文件版本。</p><p>只复用文件，不继承来源版本的 Metadata 和 SupportedHarnessVersions；不能跨 Record 或跨 Registry 复用。</p>
        :rtype: str
        """
        return self._SourceVersionId

    @SourceVersionId.setter
    def SourceVersionId(self, SourceVersionId):
        self._SourceVersionId = SourceVersionId


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._SizeBytes = params.get("SizeBytes")
        self._SHA256 = params.get("SHA256")
        self._SourceVersionId = params.get("SourceVersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFilter(AbstractModel):
    r"""通用过滤条件。Name 为字段名，Values 为字段候选值；字段间 AND、Values 内 OR。

    """

    def __init__(self):
        r"""
        :param _Name: <p>过滤字段名。DescribeRegistryList 支持 <code>name</code> / <code>search</code>（模糊搜索）与 <code>archived</code> / <code>status</code>（true / false / all）；DescribeRegistryRecordList 支持 <code>name</code> / <code>search</code>（模糊）、<code>descriptor-type</code>、<code>lifecycle-status</code>（精确）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Values: <p>过滤字段候选值列表；至少 1 项。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""<p>过滤字段名。DescribeRegistryList 支持 <code>name</code> / <code>search</code>（模糊搜索）与 <code>archived</code> / <code>status</code>（true / false / all）；DescribeRegistryRecordList 支持 <code>name</code> / <code>search</code>（模糊）、<code>descriptor-type</code>、<code>lifecycle-status</code>（精确）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""<p>过滤字段候选值列表；至少 1 项。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Values = params.get("Values")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudMCPSourceInput(AbstractModel):
    r"""MCP Record 内容来源。Type 判别 MANUAL 与 URL_IMPORT。

    """

    def __init__(self):
        r"""
        :param _Type: <p>来源类型。MANUAL：直接提交 MCP Descriptors JSON 文本；URL_IMPORT：从远端 MCP server.json URL 导入。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Descriptors: <p>Type=MANUAL 时必填；值为完整 MCP server.json 对象的 JSON 文本；完整 MCP 2025-12-11 标准校验由后端执行。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Descriptors: str
        :param _EndpointURL: <p>远端 MCP server.json URL；HTTPS。Type=URL_IMPORT 时必填。Version 从远端 initialize.serverInfo.version 观测获得，无需请求参数。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EndpointURL: str
        """
        self._Type = None
        self._Descriptors = None
        self._EndpointURL = None

    @property
    def Type(self):
        r"""<p>来源类型。MANUAL：直接提交 MCP Descriptors JSON 文本；URL_IMPORT：从远端 MCP server.json URL 导入。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Descriptors(self):
        r"""<p>Type=MANUAL 时必填；值为完整 MCP server.json 对象的 JSON 文本；完整 MCP 2025-12-11 标准校验由后端执行。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Descriptors

    @Descriptors.setter
    def Descriptors(self, Descriptors):
        self._Descriptors = Descriptors

    @property
    def EndpointURL(self):
        r"""<p>远端 MCP server.json URL；HTTPS。Type=URL_IMPORT 时必填。Version 从远端 initialize.serverInfo.version 观测获得，无需请求参数。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EndpointURL

    @EndpointURL.setter
    def EndpointURL(self, EndpointURL):
        self._EndpointURL = EndpointURL


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Descriptors = params.get("Descriptors")
        self._EndpointURL = params.get("EndpointURL")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudRecord(AbstractModel):
    r"""Registry Record 对象。Record 只保存元数据；协议描述符与内容状态请通过 Version 相关接口获取。

    """

    def __init__(self):
        r"""
        :param _RecordId: <p>Record ID；格式 <code>rec-</code> + 8 位小写字母/数字。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RecordId: str
        :param _RegistryId: <p>所属 Registry ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RegistryId: str
        :param _Name: <p>Record 名称；同一 Registry 内可重复。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Description: <p>描述。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _DescriptorType: <p>协议描述符类型；创建后不可变。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DescriptorType: str
        :param _LifecycleStatus: <p>生命周期状态。ACTIVE：可用；DELETED：软删除墓碑，不再参与常规查询、下发或版本配额。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LifecycleStatus: str
        :param _CreateTime: <p>创建时间，ISO 8601 UTC。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _UpdateTime: <p>最近一次更新时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        :param _AppId: <p>所属租户 AppId。</p><p>普通模式返回，MARKETPLACE 模式不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: int
        :param _CreatorUin: <p>创建者主账号 UIN。</p><p>普通模式返回，MARKETPLACE 模式不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorUin: str
        :param _CreatorSubAccountUin: <p>创建者子账号 UIN；主账号直接创建时为空。</p><p>普通模式返回，MARKETPLACE 模式不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorSubAccountUin: str
        :param _VersionCount: <p>Record 下未删除 Version 数量。</p><p>MARKETPLACE 模式仅统计市场可读版本。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionCount: int
        :param _LabelSet: <p>Record 下所有 Label Name（含未绑定 Label），包括系统 Label（stable / latest）和自定义 Label。仅名称，不含 VersionId、更新时间或操作者。</p><p>MARKETPLACE 模式仅统计市场可读版本。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LabelSet: list of str
        """
        self._RecordId = None
        self._RegistryId = None
        self._Name = None
        self._Description = None
        self._DescriptorType = None
        self._LifecycleStatus = None
        self._CreateTime = None
        self._UpdateTime = None
        self._AppId = None
        self._CreatorUin = None
        self._CreatorSubAccountUin = None
        self._VersionCount = None
        self._LabelSet = None

    @property
    def RecordId(self):
        r"""<p>Record ID；格式 <code>rec-</code> + 8 位小写字母/数字。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def RegistryId(self):
        r"""<p>所属 Registry ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def Name(self):
        r"""<p>Record 名称；同一 Registry 内可重复。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>描述。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def DescriptorType(self):
        r"""<p>协议描述符类型；创建后不可变。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DescriptorType

    @DescriptorType.setter
    def DescriptorType(self, DescriptorType):
        self._DescriptorType = DescriptorType

    @property
    def LifecycleStatus(self):
        r"""<p>生命周期状态。ACTIVE：可用；DELETED：软删除墓碑，不再参与常规查询、下发或版本配额。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LifecycleStatus

    @LifecycleStatus.setter
    def LifecycleStatus(self, LifecycleStatus):
        self._LifecycleStatus = LifecycleStatus

    @property
    def CreateTime(self):
        r"""<p>创建时间，ISO 8601 UTC。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>最近一次更新时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def AppId(self):
        r"""<p>所属租户 AppId。</p><p>普通模式返回，MARKETPLACE 模式不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def CreatorUin(self):
        r"""<p>创建者主账号 UIN。</p><p>普通模式返回，MARKETPLACE 模式不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def CreatorSubAccountUin(self):
        r"""<p>创建者子账号 UIN；主账号直接创建时为空。</p><p>普通模式返回，MARKETPLACE 模式不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorSubAccountUin

    @CreatorSubAccountUin.setter
    def CreatorSubAccountUin(self, CreatorSubAccountUin):
        self._CreatorSubAccountUin = CreatorSubAccountUin

    @property
    def VersionCount(self):
        r"""<p>Record 下未删除 Version 数量。</p><p>MARKETPLACE 模式仅统计市场可读版本。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._VersionCount

    @VersionCount.setter
    def VersionCount(self, VersionCount):
        self._VersionCount = VersionCount

    @property
    def LabelSet(self):
        r"""<p>Record 下所有 Label Name（含未绑定 Label），包括系统 Label（stable / latest）和自定义 Label。仅名称，不含 VersionId、更新时间或操作者。</p><p>MARKETPLACE 模式仅统计市场可读版本。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._LabelSet

    @LabelSet.setter
    def LabelSet(self, LabelSet):
        self._LabelSet = LabelSet


    def _deserialize(self, params):
        self._RecordId = params.get("RecordId")
        self._RegistryId = params.get("RegistryId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._DescriptorType = params.get("DescriptorType")
        self._LifecycleStatus = params.get("LifecycleStatus")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._AppId = params.get("AppId")
        self._CreatorUin = params.get("CreatorUin")
        self._CreatorSubAccountUin = params.get("CreatorSubAccountUin")
        self._VersionCount = params.get("VersionCount")
        self._LabelSet = params.get("LabelSet")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudRecordLabelMutation(AbstractModel):
    r"""Record Label 变更操作项。Operation=SET 时可携带 VersionId；DELETE 时禁止 VersionId。

    """

    def __init__(self):
        r"""
        :param _Operation: <p>操作类型。SET：创建或移动 Label；DELETE：删除自定义 Label（stable/latest 保留 Label 禁止删除）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Operation: str
        :param _Name: <p>Label 名称，长度 1..63，格式 ^[a-z][a-z0-9._-]{0,62}$，按小写规范化。stable、latest 为系统保留 Label。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _VersionId: <p>目标 Version ID。SET 时可选：省略表示未绑定（自定义 Label 允许，stable 禁止）；DELETE 时禁止携带。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionId: str
        :param _Reason: <p>变更原因，最大 1024 字符，可选。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Reason: str
        """
        self._Operation = None
        self._Name = None
        self._VersionId = None
        self._Reason = None

    @property
    def Operation(self):
        r"""<p>操作类型。SET：创建或移动 Label；DELETE：删除自定义 Label（stable/latest 保留 Label 禁止删除）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Operation

    @Operation.setter
    def Operation(self, Operation):
        self._Operation = Operation

    @property
    def Name(self):
        r"""<p>Label 名称，长度 1..63，格式 ^[a-z][a-z0-9._-]{0,62}$，按小写规范化。stable、latest 为系统保留 Label。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def VersionId(self):
        r"""<p>目标 Version ID。SET 时可选：省略表示未绑定（自定义 Label 允许，stable 禁止）；DELETE 时禁止携带。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Reason(self):
        r"""<p>变更原因，最大 1024 字符，可选。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Reason

    @Reason.setter
    def Reason(self, Reason):
        self._Reason = Reason


    def _deserialize(self, params):
        self._Operation = params.get("Operation")
        self._Name = params.get("Name")
        self._VersionId = params.get("VersionId")
        self._Reason = params.get("Reason")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudRecordVersion(AbstractModel):
    r"""Record 的版本信息，包含不可变描述符、来源配置与审批状态。DescribeRegistryRecordVersionList 另返回所属 Record 当前的 Name、Description、DescriptorType 展示投影；这些展示字段不属于版本快照，其他接口可不返回。

    """

    def __init__(self):
        r"""
        :param _VersionId: <p>Version ID；格式 <code>rv-</code> + 8 位小写字母/数字。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionId: str
        :param _RecordId: <p>所属 Record ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RecordId: str
        :param _Revision: <p>Version 递增序号（1 起）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Revision: int
        :param _Status: <p>Version 状态。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _ApprovalMode: <p>审批模式；创建时锁定，后续变更 Registry 审批模式不影响本 Version。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ApprovalMode: str
        :param _AppId: <p>所属租户 AppId。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: int
        :param _CreatorUin: <p>创建者主账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorUin: str
        :param _CreateTime: <p>创建时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _UpdateTime: <p>最近一次更新时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        :param _VersionName: <p>Version 别名（可选）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionName: str
        :param _Descriptors: <p>协议描述符对象。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Descriptors: str
        :param _SourceType: <p>内容来源。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SourceType: str
        :param _SourceConfig: <p>规范化来源配置对象。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SourceConfig: str
        :param _ContentStatus: <p>内容状态。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ContentStatus: str
        :param _ContentSHA256: <p>READY 内容 SHA-256。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ContentSHA256: str
        :param _ContentSizeBytes: <p>READY 内容字节数。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ContentSizeBytes: int
        :param _ConfigSHA256: <p>配置内容规范化后的 SHA-256（用于幂等去重）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ConfigSHA256: str
        :param _CreatorSubAccountUin: <p>创建者子账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorSubAccountUin: str
        :param _ApprovalActions: <p>Version 历次审批动作。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ApprovalActions: list of CloudVersionApprovalAction
        :param _ContentReadyTime: <p>文件内容就绪时间，UTC RFC3339 格式。</p><p>仅 TAR_PACKAGE 或 FILE 来源且 ContentStatus=READY 的版本返回；其他来源或未就绪文件为空。Skill 沿用现有 TAR 内容校验机制，Plugin 仅确认文件大小和完整性。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ContentReadyTime: str
        :param _ChangeLog: <p>本次 Version 的变更原因，最大 4096 字符；不可修改。Revision 1 或未填写时返回空字符串。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ChangeLog: str
        :param _LabelSet: <p>当前绑定该 Version 的 Label Name 列表（例如 stable / latest 或自定义 Label 名称）。未绑定 Label 不在此返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LabelSet: list of str
        :param _SupportedHarnessVersions: <p>该资产版本支持的 Harness 引擎与具体版本对象列表。</p><p>参数格式：元素为 HarnessVersionReference，包含必填的 HarnessEngine 和 HarnessEngineVersion，原样使用 DescribeHarnessEngineList 返回值；每个字段 1 至 128 字符，最多 128 项，按二元组区分大小写去重。不使用拼接标识、通配符或版本范围。</p><p>默认值：[]</p><p>随版本创建，不继承。省略或空列表表示未声明，不代表支持所有 Harness。旧字符串快照按未声明返回 []，不推断引擎，不匹配兼容筛选。supported_harness_engine 和 supported_harness_version 必须同时传入并精确匹配同一个对象；Managed Harness 按目标引擎与版本二元组校验。</p>
        :type SupportedHarnessVersions: list of HarnessVersionReference
        :param _Metadata: <p>版本元数据的 Name/Value 对象数组。</p><p>参数格式：每项仅包含必填的 Name、Value 两个字符串字段。Name 非空、小写且数组内唯一，不自动转换；重复 Name 即使 Value 相同也返回 InvalidParameter。Value 允许空字符串，保留大小写；不接受嵌套对象、数组或非字符串值。</p><p>默认值：空数组 []。创建新版本时省略或 [] 均为空，不继承；null、JSON 字符串和原生对象非法。响应按 Name 升序返回，旧 SQL NULL 归一为 []。服务内部使用 map[string]string，数据库 JSON 列保存对象。publisher 表示发布者展示名称；metadata.&lt;key&gt; 按完整小写名称精确筛选，规则不变。</p>
        :type Metadata: list of MetadataEntry
        :param _Name: <p>所属 Record 当前的名称。仅 DescribeRegistryRecordVersionList 在普通模式和市场模式中返回，用于卡片展示。</p><p>展示投影不保存到不可变版本快照；其他返回版本信息的接口可不包含此字段。</p>
        :type Name: str
        :param _Description: <p>所属 Record 当前的描述。仅 DescribeRegistryRecordVersionList 在普通模式和市场模式中返回，允许为空字符串。</p><p>Record 描述更新后，列表查询同步反映新值，包括空字符串；固定 VersionId、Descriptors 和其他版本内容不变。其他返回版本信息的接口可不包含此字段。</p>
        :type Description: str
        :param _DescriptorType: <p>所属 Record 的底层资产类型。仅 DescribeRegistryRecordVersionList 在普通模式和市场模式中返回，用于卡片展示及 descriptor_type 筛选。</p><p>取值包括 MCP、A2A、AGUI、CUSTOM、AGENT_SKILLS 和 PLUGIN。不新增 Kind 或 TOOL 类型；此展示投影不保存到版本快照，其他返回版本信息的接口可不包含此字段。</p>
        :type DescriptorType: str
        """
        self._VersionId = None
        self._RecordId = None
        self._Revision = None
        self._Status = None
        self._ApprovalMode = None
        self._AppId = None
        self._CreatorUin = None
        self._CreateTime = None
        self._UpdateTime = None
        self._VersionName = None
        self._Descriptors = None
        self._SourceType = None
        self._SourceConfig = None
        self._ContentStatus = None
        self._ContentSHA256 = None
        self._ContentSizeBytes = None
        self._ConfigSHA256 = None
        self._CreatorSubAccountUin = None
        self._ApprovalActions = None
        self._ContentReadyTime = None
        self._ChangeLog = None
        self._LabelSet = None
        self._SupportedHarnessVersions = None
        self._Metadata = None
        self._Name = None
        self._Description = None
        self._DescriptorType = None

    @property
    def VersionId(self):
        r"""<p>Version ID；格式 <code>rv-</code> + 8 位小写字母/数字。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def RecordId(self):
        r"""<p>所属 Record ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def Revision(self):
        r"""<p>Version 递增序号（1 起）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Revision

    @Revision.setter
    def Revision(self, Revision):
        self._Revision = Revision

    @property
    def Status(self):
        r"""<p>Version 状态。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ApprovalMode(self):
        r"""<p>审批模式；创建时锁定，后续变更 Registry 审批模式不影响本 Version。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ApprovalMode

    @ApprovalMode.setter
    def ApprovalMode(self, ApprovalMode):
        self._ApprovalMode = ApprovalMode

    @property
    def AppId(self):
        r"""<p>所属租户 AppId。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def CreatorUin(self):
        r"""<p>创建者主账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def CreateTime(self):
        r"""<p>创建时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>最近一次更新时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def VersionName(self):
        r"""<p>Version 别名（可选）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def Descriptors(self):
        r"""<p>协议描述符对象。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Descriptors

    @Descriptors.setter
    def Descriptors(self, Descriptors):
        self._Descriptors = Descriptors

    @property
    def SourceType(self):
        r"""<p>内容来源。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SourceType

    @SourceType.setter
    def SourceType(self, SourceType):
        self._SourceType = SourceType

    @property
    def SourceConfig(self):
        r"""<p>规范化来源配置对象。（JSON 字符串形式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SourceConfig

    @SourceConfig.setter
    def SourceConfig(self, SourceConfig):
        self._SourceConfig = SourceConfig

    @property
    def ContentStatus(self):
        r"""<p>内容状态。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ContentStatus

    @ContentStatus.setter
    def ContentStatus(self, ContentStatus):
        self._ContentStatus = ContentStatus

    @property
    def ContentSHA256(self):
        r"""<p>READY 内容 SHA-256。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ContentSHA256

    @ContentSHA256.setter
    def ContentSHA256(self, ContentSHA256):
        self._ContentSHA256 = ContentSHA256

    @property
    def ContentSizeBytes(self):
        r"""<p>READY 内容字节数。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ContentSizeBytes

    @ContentSizeBytes.setter
    def ContentSizeBytes(self, ContentSizeBytes):
        self._ContentSizeBytes = ContentSizeBytes

    @property
    def ConfigSHA256(self):
        r"""<p>配置内容规范化后的 SHA-256（用于幂等去重）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ConfigSHA256

    @ConfigSHA256.setter
    def ConfigSHA256(self, ConfigSHA256):
        self._ConfigSHA256 = ConfigSHA256

    @property
    def CreatorSubAccountUin(self):
        r"""<p>创建者子账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorSubAccountUin

    @CreatorSubAccountUin.setter
    def CreatorSubAccountUin(self, CreatorSubAccountUin):
        self._CreatorSubAccountUin = CreatorSubAccountUin

    @property
    def ApprovalActions(self):
        r"""<p>Version 历次审批动作。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CloudVersionApprovalAction
        """
        return self._ApprovalActions

    @ApprovalActions.setter
    def ApprovalActions(self, ApprovalActions):
        self._ApprovalActions = ApprovalActions

    @property
    def ContentReadyTime(self):
        r"""<p>文件内容就绪时间，UTC RFC3339 格式。</p><p>仅 TAR_PACKAGE 或 FILE 来源且 ContentStatus=READY 的版本返回；其他来源或未就绪文件为空。Skill 沿用现有 TAR 内容校验机制，Plugin 仅确认文件大小和完整性。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ContentReadyTime

    @ContentReadyTime.setter
    def ContentReadyTime(self, ContentReadyTime):
        self._ContentReadyTime = ContentReadyTime

    @property
    def ChangeLog(self):
        r"""<p>本次 Version 的变更原因，最大 4096 字符；不可修改。Revision 1 或未填写时返回空字符串。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ChangeLog

    @ChangeLog.setter
    def ChangeLog(self, ChangeLog):
        self._ChangeLog = ChangeLog

    @property
    def LabelSet(self):
        r"""<p>当前绑定该 Version 的 Label Name 列表（例如 stable / latest 或自定义 Label 名称）。未绑定 Label 不在此返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._LabelSet

    @LabelSet.setter
    def LabelSet(self, LabelSet):
        self._LabelSet = LabelSet

    @property
    def SupportedHarnessVersions(self):
        r"""<p>该资产版本支持的 Harness 引擎与具体版本对象列表。</p><p>参数格式：元素为 HarnessVersionReference，包含必填的 HarnessEngine 和 HarnessEngineVersion，原样使用 DescribeHarnessEngineList 返回值；每个字段 1 至 128 字符，最多 128 项，按二元组区分大小写去重。不使用拼接标识、通配符或版本范围。</p><p>默认值：[]</p><p>随版本创建，不继承。省略或空列表表示未声明，不代表支持所有 Harness。旧字符串快照按未声明返回 []，不推断引擎，不匹配兼容筛选。supported_harness_engine 和 supported_harness_version 必须同时传入并精确匹配同一个对象；Managed Harness 按目标引擎与版本二元组校验。</p>
        :rtype: list of HarnessVersionReference
        """
        return self._SupportedHarnessVersions

    @SupportedHarnessVersions.setter
    def SupportedHarnessVersions(self, SupportedHarnessVersions):
        self._SupportedHarnessVersions = SupportedHarnessVersions

    @property
    def Metadata(self):
        r"""<p>版本元数据的 Name/Value 对象数组。</p><p>参数格式：每项仅包含必填的 Name、Value 两个字符串字段。Name 非空、小写且数组内唯一，不自动转换；重复 Name 即使 Value 相同也返回 InvalidParameter。Value 允许空字符串，保留大小写；不接受嵌套对象、数组或非字符串值。</p><p>默认值：空数组 []。创建新版本时省略或 [] 均为空，不继承；null、JSON 字符串和原生对象非法。响应按 Name 升序返回，旧 SQL NULL 归一为 []。服务内部使用 map[string]string，数据库 JSON 列保存对象。publisher 表示发布者展示名称；metadata.&lt;key&gt; 按完整小写名称精确筛选，规则不变。</p>
        :rtype: list of MetadataEntry
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata

    @property
    def Name(self):
        r"""<p>所属 Record 当前的名称。仅 DescribeRegistryRecordVersionList 在普通模式和市场模式中返回，用于卡片展示。</p><p>展示投影不保存到不可变版本快照；其他返回版本信息的接口可不包含此字段。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>所属 Record 当前的描述。仅 DescribeRegistryRecordVersionList 在普通模式和市场模式中返回，允许为空字符串。</p><p>Record 描述更新后，列表查询同步反映新值，包括空字符串；固定 VersionId、Descriptors 和其他版本内容不变。其他返回版本信息的接口可不包含此字段。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def DescriptorType(self):
        r"""<p>所属 Record 的底层资产类型。仅 DescribeRegistryRecordVersionList 在普通模式和市场模式中返回，用于卡片展示及 descriptor_type 筛选。</p><p>取值包括 MCP、A2A、AGUI、CUSTOM、AGENT_SKILLS 和 PLUGIN。不新增 Kind 或 TOOL 类型；此展示投影不保存到版本快照，其他返回版本信息的接口可不包含此字段。</p>
        :rtype: str
        """
        return self._DescriptorType

    @DescriptorType.setter
    def DescriptorType(self, DescriptorType):
        self._DescriptorType = DescriptorType


    def _deserialize(self, params):
        self._VersionId = params.get("VersionId")
        self._RecordId = params.get("RecordId")
        self._Revision = params.get("Revision")
        self._Status = params.get("Status")
        self._ApprovalMode = params.get("ApprovalMode")
        self._AppId = params.get("AppId")
        self._CreatorUin = params.get("CreatorUin")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._VersionName = params.get("VersionName")
        self._Descriptors = params.get("Descriptors")
        self._SourceType = params.get("SourceType")
        self._SourceConfig = params.get("SourceConfig")
        self._ContentStatus = params.get("ContentStatus")
        self._ContentSHA256 = params.get("ContentSHA256")
        self._ContentSizeBytes = params.get("ContentSizeBytes")
        self._ConfigSHA256 = params.get("ConfigSHA256")
        self._CreatorSubAccountUin = params.get("CreatorSubAccountUin")
        if params.get("ApprovalActions") is not None:
            self._ApprovalActions = []
            for item in params.get("ApprovalActions"):
                obj = CloudVersionApprovalAction()
                obj._deserialize(item)
                self._ApprovalActions.append(obj)
        self._ContentReadyTime = params.get("ContentReadyTime")
        self._ChangeLog = params.get("ChangeLog")
        self._LabelSet = params.get("LabelSet")
        if params.get("SupportedHarnessVersions") is not None:
            self._SupportedHarnessVersions = []
            for item in params.get("SupportedHarnessVersions"):
                obj = HarnessVersionReference()
                obj._deserialize(item)
                self._SupportedHarnessVersions.append(obj)
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = MetadataEntry()
                obj._deserialize(item)
                self._Metadata.append(obj)
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._DescriptorType = params.get("DescriptorType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudRegistry(AbstractModel):
    r"""Registry 对象。包含注册中心的基本信息与 Record 计数。

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>Registry ID；格式 <code>reg-</code> + 8 位小写字母/数字。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RegistryId: str
        :param _Name: <p>Registry 同一 AppId + Region 唯一名称。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Description: <p>描述。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _ApprovalMode: <p>审批模式；AUTO 自动通过，MANUAL 需人工审批；创建时确定，不可修改。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ApprovalMode: str
        :param _Region: <p>Registry 所在腾讯云地域，如 <code>ap-guangzhou</code>。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _Status: <p>Registry 状态。ACTIVE / ARCHIVED。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _CreateTime: <p>创建时间，ISO 8601 UTC，如 <code>2026-08-11T10:00:00Z</code>。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _UpdateTime: <p>最近一次更新时间，ISO 8601 UTC。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        :param _RecordCount: <p>Registry 下 Record 总数。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RecordCount: int
        :param _Tags: <p>权威读取的腾讯云自定义标签，按 Key、Value 稳定排序；无标签时固定返回空数组，不返回 null。</p>
        :type Tags: list of CloudTag
        :param _PublishedRecordCount: <p>Stable Label 已绑定的 Record 数量。Approved Version 数量和可对外消费的 Record 数量已不再等价。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PublishedRecordCount: int
        :param _AppId: <p>所属租户 AppId。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: int
        :param _CreatorUin: <p>创建者主账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorUin: str
        :param _CreatorSubAccountUin: <p>创建者子账号 UIN；主账号直接创建时为空字符串。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorSubAccountUin: str
        """
        self._RegistryId = None
        self._Name = None
        self._Description = None
        self._ApprovalMode = None
        self._Region = None
        self._Status = None
        self._CreateTime = None
        self._UpdateTime = None
        self._RecordCount = None
        self._Tags = None
        self._PublishedRecordCount = None
        self._AppId = None
        self._CreatorUin = None
        self._CreatorSubAccountUin = None

    @property
    def RegistryId(self):
        r"""<p>Registry ID；格式 <code>reg-</code> + 8 位小写字母/数字。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def Name(self):
        r"""<p>Registry 同一 AppId + Region 唯一名称。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>描述。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def ApprovalMode(self):
        r"""<p>审批模式；AUTO 自动通过，MANUAL 需人工审批；创建时确定，不可修改。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ApprovalMode

    @ApprovalMode.setter
    def ApprovalMode(self, ApprovalMode):
        self._ApprovalMode = ApprovalMode

    @property
    def Region(self):
        r"""<p>Registry 所在腾讯云地域，如 <code>ap-guangzhou</code>。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Status(self):
        r"""<p>Registry 状态。ACTIVE / ARCHIVED。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreateTime(self):
        r"""<p>创建时间，ISO 8601 UTC，如 <code>2026-08-11T10:00:00Z</code>。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>最近一次更新时间，ISO 8601 UTC。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def RecordCount(self):
        r"""<p>Registry 下 Record 总数。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RecordCount

    @RecordCount.setter
    def RecordCount(self, RecordCount):
        self._RecordCount = RecordCount

    @property
    def Tags(self):
        r"""<p>权威读取的腾讯云自定义标签，按 Key、Value 稳定排序；无标签时固定返回空数组，不返回 null。</p>
        :rtype: list of CloudTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def PublishedRecordCount(self):
        r"""<p>Stable Label 已绑定的 Record 数量。Approved Version 数量和可对外消费的 Record 数量已不再等价。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._PublishedRecordCount

    @PublishedRecordCount.setter
    def PublishedRecordCount(self, PublishedRecordCount):
        self._PublishedRecordCount = PublishedRecordCount

    @property
    def AppId(self):
        r"""<p>所属租户 AppId。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def CreatorUin(self):
        r"""<p>创建者主账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def CreatorSubAccountUin(self):
        r"""<p>创建者子账号 UIN；主账号直接创建时为空字符串。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorSubAccountUin

    @CreatorSubAccountUin.setter
    def CreatorSubAccountUin(self, CreatorSubAccountUin):
        self._CreatorSubAccountUin = CreatorSubAccountUin


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._ApprovalMode = params.get("ApprovalMode")
        self._Region = params.get("Region")
        self._Status = params.get("Status")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._RecordCount = params.get("RecordCount")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = CloudTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._PublishedRecordCount = params.get("PublishedRecordCount")
        self._AppId = params.get("AppId")
        self._CreatorUin = params.get("CreatorUin")
        self._CreatorSubAccountUin = params.get("CreatorSubAccountUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudSkillSourceInput(AbstractModel):
    r"""AGENT_SKILLS 内容来源。Type 判别 MANUAL 与 TAR_PACKAGE 两种模式。

    """

    def __init__(self):
        r"""
        :param _Type: <p>来源类型。MANUAL：直接提交 SKILL.md 文本；TAR_PACKAGE：由服务端签发 COS PUT 预签名 URL，客户端上传后由服务端异步校验。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _SkillMd: <p>SKILL.md 原文；Type=MANUAL 时必填非空；Type=TAR_PACKAGE 时不得提供。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SkillMd: str
        """
        self._Type = None
        self._SkillMd = None

    @property
    def Type(self):
        r"""<p>来源类型。MANUAL：直接提交 SKILL.md 文本；TAR_PACKAGE：由服务端签发 COS PUT 预签名 URL，客户端上传后由服务端异步校验。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def SkillMd(self):
        r"""<p>SKILL.md 原文；Type=MANUAL 时必填非空；Type=TAR_PACKAGE 时不得提供。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SkillMd

    @SkillMd.setter
    def SkillMd(self, SkillMd):
        self._SkillMd = SkillMd


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._SkillMd = params.get("SkillMd")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudTag(AbstractModel):
    r"""腾讯云自定义标签。

    """

    def __init__(self):
        r"""
        :param _Key: <p>自定义标签键；不可使用 qcs:、project 或项目预留前缀，且不可包含首尾空格。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: <p>自定义标签值，不可包含首尾空格。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>自定义标签键；不可使用 qcs:、project 或项目预留前缀，且不可包含首尾空格。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>自定义标签值，不可包含首尾空格。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudVersionApprovalAction(AbstractModel):
    r"""Version 一次审批动作条目。

    """

    def __init__(self):
        r"""
        :param _ActionId: <p>动作 ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ActionId: str
        :param _ActionType: <p>动作类型。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ActionType: str
        :param _ActorType: <p>动作发起者类型。USER 用户；SYSTEM 系统自动通过。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ActorType: str
        :param _ActorUin: <p>发起者主账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ActorUin: str
        :param _ActorSubAccountUin: <p>发起者子账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ActorSubAccountUin: str
        :param _Comment: <p>动作留言。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Comment: str
        :param _CreateTime: <p>发生时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _RequestId: <p>对应云 API 请求的 RequestId。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RequestId: str
        """
        self._ActionId = None
        self._ActionType = None
        self._ActorType = None
        self._ActorUin = None
        self._ActorSubAccountUin = None
        self._Comment = None
        self._CreateTime = None
        self._RequestId = None

    @property
    def ActionId(self):
        r"""<p>动作 ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ActionId

    @ActionId.setter
    def ActionId(self, ActionId):
        self._ActionId = ActionId

    @property
    def ActionType(self):
        r"""<p>动作类型。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ActionType

    @ActionType.setter
    def ActionType(self, ActionType):
        self._ActionType = ActionType

    @property
    def ActorType(self):
        r"""<p>动作发起者类型。USER 用户；SYSTEM 系统自动通过。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ActorType

    @ActorType.setter
    def ActorType(self, ActorType):
        self._ActorType = ActorType

    @property
    def ActorUin(self):
        r"""<p>发起者主账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ActorUin

    @ActorUin.setter
    def ActorUin(self, ActorUin):
        self._ActorUin = ActorUin

    @property
    def ActorSubAccountUin(self):
        r"""<p>发起者子账号 UIN。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ActorSubAccountUin

    @ActorSubAccountUin.setter
    def ActorSubAccountUin(self, ActorSubAccountUin):
        self._ActorSubAccountUin = ActorSubAccountUin

    @property
    def Comment(self):
        r"""<p>动作留言。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment

    @property
    def CreateTime(self):
        r"""<p>发生时间。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def RequestId(self):
        r"""<p>对应云 API 请求的 RequestId。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ActionId = params.get("ActionId")
        self._ActionType = params.get("ActionType")
        self._ActorType = params.get("ActorType")
        self._ActorUin = params.get("ActorUin")
        self._ActorSubAccountUin = params.get("ActorSubAccountUin")
        self._Comment = params.get("Comment")
        self._CreateTime = params.get("CreateTime")
        self._RequestId = params.get("RequestId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ComputerConfiguration(AbstractModel):
    r"""桌面电脑环境类沙箱配置

    """

    def __init__(self):
        r"""
        :param _WAAConfiguration: <p>waa沙箱工具配置</p>
        :type WAAConfiguration: :class:`tencentcloud.ags.v20250920.models.WAAConfiguration`
        :param _OSWorldConfiguration: <p>配置内置 OSWorld</p>
        :type OSWorldConfiguration: :class:`tencentcloud.ags.v20250920.models.OSWorldConfiguration`
        """
        self._WAAConfiguration = None
        self._OSWorldConfiguration = None

    @property
    def WAAConfiguration(self):
        r"""<p>waa沙箱工具配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.WAAConfiguration`
        """
        return self._WAAConfiguration

    @WAAConfiguration.setter
    def WAAConfiguration(self, WAAConfiguration):
        self._WAAConfiguration = WAAConfiguration

    @property
    def OSWorldConfiguration(self):
        r"""<p>配置内置 OSWorld</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.OSWorldConfiguration`
        """
        return self._OSWorldConfiguration

    @OSWorldConfiguration.setter
    def OSWorldConfiguration(self, OSWorldConfiguration):
        self._OSWorldConfiguration = OSWorldConfiguration


    def _deserialize(self, params):
        if params.get("WAAConfiguration") is not None:
            self._WAAConfiguration = WAAConfiguration()
            self._WAAConfiguration._deserialize(params.get("WAAConfiguration"))
        if params.get("OSWorldConfiguration") is not None:
            self._OSWorldConfiguration = OSWorldConfiguration()
            self._OSWorldConfiguration._deserialize(params.get("OSWorldConfiguration"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CosSource(AbstractModel):
    r"""COS 存储源配置

    """

    def __init__(self):
        r"""
        :param _Endpoint: COS 访问 Endpoint
注意：此字段可能返回 null，表示取不到有效值。
        :type Endpoint: str
        :param _BucketName: COS Bucket 名称
注意：此字段可能返回 null，表示取不到有效值。
        :type BucketName: str
        :param _BucketPath: 已固化的 COS Bucket 路径，不包含模板变量
注意：此字段可能返回 null，表示取不到有效值。
        :type BucketPath: str
        """
        self._Endpoint = None
        self._BucketName = None
        self._BucketPath = None

    @property
    def Endpoint(self):
        r"""COS 访问 Endpoint
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Endpoint

    @Endpoint.setter
    def Endpoint(self, Endpoint):
        self._Endpoint = Endpoint

    @property
    def BucketName(self):
        r"""COS Bucket 名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BucketName

    @BucketName.setter
    def BucketName(self, BucketName):
        self._BucketName = BucketName

    @property
    def BucketPath(self):
        r"""已固化的 COS Bucket 路径，不包含模板变量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BucketPath

    @BucketPath.setter
    def BucketPath(self, BucketPath):
        self._BucketPath = BucketPath


    def _deserialize(self, params):
        self._Endpoint = params.get("Endpoint")
        self._BucketName = params.get("BucketName")
        self._BucketPath = params.get("BucketPath")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CosSpec(AbstractModel):
    r"""COS 存储模板；BucketPathPattern 表达派生规则

    """

    def __init__(self):
        r"""
        :param _Endpoint: <p>COS 访问域名。</p><p>填写 default 时，系统生成默认访问域名。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Endpoint: str
        :param _BucketName: <p>COS 存储桶名称。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BucketName: str
        :param _BucketPathPattern: <p>COS 存储桶内的路径模板。</p><p>参数格式：支持 ${reuse_key} 变量，派生时替换为实际复用键。</p><p>入参限制：新建存储模板时必须包含 ${reuse_key}。</p><p>历史固定路径模板仍兼容。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BucketPathPattern: str
        """
        self._Endpoint = None
        self._BucketName = None
        self._BucketPathPattern = None

    @property
    def Endpoint(self):
        r"""<p>COS 访问域名。</p><p>填写 default 时，系统生成默认访问域名。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Endpoint

    @Endpoint.setter
    def Endpoint(self, Endpoint):
        self._Endpoint = Endpoint

    @property
    def BucketName(self):
        r"""<p>COS 存储桶名称。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BucketName

    @BucketName.setter
    def BucketName(self, BucketName):
        self._BucketName = BucketName

    @property
    def BucketPathPattern(self):
        r"""<p>COS 存储桶内的路径模板。</p><p>参数格式：支持 ${reuse_key} 变量，派生时替换为实际复用键。</p><p>入参限制：新建存储模板时必须包含 ${reuse_key}。</p><p>历史固定路径模板仍兼容。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BucketPathPattern

    @BucketPathPattern.setter
    def BucketPathPattern(self, BucketPathPattern):
        self._BucketPathPattern = BucketPathPattern


    def _deserialize(self, params):
        self._Endpoint = params.get("Endpoint")
        self._BucketName = params.get("BucketName")
        self._BucketPathPattern = params.get("BucketPathPattern")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CosStorageSource(AbstractModel):
    r"""沙箱实例对象存储挂载配置

    """

    def __init__(self):
        r"""
        :param _Endpoint: 对象存储访问域名
        :type Endpoint: str
        :param _BucketName: 对象存储桶名称
        :type BucketName: str
        :param _BucketPath: 对象存储桶路径，必须为以/起始的绝对路径
        :type BucketPath: str
        """
        self._Endpoint = None
        self._BucketName = None
        self._BucketPath = None

    @property
    def Endpoint(self):
        r"""对象存储访问域名
        :rtype: str
        """
        return self._Endpoint

    @Endpoint.setter
    def Endpoint(self, Endpoint):
        self._Endpoint = Endpoint

    @property
    def BucketName(self):
        r"""对象存储桶名称
        :rtype: str
        """
        return self._BucketName

    @BucketName.setter
    def BucketName(self, BucketName):
        self._BucketName = BucketName

    @property
    def BucketPath(self):
        r"""对象存储桶路径，必须为以/起始的绝对路径
        :rtype: str
        """
        return self._BucketPath

    @BucketPath.setter
    def BucketPath(self, BucketPath):
        self._BucketPath = BucketPath


    def _deserialize(self, params):
        self._Endpoint = params.get("Endpoint")
        self._BucketName = params.get("BucketName")
        self._BucketPath = params.get("BucketPath")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAPIKeyRequest(AbstractModel):
    r"""CreateAPIKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: API密钥名称，方便用户记忆
        :type Name: str
        """
        self._Name = None

    @property
    def Name(self):
        r"""API密钥名称，方便用户记忆
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAPIKeyResponse(AbstractModel):
    r"""CreateAPIKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: 用户传入的API密钥名称，方便用户记忆
        :type Name: str
        :param _APIKey: 生成的API密钥，仅返回此一次，后续无法获取
        :type APIKey: str
        :param _KeyId: API密钥ID
        :type KeyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Name = None
        self._APIKey = None
        self._KeyId = None
        self._RequestId = None

    @property
    def Name(self):
        r"""用户传入的API密钥名称，方便用户记忆
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def APIKey(self):
        r"""生成的API密钥，仅返回此一次，后续无法获取
        :rtype: str
        """
        return self._APIKey

    @APIKey.setter
    def APIKey(self, APIKey):
        self._APIKey = APIKey

    @property
    def KeyId(self):
        r"""API密钥ID
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._APIKey = params.get("APIKey")
        self._KeyId = params.get("KeyId")
        self._RequestId = params.get("RequestId")


class CreateDeploymentRequest(AbstractModel):
    r"""CreateDeployment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeploymentName: <p>唯一的 Deployment 名称，必须符合 DNS-1123 命名规范，创建后不可修改。</p>
        :type DeploymentName: str
        :param _ToolId: <p>用于关联 Sandbox Tool 的标识，格式为 sdt- 加 8 位小写 base36 字符。</p>
        :type ToolId: str
        :param _ScalingConfiguration: <p>伸缩配置；省略的成员由服务端补全默认值。</p>
        :type ScalingConfiguration: :class:`tencentcloud.ags.v20250920.models.ScalingConfiguration`
        :param _LifecycleConfiguration: <p>空闲生命周期配置；省略的成员由服务端补全默认值。</p>
        :type LifecycleConfiguration: :class:`tencentcloud.ags.v20250920.models.LifecycleConfiguration`
        :param _AffinityConfiguration: <p>Affinity 配置；省略或空 Mode 表示不启用。</p>
        :type AffinityConfiguration: :class:`tencentcloud.ags.v20250920.models.AffinityConfiguration`
        :param _Tags: <p>标签</p>
        :type Tags: list of Tag
        """
        self._DeploymentName = None
        self._ToolId = None
        self._ScalingConfiguration = None
        self._LifecycleConfiguration = None
        self._AffinityConfiguration = None
        self._Tags = None

    @property
    def DeploymentName(self):
        r"""<p>唯一的 Deployment 名称，必须符合 DNS-1123 命名规范，创建后不可修改。</p>
        :rtype: str
        """
        return self._DeploymentName

    @DeploymentName.setter
    def DeploymentName(self, DeploymentName):
        self._DeploymentName = DeploymentName

    @property
    def ToolId(self):
        r"""<p>用于关联 Sandbox Tool 的标识，格式为 sdt- 加 8 位小写 base36 字符。</p>
        :rtype: str
        """
        return self._ToolId

    @ToolId.setter
    def ToolId(self, ToolId):
        self._ToolId = ToolId

    @property
    def ScalingConfiguration(self):
        r"""<p>伸缩配置；省略的成员由服务端补全默认值。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ScalingConfiguration`
        """
        return self._ScalingConfiguration

    @ScalingConfiguration.setter
    def ScalingConfiguration(self, ScalingConfiguration):
        self._ScalingConfiguration = ScalingConfiguration

    @property
    def LifecycleConfiguration(self):
        r"""<p>空闲生命周期配置；省略的成员由服务端补全默认值。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.LifecycleConfiguration`
        """
        return self._LifecycleConfiguration

    @LifecycleConfiguration.setter
    def LifecycleConfiguration(self, LifecycleConfiguration):
        self._LifecycleConfiguration = LifecycleConfiguration

    @property
    def AffinityConfiguration(self):
        r"""<p>Affinity 配置；省略或空 Mode 表示不启用。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AffinityConfiguration`
        """
        return self._AffinityConfiguration

    @AffinityConfiguration.setter
    def AffinityConfiguration(self, AffinityConfiguration):
        self._AffinityConfiguration = AffinityConfiguration

    @property
    def Tags(self):
        r"""<p>标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._DeploymentName = params.get("DeploymentName")
        self._ToolId = params.get("ToolId")
        if params.get("ScalingConfiguration") is not None:
            self._ScalingConfiguration = ScalingConfiguration()
            self._ScalingConfiguration._deserialize(params.get("ScalingConfiguration"))
        if params.get("LifecycleConfiguration") is not None:
            self._LifecycleConfiguration = LifecycleConfiguration()
            self._LifecycleConfiguration._deserialize(params.get("LifecycleConfiguration"))
        if params.get("AffinityConfiguration") is not None:
            self._AffinityConfiguration = AffinityConfiguration()
            self._AffinityConfiguration._deserialize(params.get("AffinityConfiguration"))
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateDeploymentResponse(AbstractModel):
    r"""CreateDeployment返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Deployment: <p>已创建并完成默认值物化的 Deployment。</p>
        :type Deployment: :class:`tencentcloud.ags.v20250920.models.Deployment`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Deployment = None
        self._RequestId = None

    @property
    def Deployment(self):
        r"""<p>已创建并完成默认值物化的 Deployment。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.Deployment`
        """
        return self._Deployment

    @Deployment.setter
    def Deployment(self, Deployment):
        self._Deployment = Deployment

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Deployment") is not None:
            self._Deployment = Deployment()
            self._Deployment._deserialize(params.get("Deployment"))
        self._RequestId = params.get("RequestId")


class CreatePreCacheImageCleanupPolicyRequest(AbstractModel):
    r"""CreatePreCacheImageCleanupPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>策略名</p>
        :type Name: str
        :param _IdleTTL: <p>闲置过期时间</p><p>参数格式：正数 m/h/d</p>
        :type IdleTTL: str
        :param _RegistryHost: <p>镜像仓库地址</p><p>入参限制：精准匹配，不传或空串表示不限，最多 255 字符</p>
        :type RegistryHost: str
        :param _RepoPattern: <p>镜像仓库名</p><p>入参限制：正则匹配，最多 256 字符，编译后指令数不超过 128，账号全部启用策略合计不超过 1280；不传或空串表示全部 Repo</p>
        :type RepoPattern: str
        :param _Enabled: <p>策略启用配置</p><p>枚举值：</p><ul><li>true： 启用策略</li><li>false： 禁用策略</li></ul><p>默认值：true</p>
        :type Enabled: bool
        """
        self._Name = None
        self._IdleTTL = None
        self._RegistryHost = None
        self._RepoPattern = None
        self._Enabled = None

    @property
    def Name(self):
        r"""<p>策略名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def IdleTTL(self):
        r"""<p>闲置过期时间</p><p>参数格式：正数 m/h/d</p>
        :rtype: str
        """
        return self._IdleTTL

    @IdleTTL.setter
    def IdleTTL(self, IdleTTL):
        self._IdleTTL = IdleTTL

    @property
    def RegistryHost(self):
        r"""<p>镜像仓库地址</p><p>入参限制：精准匹配，不传或空串表示不限，最多 255 字符</p>
        :rtype: str
        """
        return self._RegistryHost

    @RegistryHost.setter
    def RegistryHost(self, RegistryHost):
        self._RegistryHost = RegistryHost

    @property
    def RepoPattern(self):
        r"""<p>镜像仓库名</p><p>入参限制：正则匹配，最多 256 字符，编译后指令数不超过 128，账号全部启用策略合计不超过 1280；不传或空串表示全部 Repo</p>
        :rtype: str
        """
        return self._RepoPattern

    @RepoPattern.setter
    def RepoPattern(self, RepoPattern):
        self._RepoPattern = RepoPattern

    @property
    def Enabled(self):
        r"""<p>策略启用配置</p><p>枚举值：</p><ul><li>true： 启用策略</li><li>false： 禁用策略</li></ul><p>默认值：true</p>
        :rtype: bool
        """
        return self._Enabled

    @Enabled.setter
    def Enabled(self, Enabled):
        self._Enabled = Enabled


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._IdleTTL = params.get("IdleTTL")
        self._RegistryHost = params.get("RegistryHost")
        self._RepoPattern = params.get("RepoPattern")
        self._Enabled = params.get("Enabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreatePreCacheImageCleanupPolicyResponse(AbstractModel):
    r"""CreatePreCacheImageCleanupPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CleanupPolicy: <p>清理策略详情</p>
        :type CleanupPolicy: :class:`tencentcloud.ags.v20250920.models.PreCacheImageCleanupPolicy`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CleanupPolicy = None
        self._RequestId = None

    @property
    def CleanupPolicy(self):
        r"""<p>清理策略详情</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.PreCacheImageCleanupPolicy`
        """
        return self._CleanupPolicy

    @CleanupPolicy.setter
    def CleanupPolicy(self, CleanupPolicy):
        self._CleanupPolicy = CleanupPolicy

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("CleanupPolicy") is not None:
            self._CleanupPolicy = PreCacheImageCleanupPolicy()
            self._CleanupPolicy._deserialize(params.get("CleanupPolicy"))
        self._RequestId = params.get("RequestId")


class CreatePreCacheImageTaskRequest(AbstractModel):
    r"""CreatePreCacheImageTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Image: <p>镜像地址。仅支持 repository:tag、repository@sha256:&lt;64 位摘要&gt; 或 repository:tag@sha256:&lt;64 位摘要&gt;。</p>
        :type Image: str
        :param _ImageRegistryType: <p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code></p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :type ImageRegistryType: str
        :param _ImageRegistryConfig: <p>镜像仓库配置</p>
        :type ImageRegistryConfig: :class:`tencentcloud.ags.v20250920.models.ImageRegistryConfig`
        :param _PreCacheType: <p>镜像预热类型</p><p>枚举值：</p><ul><li>image： 镜像预热</li><li>image_volume： 镜像卷预热</li></ul><p>默认值：image</p>
        :type PreCacheType: str
        :param _IdleTTL: <p>镜像或镜像卷的闲置清理设置。</p><p>枚举值：</p><ul><li>inherit： 继承账号配置的自动清理策略</li><li>0： 永不自动清理</li><li>正整数加 m/h/d： 空闲相应时间后自动清理</li></ul><p>默认值：inherit</p><p>新建资源时，未传此参数则继承账号策略。重复预热并复用已有资源时，未传此参数则保留原设置。</p>
        :type IdleTTL: str
        """
        self._Image = None
        self._ImageRegistryType = None
        self._ImageRegistryConfig = None
        self._PreCacheType = None
        self._IdleTTL = None

    @property
    def Image(self):
        r"""<p>镜像地址。仅支持 repository:tag、repository@sha256:&lt;64 位摘要&gt; 或 repository:tag@sha256:&lt;64 位摘要&gt;。</p>
        :rtype: str
        """
        return self._Image

    @Image.setter
    def Image(self, Image):
        self._Image = Image

    @property
    def ImageRegistryType(self):
        r"""<p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code></p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :rtype: str
        """
        return self._ImageRegistryType

    @ImageRegistryType.setter
    def ImageRegistryType(self, ImageRegistryType):
        self._ImageRegistryType = ImageRegistryType

    @property
    def ImageRegistryConfig(self):
        r"""<p>镜像仓库配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ImageRegistryConfig`
        """
        return self._ImageRegistryConfig

    @ImageRegistryConfig.setter
    def ImageRegistryConfig(self, ImageRegistryConfig):
        self._ImageRegistryConfig = ImageRegistryConfig

    @property
    def PreCacheType(self):
        r"""<p>镜像预热类型</p><p>枚举值：</p><ul><li>image： 镜像预热</li><li>image_volume： 镜像卷预热</li></ul><p>默认值：image</p>
        :rtype: str
        """
        return self._PreCacheType

    @PreCacheType.setter
    def PreCacheType(self, PreCacheType):
        self._PreCacheType = PreCacheType

    @property
    def IdleTTL(self):
        r"""<p>镜像或镜像卷的闲置清理设置。</p><p>枚举值：</p><ul><li>inherit： 继承账号配置的自动清理策略</li><li>0： 永不自动清理</li><li>正整数加 m/h/d： 空闲相应时间后自动清理</li></ul><p>默认值：inherit</p><p>新建资源时，未传此参数则继承账号策略。重复预热并复用已有资源时，未传此参数则保留原设置。</p>
        :rtype: str
        """
        return self._IdleTTL

    @IdleTTL.setter
    def IdleTTL(self, IdleTTL):
        self._IdleTTL = IdleTTL


    def _deserialize(self, params):
        self._Image = params.get("Image")
        self._ImageRegistryType = params.get("ImageRegistryType")
        if params.get("ImageRegistryConfig") is not None:
            self._ImageRegistryConfig = ImageRegistryConfig()
            self._ImageRegistryConfig._deserialize(params.get("ImageRegistryConfig"))
        self._PreCacheType = params.get("PreCacheType")
        self._IdleTTL = params.get("IdleTTL")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreatePreCacheImageTaskResponse(AbstractModel):
    r"""CreatePreCacheImageTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Image: <p>镜像地址</p>
        :type Image: str
        :param _ImageDigest: <p>镜像 Digest</p>
        :type ImageDigest: str
        :param _ImageRegistryType: <p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>。</p>
        :type ImageRegistryType: str
        :param _PreCacheImageId: <p>预热资源 ID。普通镜像以 pcimg- 开头，镜像卷以 pcvol- 开头。</p><p>使用此 ID 调用 DescribePreCacheImageTask 查询进度。查询镜像卷时，同时指定 PreCacheType 为 image_volume。</p>
        :type PreCacheImageId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Image = None
        self._ImageDigest = None
        self._ImageRegistryType = None
        self._PreCacheImageId = None
        self._RequestId = None

    @property
    def Image(self):
        r"""<p>镜像地址</p>
        :rtype: str
        """
        return self._Image

    @Image.setter
    def Image(self, Image):
        self._Image = Image

    @property
    def ImageDigest(self):
        r"""<p>镜像 Digest</p>
        :rtype: str
        """
        return self._ImageDigest

    @ImageDigest.setter
    def ImageDigest(self, ImageDigest):
        self._ImageDigest = ImageDigest

    @property
    def ImageRegistryType(self):
        r"""<p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>。</p>
        :rtype: str
        """
        return self._ImageRegistryType

    @ImageRegistryType.setter
    def ImageRegistryType(self, ImageRegistryType):
        self._ImageRegistryType = ImageRegistryType

    @property
    def PreCacheImageId(self):
        r"""<p>预热资源 ID。普通镜像以 pcimg- 开头，镜像卷以 pcvol- 开头。</p><p>使用此 ID 调用 DescribePreCacheImageTask 查询进度。查询镜像卷时，同时指定 PreCacheType 为 image_volume。</p>
        :rtype: str
        """
        return self._PreCacheImageId

    @PreCacheImageId.setter
    def PreCacheImageId(self, PreCacheImageId):
        self._PreCacheImageId = PreCacheImageId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Image = params.get("Image")
        self._ImageDigest = params.get("ImageDigest")
        self._ImageRegistryType = params.get("ImageRegistryType")
        self._PreCacheImageId = params.get("PreCacheImageId")
        self._RequestId = params.get("RequestId")


class CreateRegistryRecordRequest(AbstractModel):
    r"""CreateRegistryRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>所属 Registry ID。</p>
        :type RegistryId: str
        :param _Name: <p>Record 名称，长度 1..255，同一租户、Registry 内按规范化 Name 唯一（大小写不敏感）；软删除后允许复用。</p>
        :type Name: str
        :param _DescriptorType: <p>资产类型。取值包括 MCP、A2A、AGUI、CUSTOM、AGENT_SKILLS 和 PLUGIN。Record 创建后不可修改。PLUGIN 按通用文件资产保存，由运行端解析和加载。</p>
        :type DescriptorType: str
        :param _Description: <p>Record 描述，最大 4096 字符，可选，默认空。</p>
        :type Description: str
        :param _VersionName: <p>Revision 1 的展示名称，可选。</p>
        :type VersionName: str
        :param _MCPSource: <p>DescriptorType=MCP 时必填，其他类型禁止。</p>
        :type MCPSource: :class:`tencentcloud.ags.v20250920.models.CloudMCPSourceInput`
        :param _AgentSource: <p>DescriptorType=A2A 或 AGUI 时必填，其他类型禁止。</p>
        :type AgentSource: :class:`tencentcloud.ags.v20250920.models.CloudAgentSourceInput`
        :param _SkillSource: <p>DescriptorType=AGENT_SKILLS 时必填，其他类型禁止。</p>
        :type SkillSource: :class:`tencentcloud.ags.v20250920.models.CloudSkillSourceInput`
        :param _CustomDescriptors: <p>DescriptorType=CUSTOM 时必填，其他类型禁止。内容必须是 JSON object 字符串；服务端解析后写入 CloudRecordVersion.Descriptors，Version 的 SourceType 固定为 MANUAL、SourceConfig 固定为空对象。</p>
        :type CustomDescriptors: str
        :param _FileSource: <p>Plugin 通用文件来源。DescriptorType=PLUGIN 时必填，其他类型禁止。</p><p>入参限制：Create 仅支持 Type=FILE；声明 SizeBytes 为 1..54525952 字节，可选 SHA256 为 64 位小写十六进制摘要。</p><p>Registry 保存原始文件，不校验插件内容格式或语义；由运行端解析和加载。Skill 继续使用原 SkillSource。</p>
        :type FileSource: :class:`tencentcloud.ags.v20250920.models.CloudFileSourceInput`
        :param _SupportedHarnessVersions: <p>本版本支持的 HarnessVersionReference 对象列表；每项包含 HarnessEngine 和 HarnessEngineVersion，原样使用 DescribeHarnessEngineList 返回的选项。</p><p>入参限制：两个字段均必填，各为 1 至 128 字符的精确值，区分大小写，不含空白、通配符或版本范围；最多 128 项，按引擎与版本二元组去重。不接受旧字符串数组、null、缺少字段或额外字段。</p><p>省略或空数组表示未声明，不继承前一版本，不代表支持所有 Harness。兼容性按同一对象的引擎与版本共同判断。修改兼容声明需创建新 Version，文件资产可通过 FileSource.Type=VERSION 复用制品。</p>
        :type SupportedHarnessVersions: list of HarnessVersionReference
        :param _Metadata: <p>版本元数据的 Name/Value 对象数组。</p><p>参数格式：每项仅包含必填的 Name、Value 两个字符串字段。Name 非空、小写且数组内唯一，不自动转换；重复 Name 即使 Value 相同也返回 InvalidParameter。Value 允许空字符串，保留大小写；不接受嵌套对象、数组或非字符串值。</p><p>默认值：空数组 []。创建新版本时省略或 [] 均为空，不继承；null、JSON 字符串和原生对象非法。响应按 Name 升序返回，旧 SQL NULL 归一为 []。服务内部使用 map[string]string，数据库 JSON 列保存对象。publisher 表示发布者展示名称；metadata.&lt;key&gt; 按完整小写名称精确筛选，规则不变。</p>
        :type Metadata: list of MetadataEntry
        """
        self._RegistryId = None
        self._Name = None
        self._DescriptorType = None
        self._Description = None
        self._VersionName = None
        self._MCPSource = None
        self._AgentSource = None
        self._SkillSource = None
        self._CustomDescriptors = None
        self._FileSource = None
        self._SupportedHarnessVersions = None
        self._Metadata = None

    @property
    def RegistryId(self):
        r"""<p>所属 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def Name(self):
        r"""<p>Record 名称，长度 1..255，同一租户、Registry 内按规范化 Name 唯一（大小写不敏感）；软删除后允许复用。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DescriptorType(self):
        r"""<p>资产类型。取值包括 MCP、A2A、AGUI、CUSTOM、AGENT_SKILLS 和 PLUGIN。Record 创建后不可修改。PLUGIN 按通用文件资产保存，由运行端解析和加载。</p>
        :rtype: str
        """
        return self._DescriptorType

    @DescriptorType.setter
    def DescriptorType(self, DescriptorType):
        self._DescriptorType = DescriptorType

    @property
    def Description(self):
        r"""<p>Record 描述，最大 4096 字符，可选，默认空。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def VersionName(self):
        r"""<p>Revision 1 的展示名称，可选。</p>
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def MCPSource(self):
        r"""<p>DescriptorType=MCP 时必填，其他类型禁止。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudMCPSourceInput`
        """
        return self._MCPSource

    @MCPSource.setter
    def MCPSource(self, MCPSource):
        self._MCPSource = MCPSource

    @property
    def AgentSource(self):
        r"""<p>DescriptorType=A2A 或 AGUI 时必填，其他类型禁止。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudAgentSourceInput`
        """
        return self._AgentSource

    @AgentSource.setter
    def AgentSource(self, AgentSource):
        self._AgentSource = AgentSource

    @property
    def SkillSource(self):
        r"""<p>DescriptorType=AGENT_SKILLS 时必填，其他类型禁止。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudSkillSourceInput`
        """
        return self._SkillSource

    @SkillSource.setter
    def SkillSource(self, SkillSource):
        self._SkillSource = SkillSource

    @property
    def CustomDescriptors(self):
        r"""<p>DescriptorType=CUSTOM 时必填，其他类型禁止。内容必须是 JSON object 字符串；服务端解析后写入 CloudRecordVersion.Descriptors，Version 的 SourceType 固定为 MANUAL、SourceConfig 固定为空对象。</p>
        :rtype: str
        """
        return self._CustomDescriptors

    @CustomDescriptors.setter
    def CustomDescriptors(self, CustomDescriptors):
        self._CustomDescriptors = CustomDescriptors

    @property
    def FileSource(self):
        r"""<p>Plugin 通用文件来源。DescriptorType=PLUGIN 时必填，其他类型禁止。</p><p>入参限制：Create 仅支持 Type=FILE；声明 SizeBytes 为 1..54525952 字节，可选 SHA256 为 64 位小写十六进制摘要。</p><p>Registry 保存原始文件，不校验插件内容格式或语义；由运行端解析和加载。Skill 继续使用原 SkillSource。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudFileSourceInput`
        """
        return self._FileSource

    @FileSource.setter
    def FileSource(self, FileSource):
        self._FileSource = FileSource

    @property
    def SupportedHarnessVersions(self):
        r"""<p>本版本支持的 HarnessVersionReference 对象列表；每项包含 HarnessEngine 和 HarnessEngineVersion，原样使用 DescribeHarnessEngineList 返回的选项。</p><p>入参限制：两个字段均必填，各为 1 至 128 字符的精确值，区分大小写，不含空白、通配符或版本范围；最多 128 项，按引擎与版本二元组去重。不接受旧字符串数组、null、缺少字段或额外字段。</p><p>省略或空数组表示未声明，不继承前一版本，不代表支持所有 Harness。兼容性按同一对象的引擎与版本共同判断。修改兼容声明需创建新 Version，文件资产可通过 FileSource.Type=VERSION 复用制品。</p>
        :rtype: list of HarnessVersionReference
        """
        return self._SupportedHarnessVersions

    @SupportedHarnessVersions.setter
    def SupportedHarnessVersions(self, SupportedHarnessVersions):
        self._SupportedHarnessVersions = SupportedHarnessVersions

    @property
    def Metadata(self):
        r"""<p>版本元数据的 Name/Value 对象数组。</p><p>参数格式：每项仅包含必填的 Name、Value 两个字符串字段。Name 非空、小写且数组内唯一，不自动转换；重复 Name 即使 Value 相同也返回 InvalidParameter。Value 允许空字符串，保留大小写；不接受嵌套对象、数组或非字符串值。</p><p>默认值：空数组 []。创建新版本时省略或 [] 均为空，不继承；null、JSON 字符串和原生对象非法。响应按 Name 升序返回，旧 SQL NULL 归一为 []。服务内部使用 map[string]string，数据库 JSON 列保存对象。publisher 表示发布者展示名称；metadata.&lt;key&gt; 按完整小写名称精确筛选，规则不变。</p>
        :rtype: list of MetadataEntry
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._Name = params.get("Name")
        self._DescriptorType = params.get("DescriptorType")
        self._Description = params.get("Description")
        self._VersionName = params.get("VersionName")
        if params.get("MCPSource") is not None:
            self._MCPSource = CloudMCPSourceInput()
            self._MCPSource._deserialize(params.get("MCPSource"))
        if params.get("AgentSource") is not None:
            self._AgentSource = CloudAgentSourceInput()
            self._AgentSource._deserialize(params.get("AgentSource"))
        if params.get("SkillSource") is not None:
            self._SkillSource = CloudSkillSourceInput()
            self._SkillSource._deserialize(params.get("SkillSource"))
        self._CustomDescriptors = params.get("CustomDescriptors")
        if params.get("FileSource") is not None:
            self._FileSource = CloudFileSourceInput()
            self._FileSource._deserialize(params.get("FileSource"))
        if params.get("SupportedHarnessVersions") is not None:
            self._SupportedHarnessVersions = []
            for item in params.get("SupportedHarnessVersions"):
                obj = HarnessVersionReference()
                obj._deserialize(item)
                self._SupportedHarnessVersions.append(obj)
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = MetadataEntry()
                obj._deserialize(item)
                self._Metadata.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateRegistryRecordResponse(AbstractModel):
    r"""CreateRegistryRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RecordId: <p>新 Record ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RecordId: str
        :param _Record: <p>新建的 Record 详情。</p>
        :type Record: :class:`tencentcloud.ags.v20250920.models.CloudRecord`
        :param _Version: <p>本次创建的 Revision 1 Version 详情。</p>
        :type Version: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        :param _UploadURL: <p>文件上传预签名 URL。使用文件上传方式创建 Skill 或 Plugin 版本时返回；Plugin 文件使用 application/octet-stream 上传。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UploadURL: str
        :param _ExpireTime: <p>文件上传链接的过期时间，使用文件上传方式创建 Skill 或 Plugin 版本时返回。</p><p>参数格式：ISO 8601 UTC，例如 2026-10-21T15:30:08Z。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpireTime: str
        :param _ContentStatus: <p>文件版本的内容状态，使用文件上传方式创建 Skill 或 Plugin 版本时返回。创建上传会话后通常为 UPLOADING；文件处理完成后为 READY，失败为 FAILED。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ContentStatus: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RecordId = None
        self._Record = None
        self._Version = None
        self._UploadURL = None
        self._ExpireTime = None
        self._ContentStatus = None
        self._RequestId = None

    @property
    def RecordId(self):
        r"""<p>新 Record ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def Record(self):
        r"""<p>新建的 Record 详情。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecord`
        """
        return self._Record

    @Record.setter
    def Record(self, Record):
        self._Record = Record

    @property
    def Version(self):
        r"""<p>本次创建的 Revision 1 Version 详情。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def UploadURL(self):
        r"""<p>文件上传预签名 URL。使用文件上传方式创建 Skill 或 Plugin 版本时返回；Plugin 文件使用 application/octet-stream 上传。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UploadURL

    @UploadURL.setter
    def UploadURL(self, UploadURL):
        self._UploadURL = UploadURL

    @property
    def ExpireTime(self):
        r"""<p>文件上传链接的过期时间，使用文件上传方式创建 Skill 或 Plugin 版本时返回。</p><p>参数格式：ISO 8601 UTC，例如 2026-10-21T15:30:08Z。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def ContentStatus(self):
        r"""<p>文件版本的内容状态，使用文件上传方式创建 Skill 或 Plugin 版本时返回。创建上传会话后通常为 UPLOADING；文件处理完成后为 READY，失败为 FAILED。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ContentStatus

    @ContentStatus.setter
    def ContentStatus(self, ContentStatus):
        self._ContentStatus = ContentStatus

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RecordId = params.get("RecordId")
        if params.get("Record") is not None:
            self._Record = CloudRecord()
            self._Record._deserialize(params.get("Record"))
        if params.get("Version") is not None:
            self._Version = CloudRecordVersion()
            self._Version._deserialize(params.get("Version"))
        self._UploadURL = params.get("UploadURL")
        self._ExpireTime = params.get("ExpireTime")
        self._ContentStatus = params.get("ContentStatus")
        self._RequestId = params.get("RequestId")


class CreateRegistryRequest(AbstractModel):
    r"""CreateRegistry请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>同一 AppId + Region 唯一、长度 1–255</p>
        :type Name: str
        :param _Description: <p>描述文本；最长 4096。</p>
        :type Description: str
        :param _ApprovalMode: <p>审批模式；创建时确定，创建后不可修改；省略时默认为 AUTO，枚举值区分大小写。</p>
        :type ApprovalMode: str
        :param _Tags: <p>创建时绑定的腾讯云自定义标签；Key 不可重复；最多 10 个。</p>
        :type Tags: list of CloudTag
        """
        self._Name = None
        self._Description = None
        self._ApprovalMode = None
        self._Tags = None

    @property
    def Name(self):
        r"""<p>同一 AppId + Region 唯一、长度 1–255</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>描述文本；最长 4096。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def ApprovalMode(self):
        r"""<p>审批模式；创建时确定，创建后不可修改；省略时默认为 AUTO，枚举值区分大小写。</p>
        :rtype: str
        """
        return self._ApprovalMode

    @ApprovalMode.setter
    def ApprovalMode(self, ApprovalMode):
        self._ApprovalMode = ApprovalMode

    @property
    def Tags(self):
        r"""<p>创建时绑定的腾讯云自定义标签；Key 不可重复；最多 10 个。</p>
        :rtype: list of CloudTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._ApprovalMode = params.get("ApprovalMode")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = CloudTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateRegistryResponse(AbstractModel):
    r"""CreateRegistry返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>创建成功的 Registry ID。</p>
        :type RegistryId: str
        :param _Registry: <p>Registry 详细信息。</p>
        :type Registry: :class:`tencentcloud.ags.v20250920.models.CloudRegistry`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RegistryId = None
        self._Registry = None
        self._RequestId = None

    @property
    def RegistryId(self):
        r"""<p>创建成功的 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def Registry(self):
        r"""<p>Registry 详细信息。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRegistry`
        """
        return self._Registry

    @Registry.setter
    def Registry(self, Registry):
        self._Registry = Registry

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        if params.get("Registry") is not None:
            self._Registry = CloudRegistry()
            self._Registry._deserialize(params.get("Registry"))
        self._RequestId = params.get("RequestId")


class CreateSandboxSnapshotRequest(AbstractModel):
    r"""CreateSandboxSnapshot请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>待制作快照的沙箱实例 ID</p>
        :type InstanceId: str
        :param _SnapshotName: <p>快照名称</p>
        :type SnapshotName: str
        :param _Memory: <p>制作快照时是否包含内存状态</p>
        :type Memory: bool
        :param _Tags: <p>云资源标签</p>
        :type Tags: list of Tag
        :param _ClientToken: <p>幂等 token</p>
        :type ClientToken: str
        """
        self._InstanceId = None
        self._SnapshotName = None
        self._Memory = None
        self._Tags = None
        self._ClientToken = None

    @property
    def InstanceId(self):
        r"""<p>待制作快照的沙箱实例 ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def SnapshotName(self):
        r"""<p>快照名称</p>
        :rtype: str
        """
        return self._SnapshotName

    @SnapshotName.setter
    def SnapshotName(self, SnapshotName):
        self._SnapshotName = SnapshotName

    @property
    def Memory(self):
        r"""<p>制作快照时是否包含内存状态</p>
        :rtype: bool
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def Tags(self):
        r"""<p>云资源标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ClientToken(self):
        r"""<p>幂等 token</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._SnapshotName = params.get("SnapshotName")
        self._Memory = params.get("Memory")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._ClientToken = params.get("ClientToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateSandboxSnapshotResponse(AbstractModel):
    r"""CreateSandboxSnapshot返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Snapshot: <p>沙箱快照</p>
        :type Snapshot: :class:`tencentcloud.ags.v20250920.models.SandboxSnapshot`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Snapshot = None
        self._RequestId = None

    @property
    def Snapshot(self):
        r"""<p>沙箱快照</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SandboxSnapshot`
        """
        return self._Snapshot

    @Snapshot.setter
    def Snapshot(self, Snapshot):
        self._Snapshot = Snapshot

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Snapshot") is not None:
            self._Snapshot = SandboxSnapshot()
            self._Snapshot._deserialize(params.get("Snapshot"))
        self._RequestId = params.get("RequestId")


class CreateSandboxToolRequest(AbstractModel):
    r"""CreateSandboxTool请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ToolName: <p>沙箱工具名称，长度 1-50 字符，支持英文、数字、下划线和连接线。同一 AppId 下沙箱工具名称必须唯一</p>
        :type ToolName: str
        :param _ToolType: <p>沙箱工具类型，目前支持：browser、code-interpreter、custom等</p><p>枚举值：</p><ul><li>browser： browser</li><li>code-interpreter： code-interpreter</li><li>mobile： mobile</li><li>osworld： osworld</li><li>custom： custom</li><li>swebench： swebench</li><li>aio： aio</li><li>android-world： android-world</li><li>waa： waa</li></ul>
        :type ToolType: str
        :param _NetworkConfiguration: <p>网络配置</p>
        :type NetworkConfiguration: :class:`tencentcloud.ags.v20250920.models.NetworkConfiguration`
        :param _Description: <p>沙箱工具描述，最大长度 200 字符</p>
        :type Description: str
        :param _DefaultTimeout: <p>默认超时时间，支持格式：5m、300s、1h 等，不指定则使用系统默认值（5 分钟）。最大 24 小时</p>
        :type DefaultTimeout: str
        :param _Tags: <p>标签规格，为沙箱工具绑定标签，支持多种资源类型的标签绑定</p>
        :type Tags: list of Tag
        :param _ClientToken: <p>幂等性 Token，长度不超过 64 字符</p>
        :type ClientToken: str
        :param _RoleArn: <p>角色ARN</p>
        :type RoleArn: str
        :param _StorageMounts: <p>沙箱工具存储配置</p>
        :type StorageMounts: list of StorageMount
        :param _CustomConfiguration: <p>沙箱工具自定义配置</p>
        :type CustomConfiguration: :class:`tencentcloud.ags.v20250920.models.CustomConfiguration`
        :param _ComputerConfiguration: <p>桌面电脑环境类沙箱配置</p>
        :type ComputerConfiguration: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        :param _LogConfiguration: <p>沙箱工具日志推送相关配置</p>
        :type LogConfiguration: :class:`tencentcloud.ags.v20250920.models.LogConfiguration`
        :param _Persistent: <p>常驻沙箱标识</p>
        :type Persistent: bool
        """
        self._ToolName = None
        self._ToolType = None
        self._NetworkConfiguration = None
        self._Description = None
        self._DefaultTimeout = None
        self._Tags = None
        self._ClientToken = None
        self._RoleArn = None
        self._StorageMounts = None
        self._CustomConfiguration = None
        self._ComputerConfiguration = None
        self._LogConfiguration = None
        self._Persistent = None

    @property
    def ToolName(self):
        r"""<p>沙箱工具名称，长度 1-50 字符，支持英文、数字、下划线和连接线。同一 AppId 下沙箱工具名称必须唯一</p>
        :rtype: str
        """
        return self._ToolName

    @ToolName.setter
    def ToolName(self, ToolName):
        self._ToolName = ToolName

    @property
    def ToolType(self):
        r"""<p>沙箱工具类型，目前支持：browser、code-interpreter、custom等</p><p>枚举值：</p><ul><li>browser： browser</li><li>code-interpreter： code-interpreter</li><li>mobile： mobile</li><li>osworld： osworld</li><li>custom： custom</li><li>swebench： swebench</li><li>aio： aio</li><li>android-world： android-world</li><li>waa： waa</li></ul>
        :rtype: str
        """
        return self._ToolType

    @ToolType.setter
    def ToolType(self, ToolType):
        self._ToolType = ToolType

    @property
    def NetworkConfiguration(self):
        r"""<p>网络配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.NetworkConfiguration`
        """
        return self._NetworkConfiguration

    @NetworkConfiguration.setter
    def NetworkConfiguration(self, NetworkConfiguration):
        self._NetworkConfiguration = NetworkConfiguration

    @property
    def Description(self):
        r"""<p>沙箱工具描述，最大长度 200 字符</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def DefaultTimeout(self):
        r"""<p>默认超时时间，支持格式：5m、300s、1h 等，不指定则使用系统默认值（5 分钟）。最大 24 小时</p>
        :rtype: str
        """
        return self._DefaultTimeout

    @DefaultTimeout.setter
    def DefaultTimeout(self, DefaultTimeout):
        self._DefaultTimeout = DefaultTimeout

    @property
    def Tags(self):
        r"""<p>标签规格，为沙箱工具绑定标签，支持多种资源类型的标签绑定</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ClientToken(self):
        r"""<p>幂等性 Token，长度不超过 64 字符</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken

    @property
    def RoleArn(self):
        r"""<p>角色ARN</p>
        :rtype: str
        """
        return self._RoleArn

    @RoleArn.setter
    def RoleArn(self, RoleArn):
        self._RoleArn = RoleArn

    @property
    def StorageMounts(self):
        r"""<p>沙箱工具存储配置</p>
        :rtype: list of StorageMount
        """
        return self._StorageMounts

    @StorageMounts.setter
    def StorageMounts(self, StorageMounts):
        self._StorageMounts = StorageMounts

    @property
    def CustomConfiguration(self):
        r"""<p>沙箱工具自定义配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CustomConfiguration`
        """
        return self._CustomConfiguration

    @CustomConfiguration.setter
    def CustomConfiguration(self, CustomConfiguration):
        self._CustomConfiguration = CustomConfiguration

    @property
    def ComputerConfiguration(self):
        r"""<p>桌面电脑环境类沙箱配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        """
        return self._ComputerConfiguration

    @ComputerConfiguration.setter
    def ComputerConfiguration(self, ComputerConfiguration):
        self._ComputerConfiguration = ComputerConfiguration

    @property
    def LogConfiguration(self):
        r"""<p>沙箱工具日志推送相关配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.LogConfiguration`
        """
        return self._LogConfiguration

    @LogConfiguration.setter
    def LogConfiguration(self, LogConfiguration):
        self._LogConfiguration = LogConfiguration

    @property
    def Persistent(self):
        r"""<p>常驻沙箱标识</p>
        :rtype: bool
        """
        return self._Persistent

    @Persistent.setter
    def Persistent(self, Persistent):
        self._Persistent = Persistent


    def _deserialize(self, params):
        self._ToolName = params.get("ToolName")
        self._ToolType = params.get("ToolType")
        if params.get("NetworkConfiguration") is not None:
            self._NetworkConfiguration = NetworkConfiguration()
            self._NetworkConfiguration._deserialize(params.get("NetworkConfiguration"))
        self._Description = params.get("Description")
        self._DefaultTimeout = params.get("DefaultTimeout")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._ClientToken = params.get("ClientToken")
        self._RoleArn = params.get("RoleArn")
        if params.get("StorageMounts") is not None:
            self._StorageMounts = []
            for item in params.get("StorageMounts"):
                obj = StorageMount()
                obj._deserialize(item)
                self._StorageMounts.append(obj)
        if params.get("CustomConfiguration") is not None:
            self._CustomConfiguration = CustomConfiguration()
            self._CustomConfiguration._deserialize(params.get("CustomConfiguration"))
        if params.get("ComputerConfiguration") is not None:
            self._ComputerConfiguration = ComputerConfiguration()
            self._ComputerConfiguration._deserialize(params.get("ComputerConfiguration"))
        if params.get("LogConfiguration") is not None:
            self._LogConfiguration = LogConfiguration()
            self._LogConfiguration._deserialize(params.get("LogConfiguration"))
        self._Persistent = params.get("Persistent")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateSandboxToolResponse(AbstractModel):
    r"""CreateSandboxTool返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ToolId: <p>创建的沙箱工具 ID</p>
        :type ToolId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ToolId = None
        self._RequestId = None

    @property
    def ToolId(self):
        r"""<p>创建的沙箱工具 ID</p>
        :rtype: str
        """
        return self._ToolId

    @ToolId.setter
    def ToolId(self, ToolId):
        self._ToolId = ToolId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ToolId = params.get("ToolId")
        self._RequestId = params.get("RequestId")


class CreateSessionRequest(AbstractModel):
    r"""CreateSession请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>会话所属空间 ID。</p>
        :type SpaceId: str
        :param _UserId: <p>用户 ID。可通过调用方业务系统接口获取。</p>
        :type UserId: str
        :param _AgentId: <p>Agent ID。可选。</p>
        :type AgentId: str
        :param _SessionId: <p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :type SessionId: str
        :param _Title: <p>会话标题，最大长度 256 字符。</p>
        :type Title: str
        :param _State: <p>初始会话状态。</p>
        :type State: :class:`tencentcloud.ags.v20250920.models.SessionState`
        :param _Metadata: <p>创建会话时设置的初始元数据，以键值对数组形式表示。每个元素包含 Metadata 名称和对应值。</p><p>入参限制：本参数可选，最多支持 64 项。Name 不能为空或重复，最大长度为 253 字节；Value 最大长度为 1024 字节，允许为空字符串。Metadata 序列化后的总大小不能超过 64 KiB。</p>
        :type Metadata: list of MetadataVar
        """
        self._SpaceId = None
        self._UserId = None
        self._AgentId = None
        self._SessionId = None
        self._Title = None
        self._State = None
        self._Metadata = None

    @property
    def SpaceId(self):
        r"""<p>会话所属空间 ID。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def UserId(self):
        r"""<p>用户 ID。可通过调用方业务系统接口获取。</p>
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId

    @property
    def AgentId(self):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        r"""<p>Agent ID。可选。</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        self._AgentId = AgentId

    @property
    def SessionId(self):
        r"""<p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def Title(self):
        r"""<p>会话标题，最大长度 256 字符。</p>
        :rtype: str
        """
        return self._Title

    @Title.setter
    def Title(self, Title):
        self._Title = Title

    @property
    def State(self):
        r"""<p>初始会话状态。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SessionState`
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def Metadata(self):
        r"""<p>创建会话时设置的初始元数据，以键值对数组形式表示。每个元素包含 Metadata 名称和对应值。</p><p>入参限制：本参数可选，最多支持 64 项。Name 不能为空或重复，最大长度为 253 字节；Value 最大长度为 1024 字节，允许为空字符串。Metadata 序列化后的总大小不能超过 64 KiB。</p>
        :rtype: list of MetadataVar
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._UserId = params.get("UserId")
        self._AgentId = params.get("AgentId")
        self._SessionId = params.get("SessionId")
        self._Title = params.get("Title")
        if params.get("State") is not None:
            self._State = SessionState()
            self._State._deserialize(params.get("State"))
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = MetadataVar()
                obj._deserialize(item)
                self._Metadata.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateSessionResponse(AbstractModel):
    r"""CreateSession返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Session: <p>会话信息。</p>
        :type Session: :class:`tencentcloud.ags.v20250920.models.SessionInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Session = None
        self._RequestId = None

    @property
    def Session(self):
        r"""<p>会话信息。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SessionInfo`
        """
        return self._Session

    @Session.setter
    def Session(self, Session):
        self._Session = Session

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Session") is not None:
            self._Session = SessionInfo()
            self._Session._deserialize(params.get("Session"))
        self._RequestId = params.get("RequestId")


class CreateSessionSpaceRequest(AbstractModel):
    r"""CreateSessionSpace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>会话空间名称，用于标识会话空间的业务用途。</p><p>入参限制：必填；去除首尾空白后不能为空；最大长度为 128 个字符。</p><p>建议名称包含业务和环境信息，便于识别和管理。</p>
        :type Name: str
        :param _Description: <p>会话空间描述，用于补充说明会话空间的业务用途。</p><p>入参限制：选填；最大长度为 512 个字符。</p><p>未传入时创建为空描述。</p>
        :type Description: str
        :param _Tags: <p>创建 SessionSpace 时为资源绑定标签。</p>
        :type Tags: list of Tag
        """
        self._Name = None
        self._Description = None
        self._Tags = None

    @property
    def Name(self):
        r"""<p>会话空间名称，用于标识会话空间的业务用途。</p><p>入参限制：必填；去除首尾空白后不能为空；最大长度为 128 个字符。</p><p>建议名称包含业务和环境信息，便于识别和管理。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>会话空间描述，用于补充说明会话空间的业务用途。</p><p>入参限制：选填；最大长度为 512 个字符。</p><p>未传入时创建为空描述。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Tags(self):
        r"""<p>创建 SessionSpace 时为资源绑定标签。</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateSessionSpaceResponse(AbstractModel):
    r"""CreateSessionSpace返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionSpace: <p>创建成功后的会话空间完整信息。</p><p>接口成功时一定返回；接口失败时返回 Error，不会返回该字段。</p>
        :type SessionSpace: :class:`tencentcloud.ags.v20250920.models.SessionSpaceInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SessionSpace = None
        self._RequestId = None

    @property
    def SessionSpace(self):
        r"""<p>创建成功后的会话空间完整信息。</p><p>接口成功时一定返回；接口失败时返回 Error，不会返回该字段。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SessionSpaceInfo`
        """
        return self._SessionSpace

    @SessionSpace.setter
    def SessionSpace(self, SessionSpace):
        self._SessionSpace = SessionSpace

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("SessionSpace") is not None:
            self._SessionSpace = SessionSpaceInfo()
            self._SessionSpace._deserialize(params.get("SessionSpace"))
        self._RequestId = params.get("RequestId")


class CreateVolumeRequest(AbstractModel):
    r"""CreateVolume请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeName: <p>数据卷名称</p>
        :type VolumeName: str
        :param _AccessMode: <p>访问模式：ReadWriteOnce、ReadWriteMany 或 ReadOnlyMany</p><p>枚举值：</p><ul><li>ReadWriteOnce： 单实例独占读写</li><li>ReadWriteMany： 多实例共享读写</li><li>ReadOnlyMany： 多实例共享只读</li></ul>
        :type AccessMode: str
        :param _StorageType: <p>存储类型，例如 Cos、Cfs、AgentBucket；StorageSpec 或 Storage 中对应类型的字段必须与该值一致；Volume 必填，模板派生 Volume 从 VolumeTemplate 继承</p><p>枚举值：</p><ul><li>Cos： 使用 Cos 作为 Volume 存储后端</li><li>Cfs： 使用 Cfs 作为存储后端</li></ul>
        :type StorageType: str
        :param _Storage: <p>Volume 的真实存储信息</p>
        :type Storage: :class:`tencentcloud.ags.v20250920.models.Storage`
        :param _Tags: <p>标签</p>
        :type Tags: list of Tag
        :param _ClientToken: <p>幂等 Token，最长 64 字符</p>
        :type ClientToken: str
        :param _StorageRoleArn: <p>访问底层存储使用的角色 ARN （暂未使用，目前使用沙箱工具的角色ARN）</p>
        :type StorageRoleArn: str
        """
        self._VolumeName = None
        self._AccessMode = None
        self._StorageType = None
        self._Storage = None
        self._Tags = None
        self._ClientToken = None
        self._StorageRoleArn = None

    @property
    def VolumeName(self):
        r"""<p>数据卷名称</p>
        :rtype: str
        """
        return self._VolumeName

    @VolumeName.setter
    def VolumeName(self, VolumeName):
        self._VolumeName = VolumeName

    @property
    def AccessMode(self):
        r"""<p>访问模式：ReadWriteOnce、ReadWriteMany 或 ReadOnlyMany</p><p>枚举值：</p><ul><li>ReadWriteOnce： 单实例独占读写</li><li>ReadWriteMany： 多实例共享读写</li><li>ReadOnlyMany： 多实例共享只读</li></ul>
        :rtype: str
        """
        return self._AccessMode

    @AccessMode.setter
    def AccessMode(self, AccessMode):
        self._AccessMode = AccessMode

    @property
    def StorageType(self):
        r"""<p>存储类型，例如 Cos、Cfs、AgentBucket；StorageSpec 或 Storage 中对应类型的字段必须与该值一致；Volume 必填，模板派生 Volume 从 VolumeTemplate 继承</p><p>枚举值：</p><ul><li>Cos： 使用 Cos 作为 Volume 存储后端</li><li>Cfs： 使用 Cfs 作为存储后端</li></ul>
        :rtype: str
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def Storage(self):
        r"""<p>Volume 的真实存储信息</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.Storage`
        """
        return self._Storage

    @Storage.setter
    def Storage(self, Storage):
        self._Storage = Storage

    @property
    def Tags(self):
        r"""<p>标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ClientToken(self):
        r"""<p>幂等 Token，最长 64 字符</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken

    @property
    def StorageRoleArn(self):
        r"""<p>访问底层存储使用的角色 ARN （暂未使用，目前使用沙箱工具的角色ARN）</p>
        :rtype: str
        """
        return self._StorageRoleArn

    @StorageRoleArn.setter
    def StorageRoleArn(self, StorageRoleArn):
        self._StorageRoleArn = StorageRoleArn


    def _deserialize(self, params):
        self._VolumeName = params.get("VolumeName")
        self._AccessMode = params.get("AccessMode")
        self._StorageType = params.get("StorageType")
        if params.get("Storage") is not None:
            self._Storage = Storage()
            self._Storage._deserialize(params.get("Storage"))
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._ClientToken = params.get("ClientToken")
        self._StorageRoleArn = params.get("StorageRoleArn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateVolumeResponse(AbstractModel):
    r"""CreateVolume返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class CreateVolumeTemplateRequest(AbstractModel):
    r"""CreateVolumeTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeTemplateName: <p>volume 模板名称</p>
        :type VolumeTemplateName: str
        :param _AccessMode: <p>访问模式：ReadWriteOnce、ReadWriteMany 或 ReadOnlyMany</p><p>枚举值：</p><ul><li>ReadWriteOnce： 单实例独占读写</li><li>ReadWriteMany： 多实例共享读写</li><li>ReadOnlyMany： 多实例共享只读</li></ul>
        :type AccessMode: str
        :param _ReclaimPolicy: <p>回收策略：Retain 或 Delete</p><p>枚举值：</p><ul><li>Retain： 派生出的 Volume 在被沙箱使用后会保留</li><li>Delete： 派生出的 Volume 在沙箱删除后会跟随删除</li></ul>
        :type ReclaimPolicy: str
        :param _StorageSpec: <p>模板存储规格；内部类型字段与 StorageType 一致</p>
        :type StorageSpec: :class:`tencentcloud.ags.v20250920.models.StorageSpec`
        :param _StorageType: <p>存储类型，例如 Cos、Cfs、AgentBucket、AgentCBS；StorageSpec 或 Storage 中对应类型的字段必须与该值一致</p>
        :type StorageType: str
        :param _VolumeNamePattern: <p>派生 Volume 名称模板，可包含 ${reuse_key}</p>
        :type VolumeNamePattern: str
        :param _DefaultCapacity: <p>预留容量字段，COS/CFS 不生效</p>
        :type DefaultCapacity: str
        :param _StorageRoleArn: <p>访问底层存储使用的角色 ARN</p>
        :type StorageRoleArn: str
        :param _Tags: <p>资源标签</p>
        :type Tags: list of Tag
        :param _ClientToken: <p>幂等 Token，最长 64 字符</p>
        :type ClientToken: str
        """
        self._VolumeTemplateName = None
        self._AccessMode = None
        self._ReclaimPolicy = None
        self._StorageSpec = None
        self._StorageType = None
        self._VolumeNamePattern = None
        self._DefaultCapacity = None
        self._StorageRoleArn = None
        self._Tags = None
        self._ClientToken = None

    @property
    def VolumeTemplateName(self):
        r"""<p>volume 模板名称</p>
        :rtype: str
        """
        return self._VolumeTemplateName

    @VolumeTemplateName.setter
    def VolumeTemplateName(self, VolumeTemplateName):
        self._VolumeTemplateName = VolumeTemplateName

    @property
    def AccessMode(self):
        r"""<p>访问模式：ReadWriteOnce、ReadWriteMany 或 ReadOnlyMany</p><p>枚举值：</p><ul><li>ReadWriteOnce： 单实例独占读写</li><li>ReadWriteMany： 多实例共享读写</li><li>ReadOnlyMany： 多实例共享只读</li></ul>
        :rtype: str
        """
        return self._AccessMode

    @AccessMode.setter
    def AccessMode(self, AccessMode):
        self._AccessMode = AccessMode

    @property
    def ReclaimPolicy(self):
        r"""<p>回收策略：Retain 或 Delete</p><p>枚举值：</p><ul><li>Retain： 派生出的 Volume 在被沙箱使用后会保留</li><li>Delete： 派生出的 Volume 在沙箱删除后会跟随删除</li></ul>
        :rtype: str
        """
        return self._ReclaimPolicy

    @ReclaimPolicy.setter
    def ReclaimPolicy(self, ReclaimPolicy):
        self._ReclaimPolicy = ReclaimPolicy

    @property
    def StorageSpec(self):
        r"""<p>模板存储规格；内部类型字段与 StorageType 一致</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.StorageSpec`
        """
        return self._StorageSpec

    @StorageSpec.setter
    def StorageSpec(self, StorageSpec):
        self._StorageSpec = StorageSpec

    @property
    def StorageType(self):
        r"""<p>存储类型，例如 Cos、Cfs、AgentBucket、AgentCBS；StorageSpec 或 Storage 中对应类型的字段必须与该值一致</p>
        :rtype: str
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def VolumeNamePattern(self):
        r"""<p>派生 Volume 名称模板，可包含 ${reuse_key}</p>
        :rtype: str
        """
        return self._VolumeNamePattern

    @VolumeNamePattern.setter
    def VolumeNamePattern(self, VolumeNamePattern):
        self._VolumeNamePattern = VolumeNamePattern

    @property
    def DefaultCapacity(self):
        r"""<p>预留容量字段，COS/CFS 不生效</p>
        :rtype: str
        """
        return self._DefaultCapacity

    @DefaultCapacity.setter
    def DefaultCapacity(self, DefaultCapacity):
        self._DefaultCapacity = DefaultCapacity

    @property
    def StorageRoleArn(self):
        r"""<p>访问底层存储使用的角色 ARN</p>
        :rtype: str
        """
        return self._StorageRoleArn

    @StorageRoleArn.setter
    def StorageRoleArn(self, StorageRoleArn):
        self._StorageRoleArn = StorageRoleArn

    @property
    def Tags(self):
        r"""<p>资源标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ClientToken(self):
        r"""<p>幂等 Token，最长 64 字符</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken


    def _deserialize(self, params):
        self._VolumeTemplateName = params.get("VolumeTemplateName")
        self._AccessMode = params.get("AccessMode")
        self._ReclaimPolicy = params.get("ReclaimPolicy")
        if params.get("StorageSpec") is not None:
            self._StorageSpec = StorageSpec()
            self._StorageSpec._deserialize(params.get("StorageSpec"))
        self._StorageType = params.get("StorageType")
        self._VolumeNamePattern = params.get("VolumeNamePattern")
        self._DefaultCapacity = params.get("DefaultCapacity")
        self._StorageRoleArn = params.get("StorageRoleArn")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._ClientToken = params.get("ClientToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateVolumeTemplateResponse(AbstractModel):
    r"""CreateVolumeTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class CustomConfiguration(AbstractModel):
    r"""沙箱自定义配置

    """

    def __init__(self):
        r"""
        :param _Image: <p>镜像地址</p>
        :type Image: str
        :param _ImageRegistryType: <p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code></p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :type ImageRegistryType: str
        :param _Command: <p>启动命令</p>
        :type Command: list of str
        :param _Args: <p>启动参数</p>
        :type Args: list of str
        :param _Env: <p>环境变量</p>
        :type Env: list of EnvVar
        :param _Ports: <p>端口配置</p>
        :type Ports: list of PortConfiguration
        :param _Resources: <p>资源配置</p>
        :type Resources: :class:`tencentcloud.ags.v20250920.models.ResourceConfiguration`
        :param _Probe: <p>探针配置</p>
        :type Probe: :class:`tencentcloud.ags.v20250920.models.ProbeConfiguration`
        :param _DNSConfig: <p>沙箱 DNS 配置</p>
        :type DNSConfig: :class:`tencentcloud.ags.v20250920.models.DNSConfig`
        :param _SecurityContext: <p>沙箱安全上下文</p>
        :type SecurityContext: :class:`tencentcloud.ags.v20250920.models.SecurityContext`
        :param _LivenessProbe: <p>业务容器运行期间的存活探针</p><p>入参限制：仅支持 HTTP GET，必须指定 HttpGet 的路径和端口。</p><p>启动实例时，省略此项会继承工具配置，指定此项会整体替换工具的存活探针。更新工具仅影响后续新启动的实例。重启策略为 Never 时仅保存配置。</p>
        :type LivenessProbe: :class:`tencentcloud.ags.v20250920.models.LivenessProbeConfiguration`
        :param _RestartPolicy: <p>业务容器重启策略</p><p>枚举值：</p><ul><li>Always： 存活探测连续失败达到阈值时，按重启配置自动重启业务容器。</li><li>Never： 不自动重启业务容器。当前仅保存存活探针配置，不执行业务存活探测。</li></ul><p>启动实例时，实例指定的策略优先，未指定时沿用工具策略。合并后若已指定 LivenessProbe 或 RestartConfig 且未指定策略，按 Always 处理。三项均未设置时沿用原有规则。</p>
        :type RestartPolicy: str
        :param _RestartConfig: <p>业务容器自动重启的次数限制和退避配置</p><p>启动实例时，未指定的字段沿用工具配置。自动重启需要有效的存活探针。重启策略为 Never 时仅保存配置。</p>
        :type RestartConfig: :class:`tencentcloud.ags.v20250920.models.RestartConfiguration`
        """
        self._Image = None
        self._ImageRegistryType = None
        self._Command = None
        self._Args = None
        self._Env = None
        self._Ports = None
        self._Resources = None
        self._Probe = None
        self._DNSConfig = None
        self._SecurityContext = None
        self._LivenessProbe = None
        self._RestartPolicy = None
        self._RestartConfig = None

    @property
    def Image(self):
        r"""<p>镜像地址</p>
        :rtype: str
        """
        return self._Image

    @Image.setter
    def Image(self, Image):
        self._Image = Image

    @property
    def ImageRegistryType(self):
        r"""<p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code></p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :rtype: str
        """
        return self._ImageRegistryType

    @ImageRegistryType.setter
    def ImageRegistryType(self, ImageRegistryType):
        self._ImageRegistryType = ImageRegistryType

    @property
    def Command(self):
        r"""<p>启动命令</p>
        :rtype: list of str
        """
        return self._Command

    @Command.setter
    def Command(self, Command):
        self._Command = Command

    @property
    def Args(self):
        r"""<p>启动参数</p>
        :rtype: list of str
        """
        return self._Args

    @Args.setter
    def Args(self, Args):
        self._Args = Args

    @property
    def Env(self):
        r"""<p>环境变量</p>
        :rtype: list of EnvVar
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Ports(self):
        r"""<p>端口配置</p>
        :rtype: list of PortConfiguration
        """
        return self._Ports

    @Ports.setter
    def Ports(self, Ports):
        self._Ports = Ports

    @property
    def Resources(self):
        r"""<p>资源配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ResourceConfiguration`
        """
        return self._Resources

    @Resources.setter
    def Resources(self, Resources):
        self._Resources = Resources

    @property
    def Probe(self):
        r"""<p>探针配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ProbeConfiguration`
        """
        return self._Probe

    @Probe.setter
    def Probe(self, Probe):
        self._Probe = Probe

    @property
    def DNSConfig(self):
        r"""<p>沙箱 DNS 配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.DNSConfig`
        """
        return self._DNSConfig

    @DNSConfig.setter
    def DNSConfig(self, DNSConfig):
        self._DNSConfig = DNSConfig

    @property
    def SecurityContext(self):
        r"""<p>沙箱安全上下文</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SecurityContext`
        """
        return self._SecurityContext

    @SecurityContext.setter
    def SecurityContext(self, SecurityContext):
        self._SecurityContext = SecurityContext

    @property
    def LivenessProbe(self):
        r"""<p>业务容器运行期间的存活探针</p><p>入参限制：仅支持 HTTP GET，必须指定 HttpGet 的路径和端口。</p><p>启动实例时，省略此项会继承工具配置，指定此项会整体替换工具的存活探针。更新工具仅影响后续新启动的实例。重启策略为 Never 时仅保存配置。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.LivenessProbeConfiguration`
        """
        return self._LivenessProbe

    @LivenessProbe.setter
    def LivenessProbe(self, LivenessProbe):
        self._LivenessProbe = LivenessProbe

    @property
    def RestartPolicy(self):
        r"""<p>业务容器重启策略</p><p>枚举值：</p><ul><li>Always： 存活探测连续失败达到阈值时，按重启配置自动重启业务容器。</li><li>Never： 不自动重启业务容器。当前仅保存存活探针配置，不执行业务存活探测。</li></ul><p>启动实例时，实例指定的策略优先，未指定时沿用工具策略。合并后若已指定 LivenessProbe 或 RestartConfig 且未指定策略，按 Always 处理。三项均未设置时沿用原有规则。</p>
        :rtype: str
        """
        return self._RestartPolicy

    @RestartPolicy.setter
    def RestartPolicy(self, RestartPolicy):
        self._RestartPolicy = RestartPolicy

    @property
    def RestartConfig(self):
        r"""<p>业务容器自动重启的次数限制和退避配置</p><p>启动实例时，未指定的字段沿用工具配置。自动重启需要有效的存活探针。重启策略为 Never 时仅保存配置。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.RestartConfiguration`
        """
        return self._RestartConfig

    @RestartConfig.setter
    def RestartConfig(self, RestartConfig):
        self._RestartConfig = RestartConfig


    def _deserialize(self, params):
        self._Image = params.get("Image")
        self._ImageRegistryType = params.get("ImageRegistryType")
        self._Command = params.get("Command")
        self._Args = params.get("Args")
        if params.get("Env") is not None:
            self._Env = []
            for item in params.get("Env"):
                obj = EnvVar()
                obj._deserialize(item)
                self._Env.append(obj)
        if params.get("Ports") is not None:
            self._Ports = []
            for item in params.get("Ports"):
                obj = PortConfiguration()
                obj._deserialize(item)
                self._Ports.append(obj)
        if params.get("Resources") is not None:
            self._Resources = ResourceConfiguration()
            self._Resources._deserialize(params.get("Resources"))
        if params.get("Probe") is not None:
            self._Probe = ProbeConfiguration()
            self._Probe._deserialize(params.get("Probe"))
        if params.get("DNSConfig") is not None:
            self._DNSConfig = DNSConfig()
            self._DNSConfig._deserialize(params.get("DNSConfig"))
        if params.get("SecurityContext") is not None:
            self._SecurityContext = SecurityContext()
            self._SecurityContext._deserialize(params.get("SecurityContext"))
        if params.get("LivenessProbe") is not None:
            self._LivenessProbe = LivenessProbeConfiguration()
            self._LivenessProbe._deserialize(params.get("LivenessProbe"))
        self._RestartPolicy = params.get("RestartPolicy")
        if params.get("RestartConfig") is not None:
            self._RestartConfig = RestartConfiguration()
            self._RestartConfig._deserialize(params.get("RestartConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CustomConfigurationDetail(AbstractModel):
    r"""沙箱自定义配置详细信息

    """

    def __init__(self):
        r"""
        :param _Image: <p>镜像地址</p>
        :type Image: str
        :param _ImageRegistryType: <p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code>。</p><p>枚举值：</p><ul><li>enterprise： TCR 企业容器镜像服务</li><li>personal： CCR 个人容器镜像服务</li></ul>
        :type ImageRegistryType: str
        :param _ImageDigest: <p>镜像 Digest</p>
        :type ImageDigest: str
        :param _Command: <p>启动命令</p>
        :type Command: list of str
        :param _Args: <p>启动参数</p>
        :type Args: list of str
        :param _Env: <p>环境变量</p>
        :type Env: list of EnvVar
        :param _Ports: <p>端口配置</p>
        :type Ports: list of PortConfiguration
        :param _Resources: <p>资源配置</p>
        :type Resources: :class:`tencentcloud.ags.v20250920.models.ResourceConfiguration`
        :param _Probe: <p>探针配置</p>
        :type Probe: :class:`tencentcloud.ags.v20250920.models.ProbeConfiguration`
        :param _DNSConfig: <p>沙箱 DNS 配置</p>
        :type DNSConfig: :class:`tencentcloud.ags.v20250920.models.DNSConfig`
        :param _SecurityContext: <p>沙箱安全上下文</p>
        :type SecurityContext: :class:`tencentcloud.ags.v20250920.models.SecurityContext`
        :param _LivenessProbe: <p>已保存的业务容器 HTTP 存活探针配置</p><p>未声明时省略此字段。重启策略为 Never 时，返回配置不代表正在执行存活探测。</p>
        :type LivenessProbe: :class:`tencentcloud.ags.v20250920.models.LivenessProbeConfiguration`
        :param _RestartPolicy: <p>已保存的业务容器重启策略</p><p>枚举值：</p><ul><li>Always： 存活探测连续失败达到阈值时，按重启配置自动重启业务容器。</li><li>Never： 不自动重启业务容器。当前仅保存存活探针配置，不执行业务存活探测。</li></ul><p>未声明策略时可省略此字段。</p>
        :type RestartPolicy: str
        :param _RestartConfig: <p>已保存的业务容器自动重启配置</p><p>未指定的子字段不返回。MaxRestarts 为 0 表示重启次数不限。</p>
        :type RestartConfig: :class:`tencentcloud.ags.v20250920.models.RestartConfiguration`
        """
        self._Image = None
        self._ImageRegistryType = None
        self._ImageDigest = None
        self._Command = None
        self._Args = None
        self._Env = None
        self._Ports = None
        self._Resources = None
        self._Probe = None
        self._DNSConfig = None
        self._SecurityContext = None
        self._LivenessProbe = None
        self._RestartPolicy = None
        self._RestartConfig = None

    @property
    def Image(self):
        r"""<p>镜像地址</p>
        :rtype: str
        """
        return self._Image

    @Image.setter
    def Image(self, Image):
        self._Image = Image

    @property
    def ImageRegistryType(self):
        r"""<p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code>。</p><p>枚举值：</p><ul><li>enterprise： TCR 企业容器镜像服务</li><li>personal： CCR 个人容器镜像服务</li></ul>
        :rtype: str
        """
        return self._ImageRegistryType

    @ImageRegistryType.setter
    def ImageRegistryType(self, ImageRegistryType):
        self._ImageRegistryType = ImageRegistryType

    @property
    def ImageDigest(self):
        r"""<p>镜像 Digest</p>
        :rtype: str
        """
        return self._ImageDigest

    @ImageDigest.setter
    def ImageDigest(self, ImageDigest):
        self._ImageDigest = ImageDigest

    @property
    def Command(self):
        r"""<p>启动命令</p>
        :rtype: list of str
        """
        return self._Command

    @Command.setter
    def Command(self, Command):
        self._Command = Command

    @property
    def Args(self):
        r"""<p>启动参数</p>
        :rtype: list of str
        """
        return self._Args

    @Args.setter
    def Args(self, Args):
        self._Args = Args

    @property
    def Env(self):
        r"""<p>环境变量</p>
        :rtype: list of EnvVar
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Ports(self):
        r"""<p>端口配置</p>
        :rtype: list of PortConfiguration
        """
        return self._Ports

    @Ports.setter
    def Ports(self, Ports):
        self._Ports = Ports

    @property
    def Resources(self):
        r"""<p>资源配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ResourceConfiguration`
        """
        return self._Resources

    @Resources.setter
    def Resources(self, Resources):
        self._Resources = Resources

    @property
    def Probe(self):
        r"""<p>探针配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ProbeConfiguration`
        """
        return self._Probe

    @Probe.setter
    def Probe(self, Probe):
        self._Probe = Probe

    @property
    def DNSConfig(self):
        r"""<p>沙箱 DNS 配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.DNSConfig`
        """
        return self._DNSConfig

    @DNSConfig.setter
    def DNSConfig(self, DNSConfig):
        self._DNSConfig = DNSConfig

    @property
    def SecurityContext(self):
        r"""<p>沙箱安全上下文</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SecurityContext`
        """
        return self._SecurityContext

    @SecurityContext.setter
    def SecurityContext(self, SecurityContext):
        self._SecurityContext = SecurityContext

    @property
    def LivenessProbe(self):
        r"""<p>已保存的业务容器 HTTP 存活探针配置</p><p>未声明时省略此字段。重启策略为 Never 时，返回配置不代表正在执行存活探测。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.LivenessProbeConfiguration`
        """
        return self._LivenessProbe

    @LivenessProbe.setter
    def LivenessProbe(self, LivenessProbe):
        self._LivenessProbe = LivenessProbe

    @property
    def RestartPolicy(self):
        r"""<p>已保存的业务容器重启策略</p><p>枚举值：</p><ul><li>Always： 存活探测连续失败达到阈值时，按重启配置自动重启业务容器。</li><li>Never： 不自动重启业务容器。当前仅保存存活探针配置，不执行业务存活探测。</li></ul><p>未声明策略时可省略此字段。</p>
        :rtype: str
        """
        return self._RestartPolicy

    @RestartPolicy.setter
    def RestartPolicy(self, RestartPolicy):
        self._RestartPolicy = RestartPolicy

    @property
    def RestartConfig(self):
        r"""<p>已保存的业务容器自动重启配置</p><p>未指定的子字段不返回。MaxRestarts 为 0 表示重启次数不限。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.RestartConfiguration`
        """
        return self._RestartConfig

    @RestartConfig.setter
    def RestartConfig(self, RestartConfig):
        self._RestartConfig = RestartConfig


    def _deserialize(self, params):
        self._Image = params.get("Image")
        self._ImageRegistryType = params.get("ImageRegistryType")
        self._ImageDigest = params.get("ImageDigest")
        self._Command = params.get("Command")
        self._Args = params.get("Args")
        if params.get("Env") is not None:
            self._Env = []
            for item in params.get("Env"):
                obj = EnvVar()
                obj._deserialize(item)
                self._Env.append(obj)
        if params.get("Ports") is not None:
            self._Ports = []
            for item in params.get("Ports"):
                obj = PortConfiguration()
                obj._deserialize(item)
                self._Ports.append(obj)
        if params.get("Resources") is not None:
            self._Resources = ResourceConfiguration()
            self._Resources._deserialize(params.get("Resources"))
        if params.get("Probe") is not None:
            self._Probe = ProbeConfiguration()
            self._Probe._deserialize(params.get("Probe"))
        if params.get("DNSConfig") is not None:
            self._DNSConfig = DNSConfig()
            self._DNSConfig._deserialize(params.get("DNSConfig"))
        if params.get("SecurityContext") is not None:
            self._SecurityContext = SecurityContext()
            self._SecurityContext._deserialize(params.get("SecurityContext"))
        if params.get("LivenessProbe") is not None:
            self._LivenessProbe = LivenessProbeConfiguration()
            self._LivenessProbe._deserialize(params.get("LivenessProbe"))
        self._RestartPolicy = params.get("RestartPolicy")
        if params.get("RestartConfig") is not None:
            self._RestartConfig = RestartConfiguration()
            self._RestartConfig._deserialize(params.get("RestartConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DNSConfig(AbstractModel):
    r"""沙箱自定义 dns 配置

    """

    def __init__(self):
        r"""
        :param _Servers: <p>DNS 服务器地址</p><p>参数格式：需要有效 IP 地址</p><p>默认值：10.0.0.1</p>
        :type Servers: list of str
        :param _Searches: <p>搜索域(对应 resolv.conf 的 search 指令)</p>
        :type Searches: list of str
        :param _Options: <p>配置项(对应  resolv.conf 选项)</p>
        :type Options: list of str
        """
        self._Servers = None
        self._Searches = None
        self._Options = None

    @property
    def Servers(self):
        r"""<p>DNS 服务器地址</p><p>参数格式：需要有效 IP 地址</p><p>默认值：10.0.0.1</p>
        :rtype: list of str
        """
        return self._Servers

    @Servers.setter
    def Servers(self, Servers):
        self._Servers = Servers

    @property
    def Searches(self):
        r"""<p>搜索域(对应 resolv.conf 的 search 指令)</p>
        :rtype: list of str
        """
        return self._Searches

    @Searches.setter
    def Searches(self, Searches):
        self._Searches = Searches

    @property
    def Options(self):
        r"""<p>配置项(对应  resolv.conf 选项)</p>
        :rtype: list of str
        """
        return self._Options

    @Options.setter
    def Options(self, Options):
        self._Options = Options


    def _deserialize(self, params):
        self._Servers = params.get("Servers")
        self._Searches = params.get("Searches")
        self._Options = params.get("Options")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteAPIKeyRequest(AbstractModel):
    r"""DeleteAPIKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 需要删除的API密钥ID
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""需要删除的API密钥ID
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteAPIKeyResponse(AbstractModel):
    r"""DeleteAPIKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteDeploymentRequest(AbstractModel):
    r"""DeleteDeployment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>待删除的 Deployment ID。</p>
        :type DeploymentId: str
        """
        self._DeploymentId = None

    @property
    def DeploymentId(self):
        r"""<p>待删除的 Deployment ID。</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteDeploymentResponse(AbstractModel):
    r"""DeleteDeployment返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteGPUResourceGroupRequest(AbstractModel):
    r"""DeleteGPUResourceGroup请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceGroupId: 待删除的 GPU 资源组 ID，必填、非空，最多 64 字节。资源组必须属于当前租户，且已清空有效 GPU 实例、占用绑定和关联沙箱工具。
        :type ResourceGroupId: str
        """
        self._ResourceGroupId = None

    @property
    def ResourceGroupId(self):
        r"""待删除的 GPU 资源组 ID，必填、非空，最多 64 字节。资源组必须属于当前租户，且已清空有效 GPU 实例、占用绑定和关联沙箱工具。
        :rtype: str
        """
        return self._ResourceGroupId

    @ResourceGroupId.setter
    def ResourceGroupId(self, ResourceGroupId):
        self._ResourceGroupId = ResourceGroupId


    def _deserialize(self, params):
        self._ResourceGroupId = params.get("ResourceGroupId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGPUResourceGroupResponse(AbstractModel):
    r"""DeleteGPUResourceGroup返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeletePreCacheImageCleanupPolicyRequest(AbstractModel):
    r"""DeletePreCacheImageCleanupPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CleanupPolicyId: <p>清理策略ID</p>
        :type CleanupPolicyId: str
        """
        self._CleanupPolicyId = None

    @property
    def CleanupPolicyId(self):
        r"""<p>清理策略ID</p>
        :rtype: str
        """
        return self._CleanupPolicyId

    @CleanupPolicyId.setter
    def CleanupPolicyId(self, CleanupPolicyId):
        self._CleanupPolicyId = CleanupPolicyId


    def _deserialize(self, params):
        self._CleanupPolicyId = params.get("CleanupPolicyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeletePreCacheImageCleanupPolicyResponse(AbstractModel):
    r"""DeletePreCacheImageCleanupPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeletePreCacheImageRequest(AbstractModel):
    r"""DeletePreCacheImage请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Image: <p>镜像地址</p>
        :type Image: str
        :param _ImageDigest: <p>镜像摘要。按镜像参数定位时，请使用创建预热任务返回的 ImageDigest。</p>
        :type ImageDigest: str
        :param _ImageRegistryType: <p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code> 。</p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :type ImageRegistryType: str
        :param _PreCacheImageId: <p>预热资源 ID。普通镜像以 pcimg- 开头，镜像卷以 pcvol- 开头。</p><p>按 ID 卸载镜像卷须同时指定 PreCacheType 为 image_volume。也可改用 Image、ImageDigest 和 ImageRegistryType 三个参数定位，两种方式互斥。</p>
        :type PreCacheImageId: str
        :param _PreCacheType: <p>预热资源类型</p><p>枚举值：</p><ul><li>image： 普通镜像</li><li>image_volume： 镜像卷</li></ul><p>默认值：image</p><p>卸载镜像卷时请指定 image_volume。仅卸载当前账号的预热记录，保留底层镜像卷，资源被引用时不能卸载。</p>
        :type PreCacheType: str
        """
        self._Image = None
        self._ImageDigest = None
        self._ImageRegistryType = None
        self._PreCacheImageId = None
        self._PreCacheType = None

    @property
    def Image(self):
        r"""<p>镜像地址</p>
        :rtype: str
        """
        return self._Image

    @Image.setter
    def Image(self, Image):
        self._Image = Image

    @property
    def ImageDigest(self):
        r"""<p>镜像摘要。按镜像参数定位时，请使用创建预热任务返回的 ImageDigest。</p>
        :rtype: str
        """
        return self._ImageDigest

    @ImageDigest.setter
    def ImageDigest(self, ImageDigest):
        self._ImageDigest = ImageDigest

    @property
    def ImageRegistryType(self):
        r"""<p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code> 。</p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :rtype: str
        """
        return self._ImageRegistryType

    @ImageRegistryType.setter
    def ImageRegistryType(self, ImageRegistryType):
        self._ImageRegistryType = ImageRegistryType

    @property
    def PreCacheImageId(self):
        r"""<p>预热资源 ID。普通镜像以 pcimg- 开头，镜像卷以 pcvol- 开头。</p><p>按 ID 卸载镜像卷须同时指定 PreCacheType 为 image_volume。也可改用 Image、ImageDigest 和 ImageRegistryType 三个参数定位，两种方式互斥。</p>
        :rtype: str
        """
        return self._PreCacheImageId

    @PreCacheImageId.setter
    def PreCacheImageId(self, PreCacheImageId):
        self._PreCacheImageId = PreCacheImageId

    @property
    def PreCacheType(self):
        r"""<p>预热资源类型</p><p>枚举值：</p><ul><li>image： 普通镜像</li><li>image_volume： 镜像卷</li></ul><p>默认值：image</p><p>卸载镜像卷时请指定 image_volume。仅卸载当前账号的预热记录，保留底层镜像卷，资源被引用时不能卸载。</p>
        :rtype: str
        """
        return self._PreCacheType

    @PreCacheType.setter
    def PreCacheType(self, PreCacheType):
        self._PreCacheType = PreCacheType


    def _deserialize(self, params):
        self._Image = params.get("Image")
        self._ImageDigest = params.get("ImageDigest")
        self._ImageRegistryType = params.get("ImageRegistryType")
        self._PreCacheImageId = params.get("PreCacheImageId")
        self._PreCacheType = params.get("PreCacheType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeletePreCacheImageResponse(AbstractModel):
    r"""DeletePreCacheImage返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteRegistryRecordRequest(AbstractModel):
    r"""DeleteRegistryRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _VersionId: <p>可选。传入时只删除 Record 下指定 Version（软删除）；省略时删除整个 Record。显式传入空字符串或 null 返回 InvalidParameter.VersionId，不得回退为删除整个 Record。</p>
        :type VersionId: str
        :param _Reason: <p>删除原因，最大 1024 字符。删除单个 Version 时必填；删除整个 Record 时可选。</p>
        :type Reason: str
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None
        self._Reason = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>可选。传入时只删除 Record 下指定 Version（软删除）；省略时删除整个 Record。显式传入空字符串或 null 返回 InvalidParameter.VersionId，不得回退为删除整个 Record。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Reason(self):
        r"""<p>删除原因，最大 1024 字符。删除单个 Version 时必填；删除整个 Record 时可选。</p>
        :rtype: str
        """
        return self._Reason

    @Reason.setter
    def Reason(self, Reason):
        self._Reason = Reason


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        self._Reason = params.get("Reason")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteRegistryRecordResponse(AbstractModel):
    r"""DeleteRegistryRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteRegistryRequest(AbstractModel):
    r"""DeleteRegistry请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>Registry ID。</p>
        :type RegistryId: str
        """
        self._RegistryId = None

    @property
    def RegistryId(self):
        r"""<p>Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteRegistryResponse(AbstractModel):
    r"""DeleteRegistry返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteSandboxSnapshotRequest(AbstractModel):
    r"""DeleteSandboxSnapshot请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SnapshotId: <p>待删除的沙箱快照 ID</p>
        :type SnapshotId: str
        """
        self._SnapshotId = None

    @property
    def SnapshotId(self):
        r"""<p>待删除的沙箱快照 ID</p>
        :rtype: str
        """
        return self._SnapshotId

    @SnapshotId.setter
    def SnapshotId(self, SnapshotId):
        self._SnapshotId = SnapshotId


    def _deserialize(self, params):
        self._SnapshotId = params.get("SnapshotId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteSandboxSnapshotResponse(AbstractModel):
    r"""DeleteSandboxSnapshot返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteSandboxToolRequest(AbstractModel):
    r"""DeleteSandboxTool请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ToolId: 沙箱工具ID
        :type ToolId: str
        """
        self._ToolId = None

    @property
    def ToolId(self):
        r"""沙箱工具ID
        :rtype: str
        """
        return self._ToolId

    @ToolId.setter
    def ToolId(self, ToolId):
        self._ToolId = ToolId


    def _deserialize(self, params):
        self._ToolId = params.get("ToolId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteSandboxToolResponse(AbstractModel):
    r"""DeleteSandboxTool返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteSessionRequest(AbstractModel):
    r"""DeleteSession请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>会话所属空间 ID。</p>
        :type SpaceId: str
        :param _UserId: <p>用户 ID。可通过调用方业务系统接口获取。</p>
        :type UserId: str
        :param _SessionId: <p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :type SessionId: str
        :param _AgentId: <p>Agent ID。可选。</p>
        :type AgentId: str
        """
        self._SpaceId = None
        self._UserId = None
        self._SessionId = None
        self._AgentId = None

    @property
    def SpaceId(self):
        r"""<p>会话所属空间 ID。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def UserId(self):
        r"""<p>用户 ID。可通过调用方业务系统接口获取。</p>
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId

    @property
    def SessionId(self):
        r"""<p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def AgentId(self):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        r"""<p>Agent ID。可选。</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        self._AgentId = AgentId


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._UserId = params.get("UserId")
        self._SessionId = params.get("SessionId")
        self._AgentId = params.get("AgentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteSessionResponse(AbstractModel):
    r"""DeleteSession返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteSessionSpaceRequest(AbstractModel):
    r"""DeleteSessionSpace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>需要删除的会话空间唯一标识。</p>
        :type SpaceId: str
        """
        self._SpaceId = None

    @property
    def SpaceId(self):
        r"""<p>需要删除的会话空间唯一标识。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteSessionSpaceResponse(AbstractModel):
    r"""DeleteSessionSpace返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteVolumeRequest(AbstractModel):
    r"""DeleteVolume请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeId: <p>稳定 Volume ID，格式 vol-xxxxxxxx</p>
        :type VolumeId: str
        :param _VolumeName: <p>volume 名称</p><p> 和 VolumeId 二选一</p>
        :type VolumeName: str
        """
        self._VolumeId = None
        self._VolumeName = None

    @property
    def VolumeId(self):
        r"""<p>稳定 Volume ID，格式 vol-xxxxxxxx</p>
        :rtype: str
        """
        return self._VolumeId

    @VolumeId.setter
    def VolumeId(self, VolumeId):
        self._VolumeId = VolumeId

    @property
    def VolumeName(self):
        r"""<p>volume 名称</p><p> 和 VolumeId 二选一</p>
        :rtype: str
        """
        return self._VolumeName

    @VolumeName.setter
    def VolumeName(self, VolumeName):
        self._VolumeName = VolumeName


    def _deserialize(self, params):
        self._VolumeId = params.get("VolumeId")
        self._VolumeName = params.get("VolumeName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteVolumeResponse(AbstractModel):
    r"""DeleteVolume返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteVolumeTemplateRequest(AbstractModel):
    r"""DeleteVolumeTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeTemplateId: <p>稳定 VolumeTemplate ID，格式 volt-xxxxxxxx</p>
        :type VolumeTemplateId: str
        :param _VolumeTemplateName: <p>Template 名称 </p><p>和 VolumeTemplateId 二选一</p>
        :type VolumeTemplateName: str
        """
        self._VolumeTemplateId = None
        self._VolumeTemplateName = None

    @property
    def VolumeTemplateId(self):
        r"""<p>稳定 VolumeTemplate ID，格式 volt-xxxxxxxx</p>
        :rtype: str
        """
        return self._VolumeTemplateId

    @VolumeTemplateId.setter
    def VolumeTemplateId(self, VolumeTemplateId):
        self._VolumeTemplateId = VolumeTemplateId

    @property
    def VolumeTemplateName(self):
        r"""<p>Template 名称 </p><p>和 VolumeTemplateId 二选一</p>
        :rtype: str
        """
        return self._VolumeTemplateName

    @VolumeTemplateName.setter
    def VolumeTemplateName(self, VolumeTemplateName):
        self._VolumeTemplateName = VolumeTemplateName


    def _deserialize(self, params):
        self._VolumeTemplateId = params.get("VolumeTemplateId")
        self._VolumeTemplateName = params.get("VolumeTemplateName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteVolumeTemplateResponse(AbstractModel):
    r"""DeleteVolumeTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class Deployment(AbstractModel):
    r"""Deployment 稳定访问入口定义

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>Deployment 稳定 ID，格式为 dpl- 加 8 位小写 base36 字符。</p>
        :type DeploymentId: str
        :param _DeploymentName: <p>唯一且创建后不可修改的名称，必须符合 DNS-1123 命名规范。</p>
        :type DeploymentName: str
        :param _ToolId: <p>用于关联 Sandbox Tool 的标识，格式为 sdt- 加 8 位小写 base36 字符。</p>
        :type ToolId: str
        :param _ScalingConfiguration: <p>完整的活跃容量配置。</p>
        :type ScalingConfiguration: :class:`tencentcloud.ags.v20250920.models.ScalingConfiguration`
        :param _LifecycleConfiguration: <p>完整的空闲生命周期配置。</p>
        :type LifecycleConfiguration: :class:`tencentcloud.ags.v20250920.models.LifecycleConfiguration`
        :param _AffinityConfiguration: <p>可选 Affinity 配置；未启用时省略。</p>
        :type AffinityConfiguration: :class:`tencentcloud.ags.v20250920.models.AffinityConfiguration`
        :param _Status: <p>Deployment 控制面状态。</p><p>枚举值：</p><ul><li>ACTIVE：入口可用。</li><li>DELETING：入口已关闭并正在异步删除。</li><li>DELETE_FAILED：最近一次异步删除失败，可再次调用 DeleteDeployment。</li></ul>
        :type Status: str
        :param _StatusReason: <p>DELETE_FAILED 状态下 1..1024 个 UTF-8 字节的安全失败摘要，格式为 {Code}[.{SubCode}]: {Message}；其他状态省略。</p>
        :type StatusReason: str
        :param _CreatedTime: <p>创建时间，UTC、秒精度 RFC3339 格式。</p>
        :type CreatedTime: str
        :param _UpdatedTime: <p>最近一次成功公共配置写入或 Deployment 状态迁移时间，UTC、秒精度 RFC3339 格式。</p>
        :type UpdatedTime: str
        :param _Tags: <p>标签</p>
        :type Tags: list of Tag
        """
        self._DeploymentId = None
        self._DeploymentName = None
        self._ToolId = None
        self._ScalingConfiguration = None
        self._LifecycleConfiguration = None
        self._AffinityConfiguration = None
        self._Status = None
        self._StatusReason = None
        self._CreatedTime = None
        self._UpdatedTime = None
        self._Tags = None

    @property
    def DeploymentId(self):
        r"""<p>Deployment 稳定 ID，格式为 dpl- 加 8 位小写 base36 字符。</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def DeploymentName(self):
        r"""<p>唯一且创建后不可修改的名称，必须符合 DNS-1123 命名规范。</p>
        :rtype: str
        """
        return self._DeploymentName

    @DeploymentName.setter
    def DeploymentName(self, DeploymentName):
        self._DeploymentName = DeploymentName

    @property
    def ToolId(self):
        r"""<p>用于关联 Sandbox Tool 的标识，格式为 sdt- 加 8 位小写 base36 字符。</p>
        :rtype: str
        """
        return self._ToolId

    @ToolId.setter
    def ToolId(self, ToolId):
        self._ToolId = ToolId

    @property
    def ScalingConfiguration(self):
        r"""<p>完整的活跃容量配置。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ScalingConfiguration`
        """
        return self._ScalingConfiguration

    @ScalingConfiguration.setter
    def ScalingConfiguration(self, ScalingConfiguration):
        self._ScalingConfiguration = ScalingConfiguration

    @property
    def LifecycleConfiguration(self):
        r"""<p>完整的空闲生命周期配置。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.LifecycleConfiguration`
        """
        return self._LifecycleConfiguration

    @LifecycleConfiguration.setter
    def LifecycleConfiguration(self, LifecycleConfiguration):
        self._LifecycleConfiguration = LifecycleConfiguration

    @property
    def AffinityConfiguration(self):
        r"""<p>可选 Affinity 配置；未启用时省略。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AffinityConfiguration`
        """
        return self._AffinityConfiguration

    @AffinityConfiguration.setter
    def AffinityConfiguration(self, AffinityConfiguration):
        self._AffinityConfiguration = AffinityConfiguration

    @property
    def Status(self):
        r"""<p>Deployment 控制面状态。</p><p>枚举值：</p><ul><li>ACTIVE：入口可用。</li><li>DELETING：入口已关闭并正在异步删除。</li><li>DELETE_FAILED：最近一次异步删除失败，可再次调用 DeleteDeployment。</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StatusReason(self):
        r"""<p>DELETE_FAILED 状态下 1..1024 个 UTF-8 字节的安全失败摘要，格式为 {Code}[.{SubCode}]: {Message}；其他状态省略。</p>
        :rtype: str
        """
        return self._StatusReason

    @StatusReason.setter
    def StatusReason(self, StatusReason):
        self._StatusReason = StatusReason

    @property
    def CreatedTime(self):
        r"""<p>创建时间，UTC、秒精度 RFC3339 格式。</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def UpdatedTime(self):
        r"""<p>最近一次成功公共配置写入或 Deployment 状态迁移时间，UTC、秒精度 RFC3339 格式。</p>
        :rtype: str
        """
        return self._UpdatedTime

    @UpdatedTime.setter
    def UpdatedTime(self, UpdatedTime):
        self._UpdatedTime = UpdatedTime

    @property
    def Tags(self):
        r"""<p>标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._DeploymentName = params.get("DeploymentName")
        self._ToolId = params.get("ToolId")
        if params.get("ScalingConfiguration") is not None:
            self._ScalingConfiguration = ScalingConfiguration()
            self._ScalingConfiguration._deserialize(params.get("ScalingConfiguration"))
        if params.get("LifecycleConfiguration") is not None:
            self._LifecycleConfiguration = LifecycleConfiguration()
            self._LifecycleConfiguration._deserialize(params.get("LifecycleConfiguration"))
        if params.get("AffinityConfiguration") is not None:
            self._AffinityConfiguration = AffinityConfiguration()
            self._AffinityConfiguration._deserialize(params.get("AffinityConfiguration"))
        self._Status = params.get("Status")
        self._StatusReason = params.get("StatusReason")
        self._CreatedTime = params.get("CreatedTime")
        self._UpdatedTime = params.get("UpdatedTime")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAPIKeyListRequest(AbstractModel):
    r"""DescribeAPIKeyList请求参数结构体

    """


class DescribeAPIKeyListResponse(AbstractModel):
    r"""DescribeAPIKeyList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _APIKeySet: API密钥简略信息列表。
        :type APIKeySet: list of APIKeyInfo
        :param _TotalCount: 列表中API密钥数量
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._APIKeySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def APIKeySet(self):
        r"""API密钥简略信息列表。
        :rtype: list of APIKeyInfo
        """
        return self._APIKeySet

    @APIKeySet.setter
    def APIKeySet(self, APIKeySet):
        self._APIKeySet = APIKeySet

    @property
    def TotalCount(self):
        r"""列表中API密钥数量
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("APIKeySet") is not None:
            self._APIKeySet = []
            for item in params.get("APIKeySet"):
                obj = APIKeyInfo()
                obj._deserialize(item)
                self._APIKeySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeAsyncTaskRequest(AbstractModel):
    r"""DescribeAsyncTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务 ID。查询变配结果时，传入 ResizeSandboxInstance 返回的 ResizeTaskId。未传入时须同时指定 TaskType 和 ResourceId。</p>
        :type TaskId: str
        :param _TaskType: <p>异步任务类型。沙箱实例变配使用 SANDBOX_INSTANCE_RESIZE。按实例查询时须同时指定 ResourceId。</p>
        :type TaskType: str
        :param _ResourceId: <p>任务关联的资源 ID。查询沙箱实例变配任务时填写实例 ID，并指定 TaskType。未指定 TaskId 时返回该实例最近一次变配任务。</p>
        :type ResourceId: str
        """
        self._TaskId = None
        self._TaskType = None
        self._ResourceId = None

    @property
    def TaskId(self):
        r"""<p>异步任务 ID。查询变配结果时，传入 ResizeSandboxInstance 返回的 ResizeTaskId。未传入时须同时指定 TaskType 和 ResourceId。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskType(self):
        r"""<p>异步任务类型。沙箱实例变配使用 SANDBOX_INSTANCE_RESIZE。按实例查询时须同时指定 ResourceId。</p>
        :rtype: str
        """
        return self._TaskType

    @TaskType.setter
    def TaskType(self, TaskType):
        self._TaskType = TaskType

    @property
    def ResourceId(self):
        r"""<p>任务关联的资源 ID。查询沙箱实例变配任务时填写实例 ID，并指定 TaskType。未指定 TaskId 时返回该实例最近一次变配任务。</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._TaskType = params.get("TaskType")
        self._ResourceId = params.get("ResourceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAsyncTaskResponse(AbstractModel):
    r"""DescribeAsyncTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskStatus: <p>任务状态。NOT_FOUND 表示未找到匹配任务，PROCESSING 表示处理中，SUCCEEDED 表示成功，FAILED 表示失败。失败时可查看 AsyncTask.Error。</p>
        :type TaskStatus: str
        :param _AsyncTask: <p>匹配的异步任务信息。TaskStatus 为 NOT_FOUND 时不返回此字段。</p>
        :type AsyncTask: :class:`tencentcloud.ags.v20250920.models.AsyncTask`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskStatus = None
        self._AsyncTask = None
        self._RequestId = None

    @property
    def TaskStatus(self):
        r"""<p>任务状态。NOT_FOUND 表示未找到匹配任务，PROCESSING 表示处理中，SUCCEEDED 表示成功，FAILED 表示失败。失败时可查看 AsyncTask.Error。</p>
        :rtype: str
        """
        return self._TaskStatus

    @TaskStatus.setter
    def TaskStatus(self, TaskStatus):
        self._TaskStatus = TaskStatus

    @property
    def AsyncTask(self):
        r"""<p>匹配的异步任务信息。TaskStatus 为 NOT_FOUND 时不返回此字段。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AsyncTask`
        """
        return self._AsyncTask

    @AsyncTask.setter
    def AsyncTask(self, AsyncTask):
        self._AsyncTask = AsyncTask

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TaskStatus = params.get("TaskStatus")
        if params.get("AsyncTask") is not None:
            self._AsyncTask = AsyncTask()
            self._AsyncTask._deserialize(params.get("AsyncTask"))
        self._RequestId = params.get("RequestId")


class DescribeDeploymentListRequest(AbstractModel):
    r"""DescribeDeploymentList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>分页偏移量，默认 0，必须大于等于 0。</p>
        :type Offset: int
        :param _Limit: <p>分页返回数量，默认 20，范围 1..200。</p>
        :type Limit: int
        :param _Filters: <p>查询过滤条件。</p><p>Filter.Name 枚举值：</p><ul><li>deployment-id：按 DeploymentId 精确匹配</li><li>deployment-name：按 DeploymentName 精确匹配</li><li>deployment-name-like：按 DeploymentName 进行普通文本包含匹配，%、_ 等字符没有通配语义</li><li>tool-id：按 ToolId 精确匹配</li><li>status：按 Deployment 状态精确匹配，支持 ACTIVE、DELETING、DELETE_FAILED</li></ul><p>所有匹配均区分大小写。不同 Filter 之间为 AND，同一 Filter 的 Values 之间为 OR。</p>
        :type Filters: list of Filter
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def Offset(self):
        r"""<p>分页偏移量，默认 0，必须大于等于 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>分页返回数量，默认 20，范围 1..200。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>查询过滤条件。</p><p>Filter.Name 枚举值：</p><ul><li>deployment-id：按 DeploymentId 精确匹配</li><li>deployment-name：按 DeploymentName 精确匹配</li><li>deployment-name-like：按 DeploymentName 进行普通文本包含匹配，%、_ 等字符没有通配语义</li><li>tool-id：按 ToolId 精确匹配</li><li>status：按 Deployment 状态精确匹配，支持 ACTIVE、DELETING、DELETE_FAILED</li></ul><p>所有匹配均区分大小写。不同 Filter 之间为 AND，同一 Filter 的 Values 之间为 OR。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeploymentListResponse(AbstractModel):
    r"""DescribeDeploymentList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DeploymentSet: <p>当前页完整 Deployment；无匹配时为空数组。</p>
        :type DeploymentSet: list of Deployment
        :param _TotalCount: <p>应用 Filters 后、分页前的结果总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DeploymentSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def DeploymentSet(self):
        r"""<p>当前页完整 Deployment；无匹配时为空数组。</p>
        :rtype: list of Deployment
        """
        return self._DeploymentSet

    @DeploymentSet.setter
    def DeploymentSet(self, DeploymentSet):
        self._DeploymentSet = DeploymentSet

    @property
    def TotalCount(self):
        r"""<p>应用 Filters 后、分页前的结果总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("DeploymentSet") is not None:
            self._DeploymentSet = []
            for item in params.get("DeploymentSet"):
                obj = Deployment()
                obj._deserialize(item)
                self._DeploymentSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeDeploymentRequest(AbstractModel):
    r"""DescribeDeployment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>待查询的 Deployment ID。</p>
        :type DeploymentId: str
        """
        self._DeploymentId = None

    @property
    def DeploymentId(self):
        r"""<p>待查询的 Deployment ID。</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeploymentResponse(AbstractModel):
    r"""DescribeDeployment返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Deployment: <p>完整 Deployment。</p>
        :type Deployment: :class:`tencentcloud.ags.v20250920.models.Deployment`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Deployment = None
        self._RequestId = None

    @property
    def Deployment(self):
        r"""<p>完整 Deployment。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.Deployment`
        """
        return self._Deployment

    @Deployment.setter
    def Deployment(self, Deployment):
        self._Deployment = Deployment

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Deployment") is not None:
            self._Deployment = Deployment()
            self._Deployment._deserialize(params.get("Deployment"))
        self._RequestId = params.get("RequestId")


class DescribeEventCenterEventsRequest(AbstractModel):
    r"""DescribeEventCenterEvents请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Filters: <p>事件筛选条件，用于按事件来源、对象、类型、级别及工具等信息查询事件。</p><p>入参限制：最多支持 12 个筛选条件，同名筛选条件不可重复；每个条件支持 1～20 个值，每个值非空且不超过 256 字节。</p><p>支持的筛选字段：Source、ObjectType、ObjectId、EventType、EventLevel、Reason、EventId、ToolId、ToolType、Message。</p>
        :type Filters: list of Filter
        :param _StartTime: <p>查询开始时间，包含该时间点。</p><p>参数格式：RFC3339 格式，例如 2026-10-23T13:28:00Z。</p><p>入参限制：必须早于 EndTime，且不能早于当前时间前 7 天。</p><p>默认值：不传时默认为 EndTime 前 1 小时。</p>
        :type StartTime: str
        :param _EndTime: <p>查询结束时间，不包含该时间点。</p><p>参数格式：RFC3339 格式，例如 2026-10-23T14:28:00Z。</p><p>入参限制：必须晚于 StartTime，不应晚于当前时间。</p><p>默认值：不传时默认为当前时间。</p><p>查询范围为 [StartTime, EndTime)。</p>
        :type EndTime: str
        :param _Offset: <p>分页偏移量。</p><p>取值范围：[0, 10000]</p><p>默认值：0</p><p>Raw 模式按去重后的事件分页，Aggregate 模式按聚合结果分页。</p>
        :type Offset: int
        :param _Limit: <p>单次返回的最大结果条数。</p><p>取值范围：[1, 100]</p><p>默认值：10</p>
        :type Limit: int
        :param _Order: <p>事件结果的时间排序方向。</p><p>枚举值：</p><ul><li>Asc： 按时间升序排列，较早的事件在前。</li><li>Desc： 按时间降序排列，较新的事件在前。默认值。</li></ul><p>默认值：Desc</p><p>Raw 模式按事件发生时间排序；Aggregate 模式按聚合结果最近发生时间排序。</p>
        :type Order: str
        :param _Mode: <p>事件查询模式。</p><p>枚举值：</p><ul><li>Raw： 明细模式，返回去重后的事件明细。默认值。</li><li>Aggregate： 聚合模式，返回聚合结果及事件数量、首次和最近发生时间；生命周期事件仍逐条展示。</li></ul><p>默认值：Raw</p><p>Raw 返回去重后的事件明细；Aggregate 返回聚合结果。</p>
        :type Mode: str
        """
        self._Filters = None
        self._StartTime = None
        self._EndTime = None
        self._Offset = None
        self._Limit = None
        self._Order = None
        self._Mode = None

    @property
    def Filters(self):
        r"""<p>事件筛选条件，用于按事件来源、对象、类型、级别及工具等信息查询事件。</p><p>入参限制：最多支持 12 个筛选条件，同名筛选条件不可重复；每个条件支持 1～20 个值，每个值非空且不超过 256 字节。</p><p>支持的筛选字段：Source、ObjectType、ObjectId、EventType、EventLevel、Reason、EventId、ToolId、ToolType、Message。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def StartTime(self):
        r"""<p>查询开始时间，包含该时间点。</p><p>参数格式：RFC3339 格式，例如 2026-10-23T13:28:00Z。</p><p>入参限制：必须早于 EndTime，且不能早于当前时间前 7 天。</p><p>默认值：不传时默认为 EndTime 前 1 小时。</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>查询结束时间，不包含该时间点。</p><p>参数格式：RFC3339 格式，例如 2026-10-23T14:28:00Z。</p><p>入参限制：必须晚于 StartTime，不应晚于当前时间。</p><p>默认值：不传时默认为当前时间。</p><p>查询范围为 [StartTime, EndTime)。</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Offset(self):
        r"""<p>分页偏移量。</p><p>取值范围：[0, 10000]</p><p>默认值：0</p><p>Raw 模式按去重后的事件分页，Aggregate 模式按聚合结果分页。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>单次返回的最大结果条数。</p><p>取值范围：[1, 100]</p><p>默认值：10</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Order(self):
        r"""<p>事件结果的时间排序方向。</p><p>枚举值：</p><ul><li>Asc： 按时间升序排列，较早的事件在前。</li><li>Desc： 按时间降序排列，较新的事件在前。默认值。</li></ul><p>默认值：Desc</p><p>Raw 模式按事件发生时间排序；Aggregate 模式按聚合结果最近发生时间排序。</p>
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order

    @property
    def Mode(self):
        r"""<p>事件查询模式。</p><p>枚举值：</p><ul><li>Raw： 明细模式，返回去重后的事件明细。默认值。</li><li>Aggregate： 聚合模式，返回聚合结果及事件数量、首次和最近发生时间；生命周期事件仍逐条展示。</li></ul><p>默认值：Raw</p><p>Raw 返回去重后的事件明细；Aggregate 返回聚合结果。</p>
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode


    def _deserialize(self, params):
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._Order = params.get("Order")
        self._Mode = params.get("Mode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEventCenterEventsResponse(AbstractModel):
    r"""DescribeEventCenterEvents返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Events: <p>本次查询返回的事件明细或聚合结果列表。无匹配结果时返回空数组。</p>
        :type Events: list of EventItem
        :param _TotalCount: <p>符合查询条件的结果总数，不受 Offset 和 Limit 影响。Raw 模式为去重后的事件总数，Aggregate 模式为聚合结果总数。</p>
        :type TotalCount: int
        :param _StartTime: <p>本次查询实际使用的开始时间，RFC3339 格式，包含该时间点。</p>
        :type StartTime: str
        :param _EndTime: <p>本次查询实际使用的结束时间，RFC3339 格式，不包含该时间点。</p>
        :type EndTime: str
        :param _Mode: <p>本次查询实际使用的模式。</p><p>枚举值：</p><ul><li>Raw： 明细模式。</li><li>Aggregate： 聚合模式。</li></ul>
        :type Mode: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Events = None
        self._TotalCount = None
        self._StartTime = None
        self._EndTime = None
        self._Mode = None
        self._RequestId = None

    @property
    def Events(self):
        r"""<p>本次查询返回的事件明细或聚合结果列表。无匹配结果时返回空数组。</p>
        :rtype: list of EventItem
        """
        return self._Events

    @Events.setter
    def Events(self, Events):
        self._Events = Events

    @property
    def TotalCount(self):
        r"""<p>符合查询条件的结果总数，不受 Offset 和 Limit 影响。Raw 模式为去重后的事件总数，Aggregate 模式为聚合结果总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def StartTime(self):
        r"""<p>本次查询实际使用的开始时间，RFC3339 格式，包含该时间点。</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>本次查询实际使用的结束时间，RFC3339 格式，不包含该时间点。</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Mode(self):
        r"""<p>本次查询实际使用的模式。</p><p>枚举值：</p><ul><li>Raw： 明细模式。</li><li>Aggregate： 聚合模式。</li></ul>
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Events") is not None:
            self._Events = []
            for item in params.get("Events"):
                obj = EventItem()
                obj._deserialize(item)
                self._Events.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Mode = params.get("Mode")
        self._RequestId = params.get("RequestId")


class DescribeEventsRequest(AbstractModel):
    r"""DescribeEvents请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>会话所属空间 ID。</p>
        :type SpaceId: str
        :param _UserId: <p>用户 ID。可通过调用方业务系统接口获取。</p>
        :type UserId: str
        :param _SessionId: <p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :type SessionId: str
        :param _AgentId: <p>Agent ID。可选。</p>
        :type AgentId: str
        :param _Author: <p>事件作者。取值示例：user、assistant、tool。</p>
        :type Author: str
        :param _AfterTimestamp: <p>起始时间，仅返回该时间之后的事件，使用 RFC3339 格式，最大长度 64 字符。</p>
        :type AfterTimestamp: str
        :param _Offset: <p>分页偏移量，默认为 0。</p>
        :type Offset: int
        :param _Limit: <p>返回数量，默认为 50，最大值为 200。</p>
        :type Limit: int
        """
        self._SpaceId = None
        self._UserId = None
        self._SessionId = None
        self._AgentId = None
        self._Author = None
        self._AfterTimestamp = None
        self._Offset = None
        self._Limit = None

    @property
    def SpaceId(self):
        r"""<p>会话所属空间 ID。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def UserId(self):
        r"""<p>用户 ID。可通过调用方业务系统接口获取。</p>
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId

    @property
    def SessionId(self):
        r"""<p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def AgentId(self):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        r"""<p>Agent ID。可选。</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        self._AgentId = AgentId

    @property
    def Author(self):
        r"""<p>事件作者。取值示例：user、assistant、tool。</p>
        :rtype: str
        """
        return self._Author

    @Author.setter
    def Author(self, Author):
        self._Author = Author

    @property
    def AfterTimestamp(self):
        r"""<p>起始时间，仅返回该时间之后的事件，使用 RFC3339 格式，最大长度 64 字符。</p>
        :rtype: str
        """
        return self._AfterTimestamp

    @AfterTimestamp.setter
    def AfterTimestamp(self, AfterTimestamp):
        self._AfterTimestamp = AfterTimestamp

    @property
    def Offset(self):
        r"""<p>分页偏移量，默认为 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量，默认为 50，最大值为 200。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._UserId = params.get("UserId")
        self._SessionId = params.get("SessionId")
        self._AgentId = params.get("AgentId")
        self._Author = params.get("Author")
        self._AfterTimestamp = params.get("AfterTimestamp")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEventsResponse(AbstractModel):
    r"""DescribeEvents返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Events: <p>事件列表。</p>
        :type Events: list of EventInfo
        :param _TotalCount: <p>符合条件的事件总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Events = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Events(self):
        r"""<p>事件列表。</p>
        :rtype: list of EventInfo
        """
        return self._Events

    @Events.setter
    def Events(self, Events):
        self._Events = Events

    @property
    def TotalCount(self):
        r"""<p>符合条件的事件总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Events") is not None:
            self._Events = []
            for item in params.get("Events"):
                obj = EventInfo()
                obj._deserialize(item)
                self._Events.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeGPUResourceGroupsRequest(AbstractModel):
    r"""DescribeGPUResourceGroups请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Filters: 过滤条件，最多 10 项，Name 不可重复，每项 Values 为 1–10 个值。不同 Name 为 AND、同一 Values 为 OR。支持 resource-group-id（精确 ID）、resource-group-name（精确名称）、resource-group-name-like（普通文本子串，% 和 _ 不作为通配符）、gpu-type、gpu-num、cpu、memory。ID/GPUType 最多 64 字节，名称最多 128 字节；gpu-num 为正整数字符串，cpu/memory 为正数字符串，单位核/GiB。
        :type Filters: list of Filter
        :param _Offset: 分页偏移量，默认为 0，必须大于等于 0。
        :type Offset: int
        :param _Limit: 每页条数，省略或传 0 时取 100；非零取值范围 1–500。
        :type Limit: int
        """
        self._Filters = None
        self._Offset = None
        self._Limit = None

    @property
    def Filters(self):
        r"""过滤条件，最多 10 项，Name 不可重复，每项 Values 为 1–10 个值。不同 Name 为 AND、同一 Values 为 OR。支持 resource-group-id（精确 ID）、resource-group-name（精确名称）、resource-group-name-like（普通文本子串，% 和 _ 不作为通配符）、gpu-type、gpu-num、cpu、memory。ID/GPUType 最多 64 字节，名称最多 128 字节；gpu-num 为正整数字符串，cpu/memory 为正数字符串，单位核/GiB。
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""分页偏移量，默认为 0，必须大于等于 0。
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""每页条数，省略或传 0 时取 100；非零取值范围 1–500。
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGPUResourceGroupsResponse(AbstractModel):
    r"""DescribeGPUResourceGroups返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceGroups: 匹配的资源组列表；无匹配时为 []。
        :type ResourceGroups: list of GPUResourceGroup
        :param _TotalCount: 匹配的资源组总数，分页前计算。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ResourceGroups = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ResourceGroups(self):
        r"""匹配的资源组列表；无匹配时为 []。
        :rtype: list of GPUResourceGroup
        """
        return self._ResourceGroups

    @ResourceGroups.setter
    def ResourceGroups(self, ResourceGroups):
        self._ResourceGroups = ResourceGroups

    @property
    def TotalCount(self):
        r"""匹配的资源组总数，分页前计算。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ResourceGroups") is not None:
            self._ResourceGroups = []
            for item in params.get("ResourceGroups"):
                obj = GPUResourceGroup()
                obj._deserialize(item)
                self._ResourceGroups.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeGPUResourceSpecsRequest(AbstractModel):
    r"""DescribeGPUResourceSpecs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GPUType: <p>GPU 类型标识，例如 5090d；指定时必须同时提供 CPU、Memory、GPUNum。</p>
        :type GPUType: str
        :param _CPU: <p>CPU 核数，必须为正数；与 GPUType、Memory、GPUNum 同时提供。</p>
        :type CPU: int
        :param _Memory: <p>主机内存 GiB，必须为正数；与 GPUType、CPU、GPUNum 同时提供。</p>
        :type Memory: int
        :param _GPUNum: <p>单台 GPU 卡数，必须为正整数；与 GPUType、CPU、Memory 同时提供。</p>
        :type GPUNum: int
        :param _Offset: <p>分页偏移量，默认为 0，必须大于等于 0。</p>
        :type Offset: int
        :param _Limit: <p>每页条数，省略或传 0 时取 100；非零取值范围 1–500。</p>
        :type Limit: int
        """
        self._GPUType = None
        self._CPU = None
        self._Memory = None
        self._GPUNum = None
        self._Offset = None
        self._Limit = None

    @property
    def GPUType(self):
        r"""<p>GPU 类型标识，例如 5090d；指定时必须同时提供 CPU、Memory、GPUNum。</p>
        :rtype: str
        """
        return self._GPUType

    @GPUType.setter
    def GPUType(self, GPUType):
        self._GPUType = GPUType

    @property
    def CPU(self):
        r"""<p>CPU 核数，必须为正数；与 GPUType、Memory、GPUNum 同时提供。</p>
        :rtype: int
        """
        return self._CPU

    @CPU.setter
    def CPU(self, CPU):
        self._CPU = CPU

    @property
    def Memory(self):
        r"""<p>主机内存 GiB，必须为正数；与 GPUType、CPU、GPUNum 同时提供。</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def GPUNum(self):
        r"""<p>单台 GPU 卡数，必须为正整数；与 GPUType、CPU、Memory 同时提供。</p>
        :rtype: int
        """
        return self._GPUNum

    @GPUNum.setter
    def GPUNum(self, GPUNum):
        self._GPUNum = GPUNum

    @property
    def Offset(self):
        r"""<p>分页偏移量，默认为 0，必须大于等于 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页条数，省略或传 0 时取 100；非零取值范围 1–500。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._GPUType = params.get("GPUType")
        self._CPU = params.get("CPU")
        self._Memory = params.get("Memory")
        self._GPUNum = params.get("GPUNum")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGPUResourceSpecsResponse(AbstractModel):
    r"""DescribeGPUResourceSpecs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _GPUResourceSpecSet: <p>可售规格与额度列表；无可售规格时为 []。</p>
        :type GPUResourceSpecSet: list of GPUResourceSpec
        :param _TotalCount: <p>筛选后、分页前的总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._GPUResourceSpecSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def GPUResourceSpecSet(self):
        r"""<p>可售规格与额度列表；无可售规格时为 []。</p>
        :rtype: list of GPUResourceSpec
        """
        return self._GPUResourceSpecSet

    @GPUResourceSpecSet.setter
    def GPUResourceSpecSet(self, GPUResourceSpecSet):
        self._GPUResourceSpecSet = GPUResourceSpecSet

    @property
    def TotalCount(self):
        r"""<p>筛选后、分页前的总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("GPUResourceSpecSet") is not None:
            self._GPUResourceSpecSet = []
            for item in params.get("GPUResourceSpecSet"):
                obj = GPUResourceSpec()
                obj._deserialize(item)
                self._GPUResourceSpecSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeGPUResourcesRequest(AbstractModel):
    r"""DescribeGPUResources请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceGroupId: <p>按资源组 ID 过滤，可省略，最多 64 字节。</p>
        :type ResourceGroupId: str
        :param _ResourceIds: <p>按GPU资源 ID 过滤，最多 500 个，每个为非空字符串且最多 64 字节；值之间为 OR，与其他条件为 AND。</p>
        :type ResourceIds: list of str
        :param _State: <p>按GPU状态过滤，可省略。大小写敏感：Delivering、Active、Isolated、Destroying。</p>
        :type State: str
        :param _AllocationState: <p>按占用状态过滤，可省略。大小写敏感：Idle、Allocating、InUse、Returning、Unavailable。</p>
        :type AllocationState: str
        :param _Offset: <p>分页偏移量，默认为 0，必须大于等于 0。</p>
        :type Offset: int
        :param _Limit: <p>每页条数，省略或传 0 时取 100；非零取值范围 1–500。</p>
        :type Limit: int
        """
        self._ResourceGroupId = None
        self._ResourceIds = None
        self._State = None
        self._AllocationState = None
        self._Offset = None
        self._Limit = None

    @property
    def ResourceGroupId(self):
        r"""<p>按资源组 ID 过滤，可省略，最多 64 字节。</p>
        :rtype: str
        """
        return self._ResourceGroupId

    @ResourceGroupId.setter
    def ResourceGroupId(self, ResourceGroupId):
        self._ResourceGroupId = ResourceGroupId

    @property
    def ResourceIds(self):
        r"""<p>按GPU资源 ID 过滤，最多 500 个，每个为非空字符串且最多 64 字节；值之间为 OR，与其他条件为 AND。</p>
        :rtype: list of str
        """
        return self._ResourceIds

    @ResourceIds.setter
    def ResourceIds(self, ResourceIds):
        self._ResourceIds = ResourceIds

    @property
    def State(self):
        r"""<p>按GPU状态过滤，可省略。大小写敏感：Delivering、Active、Isolated、Destroying。</p>
        :rtype: str
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def AllocationState(self):
        r"""<p>按占用状态过滤，可省略。大小写敏感：Idle、Allocating、InUse、Returning、Unavailable。</p>
        :rtype: str
        """
        return self._AllocationState

    @AllocationState.setter
    def AllocationState(self, AllocationState):
        self._AllocationState = AllocationState

    @property
    def Offset(self):
        r"""<p>分页偏移量，默认为 0，必须大于等于 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页条数，省略或传 0 时取 100；非零取值范围 1–500。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._ResourceGroupId = params.get("ResourceGroupId")
        self._ResourceIds = params.get("ResourceIds")
        self._State = params.get("State")
        self._AllocationState = params.get("AllocationState")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGPUResourcesResponse(AbstractModel):
    r"""DescribeGPUResources返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Resources: <p>GPU 资源列表；每台一条，无匹配时为 []。</p>
        :type Resources: list of GPUResource
        :param _TotalCount: <p>筛选后、分页前的总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Resources = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Resources(self):
        r"""<p>GPU 资源列表；每台一条，无匹配时为 []。</p>
        :rtype: list of GPUResource
        """
        return self._Resources

    @Resources.setter
    def Resources(self, Resources):
        self._Resources = Resources

    @property
    def TotalCount(self):
        r"""<p>筛选后、分页前的总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Resources") is not None:
            self._Resources = []
            for item in params.get("Resources"):
                obj = GPUResource()
                obj._deserialize(item)
                self._Resources.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribePreCacheImageCleanupPolicyListRequest(AbstractModel):
    r"""DescribePreCacheImageCleanupPolicyList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CleanupPolicyIds: <p>策略 ID 列表</p><p>入参限制：最多 100 个，每个 1～64 字符；指定时 Offset、Limit、Filters 不生效，不存在或已删除的 ID 被忽略</p>
        :type CleanupPolicyIds: list of str
        :param _Filters: <p>过滤器</p><p>入参限制：Filter={Name:String,Values:String[]}；最多 10 个 Filter，每个 Filter 的 Name 和 Values 必填，Values 最多 10 个、每个最多 255 字符</p>
        :type Filters: list of Filter
        :param _Offset: <p>偏移值</p><p>默认值：0</p>
        :type Offset: int
        :param _Limit: <p>返回数量限制</p><p>取值范围：[1, 100]</p><p>默认值：20</p>
        :type Limit: int
        """
        self._CleanupPolicyIds = None
        self._Filters = None
        self._Offset = None
        self._Limit = None

    @property
    def CleanupPolicyIds(self):
        r"""<p>策略 ID 列表</p><p>入参限制：最多 100 个，每个 1～64 字符；指定时 Offset、Limit、Filters 不生效，不存在或已删除的 ID 被忽略</p>
        :rtype: list of str
        """
        return self._CleanupPolicyIds

    @CleanupPolicyIds.setter
    def CleanupPolicyIds(self, CleanupPolicyIds):
        self._CleanupPolicyIds = CleanupPolicyIds

    @property
    def Filters(self):
        r"""<p>过滤器</p><p>入参限制：Filter={Name:String,Values:String[]}；最多 10 个 Filter，每个 Filter 的 Name 和 Values 必填，Values 最多 10 个、每个最多 255 字符</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""<p>偏移值</p><p>默认值：0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量限制</p><p>取值范围：[1, 100]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._CleanupPolicyIds = params.get("CleanupPolicyIds")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePreCacheImageCleanupPolicyListResponse(AbstractModel):
    r"""DescribePreCacheImageCleanupPolicyList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CleanupPolicySet: <p>清理策略集合</p>
        :type CleanupPolicySet: list of PreCacheImageCleanupPolicy
        :param _TotalCount: <p>返回策略数</p><p>单位：个</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CleanupPolicySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def CleanupPolicySet(self):
        r"""<p>清理策略集合</p>
        :rtype: list of PreCacheImageCleanupPolicy
        """
        return self._CleanupPolicySet

    @CleanupPolicySet.setter
    def CleanupPolicySet(self, CleanupPolicySet):
        self._CleanupPolicySet = CleanupPolicySet

    @property
    def TotalCount(self):
        r"""<p>返回策略数</p><p>单位：个</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("CleanupPolicySet") is not None:
            self._CleanupPolicySet = []
            for item in params.get("CleanupPolicySet"):
                obj = PreCacheImageCleanupPolicy()
                obj._deserialize(item)
                self._CleanupPolicySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribePreCacheImageListRequest(AbstractModel):
    r"""DescribePreCacheImageList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Filters: <p>查询过滤条件。支持 pre-cache-image-id、image、image-digest、image-registry-type、status 和 source-type。</p><p>入参限制：最多传入 10 项。仅普通镜像支持 pre-cache-image-repository-id，镜像卷不支持该条件。</p><p>不同条件之间为“且”，同一条件的多个取值之间为“或”。image 按前缀匹配，不传 status 时返回所有状态。</p>
        :type Filters: list of Filter
        :param _MaxResults: <p>返回数据列数</p><p>取值范围：[1, 100]</p><p>默认值：20</p>
        :type MaxResults: int
        :param _NextToken: <p>NextToken是每个页面唯一的分页令牌。使用返回的令牌再次调用以检索下一页。需要保持所有其他参数不变。</p>
        :type NextToken: str
        :param _NeedTotalCount: <p>默认 false；仅控制是否返回精确总数</p>
        :type NeedTotalCount: bool
        :param _Limit: <p>返回数量</p><p>取值范围：[1, 100]</p><p>默认值：20</p>
        :type Limit: int
        :param _Offset: <p>普通分页的起始偏移量</p><p>默认值：0</p><p>取值为非负整数，查询镜像卷时最大为 20000。与 Limit 配合使用，不能与 MaxResults 或 NextToken 同时使用。</p>
        :type Offset: int
        :param _PreCacheType: <p>预热资源类型</p><p>枚举值：</p><ul><li>image： 普通镜像</li><li>image_volume： 镜像卷</li></ul><p>默认值：image</p><p>查询镜像卷时请指定 image_volume。一次仅查询一种资源。</p>
        :type PreCacheType: str
        """
        self._Filters = None
        self._MaxResults = None
        self._NextToken = None
        self._NeedTotalCount = None
        self._Limit = None
        self._Offset = None
        self._PreCacheType = None

    @property
    def Filters(self):
        r"""<p>查询过滤条件。支持 pre-cache-image-id、image、image-digest、image-registry-type、status 和 source-type。</p><p>入参限制：最多传入 10 项。仅普通镜像支持 pre-cache-image-repository-id，镜像卷不支持该条件。</p><p>不同条件之间为“且”，同一条件的多个取值之间为“或”。image 按前缀匹配，不传 status 时返回所有状态。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def MaxResults(self):
        r"""<p>返回数据列数</p><p>取值范围：[1, 100]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._MaxResults

    @MaxResults.setter
    def MaxResults(self, MaxResults):
        self._MaxResults = MaxResults

    @property
    def NextToken(self):
        r"""<p>NextToken是每个页面唯一的分页令牌。使用返回的令牌再次调用以检索下一页。需要保持所有其他参数不变。</p>
        :rtype: str
        """
        return self._NextToken

    @NextToken.setter
    def NextToken(self, NextToken):
        self._NextToken = NextToken

    @property
    def NeedTotalCount(self):
        r"""<p>默认 false；仅控制是否返回精确总数</p>
        :rtype: bool
        """
        return self._NeedTotalCount

    @NeedTotalCount.setter
    def NeedTotalCount(self, NeedTotalCount):
        self._NeedTotalCount = NeedTotalCount

    @property
    def Limit(self):
        r"""<p>返回数量</p><p>取值范围：[1, 100]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>普通分页的起始偏移量</p><p>默认值：0</p><p>取值为非负整数，查询镜像卷时最大为 20000。与 Limit 配合使用，不能与 MaxResults 或 NextToken 同时使用。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def PreCacheType(self):
        r"""<p>预热资源类型</p><p>枚举值：</p><ul><li>image： 普通镜像</li><li>image_volume： 镜像卷</li></ul><p>默认值：image</p><p>查询镜像卷时请指定 image_volume。一次仅查询一种资源。</p>
        :rtype: str
        """
        return self._PreCacheType

    @PreCacheType.setter
    def PreCacheType(self, PreCacheType):
        self._PreCacheType = PreCacheType


    def _deserialize(self, params):
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._MaxResults = params.get("MaxResults")
        self._NextToken = params.get("NextToken")
        self._NeedTotalCount = params.get("NeedTotalCount")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        self._PreCacheType = params.get("PreCacheType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePreCacheImageListResponse(AbstractModel):
    r"""DescribePreCacheImageList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>镜像预热总数</p>
        :type TotalCount: int
        :param _PreCacheImageList: <p>镜像预热列表</p>
        :type PreCacheImageList: list of PreCacheImage
        :param _NextToken: <p>如果NextToken返回非空字符串 ，表示还有更多可用结果。 NextToken是每个页面唯一的分页令牌。使用返回的令牌再次调用以检索下一页。需要保持所有其他参数不变。</p>
        :type NextToken: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._PreCacheImageList = None
        self._NextToken = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>镜像预热总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def PreCacheImageList(self):
        r"""<p>镜像预热列表</p>
        :rtype: list of PreCacheImage
        """
        return self._PreCacheImageList

    @PreCacheImageList.setter
    def PreCacheImageList(self, PreCacheImageList):
        self._PreCacheImageList = PreCacheImageList

    @property
    def NextToken(self):
        r"""<p>如果NextToken返回非空字符串 ，表示还有更多可用结果。 NextToken是每个页面唯一的分页令牌。使用返回的令牌再次调用以检索下一页。需要保持所有其他参数不变。</p>
        :rtype: str
        """
        return self._NextToken

    @NextToken.setter
    def NextToken(self, NextToken):
        self._NextToken = NextToken

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("PreCacheImageList") is not None:
            self._PreCacheImageList = []
            for item in params.get("PreCacheImageList"):
                obj = PreCacheImage()
                obj._deserialize(item)
                self._PreCacheImageList.append(obj)
        self._NextToken = params.get("NextToken")
        self._RequestId = params.get("RequestId")


class DescribePreCacheImageTaskRequest(AbstractModel):
    r"""DescribePreCacheImageTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Image: <p>镜像地址</p>
        :type Image: str
        :param _ImageRegistryType: <p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code> 。</p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :type ImageRegistryType: str
        :param _ImageDigest: <p>镜像 Digest</p>
        :type ImageDigest: str
        :param _PreCacheImageId: <p>预热资源 ID。普通镜像以 pcimg- 开头，镜像卷以 pcvol- 开头。</p><p>查询镜像卷时须指定 PreCacheType 为 image_volume。按 ID 查询时不可同时传入 Image、ImageDigest、ImageRegistryType、Scopes 或 ImageRegistryConfig。</p>
        :type PreCacheImageId: str
        :param _PreCacheType: <p>镜像预热类型</p><p>枚举值：</p><ul><li>image： 镜像预热</li><li>image_volume： 镜像卷预热</li></ul><p>默认值：image</p>
        :type PreCacheType: str
        """
        self._Image = None
        self._ImageRegistryType = None
        self._ImageDigest = None
        self._PreCacheImageId = None
        self._PreCacheType = None

    @property
    def Image(self):
        r"""<p>镜像地址</p>
        :rtype: str
        """
        return self._Image

    @Image.setter
    def Image(self, Image):
        self._Image = Image

    @property
    def ImageRegistryType(self):
        r"""<p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code> 。</p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :rtype: str
        """
        return self._ImageRegistryType

    @ImageRegistryType.setter
    def ImageRegistryType(self, ImageRegistryType):
        self._ImageRegistryType = ImageRegistryType

    @property
    def ImageDigest(self):
        r"""<p>镜像 Digest</p>
        :rtype: str
        """
        return self._ImageDigest

    @ImageDigest.setter
    def ImageDigest(self, ImageDigest):
        self._ImageDigest = ImageDigest

    @property
    def PreCacheImageId(self):
        r"""<p>预热资源 ID。普通镜像以 pcimg- 开头，镜像卷以 pcvol- 开头。</p><p>查询镜像卷时须指定 PreCacheType 为 image_volume。按 ID 查询时不可同时传入 Image、ImageDigest、ImageRegistryType、Scopes 或 ImageRegistryConfig。</p>
        :rtype: str
        """
        return self._PreCacheImageId

    @PreCacheImageId.setter
    def PreCacheImageId(self, PreCacheImageId):
        self._PreCacheImageId = PreCacheImageId

    @property
    def PreCacheType(self):
        r"""<p>镜像预热类型</p><p>枚举值：</p><ul><li>image： 镜像预热</li><li>image_volume： 镜像卷预热</li></ul><p>默认值：image</p>
        :rtype: str
        """
        return self._PreCacheType

    @PreCacheType.setter
    def PreCacheType(self, PreCacheType):
        self._PreCacheType = PreCacheType


    def _deserialize(self, params):
        self._Image = params.get("Image")
        self._ImageRegistryType = params.get("ImageRegistryType")
        self._ImageDigest = params.get("ImageDigest")
        self._PreCacheImageId = params.get("PreCacheImageId")
        self._PreCacheType = params.get("PreCacheType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePreCacheImageTaskResponse(AbstractModel):
    r"""DescribePreCacheImageTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Image: <p>镜像地址</p>
        :type Image: str
        :param _ImageDigest: <p>镜像 Digest</p>
        :type ImageDigest: str
        :param _ImageRegistryType: <p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>。</p>
        :type ImageRegistryType: str
        :param _Status: <p>普通镜像或镜像卷的预热状态。</p><p>枚举值：</p><ul><li>Pending： 等待预热</li><li>Processing： 预热中</li><li>Success： 预热成功</li><li>Failed： 预热失败</li><li>Cancelled： 已取消</li><li>Deleted： 已删除或已卸载</li><li>Isolated： 已隔离，仅适用于普通镜像</li></ul>
        :type Status: str
        :param _Message: <p>镜像预热状态描述</p>
        :type Message: str
        :param _CreateTime: <p>镜像预热创建时间</p>
        :type CreateTime: str
        :param _PreCacheImageId: <p>预热资源 ID。普通镜像以 pcimg- 开头，镜像卷以 pcvol- 开头。</p><p>命中已登记的预热资源时返回。仅按镜像参数查到尚未登记的结果时，不返回此字段。</p>
        :type PreCacheImageId: str
        :param _SourceType: <p>镜像预热资源的来源类型，取值为 EXPLICIT、AUTO</p><p>枚举值：</p><ul><li>EXPLICIT： 手动创建</li><li>AUTO： 自动创建</li><li>TCR_AUTO： TCR自动预热</li></ul>
        :type SourceType: str
        :param _CachedImageSizeBytes: <p>镜像预热存储大小</p><p>单位：Byte</p>
        :type CachedImageSizeBytes: int
        :param _ReadyTime: <p>镜像预热完成时间</p>
        :type ReadyTime: str
        :param _LastUsedTime: <p>该预热镜像最近一次被沙箱实例使用时间</p>
        :type LastUsedTime: str
        :param _IdleTTL: <p>镜像预热闲置清理时间</p><p>枚举值：</p><ul><li>inherit： 继承账号配置的自动清理策略</li><li>0： 永不自动清理</li><li>正整数加 m/h/d： 空闲相应时间后自动清理</li></ul>
        :type IdleTTL: str
        :param _ExpireTime: <p>预计过期清理时间</p>
        :type ExpireTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Image = None
        self._ImageDigest = None
        self._ImageRegistryType = None
        self._Status = None
        self._Message = None
        self._CreateTime = None
        self._PreCacheImageId = None
        self._SourceType = None
        self._CachedImageSizeBytes = None
        self._ReadyTime = None
        self._LastUsedTime = None
        self._IdleTTL = None
        self._ExpireTime = None
        self._RequestId = None

    @property
    def Image(self):
        r"""<p>镜像地址</p>
        :rtype: str
        """
        return self._Image

    @Image.setter
    def Image(self, Image):
        self._Image = Image

    @property
    def ImageDigest(self):
        r"""<p>镜像 Digest</p>
        :rtype: str
        """
        return self._ImageDigest

    @ImageDigest.setter
    def ImageDigest(self, ImageDigest):
        self._ImageDigest = ImageDigest

    @property
    def ImageRegistryType(self):
        r"""<p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>。</p>
        :rtype: str
        """
        return self._ImageRegistryType

    @ImageRegistryType.setter
    def ImageRegistryType(self, ImageRegistryType):
        self._ImageRegistryType = ImageRegistryType

    @property
    def Status(self):
        r"""<p>普通镜像或镜像卷的预热状态。</p><p>枚举值：</p><ul><li>Pending： 等待预热</li><li>Processing： 预热中</li><li>Success： 预热成功</li><li>Failed： 预热失败</li><li>Cancelled： 已取消</li><li>Deleted： 已删除或已卸载</li><li>Isolated： 已隔离，仅适用于普通镜像</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Message(self):
        r"""<p>镜像预热状态描述</p>
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def CreateTime(self):
        r"""<p>镜像预热创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def PreCacheImageId(self):
        r"""<p>预热资源 ID。普通镜像以 pcimg- 开头，镜像卷以 pcvol- 开头。</p><p>命中已登记的预热资源时返回。仅按镜像参数查到尚未登记的结果时，不返回此字段。</p>
        :rtype: str
        """
        return self._PreCacheImageId

    @PreCacheImageId.setter
    def PreCacheImageId(self, PreCacheImageId):
        self._PreCacheImageId = PreCacheImageId

    @property
    def SourceType(self):
        r"""<p>镜像预热资源的来源类型，取值为 EXPLICIT、AUTO</p><p>枚举值：</p><ul><li>EXPLICIT： 手动创建</li><li>AUTO： 自动创建</li><li>TCR_AUTO： TCR自动预热</li></ul>
        :rtype: str
        """
        return self._SourceType

    @SourceType.setter
    def SourceType(self, SourceType):
        self._SourceType = SourceType

    @property
    def CachedImageSizeBytes(self):
        r"""<p>镜像预热存储大小</p><p>单位：Byte</p>
        :rtype: int
        """
        return self._CachedImageSizeBytes

    @CachedImageSizeBytes.setter
    def CachedImageSizeBytes(self, CachedImageSizeBytes):
        self._CachedImageSizeBytes = CachedImageSizeBytes

    @property
    def ReadyTime(self):
        r"""<p>镜像预热完成时间</p>
        :rtype: str
        """
        return self._ReadyTime

    @ReadyTime.setter
    def ReadyTime(self, ReadyTime):
        self._ReadyTime = ReadyTime

    @property
    def LastUsedTime(self):
        r"""<p>该预热镜像最近一次被沙箱实例使用时间</p>
        :rtype: str
        """
        return self._LastUsedTime

    @LastUsedTime.setter
    def LastUsedTime(self, LastUsedTime):
        self._LastUsedTime = LastUsedTime

    @property
    def IdleTTL(self):
        r"""<p>镜像预热闲置清理时间</p><p>枚举值：</p><ul><li>inherit： 继承账号配置的自动清理策略</li><li>0： 永不自动清理</li><li>正整数加 m/h/d： 空闲相应时间后自动清理</li></ul>
        :rtype: str
        """
        return self._IdleTTL

    @IdleTTL.setter
    def IdleTTL(self, IdleTTL):
        self._IdleTTL = IdleTTL

    @property
    def ExpireTime(self):
        r"""<p>预计过期清理时间</p>
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Image = params.get("Image")
        self._ImageDigest = params.get("ImageDigest")
        self._ImageRegistryType = params.get("ImageRegistryType")
        self._Status = params.get("Status")
        self._Message = params.get("Message")
        self._CreateTime = params.get("CreateTime")
        self._PreCacheImageId = params.get("PreCacheImageId")
        self._SourceType = params.get("SourceType")
        self._CachedImageSizeBytes = params.get("CachedImageSizeBytes")
        self._ReadyTime = params.get("ReadyTime")
        self._LastUsedTime = params.get("LastUsedTime")
        self._IdleTTL = params.get("IdleTTL")
        self._ExpireTime = params.get("ExpireTime")
        self._RequestId = params.get("RequestId")


class DescribeQuotaOverviewRequest(AbstractModel):
    r"""DescribeQuotaOverview请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>分页偏移量，从 0 开始，默认值为 0，必须大于等于 0。</p><p>单位：偏移量</p>
        :type Offset: int
        :param _Limit: <p>每页返回的配额组数量</p><p>单位：个</p>
        :type Limit: int
        :param _Filters: <p>配额组过滤条件</p>
        :type Filters: list of Filter
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def Offset(self):
        r"""<p>分页偏移量，从 0 开始，默认值为 0，必须大于等于 0。</p><p>单位：偏移量</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页返回的配额组数量</p><p>单位：个</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>配额组过滤条件</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeQuotaOverviewResponse(AbstractModel):
    r"""DescribeQuotaOverview返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AccountQuotaOverview: <p>主账号配额上限及全账号当前用量</p>
        :type AccountQuotaOverview: :class:`tencentcloud.ags.v20250920.models.AccountQuotaOverview`
        :param _QuotaGroupSet: <p>当前分页下的配额组配额与用量列表。没有数据时返回空数组。</p>
        :type QuotaGroupSet: list of QuotaGroupOverview
        :param _TotalCount: <p>满足过滤条件的配额组总数，不受当前分页大小影响。</p><p>单位：个</p>
        :type TotalCount: int
        :param _DataTime: <p>本次查询完成时间，格式为 RFC3339</p>
        :type DataTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AccountQuotaOverview = None
        self._QuotaGroupSet = None
        self._TotalCount = None
        self._DataTime = None
        self._RequestId = None

    @property
    def AccountQuotaOverview(self):
        r"""<p>主账号配额上限及全账号当前用量</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AccountQuotaOverview`
        """
        return self._AccountQuotaOverview

    @AccountQuotaOverview.setter
    def AccountQuotaOverview(self, AccountQuotaOverview):
        self._AccountQuotaOverview = AccountQuotaOverview

    @property
    def QuotaGroupSet(self):
        r"""<p>当前分页下的配额组配额与用量列表。没有数据时返回空数组。</p>
        :rtype: list of QuotaGroupOverview
        """
        return self._QuotaGroupSet

    @QuotaGroupSet.setter
    def QuotaGroupSet(self, QuotaGroupSet):
        self._QuotaGroupSet = QuotaGroupSet

    @property
    def TotalCount(self):
        r"""<p>满足过滤条件的配额组总数，不受当前分页大小影响。</p><p>单位：个</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def DataTime(self):
        r"""<p>本次查询完成时间，格式为 RFC3339</p>
        :rtype: str
        """
        return self._DataTime

    @DataTime.setter
    def DataTime(self, DataTime):
        self._DataTime = DataTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("AccountQuotaOverview") is not None:
            self._AccountQuotaOverview = AccountQuotaOverview()
            self._AccountQuotaOverview._deserialize(params.get("AccountQuotaOverview"))
        if params.get("QuotaGroupSet") is not None:
            self._QuotaGroupSet = []
            for item in params.get("QuotaGroupSet"):
                obj = QuotaGroupOverview()
                obj._deserialize(item)
                self._QuotaGroupSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._DataTime = params.get("DataTime")
        self._RequestId = params.get("RequestId")


class DescribeRegistryAuditLogListRequest(AbstractModel):
    r"""DescribeRegistryAuditLogList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _VersionId: <p>Version ID；仅过滤 Version 维度动作，可选。</p>
        :type VersionId: str
        :param _ActionFilter: <p>Action 精确过滤（如 <code>record.version.create</code>），可选。</p>
        :type ActionFilter: str
        :param _Actor: <p>发起者过滤（主账号 UIN 或子账号 UIN），可选。</p>
        :type Actor: str
        :param _StartTime: <p>起始时间；ISO 8601，可选。</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间；ISO 8601，可选。</p>
        :type EndTime: str
        :param _Offset: <p>分页起始偏移，默认 0。</p>
        :type Offset: int
        :param _Limit: <p>分页条数，默认 20，最大 100。</p>
        :type Limit: int
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None
        self._ActionFilter = None
        self._Actor = None
        self._StartTime = None
        self._EndTime = None
        self._Offset = None
        self._Limit = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>Version ID；仅过滤 Version 维度动作，可选。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def ActionFilter(self):
        r"""<p>Action 精确过滤（如 <code>record.version.create</code>），可选。</p>
        :rtype: str
        """
        return self._ActionFilter

    @ActionFilter.setter
    def ActionFilter(self, ActionFilter):
        self._ActionFilter = ActionFilter

    @property
    def Actor(self):
        r"""<p>发起者过滤（主账号 UIN 或子账号 UIN），可选。</p>
        :rtype: str
        """
        return self._Actor

    @Actor.setter
    def Actor(self, Actor):
        self._Actor = Actor

    @property
    def StartTime(self):
        r"""<p>起始时间；ISO 8601，可选。</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间；ISO 8601，可选。</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Offset(self):
        r"""<p>分页起始偏移，默认 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>分页条数，默认 20，最大 100。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        self._ActionFilter = params.get("ActionFilter")
        self._Actor = params.get("Actor")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRegistryAuditLogListResponse(AbstractModel):
    r"""DescribeRegistryAuditLogList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AuditLogSet: <p>Record 维度的审计日志。</p>
        :type AuditLogSet: list of CloudAuditLog
        :param _TotalCount: <p>符合条件的总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AuditLogSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def AuditLogSet(self):
        r"""<p>Record 维度的审计日志。</p>
        :rtype: list of CloudAuditLog
        """
        return self._AuditLogSet

    @AuditLogSet.setter
    def AuditLogSet(self, AuditLogSet):
        self._AuditLogSet = AuditLogSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("AuditLogSet") is not None:
            self._AuditLogSet = []
            for item in params.get("AuditLogSet"):
                obj = CloudAuditLog()
                obj._deserialize(item)
                self._AuditLogSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeRegistryListRequest(AbstractModel):
    r"""DescribeRegistryList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>分页起始偏移，默认 0。</p>
        :type Offset: int
        :param _Limit: <p>分页条数，默认 20，最大 100。</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。Name 支持：<code>name</code>/<code>search</code>（模糊）、<code>archived</code>/<code>status</code>（true/false/all）、<code>tag-key</code> 和 <code>tag:&lt;key&gt;</code>；最多 6 个标签过滤组，每个标签过滤组最多 10 个 Values，同 Key 多值为 OR，不同 Key 为 AND。</p>
        :type Filters: list of CloudFilter
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def Offset(self):
        r"""<p>分页起始偏移，默认 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>分页条数，默认 20，最大 100。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。Name 支持：<code>name</code>/<code>search</code>（模糊）、<code>archived</code>/<code>status</code>（true/false/all）、<code>tag-key</code> 和 <code>tag:&lt;key&gt;</code>；最多 6 个标签过滤组，每个标签过滤组最多 10 个 Values，同 Key 多值为 OR，不同 Key 为 AND。</p>
        :rtype: list of CloudFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = CloudFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRegistryListResponse(AbstractModel):
    r"""DescribeRegistryList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistrySet: <p>Registry 对象数组。</p>
        :type RegistrySet: list of CloudRegistry
        :param _TotalCount: <p>符合条件的总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RegistrySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def RegistrySet(self):
        r"""<p>Registry 对象数组。</p>
        :rtype: list of CloudRegistry
        """
        return self._RegistrySet

    @RegistrySet.setter
    def RegistrySet(self, RegistrySet):
        self._RegistrySet = RegistrySet

    @property
    def TotalCount(self):
        r"""<p>符合条件的总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("RegistrySet") is not None:
            self._RegistrySet = []
            for item in params.get("RegistrySet"):
                obj = CloudRegistry()
                obj._deserialize(item)
                self._RegistrySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeRegistryRecordListRequest(AbstractModel):
    r"""DescribeRegistryRecordList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。</p>
        :type RegistryId: str
        :param _Offset: <p>分页起始偏移，默认 0。</p>
        :type Offset: int
        :param _Limit: <p>分页条数，默认 20，最大 100。</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。支持 Filter.Name：<code>name</code>/<code>search</code>（按 Record Name 模糊搜索）；其他名称返回 <code>InvalidParameter.Filters.Name</code>。</p>
        :type Filters: list of CloudFilter
        """
        self._RegistryId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def RegistryId(self):
        r"""<p>RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def Offset(self):
        r"""<p>分页起始偏移，默认 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>分页条数，默认 20，最大 100。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。支持 Filter.Name：<code>name</code>/<code>search</code>（按 Record Name 模糊搜索）；其他名称返回 <code>InvalidParameter.Filters.Name</code>。</p>
        :rtype: list of CloudFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = CloudFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRegistryRecordListResponse(AbstractModel):
    r"""DescribeRegistryRecordList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RecordSet: <p>Record 对象数组。</p>
        :type RecordSet: list of CloudRecord
        :param _TotalCount: <p>符合条件的总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RecordSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def RecordSet(self):
        r"""<p>Record 对象数组。</p>
        :rtype: list of CloudRecord
        """
        return self._RecordSet

    @RecordSet.setter
    def RecordSet(self, RecordSet):
        self._RecordSet = RecordSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("RecordSet") is not None:
            self._RecordSet = []
            for item in params.get("RecordSet"):
                obj = CloudRecord()
                obj._deserialize(item)
                self._RecordSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeRegistryRecordRequest(AbstractModel):
    r"""DescribeRegistryRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _VersionId: <p>Version ID，与 Label 互斥。指定时返回该 Version；均省略时等价于 Label=stable。</p>
        :type VersionId: str
        :param _Label: <p>Label 名称，与 VersionId 互斥。指定时返回 Label 当前指向的 Version；均省略时等价于 stable。</p>
        :type Label: str
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None
        self._Label = None

    @property
    def RegistryId(self):
        r"""<p>RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>Version ID，与 Label 互斥。指定时返回该 Version；均省略时等价于 Label=stable。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Label(self):
        r"""<p>Label 名称，与 VersionId 互斥。指定时返回 Label 当前指向的 Version；均省略时等价于 stable。</p>
        :rtype: str
        """
        return self._Label

    @Label.setter
    def Label(self, Label):
        self._Label = Label


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        self._Label = params.get("Label")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRegistryRecordResponse(AbstractModel):
    r"""DescribeRegistryRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Record: <p>Record 元数据和全部 Label。</p>
        :type Record: :class:`tencentcloud.ags.v20250920.models.CloudRecord`
        :param _Version: <p>根据 VersionId / Label 解析得到的完整 Version。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Version: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        :param _ResolvedBy: <p>解析方式：DEFAULT_STABLE / LABEL / VERSION_ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResolvedBy: str
        :param _ResolvedLabel: <p>通过 Label 解析（ResolvedBy=LABEL 或 DEFAULT_STABLE）时返回该 Label 名称，例如 stable。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResolvedLabel: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Record = None
        self._Version = None
        self._ResolvedBy = None
        self._ResolvedLabel = None
        self._RequestId = None

    @property
    def Record(self):
        r"""<p>Record 元数据和全部 Label。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecord`
        """
        return self._Record

    @Record.setter
    def Record(self, Record):
        self._Record = Record

    @property
    def Version(self):
        r"""<p>根据 VersionId / Label 解析得到的完整 Version。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def ResolvedBy(self):
        r"""<p>解析方式：DEFAULT_STABLE / LABEL / VERSION_ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ResolvedBy

    @ResolvedBy.setter
    def ResolvedBy(self, ResolvedBy):
        self._ResolvedBy = ResolvedBy

    @property
    def ResolvedLabel(self):
        r"""<p>通过 Label 解析（ResolvedBy=LABEL 或 DEFAULT_STABLE）时返回该 Label 名称，例如 stable。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ResolvedLabel

    @ResolvedLabel.setter
    def ResolvedLabel(self, ResolvedLabel):
        self._ResolvedLabel = ResolvedLabel

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Record") is not None:
            self._Record = CloudRecord()
            self._Record._deserialize(params.get("Record"))
        if params.get("Version") is not None:
            self._Version = CloudRecordVersion()
            self._Version._deserialize(params.get("Version"))
        self._ResolvedBy = params.get("ResolvedBy")
        self._ResolvedLabel = params.get("ResolvedLabel")
        self._RequestId = params.get("RequestId")


class DescribeRegistryRecordVersionListRequest(AbstractModel):
    r"""DescribeRegistryRecordVersionList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID，与 RecordId 同时省略或为空字符串时使用市场查询；两者均非空时使用普通查询。</p><p>市场查询仅返回服务端 marketplace.registry_ids 配置来源的未删除资产的 APPROVED 版本；文件还需 READY 且制品可用。普通查询保持 AppID 隔离和原 CAM 权限，即使显式指定官方 Registry 也按普通权限处理。仅一个 ID 非空返回 InvalidParameter。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。市场和普通 Registry 查询均可省略，提供时仅查询该 Record 的版本。</p><p>省略时查询 RegistryId 所选范围内的可读版本。查询各 Record 的稳定版本时显式传 Filters 的 label=stable。</p>
        :type RecordId: str
        :param _Offset: <p>分页起始偏移，默认 0。</p>
        :type Offset: int
        :param _Limit: <p>分页条数，默认 20，最大 100。</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。两种模式默认支持 label、search、descriptor_type、supported_harness_engine、supported_harness_version、metadata. 前缀、status、source_type；record_id 和 version_id 仅支持市场模式。</p><p>同 key 多值 OR，不同 key AND。supported_harness_engine 与 supported_harness_version 必须同时提供，分别对 HarnessEngine 和 HarnessEngineVersion 区分大小写精确匹配，并命中 SupportedHarnessVersions 中同一个对象；禁止跨元素组合，未声明兼容性时不匹配，只提供其中一个返回 InvalidParameter.Filters。search 仅允许单个关键词，匹配 Record 名称或描述；label 匹配当前绑定版本。metadata. 后完整小写文本作为顶层 key，按字符串值精确匹配，不解析嵌套路径。status 支持 PREPARING/PENDING_APPROVAL/APPROVED/REJECTED/CANCELED；source_type 支持 MANUAL/URL_IMPORT/TAR_PACKAGE/FILE。未知或重复 key、空 Values、非法值拒绝。无 Filters 不默认 stable，市场默认浏览显式传 label=stable；筛选不能扩大可读范围。</p>
        :type Filters: list of CloudFilter
        """
        self._RegistryId = None
        self._RecordId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID，与 RecordId 同时省略或为空字符串时使用市场查询；两者均非空时使用普通查询。</p><p>市场查询仅返回服务端 marketplace.registry_ids 配置来源的未删除资产的 APPROVED 版本；文件还需 READY 且制品可用。普通查询保持 AppID 隔离和原 CAM 权限，即使显式指定官方 Registry 也按普通权限处理。仅一个 ID 非空返回 InvalidParameter。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。市场和普通 Registry 查询均可省略，提供时仅查询该 Record 的版本。</p><p>省略时查询 RegistryId 所选范围内的可读版本。查询各 Record 的稳定版本时显式传 Filters 的 label=stable。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def Offset(self):
        r"""<p>分页起始偏移，默认 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>分页条数，默认 20，最大 100。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。两种模式默认支持 label、search、descriptor_type、supported_harness_engine、supported_harness_version、metadata. 前缀、status、source_type；record_id 和 version_id 仅支持市场模式。</p><p>同 key 多值 OR，不同 key AND。supported_harness_engine 与 supported_harness_version 必须同时提供，分别对 HarnessEngine 和 HarnessEngineVersion 区分大小写精确匹配，并命中 SupportedHarnessVersions 中同一个对象；禁止跨元素组合，未声明兼容性时不匹配，只提供其中一个返回 InvalidParameter.Filters。search 仅允许单个关键词，匹配 Record 名称或描述；label 匹配当前绑定版本。metadata. 后完整小写文本作为顶层 key，按字符串值精确匹配，不解析嵌套路径。status 支持 PREPARING/PENDING_APPROVAL/APPROVED/REJECTED/CANCELED；source_type 支持 MANUAL/URL_IMPORT/TAR_PACKAGE/FILE。未知或重复 key、空 Values、非法值拒绝。无 Filters 不默认 stable，市场默认浏览显式传 label=stable；筛选不能扩大可读范围。</p>
        :rtype: list of CloudFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = CloudFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRegistryRecordVersionListResponse(AbstractModel):
    r"""DescribeRegistryRecordVersionList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VersionSet: <p>筛选和分页后的版本数组。普通模式指定 RecordId 时按 Revision 降序，普通跨 Record 查询与市场查询均按 CreateTime 降序、VersionId 升序。</p><p>市场模式只返回公开字段。支持此版本契约的后端返回 SupportedHarnessVersions 和 Metadata 数组，未设置时返回空数组。Metadata 的每项由字符串 Name 和 Value 组成。无匹配时返回空数组。</p>
        :type VersionSet: list of CloudRecordVersion
        :param _TotalCount: <p>符合条件的总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VersionSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def VersionSet(self):
        r"""<p>筛选和分页后的版本数组。普通模式指定 RecordId 时按 Revision 降序，普通跨 Record 查询与市场查询均按 CreateTime 降序、VersionId 升序。</p><p>市场模式只返回公开字段。支持此版本契约的后端返回 SupportedHarnessVersions 和 Metadata 数组，未设置时返回空数组。Metadata 的每项由字符串 Name 和 Value 组成。无匹配时返回空数组。</p>
        :rtype: list of CloudRecordVersion
        """
        return self._VersionSet

    @VersionSet.setter
    def VersionSet(self, VersionSet):
        self._VersionSet = VersionSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("VersionSet") is not None:
            self._VersionSet = []
            for item in params.get("VersionSet"):
                obj = CloudRecordVersion()
                obj._deserialize(item)
                self._VersionSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeRegistryRequest(AbstractModel):
    r"""DescribeRegistry请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>Registry ID。</p>
        :type RegistryId: str
        """
        self._RegistryId = None

    @property
    def RegistryId(self):
        r"""<p>Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRegistryResponse(AbstractModel):
    r"""DescribeRegistry返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Registry: <p>Registry 详情。</p>
        :type Registry: :class:`tencentcloud.ags.v20250920.models.CloudRegistry`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Registry = None
        self._RequestId = None

    @property
    def Registry(self):
        r"""<p>Registry 详情。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRegistry`
        """
        return self._Registry

    @Registry.setter
    def Registry(self, Registry):
        self._Registry = Registry

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Registry") is not None:
            self._Registry = CloudRegistry()
            self._Registry._deserialize(params.get("Registry"))
        self._RequestId = params.get("RequestId")


class DescribeSandboxInstanceListRequest(AbstractModel):
    r"""DescribeSandboxInstanceList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceIds: <p>沙箱实例ID列表，指定要查询的实例。如果为空则查询所有实例。最大支持100个ID</p>
        :type InstanceIds: list of str
        :param _ToolId: <p>沙箱工具ID，指定时查询该沙箱模板下的实例，为空则查询所有沙箱模板的实例</p>
        :type ToolId: str
        :param _Offset: <p>偏移量，默认为0</p>
        :type Offset: int
        :param _Limit: <p>返回数量，默认为20，最大值为100</p>
        :type Limit: int
        :param _Filters: <p>过滤条件</p>
        :type Filters: list of Filter
        :param _MaxResults: <p>每次调用返回的最大结果数。如果查询返回的时候有NextToken返回，您可以使用NextToken值获取更多页结果， 当NextToke返回空或者返回的结果数量小于MaxResults时，表示没有更多数据了。允许的最大页面大小为 100。</p>
        :type MaxResults: int
        :param _NextToken: <p>如果NextToken返回非空字符串 ，表示还有更多可用结果。 NextToken是每个页面唯一的分页令牌。使用返回的令牌再次调用以检索下一页。需要保持所有其他参数不变。每个分页令牌在 24 小时后过期。</p>
        :type NextToken: str
        :param _NeedTotalCount: <p>是否返回符合当前查询条件的沙箱实例总数，仅在使用 MaxResults/NextToken 分页时生效。设置为 true 时，首次请求（NextToken 为空）计算并返回精确的 TotalCount；后续使用 NextToken 翻页时返回首次请求计算的 TotalCount，分页期间该值保持不变。重新发起不带 NextToken 的请求时将重新计算。使用 NextToken 翻页时，本参数及其他查询参数必须与首次请求保持一致。默认值为 false，此时 TotalCount 返回 0。</p>
        :type NeedTotalCount: bool
        """
        self._InstanceIds = None
        self._ToolId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._MaxResults = None
        self._NextToken = None
        self._NeedTotalCount = None

    @property
    def InstanceIds(self):
        r"""<p>沙箱实例ID列表，指定要查询的实例。如果为空则查询所有实例。最大支持100个ID</p>
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds

    @property
    def ToolId(self):
        r"""<p>沙箱工具ID，指定时查询该沙箱模板下的实例，为空则查询所有沙箱模板的实例</p>
        :rtype: str
        """
        return self._ToolId

    @ToolId.setter
    def ToolId(self, ToolId):
        self._ToolId = ToolId

    @property
    def Offset(self):
        r"""<p>偏移量，默认为0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量，默认为20，最大值为100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def MaxResults(self):
        r"""<p>每次调用返回的最大结果数。如果查询返回的时候有NextToken返回，您可以使用NextToken值获取更多页结果， 当NextToke返回空或者返回的结果数量小于MaxResults时，表示没有更多数据了。允许的最大页面大小为 100。</p>
        :rtype: int
        """
        return self._MaxResults

    @MaxResults.setter
    def MaxResults(self, MaxResults):
        self._MaxResults = MaxResults

    @property
    def NextToken(self):
        r"""<p>如果NextToken返回非空字符串 ，表示还有更多可用结果。 NextToken是每个页面唯一的分页令牌。使用返回的令牌再次调用以检索下一页。需要保持所有其他参数不变。每个分页令牌在 24 小时后过期。</p>
        :rtype: str
        """
        return self._NextToken

    @NextToken.setter
    def NextToken(self, NextToken):
        self._NextToken = NextToken

    @property
    def NeedTotalCount(self):
        r"""<p>是否返回符合当前查询条件的沙箱实例总数，仅在使用 MaxResults/NextToken 分页时生效。设置为 true 时，首次请求（NextToken 为空）计算并返回精确的 TotalCount；后续使用 NextToken 翻页时返回首次请求计算的 TotalCount，分页期间该值保持不变。重新发起不带 NextToken 的请求时将重新计算。使用 NextToken 翻页时，本参数及其他查询参数必须与首次请求保持一致。默认值为 false，此时 TotalCount 返回 0。</p>
        :rtype: bool
        """
        return self._NeedTotalCount

    @NeedTotalCount.setter
    def NeedTotalCount(self, NeedTotalCount):
        self._NeedTotalCount = NeedTotalCount


    def _deserialize(self, params):
        self._InstanceIds = params.get("InstanceIds")
        self._ToolId = params.get("ToolId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._MaxResults = params.get("MaxResults")
        self._NextToken = params.get("NextToken")
        self._NeedTotalCount = params.get("NeedTotalCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSandboxInstanceListResponse(AbstractModel):
    r"""DescribeSandboxInstanceList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceSet: <p>沙箱实例列表</p>
        :type InstanceSet: list of SandboxInstance
        :param _TotalCount: <p>符合条件的实例总数</p>
        :type TotalCount: int
        :param _NextToken: <p>如果NextToken返回非空字符串 ，表示还有更多可用结果。 NextToken是每个页面唯一的分页令牌。使用返回的令牌再次调用以检索下一页。需要保持所有其他参数不变。每个分页令牌在 24 小时后过期。</p>
        :type NextToken: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceSet = None
        self._TotalCount = None
        self._NextToken = None
        self._RequestId = None

    @property
    def InstanceSet(self):
        r"""<p>沙箱实例列表</p>
        :rtype: list of SandboxInstance
        """
        return self._InstanceSet

    @InstanceSet.setter
    def InstanceSet(self, InstanceSet):
        self._InstanceSet = InstanceSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的实例总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def NextToken(self):
        r"""<p>如果NextToken返回非空字符串 ，表示还有更多可用结果。 NextToken是每个页面唯一的分页令牌。使用返回的令牌再次调用以检索下一页。需要保持所有其他参数不变。每个分页令牌在 24 小时后过期。</p>
        :rtype: str
        """
        return self._NextToken

    @NextToken.setter
    def NextToken(self, NextToken):
        self._NextToken = NextToken

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("InstanceSet") is not None:
            self._InstanceSet = []
            for item in params.get("InstanceSet"):
                obj = SandboxInstance()
                obj._deserialize(item)
                self._InstanceSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._NextToken = params.get("NextToken")
        self._RequestId = params.get("RequestId")


class DescribeSandboxInstancesRequest(AbstractModel):
    r"""DescribeSandboxInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceIds: <p>沙箱实例ID列表，指定要查询的实例。如果为空则查询所有实例。最大支持100个ID</p>
        :type InstanceIds: list of str
        """
        self._InstanceIds = None

    @property
    def InstanceIds(self):
        r"""<p>沙箱实例ID列表，指定要查询的实例。如果为空则查询所有实例。最大支持100个ID</p>
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds


    def _deserialize(self, params):
        self._InstanceIds = params.get("InstanceIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSandboxInstancesResponse(AbstractModel):
    r"""DescribeSandboxInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceSet: <p>沙箱实例列表</p>
        :type InstanceSet: list of SandboxInstance
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceSet = None
        self._RequestId = None

    @property
    def InstanceSet(self):
        r"""<p>沙箱实例列表</p>
        :rtype: list of SandboxInstance
        """
        return self._InstanceSet

    @InstanceSet.setter
    def InstanceSet(self, InstanceSet):
        self._InstanceSet = InstanceSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("InstanceSet") is not None:
            self._InstanceSet = []
            for item in params.get("InstanceSet"):
                obj = SandboxInstance()
                obj._deserialize(item)
                self._InstanceSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeSandboxSnapshotListRequest(AbstractModel):
    r"""DescribeSandboxSnapshotList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SnapshotIds: <p>待查询的沙箱快照 ID 列表</p>
        :type SnapshotIds: list of str
        :param _Filters: <p>过滤条件</p>
        :type Filters: list of Filter
        :param _Offset: <p>偏移量，与 NextToken 参数互斥</p>
        :type Offset: int
        :param _Limit: <p>返回数量上限</p>
        :type Limit: int
        :param _NextToken: <p>分页偏移 token，与 Offset 参数互斥</p>
        :type NextToken: str
        :param _MaxResults: <p>每次调用返回的最大结果数。如果查询返回的时候有NextToken返回，您可以使用NextToken值获取更多页结果， 当NextToke返回空或者返回的结果数量小于MaxResults时，表示没有更多数据了。允许的最大页面大小为 100。</p>
        :type MaxResults: int
        """
        self._SnapshotIds = None
        self._Filters = None
        self._Offset = None
        self._Limit = None
        self._NextToken = None
        self._MaxResults = None

    @property
    def SnapshotIds(self):
        r"""<p>待查询的沙箱快照 ID 列表</p>
        :rtype: list of str
        """
        return self._SnapshotIds

    @SnapshotIds.setter
    def SnapshotIds(self, SnapshotIds):
        self._SnapshotIds = SnapshotIds

    @property
    def Filters(self):
        r"""<p>过滤条件</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""<p>偏移量，与 NextToken 参数互斥</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量上限</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def NextToken(self):
        r"""<p>分页偏移 token，与 Offset 参数互斥</p>
        :rtype: str
        """
        return self._NextToken

    @NextToken.setter
    def NextToken(self, NextToken):
        self._NextToken = NextToken

    @property
    def MaxResults(self):
        r"""<p>每次调用返回的最大结果数。如果查询返回的时候有NextToken返回，您可以使用NextToken值获取更多页结果， 当NextToke返回空或者返回的结果数量小于MaxResults时，表示没有更多数据了。允许的最大页面大小为 100。</p>
        :rtype: int
        """
        return self._MaxResults

    @MaxResults.setter
    def MaxResults(self, MaxResults):
        self._MaxResults = MaxResults


    def _deserialize(self, params):
        self._SnapshotIds = params.get("SnapshotIds")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._NextToken = params.get("NextToken")
        self._MaxResults = params.get("MaxResults")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSandboxSnapshotListResponse(AbstractModel):
    r"""DescribeSandboxSnapshotList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SnapshotSet: <p>查询到的沙箱快照列表</p>
        :type SnapshotSet: list of SandboxSnapshot
        :param _TotalCount: <p>查询到的沙箱快照数量</p>
        :type TotalCount: int
        :param _NextToken: <p>分页偏移 token，可用于下一次查询</p>
        :type NextToken: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SnapshotSet = None
        self._TotalCount = None
        self._NextToken = None
        self._RequestId = None

    @property
    def SnapshotSet(self):
        r"""<p>查询到的沙箱快照列表</p>
        :rtype: list of SandboxSnapshot
        """
        return self._SnapshotSet

    @SnapshotSet.setter
    def SnapshotSet(self, SnapshotSet):
        self._SnapshotSet = SnapshotSet

    @property
    def TotalCount(self):
        r"""<p>查询到的沙箱快照数量</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def NextToken(self):
        r"""<p>分页偏移 token，可用于下一次查询</p>
        :rtype: str
        """
        return self._NextToken

    @NextToken.setter
    def NextToken(self, NextToken):
        self._NextToken = NextToken

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("SnapshotSet") is not None:
            self._SnapshotSet = []
            for item in params.get("SnapshotSet"):
                obj = SandboxSnapshot()
                obj._deserialize(item)
                self._SnapshotSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._NextToken = params.get("NextToken")
        self._RequestId = params.get("RequestId")


class DescribeSandboxToolListRequest(AbstractModel):
    r"""DescribeSandboxToolList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ToolIds: 沙箱工具ID列表，指定要查询的工具。如果为空则查询所有工具。最大支持100个ID
        :type ToolIds: list of str
        :param _Offset: 偏移量，默认为0
        :type Offset: int
        :param _Limit: 返回数量，默认为20，最大值为100
        :type Limit: int
        :param _Filters: 过滤条件。支持 access-policy-id 按关联的访问策略 ID 反向查询；其他过滤条件沿用沙箱工具列表接口约定。
        :type Filters: list of Filter
        """
        self._ToolIds = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def ToolIds(self):
        r"""沙箱工具ID列表，指定要查询的工具。如果为空则查询所有工具。最大支持100个ID
        :rtype: list of str
        """
        return self._ToolIds

    @ToolIds.setter
    def ToolIds(self, ToolIds):
        self._ToolIds = ToolIds

    @property
    def Offset(self):
        r"""偏移量，默认为0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""返回数量，默认为20，最大值为100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""过滤条件。支持 access-policy-id 按关联的访问策略 ID 反向查询；其他过滤条件沿用沙箱工具列表接口约定。
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._ToolIds = params.get("ToolIds")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSandboxToolListResponse(AbstractModel):
    r"""DescribeSandboxToolList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SandboxToolSet: 沙箱工具列表
        :type SandboxToolSet: list of SandboxTool
        :param _TotalCount: 符合条件的沙箱工具总数
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SandboxToolSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def SandboxToolSet(self):
        r"""沙箱工具列表
        :rtype: list of SandboxTool
        """
        return self._SandboxToolSet

    @SandboxToolSet.setter
    def SandboxToolSet(self, SandboxToolSet):
        self._SandboxToolSet = SandboxToolSet

    @property
    def TotalCount(self):
        r"""符合条件的沙箱工具总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("SandboxToolSet") is not None:
            self._SandboxToolSet = []
            for item in params.get("SandboxToolSet"):
                obj = SandboxTool()
                obj._deserialize(item)
                self._SandboxToolSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeSessionRequest(AbstractModel):
    r"""DescribeSession请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>会话所属空间 ID。</p>
        :type SpaceId: str
        :param _UserId: <p>用户 ID。可通过调用方业务系统接口获取。</p>
        :type UserId: str
        :param _SessionId: <p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :type SessionId: str
        :param _AgentId: <p>Agent ID。可选。</p>
        :type AgentId: str
        :param _NumRecentEvents: <p>返回最近事件数量，默认为 0，最大值为 200。</p>
        :type NumRecentEvents: int
        :param _AfterTimestamp: <p>事件起始时间，RFC3339 格式，最大长度 64 字符。</p>
        :type AfterTimestamp: str
        """
        self._SpaceId = None
        self._UserId = None
        self._SessionId = None
        self._AgentId = None
        self._NumRecentEvents = None
        self._AfterTimestamp = None

    @property
    def SpaceId(self):
        r"""<p>会话所属空间 ID。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def UserId(self):
        r"""<p>用户 ID。可通过调用方业务系统接口获取。</p>
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId

    @property
    def SessionId(self):
        r"""<p>会话 ID。可通过 CreateSession 或 DescribeSessions 接口获取。</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def AgentId(self):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        r"""<p>Agent ID。可选。</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        self._AgentId = AgentId

    @property
    def NumRecentEvents(self):
        r"""<p>返回最近事件数量，默认为 0，最大值为 200。</p>
        :rtype: int
        """
        return self._NumRecentEvents

    @NumRecentEvents.setter
    def NumRecentEvents(self, NumRecentEvents):
        self._NumRecentEvents = NumRecentEvents

    @property
    def AfterTimestamp(self):
        r"""<p>事件起始时间，RFC3339 格式，最大长度 64 字符。</p>
        :rtype: str
        """
        return self._AfterTimestamp

    @AfterTimestamp.setter
    def AfterTimestamp(self, AfterTimestamp):
        self._AfterTimestamp = AfterTimestamp


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._UserId = params.get("UserId")
        self._SessionId = params.get("SessionId")
        self._AgentId = params.get("AgentId")
        self._NumRecentEvents = params.get("NumRecentEvents")
        self._AfterTimestamp = params.get("AfterTimestamp")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSessionResponse(AbstractModel):
    r"""DescribeSession返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Session: <p>会话信息。</p>
        :type Session: :class:`tencentcloud.ags.v20250920.models.SessionInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Session = None
        self._RequestId = None

    @property
    def Session(self):
        r"""<p>会话信息。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SessionInfo`
        """
        return self._Session

    @Session.setter
    def Session(self, Session):
        self._Session = Session

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Session") is not None:
            self._Session = SessionInfo()
            self._Session._deserialize(params.get("Session"))
        self._RequestId = params.get("RequestId")


class DescribeSessionSpaceRequest(AbstractModel):
    r"""DescribeSessionSpace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>需要查询的会话空间唯一标识。</p><p>入参限制：必填，不能为空。</p><p>可通过 CreateSessionSpace 或 DescribeSessionSpaces 获取，不应自行构造。</p>
        :type SpaceId: str
        """
        self._SpaceId = None

    @property
    def SpaceId(self):
        r"""<p>需要查询的会话空间唯一标识。</p><p>入参限制：必填，不能为空。</p><p>可通过 CreateSessionSpace 或 DescribeSessionSpaces 获取，不应自行构造。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSessionSpaceResponse(AbstractModel):
    r"""DescribeSessionSpace返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionSpace: <p>查询到的会话空间信息。</p>
        :type SessionSpace: :class:`tencentcloud.ags.v20250920.models.SessionSpaceInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SessionSpace = None
        self._RequestId = None

    @property
    def SessionSpace(self):
        r"""<p>查询到的会话空间信息。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SessionSpaceInfo`
        """
        return self._SessionSpace

    @SessionSpace.setter
    def SessionSpace(self, SessionSpace):
        self._SessionSpace = SessionSpace

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("SessionSpace") is not None:
            self._SessionSpace = SessionSpaceInfo()
            self._SessionSpace._deserialize(params.get("SessionSpace"))
        self._RequestId = params.get("RequestId")


class DescribeSessionSpacesRequest(AbstractModel):
    r"""DescribeSessionSpaces请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>分页查询的起始偏移量。</p>
        :type Offset: int
        :param _Limit: <p>单次分页查询返回的会话空间数量。</p>
        :type Limit: int
        :param _Filters: <p>会话空间筛选条件列表，支持按空间 ID 精确匹配、名称精确或模糊匹配、描述模糊匹配。同一 Filter 内多个 Values 之间为 OR，不同 Filter 之间为 AND。不传或传空数组时不增加筛选限制。</p><p>入参限制：Filter.Name 支持 space-id、name、name-like、description-like，不可重复。name 与 name-like 不可同时提供。Values 不可为空数组，筛选值不可为空或纯空白。匹配区分大小写，包含匹配中的 %、_ 按普通字符处理，不具有通配含义。</p><p>例如 Name 为 name-like，Values 为 [&quot;客服&quot;,&quot;测试&quot;]，表示查询名称包含“客服”或“测试”的会话空间。</p>
        :type Filters: list of Filter
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def Offset(self):
        r"""<p>分页查询的起始偏移量。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>单次分页查询返回的会话空间数量。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>会话空间筛选条件列表，支持按空间 ID 精确匹配、名称精确或模糊匹配、描述模糊匹配。同一 Filter 内多个 Values 之间为 OR，不同 Filter 之间为 AND。不传或传空数组时不增加筛选限制。</p><p>入参限制：Filter.Name 支持 space-id、name、name-like、description-like，不可重复。name 与 name-like 不可同时提供。Values 不可为空数组，筛选值不可为空或纯空白。匹配区分大小写，包含匹配中的 %、_ 按普通字符处理，不具有通配含义。</p><p>例如 Name 为 name-like，Values 为 [&quot;客服&quot;,&quot;测试&quot;]，表示查询名称包含“客服”或“测试”的会话空间。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSessionSpacesResponse(AbstractModel):
    r"""DescribeSessionSpaces返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionSpaces: <p>会话空间列表。</p>
        :type SessionSpaces: list of SessionSpaceInfo
        :param _TotalCount: <p>满足查询条件的会话空间总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SessionSpaces = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def SessionSpaces(self):
        r"""<p>会话空间列表。</p>
        :rtype: list of SessionSpaceInfo
        """
        return self._SessionSpaces

    @SessionSpaces.setter
    def SessionSpaces(self, SessionSpaces):
        self._SessionSpaces = SessionSpaces

    @property
    def TotalCount(self):
        r"""<p>满足查询条件的会话空间总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("SessionSpaces") is not None:
            self._SessionSpaces = []
            for item in params.get("SessionSpaces"):
                obj = SessionSpaceInfo()
                obj._deserialize(item)
                self._SessionSpaces.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeSessionsRequest(AbstractModel):
    r"""DescribeSessions请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>查询的会话空间 ID。</p>
        :type SpaceId: str
        :param _AgentIds: <p>Agent ID 列表，最多支持 100 个。</p>
        :type AgentIds: list of str
        :param _UserIds: <p>用户 ID 列表，最多支持 100 个。</p>
        :type UserIds: list of str
        :param _Offset: <p>分页偏移量，默认为 0。</p>
        :type Offset: int
        :param _Limit: <p>返回数量，默认为 20，最大值为 100。</p>
        :type Limit: int
        :param _SessionIds: <p>会话 ID 列表，最多支持 100 个。</p>
        :type SessionIds: list of str
        :param _Filters: <p>会话筛选条件列表，支持 Metadata 精确匹配、标题精确匹配和标题模糊匹配。同一 Filter 内多个 Values 之间为 OR，不同 Filter 之间为 AND。不传或传空数组时不增加筛选限制。</p><p>入参限制：最多传入 10 个 Filter，每个 Filter 最多支持 100 个 Values。Filter.Name 不可重复，支持 metadata:MetadataKey、title、title-like；title 与 title-like 不可同时提供。标题筛选值不可为空或纯空白。匹配区分大小写，标题包含匹配中的 %、_ 按普通字符处理，不具有通配含义。</p><p>例如 Name 为 title-like，Values 为 [&quot;客服&quot;,&quot;测试&quot;]，表示查询标题包含“客服”或“测试”的会话。Name 为 metadata:env，Values 为 [&quot;dev&quot;,&quot;test&quot;]，表示按 Metadata env 的值精确筛选。标题条件与 Metadata、SessionIds、UserIds 筛选条件可组合使用，条件之间为 AND。筛选在分页前执行，TotalCount 为符合条件的会话总数。</p>
        :type Filters: list of Filter
        """
        self._SpaceId = None
        self._AgentIds = None
        self._UserIds = None
        self._Offset = None
        self._Limit = None
        self._SessionIds = None
        self._Filters = None

    @property
    def SpaceId(self):
        r"""<p>查询的会话空间 ID。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def AgentIds(self):
        warnings.warn("parameter `AgentIds` is deprecated", DeprecationWarning) 

        r"""<p>Agent ID 列表，最多支持 100 个。</p>
        :rtype: list of str
        """
        return self._AgentIds

    @AgentIds.setter
    def AgentIds(self, AgentIds):
        warnings.warn("parameter `AgentIds` is deprecated", DeprecationWarning) 

        self._AgentIds = AgentIds

    @property
    def UserIds(self):
        r"""<p>用户 ID 列表，最多支持 100 个。</p>
        :rtype: list of str
        """
        return self._UserIds

    @UserIds.setter
    def UserIds(self, UserIds):
        self._UserIds = UserIds

    @property
    def Offset(self):
        r"""<p>分页偏移量，默认为 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量，默认为 20，最大值为 100。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def SessionIds(self):
        r"""<p>会话 ID 列表，最多支持 100 个。</p>
        :rtype: list of str
        """
        return self._SessionIds

    @SessionIds.setter
    def SessionIds(self, SessionIds):
        self._SessionIds = SessionIds

    @property
    def Filters(self):
        r"""<p>会话筛选条件列表，支持 Metadata 精确匹配、标题精确匹配和标题模糊匹配。同一 Filter 内多个 Values 之间为 OR，不同 Filter 之间为 AND。不传或传空数组时不增加筛选限制。</p><p>入参限制：最多传入 10 个 Filter，每个 Filter 最多支持 100 个 Values。Filter.Name 不可重复，支持 metadata:MetadataKey、title、title-like；title 与 title-like 不可同时提供。标题筛选值不可为空或纯空白。匹配区分大小写，标题包含匹配中的 %、_ 按普通字符处理，不具有通配含义。</p><p>例如 Name 为 title-like，Values 为 [&quot;客服&quot;,&quot;测试&quot;]，表示查询标题包含“客服”或“测试”的会话。Name 为 metadata:env，Values 为 [&quot;dev&quot;,&quot;test&quot;]，表示按 Metadata env 的值精确筛选。标题条件与 Metadata、SessionIds、UserIds 筛选条件可组合使用，条件之间为 AND。筛选在分页前执行，TotalCount 为符合条件的会话总数。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._AgentIds = params.get("AgentIds")
        self._UserIds = params.get("UserIds")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._SessionIds = params.get("SessionIds")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSessionsResponse(AbstractModel):
    r"""DescribeSessions返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>符合条件的会话总数。</p>
        :type TotalCount: int
        :param _Sessions: <p>会话列表。</p>
        :type Sessions: list of SessionInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Sessions = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>符合条件的会话总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Sessions(self):
        r"""<p>会话列表。</p>
        :rtype: list of SessionInfo
        """
        return self._Sessions

    @Sessions.setter
    def Sessions(self, Sessions):
        self._Sessions = Sessions

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("Sessions") is not None:
            self._Sessions = []
            for item in params.get("Sessions"):
                obj = SessionInfo()
                obj._deserialize(item)
                self._Sessions.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeVolumeListRequest(AbstractModel):
    r"""DescribeVolumeList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeIds: <p>数据卷 ID 精确过滤列表。</p><p>参数格式：数据卷 ID 以 vol- 开头，请使用创建或查询接口返回的完整 ID。</p><p>入参限制：最多 100 个 ID，单个 ID 最长 64 个字符。</p><p>VolumeIds 非空时优先按 ID 查询，VolumeNames 不参与过滤；Filters 仍然生效。</p>
        :type VolumeIds: list of str
        :param _VolumeNames: <p>数据卷名称精确过滤列表，名称在当前账号内解析。</p><p>入参限制：最多 100 个名称，单个名称最长 128 个字符。</p><p>仅在 VolumeIds 为空时按名称查询；Filters 仍然生效。</p>
        :type VolumeNames: list of str
        :param _Filters: <p>数据卷过滤条件。支持 volume-name（数据卷名称）、status（状态）、volume-template-id（来源存储模板 ID）、tag-key（标签键）、tag-value（标签值）及 tag:标签键（指定标签键的值）。</p><p>入参限制：最多 10 个过滤条件；每个条件的 Name 最长 64 个字符，Values 为 1～10 项，单项最长 256 个字符。status 支持 CREATING、ACTIVE、DELETING、DELETED、FAILED。</p><p>不同过滤名称之间为 AND；同名过滤条件的 Values 合并去重，值之间为 OR。标签过滤对独立数据卷使用自身标签，对模板派生数据卷使用模板标签。</p>
        :type Filters: list of Filter
        :param _Offset: <p>分页偏移量，从 0 开始。</p><p>默认值：0</p><p>取值须为非负整数。</p>
        :type Offset: int
        :param _Limit: <p>单次返回的数据卷数量上限。</p><p>取值范围：[1, 100]</p><p>默认值：20</p><p>未传入或传入 0 时按默认值 20 处理。</p>
        :type Limit: int
        """
        self._VolumeIds = None
        self._VolumeNames = None
        self._Filters = None
        self._Offset = None
        self._Limit = None

    @property
    def VolumeIds(self):
        r"""<p>数据卷 ID 精确过滤列表。</p><p>参数格式：数据卷 ID 以 vol- 开头，请使用创建或查询接口返回的完整 ID。</p><p>入参限制：最多 100 个 ID，单个 ID 最长 64 个字符。</p><p>VolumeIds 非空时优先按 ID 查询，VolumeNames 不参与过滤；Filters 仍然生效。</p>
        :rtype: list of str
        """
        return self._VolumeIds

    @VolumeIds.setter
    def VolumeIds(self, VolumeIds):
        self._VolumeIds = VolumeIds

    @property
    def VolumeNames(self):
        r"""<p>数据卷名称精确过滤列表，名称在当前账号内解析。</p><p>入参限制：最多 100 个名称，单个名称最长 128 个字符。</p><p>仅在 VolumeIds 为空时按名称查询；Filters 仍然生效。</p>
        :rtype: list of str
        """
        return self._VolumeNames

    @VolumeNames.setter
    def VolumeNames(self, VolumeNames):
        self._VolumeNames = VolumeNames

    @property
    def Filters(self):
        r"""<p>数据卷过滤条件。支持 volume-name（数据卷名称）、status（状态）、volume-template-id（来源存储模板 ID）、tag-key（标签键）、tag-value（标签值）及 tag:标签键（指定标签键的值）。</p><p>入参限制：最多 10 个过滤条件；每个条件的 Name 最长 64 个字符，Values 为 1～10 项，单项最长 256 个字符。status 支持 CREATING、ACTIVE、DELETING、DELETED、FAILED。</p><p>不同过滤名称之间为 AND；同名过滤条件的 Values 合并去重，值之间为 OR。标签过滤对独立数据卷使用自身标签，对模板派生数据卷使用模板标签。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""<p>分页偏移量，从 0 开始。</p><p>默认值：0</p><p>取值须为非负整数。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>单次返回的数据卷数量上限。</p><p>取值范围：[1, 100]</p><p>默认值：20</p><p>未传入或传入 0 时按默认值 20 处理。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._VolumeIds = params.get("VolumeIds")
        self._VolumeNames = params.get("VolumeNames")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVolumeListResponse(AbstractModel):
    r"""DescribeVolumeList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeSet: <p>当前分页中符合过滤条件且调用者有权限访问的数据卷列表。</p><p>按创建时间降序排列；创建时间相同时按数据卷 ID 降序排列。无匹配数据时返回空列表。</p>
        :type VolumeSet: list of Volume
        :param _TotalCount: <p>符合过滤条件且调用者有权限访问的 Volume 总数</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VolumeSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def VolumeSet(self):
        r"""<p>当前分页中符合过滤条件且调用者有权限访问的数据卷列表。</p><p>按创建时间降序排列；创建时间相同时按数据卷 ID 降序排列。无匹配数据时返回空列表。</p>
        :rtype: list of Volume
        """
        return self._VolumeSet

    @VolumeSet.setter
    def VolumeSet(self, VolumeSet):
        self._VolumeSet = VolumeSet

    @property
    def TotalCount(self):
        r"""<p>符合过滤条件且调用者有权限访问的 Volume 总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("VolumeSet") is not None:
            self._VolumeSet = []
            for item in params.get("VolumeSet"):
                obj = Volume()
                obj._deserialize(item)
                self._VolumeSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeVolumeTemplateListRequest(AbstractModel):
    r"""DescribeVolumeTemplateList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeTemplateIds: <p>VolumeTemplate ID 精确过滤列表，单次最多 100 个，格式为 volt-xxxxxxxx</p>
        :type VolumeTemplateIds: list of str
        :param _VolumeTemplateNames: <p>VolumeTemplate 名称精确过滤列表</p>
        :type VolumeTemplateNames: list of str
        :param _Filters: <p>通用过滤条件；不同 Filter 之间为 AND，同一 Filter 的 Values 之间为 OR</p>
        :type Filters: list of Filter
        :param _Offset: <p>分页偏移量，从 0 开始，默认值为 0</p>
        :type Offset: int
        :param _Limit: <p>单次返回数量，默认值为 20，最大值为 100</p>
        :type Limit: int
        """
        self._VolumeTemplateIds = None
        self._VolumeTemplateNames = None
        self._Filters = None
        self._Offset = None
        self._Limit = None

    @property
    def VolumeTemplateIds(self):
        r"""<p>VolumeTemplate ID 精确过滤列表，单次最多 100 个，格式为 volt-xxxxxxxx</p>
        :rtype: list of str
        """
        return self._VolumeTemplateIds

    @VolumeTemplateIds.setter
    def VolumeTemplateIds(self, VolumeTemplateIds):
        self._VolumeTemplateIds = VolumeTemplateIds

    @property
    def VolumeTemplateNames(self):
        r"""<p>VolumeTemplate 名称精确过滤列表</p>
        :rtype: list of str
        """
        return self._VolumeTemplateNames

    @VolumeTemplateNames.setter
    def VolumeTemplateNames(self, VolumeTemplateNames):
        self._VolumeTemplateNames = VolumeTemplateNames

    @property
    def Filters(self):
        r"""<p>通用过滤条件；不同 Filter 之间为 AND，同一 Filter 的 Values 之间为 OR</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""<p>分页偏移量，从 0 开始，默认值为 0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>单次返回数量，默认值为 20，最大值为 100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._VolumeTemplateIds = params.get("VolumeTemplateIds")
        self._VolumeTemplateNames = params.get("VolumeTemplateNames")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVolumeTemplateListResponse(AbstractModel):
    r"""DescribeVolumeTemplateList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeTemplateSet: <p>模板列表</p>
        :type VolumeTemplateSet: list of VolumeTemplate
        :param _TotalCount: <p>符合过滤条件且调用者有权限访问的 VolumeTemplate 总数</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VolumeTemplateSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def VolumeTemplateSet(self):
        r"""<p>模板列表</p>
        :rtype: list of VolumeTemplate
        """
        return self._VolumeTemplateSet

    @VolumeTemplateSet.setter
    def VolumeTemplateSet(self, VolumeTemplateSet):
        self._VolumeTemplateSet = VolumeTemplateSet

    @property
    def TotalCount(self):
        r"""<p>符合过滤条件且调用者有权限访问的 VolumeTemplate 总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("VolumeTemplateSet") is not None:
            self._VolumeTemplateSet = []
            for item in params.get("VolumeTemplateSet"):
                obj = VolumeTemplate()
                obj._deserialize(item)
                self._VolumeTemplateSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class EnvVar(AbstractModel):
    r"""环境变量

    """

    def __init__(self):
        r"""
        :param _Name: 环境变量名
        :type Name: str
        :param _Value: 环境变量值
        :type Value: str
        """
        self._Name = None
        self._Value = None

    @property
    def Name(self):
        r"""环境变量名
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Value(self):
        r"""环境变量值
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventActionsInfo(AbstractModel):
    r"""Agent 状态切换事件信息

    """

    def __init__(self):
        r"""
        :param _StateDelta: 状态增量，JSON 字符串，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :type StateDelta: str
        """
        self._StateDelta = None

    @property
    def StateDelta(self):
        r"""状态增量，JSON 字符串，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StateDelta

    @StateDelta.setter
    def StateDelta(self, StateDelta):
        self._StateDelta = StateDelta


    def _deserialize(self, params):
        self._StateDelta = params.get("StateDelta")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventContentInfo(AbstractModel):
    r"""事件内容信息

    """

    def __init__(self):
        r"""
        :param _Role: 角色，最大长度 64 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :type Role: str
        :param _Parts: 内容片段列表。
注意：此字段可能返回 null，表示取不到有效值。
        :type Parts: list of EventPartInfo
        """
        self._Role = None
        self._Parts = None

    @property
    def Role(self):
        r"""角色，最大长度 64 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Role

    @Role.setter
    def Role(self, Role):
        self._Role = Role

    @property
    def Parts(self):
        r"""内容片段列表。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of EventPartInfo
        """
        return self._Parts

    @Parts.setter
    def Parts(self, Parts):
        self._Parts = Parts


    def _deserialize(self, params):
        self._Role = params.get("Role")
        if params.get("Parts") is not None:
            self._Parts = []
            for item in params.get("Parts"):
                obj = EventPartInfo()
                obj._deserialize(item)
                self._Parts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventInfo(AbstractModel):
    r"""事件信息

    """

    def __init__(self):
        r"""
        :param _EventId: <p>事件 ID。为空时由服务生成。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EventId: str
        :param _InvocationId: <p>调用 ID，最大长度 128 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InvocationId: str
        :param _Author: <p>事件作者，最大长度 128 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Author: str
        :param _Content: <p>事件内容。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Content: :class:`tencentcloud.ags.v20250920.models.EventContentInfo`
        :param _Actions: <p>事件动作信息。StateDelta 为 JSON 对象字符串</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Actions: :class:`tencentcloud.ags.v20250920.models.EventActionsInfo`
        :param _Metadata: <p>事件元数据。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Metadata: str
        :param _Extensions: <p>事件扩展信息 JSON 对象字符串，最大长度 8192 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Extensions: str
        :param _ErrorCode: <p>错误码，最大长度 128 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorCode: str
        :param _ErrorMessage: <p>错误信息，最大长度 2048 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorMessage: str
        :param _Timestamp: <p>事件时间。</p>
        :type Timestamp: str
        """
        self._EventId = None
        self._InvocationId = None
        self._Author = None
        self._Content = None
        self._Actions = None
        self._Metadata = None
        self._Extensions = None
        self._ErrorCode = None
        self._ErrorMessage = None
        self._Timestamp = None

    @property
    def EventId(self):
        r"""<p>事件 ID。为空时由服务生成。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EventId

    @EventId.setter
    def EventId(self, EventId):
        self._EventId = EventId

    @property
    def InvocationId(self):
        r"""<p>调用 ID，最大长度 128 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InvocationId

    @InvocationId.setter
    def InvocationId(self, InvocationId):
        self._InvocationId = InvocationId

    @property
    def Author(self):
        r"""<p>事件作者，最大长度 128 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Author

    @Author.setter
    def Author(self, Author):
        self._Author = Author

    @property
    def Content(self):
        r"""<p>事件内容。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.EventContentInfo`
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content

    @property
    def Actions(self):
        r"""<p>事件动作信息。StateDelta 为 JSON 对象字符串</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.EventActionsInfo`
        """
        return self._Actions

    @Actions.setter
    def Actions(self, Actions):
        self._Actions = Actions

    @property
    def Metadata(self):
        r"""<p>事件元数据。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata

    @property
    def Extensions(self):
        r"""<p>事件扩展信息 JSON 对象字符串，最大长度 8192 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Extensions

    @Extensions.setter
    def Extensions(self, Extensions):
        self._Extensions = Extensions

    @property
    def ErrorCode(self):
        r"""<p>错误码，最大长度 128 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ErrorCode

    @ErrorCode.setter
    def ErrorCode(self, ErrorCode):
        self._ErrorCode = ErrorCode

    @property
    def ErrorMessage(self):
        r"""<p>错误信息，最大长度 2048 字符。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ErrorMessage

    @ErrorMessage.setter
    def ErrorMessage(self, ErrorMessage):
        self._ErrorMessage = ErrorMessage

    @property
    def Timestamp(self):
        r"""<p>事件时间。</p>
        :rtype: str
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp


    def _deserialize(self, params):
        self._EventId = params.get("EventId")
        self._InvocationId = params.get("InvocationId")
        self._Author = params.get("Author")
        if params.get("Content") is not None:
            self._Content = EventContentInfo()
            self._Content._deserialize(params.get("Content"))
        if params.get("Actions") is not None:
            self._Actions = EventActionsInfo()
            self._Actions._deserialize(params.get("Actions"))
        self._Metadata = params.get("Metadata")
        self._Extensions = params.get("Extensions")
        self._ErrorCode = params.get("ErrorCode")
        self._ErrorMessage = params.get("ErrorMessage")
        self._Timestamp = params.get("Timestamp")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventItem(AbstractModel):
    r"""用于描述事件中心中的一条事件记录，包含事件标识、所属资源、事件类型、级别、发生时间、原因及业务扩展信息。

    """

    def __init__(self):
        r"""
        :param _EventId: <p>事件唯一标识，用于区分事件及识别重复投递。聚合模式下为该聚合结果代表事件的标识。</p>
        :type EventId: str
        :param _Source: <p>事件来源。</p>
        :type Source: str
        :param _ObjectType: <p>事件关联的对象类型。</p>
        :type ObjectType: str
        :param _ObjectId: <p>事件关联的对象 ID。</p>
        :type ObjectId: str
        :param _EventLevel: <p>事件级别。Normal 表示正常事件，Warning 表示告警事件。</p>
        :type EventLevel: str
        :param _EventType: <p>事件类型。</p>
        :type EventType: str
        :param _Reason: <p>事件原因标识，无原因信息时不返回。例如 Manual 表示通过停止接口主动停止，包括人工、脚本或 SDK 调用，不代表一定由人工操作。</p>
        :type Reason: str
        :param _Message: <p>事件的说明文本。建议使用 EventType 和 Reason 判断事件类型及原因，不依赖说明文本进行业务判断。</p>
        :type Message: str
        :param _Extensions: <p>事件扩展信息，以 JSON 字符串返回。当前 Sandbox 事件包含 ToolId、ToolType，以及可选的 ToolName。调用方需解析 JSON 字符串后读取扩展字段。</p>
        :type Extensions: str
        :param _OccurredAt: <p>事件发生时间，RFC3339 格式。仅 Raw 模式返回。</p>
        :type OccurredAt: str
        :param _Count: <p>当前查询范围内，该聚合结果包含的去重事件数。仅 Aggregate 模式返回。当前生命周期事件逐条展示，该值为 1。</p>
        :type Count: int
        :param _FirstOccurredAt: <p>当前查询范围内，该聚合结果中最早的事件发生时间，RFC3339 格式。仅 Aggregate 模式返回，不代表该对象历史上的首次事件时间。</p>
        :type FirstOccurredAt: str
        :param _LastOccurredAt: <p>当前查询范围内，该聚合结果中最近的事件发生时间，RFC3339 格式。仅 Aggregate 模式返回，不代表该对象此后不会再发生事件。</p>
        :type LastOccurredAt: str
        """
        self._EventId = None
        self._Source = None
        self._ObjectType = None
        self._ObjectId = None
        self._EventLevel = None
        self._EventType = None
        self._Reason = None
        self._Message = None
        self._Extensions = None
        self._OccurredAt = None
        self._Count = None
        self._FirstOccurredAt = None
        self._LastOccurredAt = None

    @property
    def EventId(self):
        r"""<p>事件唯一标识，用于区分事件及识别重复投递。聚合模式下为该聚合结果代表事件的标识。</p>
        :rtype: str
        """
        return self._EventId

    @EventId.setter
    def EventId(self, EventId):
        self._EventId = EventId

    @property
    def Source(self):
        r"""<p>事件来源。</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def ObjectType(self):
        r"""<p>事件关联的对象类型。</p>
        :rtype: str
        """
        return self._ObjectType

    @ObjectType.setter
    def ObjectType(self, ObjectType):
        self._ObjectType = ObjectType

    @property
    def ObjectId(self):
        r"""<p>事件关联的对象 ID。</p>
        :rtype: str
        """
        return self._ObjectId

    @ObjectId.setter
    def ObjectId(self, ObjectId):
        self._ObjectId = ObjectId

    @property
    def EventLevel(self):
        r"""<p>事件级别。Normal 表示正常事件，Warning 表示告警事件。</p>
        :rtype: str
        """
        return self._EventLevel

    @EventLevel.setter
    def EventLevel(self, EventLevel):
        self._EventLevel = EventLevel

    @property
    def EventType(self):
        r"""<p>事件类型。</p>
        :rtype: str
        """
        return self._EventType

    @EventType.setter
    def EventType(self, EventType):
        self._EventType = EventType

    @property
    def Reason(self):
        r"""<p>事件原因标识，无原因信息时不返回。例如 Manual 表示通过停止接口主动停止，包括人工、脚本或 SDK 调用，不代表一定由人工操作。</p>
        :rtype: str
        """
        return self._Reason

    @Reason.setter
    def Reason(self, Reason):
        self._Reason = Reason

    @property
    def Message(self):
        r"""<p>事件的说明文本。建议使用 EventType 和 Reason 判断事件类型及原因，不依赖说明文本进行业务判断。</p>
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def Extensions(self):
        r"""<p>事件扩展信息，以 JSON 字符串返回。当前 Sandbox 事件包含 ToolId、ToolType，以及可选的 ToolName。调用方需解析 JSON 字符串后读取扩展字段。</p>
        :rtype: str
        """
        return self._Extensions

    @Extensions.setter
    def Extensions(self, Extensions):
        self._Extensions = Extensions

    @property
    def OccurredAt(self):
        r"""<p>事件发生时间，RFC3339 格式。仅 Raw 模式返回。</p>
        :rtype: str
        """
        return self._OccurredAt

    @OccurredAt.setter
    def OccurredAt(self, OccurredAt):
        self._OccurredAt = OccurredAt

    @property
    def Count(self):
        r"""<p>当前查询范围内，该聚合结果包含的去重事件数。仅 Aggregate 模式返回。当前生命周期事件逐条展示，该值为 1。</p>
        :rtype: int
        """
        return self._Count

    @Count.setter
    def Count(self, Count):
        self._Count = Count

    @property
    def FirstOccurredAt(self):
        r"""<p>当前查询范围内，该聚合结果中最早的事件发生时间，RFC3339 格式。仅 Aggregate 模式返回，不代表该对象历史上的首次事件时间。</p>
        :rtype: str
        """
        return self._FirstOccurredAt

    @FirstOccurredAt.setter
    def FirstOccurredAt(self, FirstOccurredAt):
        self._FirstOccurredAt = FirstOccurredAt

    @property
    def LastOccurredAt(self):
        r"""<p>当前查询范围内，该聚合结果中最近的事件发生时间，RFC3339 格式。仅 Aggregate 模式返回，不代表该对象此后不会再发生事件。</p>
        :rtype: str
        """
        return self._LastOccurredAt

    @LastOccurredAt.setter
    def LastOccurredAt(self, LastOccurredAt):
        self._LastOccurredAt = LastOccurredAt


    def _deserialize(self, params):
        self._EventId = params.get("EventId")
        self._Source = params.get("Source")
        self._ObjectType = params.get("ObjectType")
        self._ObjectId = params.get("ObjectId")
        self._EventLevel = params.get("EventLevel")
        self._EventType = params.get("EventType")
        self._Reason = params.get("Reason")
        self._Message = params.get("Message")
        self._Extensions = params.get("Extensions")
        self._OccurredAt = params.get("OccurredAt")
        self._Count = params.get("Count")
        self._FirstOccurredAt = params.get("FirstOccurredAt")
        self._LastOccurredAt = params.get("LastOccurredAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventPartInfo(AbstractModel):
    r"""多模态内容片段信息

    """

    def __init__(self):
        r"""
        :param _Text: 文本内容，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :type Text: str
        :param _Thought: 是否为思考内容。
注意：此字段可能返回 null，表示取不到有效值。
        :type Thought: bool
        :param _FunctionCall: 工具调用信息，JSON 字符串，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :type FunctionCall: str
        :param _FunctionResponse: 工具返回信息，JSON 字符串，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :type FunctionResponse: str
        :param _InlineData: 内联数据。
注意：此字段可能返回 null，表示取不到有效值。
        :type InlineData: :class:`tencentcloud.ags.v20250920.models.InlineDataInfo`
        """
        self._Text = None
        self._Thought = None
        self._FunctionCall = None
        self._FunctionResponse = None
        self._InlineData = None

    @property
    def Text(self):
        r"""文本内容，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Text

    @Text.setter
    def Text(self, Text):
        self._Text = Text

    @property
    def Thought(self):
        r"""是否为思考内容。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._Thought

    @Thought.setter
    def Thought(self, Thought):
        self._Thought = Thought

    @property
    def FunctionCall(self):
        r"""工具调用信息，JSON 字符串，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FunctionCall

    @FunctionCall.setter
    def FunctionCall(self, FunctionCall):
        self._FunctionCall = FunctionCall

    @property
    def FunctionResponse(self):
        r"""工具返回信息，JSON 字符串，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FunctionResponse

    @FunctionResponse.setter
    def FunctionResponse(self, FunctionResponse):
        self._FunctionResponse = FunctionResponse

    @property
    def InlineData(self):
        r"""内联数据。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.InlineDataInfo`
        """
        return self._InlineData

    @InlineData.setter
    def InlineData(self, InlineData):
        self._InlineData = InlineData


    def _deserialize(self, params):
        self._Text = params.get("Text")
        self._Thought = params.get("Thought")
        self._FunctionCall = params.get("FunctionCall")
        self._FunctionResponse = params.get("FunctionResponse")
        if params.get("InlineData") is not None:
            self._InlineData = InlineDataInfo()
            self._InlineData._deserialize(params.get("InlineData"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Filter(AbstractModel):
    r"""过滤列表规则

    """

    def __init__(self):
        r"""
        :param _Name: 属性名称, 若存在多个Filter时，Filter间的关系为逻辑与（AND）关系。
        :type Name: str
        :param _Values: 属性值, 若同一个Filter存在多个Values，同一Filter下Values间的关系为逻辑或（OR）关系。
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""属性名称, 若存在多个Filter时，Filter间的关系为逻辑与（AND）关系。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""属性值, 若同一个Filter存在多个Values，同一Filter下Values间的关系为逻辑或（OR）关系。
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Values = params.get("Values")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GPUResource(AbstractModel):
    r"""已购买GPU资源详细信息

    """

    def __init__(self):
        r"""
        :param _ResourceId: <p>GPU 资源 ID，与沙箱 InstanceId、底层 VM ID 不同。</p>
        :type ResourceId: str
        :param _ResourceGroupId: <p>所属 GPU 资源组 ID。</p>
        :type ResourceGroupId: str
        :param _State: <p>GPU资源状态，大小写敏感：Delivering（准备中）、Active（已生效）、Isolated（已隔离）、Destroying（释放中）。不返回 Destroyed 和补偿完成的 Failed。</p>
        :type State: str
        :param _AllocationState: <p>占用状态，大小写敏感：Idle（可领取）、Allocating（领取中）、InUse（使用中）、Returning（归还中）、Unavailable（暂不可用）。不能根据 InstanceId 是否存在判断是否空闲。</p>
        :type AllocationState: str
        :param _InstanceId: <p>已绑定的最终 AGS 沙箱实例 ID；尚未绑定或未占用时可能不返回。</p>
        :type InstanceId: str
        :param _ActiveAt: <p>生效时间，未生效时可能不返回。</p>
        :type ActiveAt: str
        :param _ExpireAt: <p>到期时间，未生效时可能不返回。</p>
        :type ExpireAt: str
        :param _RenewFlag: <p>续费标记：0 不自动续费，1 自动续费，2 不再续费。</p>
        :type RenewFlag: int
        :param _StatusReason: <p>安全的状态原因标识；空串表示无额外原因，PhysicalUnavailable 表示物理状态不可用，BindingPending 表示绑定身份尚待确认。未知值应作状态确认中处理。</p>
        :type StatusReason: str
        """
        self._ResourceId = None
        self._ResourceGroupId = None
        self._State = None
        self._AllocationState = None
        self._InstanceId = None
        self._ActiveAt = None
        self._ExpireAt = None
        self._RenewFlag = None
        self._StatusReason = None

    @property
    def ResourceId(self):
        r"""<p>GPU 资源 ID，与沙箱 InstanceId、底层 VM ID 不同。</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def ResourceGroupId(self):
        r"""<p>所属 GPU 资源组 ID。</p>
        :rtype: str
        """
        return self._ResourceGroupId

    @ResourceGroupId.setter
    def ResourceGroupId(self, ResourceGroupId):
        self._ResourceGroupId = ResourceGroupId

    @property
    def State(self):
        r"""<p>GPU资源状态，大小写敏感：Delivering（准备中）、Active（已生效）、Isolated（已隔离）、Destroying（释放中）。不返回 Destroyed 和补偿完成的 Failed。</p>
        :rtype: str
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def AllocationState(self):
        r"""<p>占用状态，大小写敏感：Idle（可领取）、Allocating（领取中）、InUse（使用中）、Returning（归还中）、Unavailable（暂不可用）。不能根据 InstanceId 是否存在判断是否空闲。</p>
        :rtype: str
        """
        return self._AllocationState

    @AllocationState.setter
    def AllocationState(self, AllocationState):
        self._AllocationState = AllocationState

    @property
    def InstanceId(self):
        r"""<p>已绑定的最终 AGS 沙箱实例 ID；尚未绑定或未占用时可能不返回。</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def ActiveAt(self):
        r"""<p>生效时间，未生效时可能不返回。</p>
        :rtype: str
        """
        return self._ActiveAt

    @ActiveAt.setter
    def ActiveAt(self, ActiveAt):
        self._ActiveAt = ActiveAt

    @property
    def ExpireAt(self):
        r"""<p>到期时间，未生效时可能不返回。</p>
        :rtype: str
        """
        return self._ExpireAt

    @ExpireAt.setter
    def ExpireAt(self, ExpireAt):
        self._ExpireAt = ExpireAt

    @property
    def RenewFlag(self):
        r"""<p>续费标记：0 不自动续费，1 自动续费，2 不再续费。</p>
        :rtype: int
        """
        return self._RenewFlag

    @RenewFlag.setter
    def RenewFlag(self, RenewFlag):
        self._RenewFlag = RenewFlag

    @property
    def StatusReason(self):
        r"""<p>安全的状态原因标识；空串表示无额外原因，PhysicalUnavailable 表示物理状态不可用，BindingPending 表示绑定身份尚待确认。未知值应作状态确认中处理。</p>
        :rtype: str
        """
        return self._StatusReason

    @StatusReason.setter
    def StatusReason(self, StatusReason):
        self._StatusReason = StatusReason


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._ResourceGroupId = params.get("ResourceGroupId")
        self._State = params.get("State")
        self._AllocationState = params.get("AllocationState")
        self._InstanceId = params.get("InstanceId")
        self._ActiveAt = params.get("ActiveAt")
        self._ExpireAt = params.get("ExpireAt")
        self._RenewFlag = params.get("RenewFlag")
        self._StatusReason = params.get("StatusReason")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GPUResourceGroup(AbstractModel):
    r"""GPU 资源组元数据及统计；资源组是管理集合，期限和续费标记逐台保存。

    """

    def __init__(self):
        r"""
        :param _ResourceGroupId: GPU 资源组 ID。
        :type ResourceGroupId: str
        :param _Name: 资源组名称。
        :type Name: str
        :param _Spec: 资源组固定规格；已下架规格的已购组仍可查询。
        :type Spec: :class:`tencentcloud.ags.v20250920.models.GPUResourceGroupSpec`
        :param _Statistics: 当前资源统计。
        :type Statistics: :class:`tencentcloud.ags.v20250920.models.GPUResourceGroupStatistics`
        """
        self._ResourceGroupId = None
        self._Name = None
        self._Spec = None
        self._Statistics = None

    @property
    def ResourceGroupId(self):
        r"""GPU 资源组 ID。
        :rtype: str
        """
        return self._ResourceGroupId

    @ResourceGroupId.setter
    def ResourceGroupId(self, ResourceGroupId):
        self._ResourceGroupId = ResourceGroupId

    @property
    def Name(self):
        r"""资源组名称。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Spec(self):
        r"""资源组固定规格；已下架规格的已购组仍可查询。
        :rtype: :class:`tencentcloud.ags.v20250920.models.GPUResourceGroupSpec`
        """
        return self._Spec

    @Spec.setter
    def Spec(self, Spec):
        self._Spec = Spec

    @property
    def Statistics(self):
        r"""当前资源统计。
        :rtype: :class:`tencentcloud.ags.v20250920.models.GPUResourceGroupStatistics`
        """
        return self._Statistics

    @Statistics.setter
    def Statistics(self, Statistics):
        self._Statistics = Statistics


    def _deserialize(self, params):
        self._ResourceGroupId = params.get("ResourceGroupId")
        self._Name = params.get("Name")
        if params.get("Spec") is not None:
            self._Spec = GPUResourceGroupSpec()
            self._Spec._deserialize(params.get("Spec"))
        if params.get("Statistics") is not None:
            self._Statistics = GPUResourceGroupStatistics()
            self._Statistics._deserialize(params.get("Statistics"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GPUResourceGroupSpec(AbstractModel):
    r"""已购买 GPU 资源组的固定规格及展示元数据。

    """

    def __init__(self):
        r"""
        :param _GPUType: <p>GPU 类型标识，例如 5090d。</p>
        :type GPUType: str
        :param _GPUTypeAlias: <p>GPU 类型展示名称；为空时使用 GPUType 展示。</p>
        :type GPUTypeAlias: str
        :param _GPUMemoryGiB: <p>单台实例全部 GPU 的总显存，单位 GiB；不需要再乘 GPUNum。0 表示展示元数据未维护。</p>
        :type GPUMemoryGiB: int
        :param _CPU: <p>单台实例 CPU 核数。</p>
        :type CPU: int
        :param _Memory: <p>单台实例主机内存，单位 GiB；不是 GPU 显存。</p>
        :type Memory: int
        :param _GPUNum: <p>单台实例的 GPU 卡数。</p>
        :type GPUNum: int
        """
        self._GPUType = None
        self._GPUTypeAlias = None
        self._GPUMemoryGiB = None
        self._CPU = None
        self._Memory = None
        self._GPUNum = None

    @property
    def GPUType(self):
        r"""<p>GPU 类型标识，例如 5090d。</p>
        :rtype: str
        """
        return self._GPUType

    @GPUType.setter
    def GPUType(self, GPUType):
        self._GPUType = GPUType

    @property
    def GPUTypeAlias(self):
        r"""<p>GPU 类型展示名称；为空时使用 GPUType 展示。</p>
        :rtype: str
        """
        return self._GPUTypeAlias

    @GPUTypeAlias.setter
    def GPUTypeAlias(self, GPUTypeAlias):
        self._GPUTypeAlias = GPUTypeAlias

    @property
    def GPUMemoryGiB(self):
        r"""<p>单台实例全部 GPU 的总显存，单位 GiB；不需要再乘 GPUNum。0 表示展示元数据未维护。</p>
        :rtype: int
        """
        return self._GPUMemoryGiB

    @GPUMemoryGiB.setter
    def GPUMemoryGiB(self, GPUMemoryGiB):
        self._GPUMemoryGiB = GPUMemoryGiB

    @property
    def CPU(self):
        r"""<p>单台实例 CPU 核数。</p>
        :rtype: int
        """
        return self._CPU

    @CPU.setter
    def CPU(self, CPU):
        self._CPU = CPU

    @property
    def Memory(self):
        r"""<p>单台实例主机内存，单位 GiB；不是 GPU 显存。</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def GPUNum(self):
        r"""<p>单台实例的 GPU 卡数。</p>
        :rtype: int
        """
        return self._GPUNum

    @GPUNum.setter
    def GPUNum(self, GPUNum):
        self._GPUNum = GPUNum


    def _deserialize(self, params):
        self._GPUType = params.get("GPUType")
        self._GPUTypeAlias = params.get("GPUTypeAlias")
        self._GPUMemoryGiB = params.get("GPUMemoryGiB")
        self._CPU = params.get("CPU")
        self._Memory = params.get("Memory")
        self._GPUNum = params.get("GPUNum")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GPUResourceGroupStatistics(AbstractModel):
    r"""组内当前资源统计。可用/占用是额外维度，不能与 StateCounts 相加。

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>组内当前资源总数，单位台；不含已销毁和补偿完成的失败资源。</p>
        :type TotalCount: int
        :param _AvailableCount: <p>Active、无占用且物理状态当前可领取的资源数量，单位台。</p>
        :type AvailableCount: int
        :param _AllocatedCount: <p>仍被占用或绑定的资源数量，含领取中、使用中及归还未完成，单位台。</p>
        :type AllocatedCount: int
        :param _StateCounts: <p>资源状态计数，四项之和等于本组 TotalCount。</p>
        :type StateCounts: :class:`tencentcloud.ags.v20250920.models.GPUResourceStateCount`
        """
        self._TotalCount = None
        self._AvailableCount = None
        self._AllocatedCount = None
        self._StateCounts = None

    @property
    def TotalCount(self):
        r"""<p>组内当前资源总数，单位台；不含已销毁和补偿完成的失败资源。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def AvailableCount(self):
        r"""<p>Active、无占用且物理状态当前可领取的资源数量，单位台。</p>
        :rtype: int
        """
        return self._AvailableCount

    @AvailableCount.setter
    def AvailableCount(self, AvailableCount):
        self._AvailableCount = AvailableCount

    @property
    def AllocatedCount(self):
        r"""<p>仍被占用或绑定的资源数量，含领取中、使用中及归还未完成，单位台。</p>
        :rtype: int
        """
        return self._AllocatedCount

    @AllocatedCount.setter
    def AllocatedCount(self, AllocatedCount):
        self._AllocatedCount = AllocatedCount

    @property
    def StateCounts(self):
        r"""<p>资源状态计数，四项之和等于本组 TotalCount。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.GPUResourceStateCount`
        """
        return self._StateCounts

    @StateCounts.setter
    def StateCounts(self, StateCounts):
        self._StateCounts = StateCounts


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        self._AvailableCount = params.get("AvailableCount")
        self._AllocatedCount = params.get("AllocatedCount")
        if params.get("StateCounts") is not None:
            self._StateCounts = GPUResourceStateCount()
            self._StateCounts._deserialize(params.get("StateCounts"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GPUResourceSpec(AbstractModel):
    r"""当前地域可售 GPU 规格与当前租户可购买额度。

    """

    def __init__(self):
        r"""
        :param _GPUType: <p>GPU 类型标识，例如 5090d。</p>
        :type GPUType: str
        :param _GPUTypeAlias: <p>GPU 类型展示名称；为空时使用 GPUType 展示。</p>
        :type GPUTypeAlias: str
        :param _GPUMemoryGiB: <p>单台实例全部 GPU 的总显存，单位 GiB；不需要再乘 GPUNum。0 表示展示元数据未维护。</p>
        :type GPUMemoryGiB: int
        :param _CPU: <p>单台实例 CPU 核数。</p>
        :type CPU: int
        :param _Memory: <p>单台实例主机内存，单位 GiB；不是 GPU 显存。</p>
        :type Memory: int
        :param _GPUNum: <p>单台实例的 GPU 卡数。</p>
        :type GPUNum: int
        :param _AvailableCount: <p>当前可购买数量，单位台，不是卡数；0 表示确认无额度，null 表示额度未知。实际购买时仍会重新校验。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AvailableCount: int
        """
        self._GPUType = None
        self._GPUTypeAlias = None
        self._GPUMemoryGiB = None
        self._CPU = None
        self._Memory = None
        self._GPUNum = None
        self._AvailableCount = None

    @property
    def GPUType(self):
        r"""<p>GPU 类型标识，例如 5090d。</p>
        :rtype: str
        """
        return self._GPUType

    @GPUType.setter
    def GPUType(self, GPUType):
        self._GPUType = GPUType

    @property
    def GPUTypeAlias(self):
        r"""<p>GPU 类型展示名称；为空时使用 GPUType 展示。</p>
        :rtype: str
        """
        return self._GPUTypeAlias

    @GPUTypeAlias.setter
    def GPUTypeAlias(self, GPUTypeAlias):
        self._GPUTypeAlias = GPUTypeAlias

    @property
    def GPUMemoryGiB(self):
        r"""<p>单台实例全部 GPU 的总显存，单位 GiB；不需要再乘 GPUNum。0 表示展示元数据未维护。</p>
        :rtype: int
        """
        return self._GPUMemoryGiB

    @GPUMemoryGiB.setter
    def GPUMemoryGiB(self, GPUMemoryGiB):
        self._GPUMemoryGiB = GPUMemoryGiB

    @property
    def CPU(self):
        r"""<p>单台实例 CPU 核数。</p>
        :rtype: int
        """
        return self._CPU

    @CPU.setter
    def CPU(self, CPU):
        self._CPU = CPU

    @property
    def Memory(self):
        r"""<p>单台实例主机内存，单位 GiB；不是 GPU 显存。</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def GPUNum(self):
        r"""<p>单台实例的 GPU 卡数。</p>
        :rtype: int
        """
        return self._GPUNum

    @GPUNum.setter
    def GPUNum(self, GPUNum):
        self._GPUNum = GPUNum

    @property
    def AvailableCount(self):
        r"""<p>当前可购买数量，单位台，不是卡数；0 表示确认无额度，null 表示额度未知。实际购买时仍会重新校验。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AvailableCount

    @AvailableCount.setter
    def AvailableCount(self, AvailableCount):
        self._AvailableCount = AvailableCount


    def _deserialize(self, params):
        self._GPUType = params.get("GPUType")
        self._GPUTypeAlias = params.get("GPUTypeAlias")
        self._GPUMemoryGiB = params.get("GPUMemoryGiB")
        self._CPU = params.get("CPU")
        self._Memory = params.get("Memory")
        self._GPUNum = params.get("GPUNum")
        self._AvailableCount = params.get("AvailableCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GPUResourceStateCount(AbstractModel):
    r"""资源状态计数；四项之和为组内 TotalCount，不含已销毁和补偿完成的失败资源。

    """

    def __init__(self):
        r"""
        :param _Delivering: <p>准备中的资源数量，单位台。</p>
        :type Delivering: int
        :param _Active: <p>已生效的资源数量，单位台；不等于当前可领取数量。</p>
        :type Active: int
        :param _Isolated: <p>已隔离的资源数量，单位台。</p>
        :type Isolated: int
        :param _Destroying: <p>正在释放的资源数量，单位台。</p>
        :type Destroying: int
        """
        self._Delivering = None
        self._Active = None
        self._Isolated = None
        self._Destroying = None

    @property
    def Delivering(self):
        r"""<p>准备中的资源数量，单位台。</p>
        :rtype: int
        """
        return self._Delivering

    @Delivering.setter
    def Delivering(self, Delivering):
        self._Delivering = Delivering

    @property
    def Active(self):
        r"""<p>已生效的资源数量，单位台；不等于当前可领取数量。</p>
        :rtype: int
        """
        return self._Active

    @Active.setter
    def Active(self, Active):
        self._Active = Active

    @property
    def Isolated(self):
        r"""<p>已隔离的资源数量，单位台。</p>
        :rtype: int
        """
        return self._Isolated

    @Isolated.setter
    def Isolated(self, Isolated):
        self._Isolated = Isolated

    @property
    def Destroying(self):
        r"""<p>正在释放的资源数量，单位台。</p>
        :rtype: int
        """
        return self._Destroying

    @Destroying.setter
    def Destroying(self, Destroying):
        self._Destroying = Destroying


    def _deserialize(self, params):
        self._Delivering = params.get("Delivering")
        self._Active = params.get("Active")
        self._Isolated = params.get("Isolated")
        self._Destroying = params.get("Destroying")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetSkillPackageDownloadURLRequest(AbstractModel):
    r"""GetSkillPackageDownloadURL请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID；必须 AGENT_SKILLS 且 ContentStatus=READY。</p>
        :type RecordId: str
        :param _VersionId: <p>可选。指定要下载的 Version；与 Label 互斥；均省略时使用 Stable。</p>
        :type VersionId: str
        :param _Label: <p>可选。指定要下载的 Label 目标；与 VersionId 互斥；均省略时使用 Stable。</p>
        :type Label: str
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None
        self._Label = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID；必须 AGENT_SKILLS 且 ContentStatus=READY。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>可选。指定要下载的 Version；与 Label 互斥；均省略时使用 Stable。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Label(self):
        r"""<p>可选。指定要下载的 Label 目标；与 VersionId 互斥；均省略时使用 Stable。</p>
        :rtype: str
        """
        return self._Label

    @Label.setter
    def Label(self, Label):
        self._Label = Label


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        self._Label = params.get("Label")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetSkillPackageDownloadURLResponse(AbstractModel):
    r"""GetSkillPackageDownloadURL返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DownloadURL: <p>COS GET 预签名 URL；带 response-content-disposition；默认 TTL 5 分钟；bearer 凭证禁止持久化。</p>
        :type DownloadURL: str
        :param _ExpireTime: <p>URL 过期时间。</p>
        :type ExpireTime: str
        :param _SHA256: <p>服务端记录的 SHA-256；下载后应本地自检。</p>
        :type SHA256: str
        :param _ResolvedVersionId: <p>解析出的 Version ID（Stable Version）。</p>
        :type ResolvedVersionId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DownloadURL = None
        self._ExpireTime = None
        self._SHA256 = None
        self._ResolvedVersionId = None
        self._RequestId = None

    @property
    def DownloadURL(self):
        r"""<p>COS GET 预签名 URL；带 response-content-disposition；默认 TTL 5 分钟；bearer 凭证禁止持久化。</p>
        :rtype: str
        """
        return self._DownloadURL

    @DownloadURL.setter
    def DownloadURL(self, DownloadURL):
        self._DownloadURL = DownloadURL

    @property
    def ExpireTime(self):
        r"""<p>URL 过期时间。</p>
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def SHA256(self):
        r"""<p>服务端记录的 SHA-256；下载后应本地自检。</p>
        :rtype: str
        """
        return self._SHA256

    @SHA256.setter
    def SHA256(self, SHA256):
        self._SHA256 = SHA256

    @property
    def ResolvedVersionId(self):
        r"""<p>解析出的 Version ID（Stable Version）。</p>
        :rtype: str
        """
        return self._ResolvedVersionId

    @ResolvedVersionId.setter
    def ResolvedVersionId(self, ResolvedVersionId):
        self._ResolvedVersionId = ResolvedVersionId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DownloadURL = params.get("DownloadURL")
        self._ExpireTime = params.get("ExpireTime")
        self._SHA256 = params.get("SHA256")
        self._ResolvedVersionId = params.get("ResolvedVersionId")
        self._RequestId = params.get("RequestId")


class GetSkillPackageUploadURLRequest(AbstractModel):
    r"""GetSkillPackageUploadURL请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _VersionId: <p>Version ID；格式 <code>rv-</code> + 8 位小写字母/数字。</p>
        :type VersionId: str
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>Version ID；格式 <code>rv-</code> + 8 位小写字母/数字。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetSkillPackageUploadURLResponse(AbstractModel):
    r"""GetSkillPackageUploadURL返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Version: <p>Version 详情（Revision 不变）。</p>
        :type Version: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        :param _UploadURL: <p>新的 COS PUT 预签名 URL。</p>
        :type UploadURL: str
        :param _ContentStatus: <p>重试后的内容状态。</p>
        :type ContentStatus: str
        :param _ExpireTime: <p>UploadURL 过期时间。</p>
        :type ExpireTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Version = None
        self._UploadURL = None
        self._ContentStatus = None
        self._ExpireTime = None
        self._RequestId = None

    @property
    def Version(self):
        r"""<p>Version 详情（Revision 不变）。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def UploadURL(self):
        r"""<p>新的 COS PUT 预签名 URL。</p>
        :rtype: str
        """
        return self._UploadURL

    @UploadURL.setter
    def UploadURL(self, UploadURL):
        self._UploadURL = UploadURL

    @property
    def ContentStatus(self):
        r"""<p>重试后的内容状态。</p>
        :rtype: str
        """
        return self._ContentStatus

    @ContentStatus.setter
    def ContentStatus(self, ContentStatus):
        self._ContentStatus = ContentStatus

    @property
    def ExpireTime(self):
        r"""<p>UploadURL 过期时间。</p>
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Version") is not None:
            self._Version = CloudRecordVersion()
            self._Version._deserialize(params.get("Version"))
        self._UploadURL = params.get("UploadURL")
        self._ContentStatus = params.get("ContentStatus")
        self._ExpireTime = params.get("ExpireTime")
        self._RequestId = params.get("RequestId")


class HarnessVersionReference(AbstractModel):
    r"""资产版本支持的 Harness 引擎与具体版本。HarnessEngine 和 HarnessEngineVersion 原样使用 DescribeHarnessEngineList 返回的选项，两个字段共同确定兼容性。

    """

    def __init__(self):
        r"""
        :param _HarnessEngine: <p>Harness 引擎标识，原样使用 DescribeHarnessEngineList 返回的 HarnessEngine，例如 pi。</p><p>参数格式：必填，1 至 128 字符，区分大小写，不含空白、通配符或范围表达式。与同一对象的 HarnessEngineVersion 共同标识支持的版本。</p>
        :type HarnessEngine: str
        :param _HarnessEngineVersion: <p>Harness 引擎的具体版本，原样使用 DescribeHarnessEngineList 返回的 HarnessEngineVersion，例如 1.3.0。</p><p>参数格式：必填，1 至 128 字符，区分大小写，不含空白、通配符或版本范围。必须与同一个对象的 HarnessEngine 精确匹配；不能只比较版本号，也不自行拼接标识。</p>
        :type HarnessEngineVersion: str
        """
        self._HarnessEngine = None
        self._HarnessEngineVersion = None

    @property
    def HarnessEngine(self):
        r"""<p>Harness 引擎标识，原样使用 DescribeHarnessEngineList 返回的 HarnessEngine，例如 pi。</p><p>参数格式：必填，1 至 128 字符，区分大小写，不含空白、通配符或范围表达式。与同一对象的 HarnessEngineVersion 共同标识支持的版本。</p>
        :rtype: str
        """
        return self._HarnessEngine

    @HarnessEngine.setter
    def HarnessEngine(self, HarnessEngine):
        self._HarnessEngine = HarnessEngine

    @property
    def HarnessEngineVersion(self):
        r"""<p>Harness 引擎的具体版本，原样使用 DescribeHarnessEngineList 返回的 HarnessEngineVersion，例如 1.3.0。</p><p>参数格式：必填，1 至 128 字符，区分大小写，不含空白、通配符或版本范围。必须与同一个对象的 HarnessEngine 精确匹配；不能只比较版本号，也不自行拼接标识。</p>
        :rtype: str
        """
        return self._HarnessEngineVersion

    @HarnessEngineVersion.setter
    def HarnessEngineVersion(self, HarnessEngineVersion):
        self._HarnessEngineVersion = HarnessEngineVersion


    def _deserialize(self, params):
        self._HarnessEngine = params.get("HarnessEngine")
        self._HarnessEngineVersion = params.get("HarnessEngineVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class HttpGetAction(AbstractModel):
    r"""HTTP GET 探测动作配置

    """

    def __init__(self):
        r"""
        :param _Path: 路径
        :type Path: str
        :param _Port: 端口
        :type Port: int
        :param _Scheme: 协议
        :type Scheme: str
        """
        self._Path = None
        self._Port = None
        self._Scheme = None

    @property
    def Path(self):
        r"""路径
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path

    @property
    def Port(self):
        r"""端口
        :rtype: int
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def Scheme(self):
        r"""协议
        :rtype: str
        """
        return self._Scheme

    @Scheme.setter
    def Scheme(self, Scheme):
        self._Scheme = Scheme


    def _deserialize(self, params):
        self._Path = params.get("Path")
        self._Port = params.get("Port")
        self._Scheme = params.get("Scheme")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ImageRegistryConfig(AbstractModel):
    r"""镜像仓库配置

    """

    def __init__(self):
        r"""
        :param _CredentialId: <p>registry 凭证资源 ID，作为唯一 credential 字段</p>
        :type CredentialId: str
        :param _NetworkConfig: <p>registry 只能通过用户 VPC 访问时传入</p>
        :type NetworkConfig: :class:`tencentcloud.ags.v20250920.models.ImageRegistryNetworkConfig`
        """
        self._CredentialId = None
        self._NetworkConfig = None

    @property
    def CredentialId(self):
        r"""<p>registry 凭证资源 ID，作为唯一 credential 字段</p>
        :rtype: str
        """
        return self._CredentialId

    @CredentialId.setter
    def CredentialId(self, CredentialId):
        self._CredentialId = CredentialId

    @property
    def NetworkConfig(self):
        r"""<p>registry 只能通过用户 VPC 访问时传入</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ImageRegistryNetworkConfig`
        """
        return self._NetworkConfig

    @NetworkConfig.setter
    def NetworkConfig(self, NetworkConfig):
        self._NetworkConfig = NetworkConfig


    def _deserialize(self, params):
        self._CredentialId = params.get("CredentialId")
        if params.get("NetworkConfig") is not None:
            self._NetworkConfig = ImageRegistryNetworkConfig()
            self._NetworkConfig._deserialize(params.get("NetworkConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ImageRegistryNetworkConfig(AbstractModel):
    r"""镜像仓库网络配置

    """

    def __init__(self):
        r"""
        :param _VpcId: <p>镜像仓库所在vpc，ImageRegistryNetworkConfig 非空时必填</p>
        :type VpcId: str
        :param _SubnetId: <p>镜像仓库所在subnet，ImageRegistryNetworkConfig 非空时必填</p>
        :type SubnetId: str
        :param _SecurityGroupId: <p>可以访问镜像仓库的安全组，ImageRegistryNetworkConfig 非空时必填</p>
        :type SecurityGroupId: str
        """
        self._VpcId = None
        self._SubnetId = None
        self._SecurityGroupId = None

    @property
    def VpcId(self):
        r"""<p>镜像仓库所在vpc，ImageRegistryNetworkConfig 非空时必填</p>
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""<p>镜像仓库所在subnet，ImageRegistryNetworkConfig 非空时必填</p>
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def SecurityGroupId(self):
        r"""<p>可以访问镜像仓库的安全组，ImageRegistryNetworkConfig 非空时必填</p>
        :rtype: str
        """
        return self._SecurityGroupId

    @SecurityGroupId.setter
    def SecurityGroupId(self, SecurityGroupId):
        self._SecurityGroupId = SecurityGroupId


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._SecurityGroupId = params.get("SecurityGroupId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ImageStorageSource(AbstractModel):
    r"""镜像卷挂载源配置

    """

    def __init__(self):
        r"""
        :param _Reference: <p>镜像地址</p>
        :type Reference: str
        :param _ImageRegistryType: <p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>。</p>
        :type ImageRegistryType: str
        :param _SubPath: <p>镜像内部的路径</p>
        :type SubPath: str
        :param _Digest: <p>镜像 Digest，请求时无需传入</p>
        :type Digest: str
        """
        self._Reference = None
        self._ImageRegistryType = None
        self._SubPath = None
        self._Digest = None

    @property
    def Reference(self):
        r"""<p>镜像地址</p>
        :rtype: str
        """
        return self._Reference

    @Reference.setter
    def Reference(self, Reference):
        self._Reference = Reference

    @property
    def ImageRegistryType(self):
        r"""<p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>。</p>
        :rtype: str
        """
        return self._ImageRegistryType

    @ImageRegistryType.setter
    def ImageRegistryType(self, ImageRegistryType):
        self._ImageRegistryType = ImageRegistryType

    @property
    def SubPath(self):
        r"""<p>镜像内部的路径</p>
        :rtype: str
        """
        return self._SubPath

    @SubPath.setter
    def SubPath(self, SubPath):
        self._SubPath = SubPath

    @property
    def Digest(self):
        r"""<p>镜像 Digest，请求时无需传入</p>
        :rtype: str
        """
        return self._Digest

    @Digest.setter
    def Digest(self, Digest):
        self._Digest = Digest


    def _deserialize(self, params):
        self._Reference = params.get("Reference")
        self._ImageRegistryType = params.get("ImageRegistryType")
        self._SubPath = params.get("SubPath")
        self._Digest = params.get("Digest")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class InitScript(AbstractModel):
    r"""WAA初始化脚本配置

    """

    def __init__(self):
        r"""
        :param _Type: <p>脚本内容类型。可选值为 powershell、python。未配置时默认为 powershell。使用 python 时，镜像需预装 Python 3。</p><p>枚举值：</p><ul><li>powershell： 脚本内容为powershell，不填写即为默认powershell</li><li>python： 脚本内容为python</li></ul>
        :type Type: str
        :param _Content: <p>UTF-8 编码的脚本正文，最大 32 KiB（32,768 字节），不能包含空字符（NUL）。启动实例时显式传入空字符串 &quot;&quot; 可禁用本次脚本。</p>
        :type Content: str
        :param _TimeoutSeconds: <p>脚本执行的超时时间，单位为秒。取值为 1 至 300 的整数，未配置时默认为 300 秒。</p><p>取值范围：[1, 300]</p><p>单位：秒</p>
        :type TimeoutSeconds: int
        """
        self._Type = None
        self._Content = None
        self._TimeoutSeconds = None

    @property
    def Type(self):
        r"""<p>脚本内容类型。可选值为 powershell、python。未配置时默认为 powershell。使用 python 时，镜像需预装 Python 3。</p><p>枚举值：</p><ul><li>powershell： 脚本内容为powershell，不填写即为默认powershell</li><li>python： 脚本内容为python</li></ul>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Content(self):
        r"""<p>UTF-8 编码的脚本正文，最大 32 KiB（32,768 字节），不能包含空字符（NUL）。启动实例时显式传入空字符串 &quot;&quot; 可禁用本次脚本。</p>
        :rtype: str
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content

    @property
    def TimeoutSeconds(self):
        r"""<p>脚本执行的超时时间，单位为秒。取值为 1 至 300 的整数，未配置时默认为 300 秒。</p><p>取值范围：[1, 300]</p><p>单位：秒</p>
        :rtype: int
        """
        return self._TimeoutSeconds

    @TimeoutSeconds.setter
    def TimeoutSeconds(self, TimeoutSeconds):
        self._TimeoutSeconds = TimeoutSeconds


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Content = params.get("Content")
        self._TimeoutSeconds = params.get("TimeoutSeconds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class InlineDataInfo(AbstractModel):
    r"""文件内容数据信息

    """

    def __init__(self):
        r"""
        :param _MimeType: 媒体类型，最大长度 128 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :type MimeType: str
        :param _Data: Base64 编码数据，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: str
        """
        self._MimeType = None
        self._Data = None

    @property
    def MimeType(self):
        r"""媒体类型，最大长度 128 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._MimeType

    @MimeType.setter
    def MimeType(self, MimeType):
        self._MimeType = MimeType

    @property
    def Data(self):
        r"""Base64 编码数据，最大长度 8192 字符。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data


    def _deserialize(self, params):
        self._MimeType = params.get("MimeType")
        self._Data = params.get("Data")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LifecycleConfiguration(AbstractModel):
    r"""Deployment 管理的 Sandbox Instance 的空闲生命周期配置

    """

    def __init__(self):
        r"""
        :param _IdleTimeoutSeconds: <p>Sandbox Instance 没有活跃 Deployment 请求或连接后进入 IdleAction 的秒数，必须大于等于 30。</p>
        :type IdleTimeoutSeconds: int
        :param _IdleAction: <p>空闲处理动作。</p><p>枚举值：</p><ul><li>STOP：停止并释放 Sandbox Instance。</li><li>PAUSE：暂停并保留 Sandbox Instance 状态。</li></ul>
        :type IdleAction: str
        """
        self._IdleTimeoutSeconds = None
        self._IdleAction = None

    @property
    def IdleTimeoutSeconds(self):
        r"""<p>Sandbox Instance 没有活跃 Deployment 请求或连接后进入 IdleAction 的秒数，必须大于等于 30。</p>
        :rtype: int
        """
        return self._IdleTimeoutSeconds

    @IdleTimeoutSeconds.setter
    def IdleTimeoutSeconds(self, IdleTimeoutSeconds):
        self._IdleTimeoutSeconds = IdleTimeoutSeconds

    @property
    def IdleAction(self):
        r"""<p>空闲处理动作。</p><p>枚举值：</p><ul><li>STOP：停止并释放 Sandbox Instance。</li><li>PAUSE：暂停并保留 Sandbox Instance 状态。</li></ul>
        :rtype: str
        """
        return self._IdleAction

    @IdleAction.setter
    def IdleAction(self, IdleAction):
        self._IdleAction = IdleAction


    def _deserialize(self, params):
        self._IdleTimeoutSeconds = params.get("IdleTimeoutSeconds")
        self._IdleAction = params.get("IdleAction")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LivenessProbeConfiguration(AbstractModel):
    r"""业务主容器存活探针。仅支持 HTTP GET，配置时必须指定 HttpGet 的路径和端口。配置 LivenessProbe、RestartPolicy 或 RestartConfig 中任一项时，若工具与实例配置合并后的重启策略为 Always（含默认值），必须提供有效的 LivenessProbe。Never 时仅保存探针配置，不执行存活探测。初始延迟、超时、周期以秒计，默认分别为 30、3、10。成功阈值固定为 1，失败阈值默认 3。

    """

    def __init__(self):
        r"""
        :param _HttpGet: <p>HTTP GET 探测配置</p>
        :type HttpGet: :class:`tencentcloud.ags.v20250920.models.HttpGetAction`
        :param _InitialDelaySeconds: <p>业务容器开始运行后，首次存活探测前的等待时间</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>默认值：30</p>
        :type InitialDelaySeconds: int
        :param _TimeoutSeconds: <p>单次 HTTP 存活探测的超时时间</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>默认值：3</p><p>填写超过 5 秒的值时，实际按 5 秒执行。</p>
        :type TimeoutSeconds: int
        :param _PeriodSeconds: <p>相邻两次存活探测的时间间隔</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>默认值：10</p><p>填写小于 10 秒的值时，实际按 10 秒执行。</p>
        :type PeriodSeconds: int
        :param _SuccessThreshold: <p>判定存活探测成功所需的连续成功次数，仅支持 1</p><p>默认值：1</p>
        :type SuccessThreshold: int
        :param _FailureThreshold: <p>判定业务容器存活探测失败所需的连续失败次数</p><p>取值范围：[1, 2147483647]</p><p>默认值：3</p><p>填写 1 或 2 时按 3 次生效。达到阈值后，系统根据重启策略和重启次数上限决定是否重启业务容器。</p>
        :type FailureThreshold: int
        """
        self._HttpGet = None
        self._InitialDelaySeconds = None
        self._TimeoutSeconds = None
        self._PeriodSeconds = None
        self._SuccessThreshold = None
        self._FailureThreshold = None

    @property
    def HttpGet(self):
        r"""<p>HTTP GET 探测配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.HttpGetAction`
        """
        return self._HttpGet

    @HttpGet.setter
    def HttpGet(self, HttpGet):
        self._HttpGet = HttpGet

    @property
    def InitialDelaySeconds(self):
        r"""<p>业务容器开始运行后，首次存活探测前的等待时间</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>默认值：30</p>
        :rtype: int
        """
        return self._InitialDelaySeconds

    @InitialDelaySeconds.setter
    def InitialDelaySeconds(self, InitialDelaySeconds):
        self._InitialDelaySeconds = InitialDelaySeconds

    @property
    def TimeoutSeconds(self):
        r"""<p>单次 HTTP 存活探测的超时时间</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>默认值：3</p><p>填写超过 5 秒的值时，实际按 5 秒执行。</p>
        :rtype: int
        """
        return self._TimeoutSeconds

    @TimeoutSeconds.setter
    def TimeoutSeconds(self, TimeoutSeconds):
        self._TimeoutSeconds = TimeoutSeconds

    @property
    def PeriodSeconds(self):
        r"""<p>相邻两次存活探测的时间间隔</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>默认值：10</p><p>填写小于 10 秒的值时，实际按 10 秒执行。</p>
        :rtype: int
        """
        return self._PeriodSeconds

    @PeriodSeconds.setter
    def PeriodSeconds(self, PeriodSeconds):
        self._PeriodSeconds = PeriodSeconds

    @property
    def SuccessThreshold(self):
        r"""<p>判定存活探测成功所需的连续成功次数，仅支持 1</p><p>默认值：1</p>
        :rtype: int
        """
        return self._SuccessThreshold

    @SuccessThreshold.setter
    def SuccessThreshold(self, SuccessThreshold):
        self._SuccessThreshold = SuccessThreshold

    @property
    def FailureThreshold(self):
        r"""<p>判定业务容器存活探测失败所需的连续失败次数</p><p>取值范围：[1, 2147483647]</p><p>默认值：3</p><p>填写 1 或 2 时按 3 次生效。达到阈值后，系统根据重启策略和重启次数上限决定是否重启业务容器。</p>
        :rtype: int
        """
        return self._FailureThreshold

    @FailureThreshold.setter
    def FailureThreshold(self, FailureThreshold):
        self._FailureThreshold = FailureThreshold


    def _deserialize(self, params):
        if params.get("HttpGet") is not None:
            self._HttpGet = HttpGetAction()
            self._HttpGet._deserialize(params.get("HttpGet"))
        self._InitialDelaySeconds = params.get("InitialDelaySeconds")
        self._TimeoutSeconds = params.get("TimeoutSeconds")
        self._PeriodSeconds = params.get("PeriodSeconds")
        self._SuccessThreshold = params.get("SuccessThreshold")
        self._FailureThreshold = params.get("FailureThreshold")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogConfiguration(AbstractModel):
    r"""沙箱工具日志采集相关配置

    """

    def __init__(self):
        r"""
        :param _CLSConfig: <p>日志推送CLS的配置。</p>
        :type CLSConfig: :class:`tencentcloud.ags.v20250920.models.CLSConfig`
        :param _LogSources: <p>日志源配置</p>
        :type LogSources: :class:`tencentcloud.ags.v20250920.models.LogSources`
        """
        self._CLSConfig = None
        self._LogSources = None

    @property
    def CLSConfig(self):
        r"""<p>日志推送CLS的配置。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CLSConfig`
        """
        return self._CLSConfig

    @CLSConfig.setter
    def CLSConfig(self, CLSConfig):
        self._CLSConfig = CLSConfig

    @property
    def LogSources(self):
        r"""<p>日志源配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.LogSources`
        """
        return self._LogSources

    @LogSources.setter
    def LogSources(self, LogSources):
        self._LogSources = LogSources


    def _deserialize(self, params):
        if params.get("CLSConfig") is not None:
            self._CLSConfig = CLSConfig()
            self._CLSConfig._deserialize(params.get("CLSConfig"))
        if params.get("LogSources") is not None:
            self._LogSources = LogSources()
            self._LogSources._deserialize(params.get("LogSources"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogSources(AbstractModel):
    r"""日志源配置

    """

    def __init__(self):
        r"""
        :param _Files: <p>需要采集的日志文件路径，必须是 /logs/ 目录下的文件，不支持子目录，最大支持 10 个文件。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Files: list of str
        """
        self._Files = None

    @property
    def Files(self):
        r"""<p>需要采集的日志文件路径，必须是 /logs/ 目录下的文件，不支持子目录，最大支持 10 个文件。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Files

    @Files.setter
    def Files(self, Files):
        self._Files = Files


    def _deserialize(self, params):
        self._Files = params.get("Files")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MetadataEntry(AbstractModel):
    r"""版本元数据的字符串名称和值。Name 必须非空、小写且在同一 Metadata 数组内唯一；重复名称不允许覆盖。

    """

    def __init__(self):
        r"""
        :param _Name: <p>元数据名称。</p><p>参数格式：非空小写字符串，同一 Metadata 数组内唯一，不自动转换大小写。重复名称返回 InvalidParameter，即使 Value 相同也拒绝。</p>
        :type Name: str
        :param _Value: <p>元数据的字符串值。</p><p>参数格式：允许空字符串，保留大小写，不支持嵌套对象、数组、数字、布尔值或 null。publisher 的 Value 为发布者展示名称。</p>
        :type Value: str
        """
        self._Name = None
        self._Value = None

    @property
    def Name(self):
        r"""<p>元数据名称。</p><p>参数格式：非空小写字符串，同一 Metadata 数组内唯一，不自动转换大小写。重复名称返回 InvalidParameter，即使 Value 相同也拒绝。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Value(self):
        r"""<p>元数据的字符串值。</p><p>参数格式：允许空字符串，保留大小写，不支持嵌套对象、数组、数字、布尔值或 null。publisher 的 Value 为发布者展示名称。</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MetadataVar(AbstractModel):
    r"""metadata 项

    """

    def __init__(self):
        r"""
        :param _Name: <p>元数据名</p>
        :type Name: str
        :param _Value: <p>元数据值</p>
        :type Value: str
        """
        self._Name = None
        self._Value = None

    @property
    def Name(self):
        r"""<p>元数据名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Value(self):
        r"""<p>元数据值</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDeploymentRequest(AbstractModel):
    r"""ModifyDeployment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>待修改的 Deployment ID。</p>
        :type DeploymentId: str
        :param _ScalingConfiguration: <p>完整替换伸缩配置；提供时必须包含全部三个成员。</p>
        :type ScalingConfiguration: :class:`tencentcloud.ags.v20250920.models.ScalingConfiguration`
        :param _LifecycleConfiguration: <p>完整替换生命周期配置；提供时必须包含全部两个成员。</p>
        :type LifecycleConfiguration: :class:`tencentcloud.ags.v20250920.models.LifecycleConfiguration`
        :param _Tags: <p>标签</p>
        :type Tags: list of Tag
        """
        self._DeploymentId = None
        self._ScalingConfiguration = None
        self._LifecycleConfiguration = None
        self._Tags = None

    @property
    def DeploymentId(self):
        r"""<p>待修改的 Deployment ID。</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def ScalingConfiguration(self):
        r"""<p>完整替换伸缩配置；提供时必须包含全部三个成员。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ScalingConfiguration`
        """
        return self._ScalingConfiguration

    @ScalingConfiguration.setter
    def ScalingConfiguration(self, ScalingConfiguration):
        self._ScalingConfiguration = ScalingConfiguration

    @property
    def LifecycleConfiguration(self):
        r"""<p>完整替换生命周期配置；提供时必须包含全部两个成员。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.LifecycleConfiguration`
        """
        return self._LifecycleConfiguration

    @LifecycleConfiguration.setter
    def LifecycleConfiguration(self, LifecycleConfiguration):
        self._LifecycleConfiguration = LifecycleConfiguration

    @property
    def Tags(self):
        r"""<p>标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        if params.get("ScalingConfiguration") is not None:
            self._ScalingConfiguration = ScalingConfiguration()
            self._ScalingConfiguration._deserialize(params.get("ScalingConfiguration"))
        if params.get("LifecycleConfiguration") is not None:
            self._LifecycleConfiguration = LifecycleConfiguration()
            self._LifecycleConfiguration._deserialize(params.get("LifecycleConfiguration"))
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDeploymentResponse(AbstractModel):
    r"""ModifyDeployment返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Deployment: <p>修改后的完整 Deployment。</p>
        :type Deployment: :class:`tencentcloud.ags.v20250920.models.Deployment`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Deployment = None
        self._RequestId = None

    @property
    def Deployment(self):
        r"""<p>修改后的完整 Deployment。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.Deployment`
        """
        return self._Deployment

    @Deployment.setter
    def Deployment(self, Deployment):
        self._Deployment = Deployment

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Deployment") is not None:
            self._Deployment = Deployment()
            self._Deployment._deserialize(params.get("Deployment"))
        self._RequestId = params.get("RequestId")


class ModifyGPUResourceGroupRequest(AbstractModel):
    r"""ModifyGPUResourceGroup请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceGroupId: GPU 资源组 ID，必填、非空，最多 64 字节。
        :type ResourceGroupId: str
        :param _Name: 新的资源组名称；去除首尾空白后不能为空，最多 128 字节，UTF-8 中文通常占 3 字节。
        :type Name: str
        """
        self._ResourceGroupId = None
        self._Name = None

    @property
    def ResourceGroupId(self):
        r"""GPU 资源组 ID，必填、非空，最多 64 字节。
        :rtype: str
        """
        return self._ResourceGroupId

    @ResourceGroupId.setter
    def ResourceGroupId(self, ResourceGroupId):
        self._ResourceGroupId = ResourceGroupId

    @property
    def Name(self):
        r"""新的资源组名称；去除首尾空白后不能为空，最多 128 字节，UTF-8 中文通常占 3 字节。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._ResourceGroupId = params.get("ResourceGroupId")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyGPUResourceGroupResponse(AbstractModel):
    r"""ModifyGPUResourceGroup返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifySessionRequest(AbstractModel):
    r"""ModifySession请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>会话所属的 SessionSpace ID。</p>
        :type SpaceId: str
        :param _UserId: <p>会话所属的用户 ID。</p>
        :type UserId: str
        :param _SessionId: <p>待修改的会话 ID。</p>
        :type SessionId: str
        :param _Title: <p>修改后的会话标题。</p><p>入参限制：本参数可选，最大长度为 255 个字符。</p><p>不传表示保持原会话标题不变，传空字符串表示清空会话标题。Title 与 Metadata 至少传入一项。</p>
        :type Title: str
        :param _Metadata: <p>修改后的完整会话元数据，以键值对数组形式表示。</p><p>入参限制：本参数可选，最多支持 64 项。Name 不能为空或重复，最大长度为 253 字节；Value 最大长度为 1024 字节，允许为空字符串。Metadata 序列化后的总大小不能超过 64 KiB。</p><p>不传表示保持原 Metadata 不变；传空数组表示清空全部 Metadata；传非空数组表示使用传入内容全量覆盖原 Metadata。Metadata 与 Title 至少传入一项。</p>
        :type Metadata: list of MetadataVar
        """
        self._SpaceId = None
        self._UserId = None
        self._SessionId = None
        self._Title = None
        self._Metadata = None

    @property
    def SpaceId(self):
        r"""<p>会话所属的 SessionSpace ID。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def UserId(self):
        r"""<p>会话所属的用户 ID。</p>
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId

    @property
    def SessionId(self):
        r"""<p>待修改的会话 ID。</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def Title(self):
        r"""<p>修改后的会话标题。</p><p>入参限制：本参数可选，最大长度为 255 个字符。</p><p>不传表示保持原会话标题不变，传空字符串表示清空会话标题。Title 与 Metadata 至少传入一项。</p>
        :rtype: str
        """
        return self._Title

    @Title.setter
    def Title(self, Title):
        self._Title = Title

    @property
    def Metadata(self):
        r"""<p>修改后的完整会话元数据，以键值对数组形式表示。</p><p>入参限制：本参数可选，最多支持 64 项。Name 不能为空或重复，最大长度为 253 字节；Value 最大长度为 1024 字节，允许为空字符串。Metadata 序列化后的总大小不能超过 64 KiB。</p><p>不传表示保持原 Metadata 不变；传空数组表示清空全部 Metadata；传非空数组表示使用传入内容全量覆盖原 Metadata。Metadata 与 Title 至少传入一项。</p>
        :rtype: list of MetadataVar
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._UserId = params.get("UserId")
        self._SessionId = params.get("SessionId")
        self._Title = params.get("Title")
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = MetadataVar()
                obj._deserialize(item)
                self._Metadata.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifySessionResponse(AbstractModel):
    r"""ModifySession返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Session: <p>修改后的完整会话信息。</p>
        :type Session: :class:`tencentcloud.ags.v20250920.models.SessionInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Session = None
        self._RequestId = None

    @property
    def Session(self):
        r"""<p>修改后的完整会话信息。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SessionInfo`
        """
        return self._Session

    @Session.setter
    def Session(self, Session):
        self._Session = Session

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Session") is not None:
            self._Session = SessionInfo()
            self._Session._deserialize(params.get("Session"))
        self._RequestId = params.get("RequestId")


class ModifySessionSpaceRequest(AbstractModel):
    r"""ModifySessionSpace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>需要修改的会话空间唯一标识。</p>
        :type SpaceId: str
        :param _Name: <p>修改后的会话空间名称。</p>
        :type Name: str
        :param _Description: <p>修改后的会话空间描述。</p>
        :type Description: str
        """
        self._SpaceId = None
        self._Name = None
        self._Description = None

    @property
    def SpaceId(self):
        r"""<p>需要修改的会话空间唯一标识。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def Name(self):
        r"""<p>修改后的会话空间名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>修改后的会话空间描述。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifySessionSpaceResponse(AbstractModel):
    r"""ModifySessionSpace返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionSpace: <p>修改后的会话空间信息。</p>
        :type SessionSpace: :class:`tencentcloud.ags.v20250920.models.SessionSpaceInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SessionSpace = None
        self._RequestId = None

    @property
    def SessionSpace(self):
        r"""<p>修改后的会话空间信息。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SessionSpaceInfo`
        """
        return self._SessionSpace

    @SessionSpace.setter
    def SessionSpace(self, SessionSpace):
        self._SessionSpace = SessionSpace

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("SessionSpace") is not None:
            self._SessionSpace = SessionSpaceInfo()
            self._SessionSpace._deserialize(params.get("SessionSpace"))
        self._RequestId = params.get("RequestId")


class MountOption(AbstractModel):
    r"""沙箱实例存储挂载配置可选项，用于覆盖沙箱工具的存储配置的部分选项，并提供子路径挂载配置。

    """

    def __init__(self):
        r"""
        :param _Name: 指定沙箱工具中的存储配置名称
        :type Name: str
        :param _MountPath: 沙箱实例本地挂载路径（可选），默认继承工具中的存储配置
        :type MountPath: str
        :param _SubPath: 沙箱实例存储挂载子路径（可选）
        :type SubPath: str
        :param _ReadOnly: 沙箱实例存储挂载读写权限（可选），默认继承工具存储配置
        :type ReadOnly: bool
        """
        self._Name = None
        self._MountPath = None
        self._SubPath = None
        self._ReadOnly = None

    @property
    def Name(self):
        r"""指定沙箱工具中的存储配置名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def MountPath(self):
        r"""沙箱实例本地挂载路径（可选），默认继承工具中的存储配置
        :rtype: str
        """
        return self._MountPath

    @MountPath.setter
    def MountPath(self, MountPath):
        self._MountPath = MountPath

    @property
    def SubPath(self):
        r"""沙箱实例存储挂载子路径（可选）
        :rtype: str
        """
        return self._SubPath

    @SubPath.setter
    def SubPath(self, SubPath):
        self._SubPath = SubPath

    @property
    def ReadOnly(self):
        r"""沙箱实例存储挂载读写权限（可选），默认继承工具存储配置
        :rtype: bool
        """
        return self._ReadOnly

    @ReadOnly.setter
    def ReadOnly(self, ReadOnly):
        self._ReadOnly = ReadOnly


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._MountPath = params.get("MountPath")
        self._SubPath = params.get("SubPath")
        self._ReadOnly = params.get("ReadOnly")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class NetworkConfiguration(AbstractModel):
    r"""沙箱网络配置

    """

    def __init__(self):
        r"""
        :param _NetworkMode: 网络模式（当前支持 PUBLIC, VPC, SANDBOX）
        :type NetworkMode: str
        :param _VpcConfig: VPC网络相关配置
        :type VpcConfig: :class:`tencentcloud.ags.v20250920.models.VPCConfig`
        """
        self._NetworkMode = None
        self._VpcConfig = None

    @property
    def NetworkMode(self):
        r"""网络模式（当前支持 PUBLIC, VPC, SANDBOX）
        :rtype: str
        """
        return self._NetworkMode

    @NetworkMode.setter
    def NetworkMode(self, NetworkMode):
        self._NetworkMode = NetworkMode

    @property
    def VpcConfig(self):
        r"""VPC网络相关配置
        :rtype: :class:`tencentcloud.ags.v20250920.models.VPCConfig`
        """
        return self._VpcConfig

    @VpcConfig.setter
    def VpcConfig(self, VpcConfig):
        self._VpcConfig = VpcConfig


    def _deserialize(self, params):
        self._NetworkMode = params.get("NetworkMode")
        if params.get("VpcConfig") is not None:
            self._VpcConfig = VPCConfig()
            self._VpcConfig._deserialize(params.get("VpcConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OSWorldConfiguration(AbstractModel):
    r"""OSWorld 内置版本配置

    """

    def __init__(self):
        r"""
        :param _Version: <p>指定内置 OSWorld 版本</p><p>枚举值：</p><ul><li>osworld1： osworld v1</li><li>osworld2： osworld v2</li></ul><p>默认值：osworld1</p>
        :type Version: str
        """
        self._Version = None

    @property
    def Version(self):
        r"""<p>指定内置 OSWorld 版本</p><p>枚举值：</p><ul><li>osworld1： osworld v1</li><li>osworld2： osworld v2</li></ul><p>默认值：osworld1</p>
        :rtype: str
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version


    def _deserialize(self, params):
        self._Version = params.get("Version")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PauseSandboxInstanceRequest(AbstractModel):
    r"""PauseSandboxInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>沙箱实例ID</p>
        :type InstanceId: str
        :param _Memory: <p>可选。带内存暂停，恢复后保留进程和内存状态。true=带内存；false=仅磁盘；不传=系统默认（当前默认 true，带内存）。</p>
        :type Memory: bool
        """
        self._InstanceId = None
        self._Memory = None

    @property
    def InstanceId(self):
        r"""<p>沙箱实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Memory(self):
        r"""<p>可选。带内存暂停，恢复后保留进程和内存状态。true=带内存；false=仅磁盘；不传=系统默认（当前默认 true，带内存）。</p>
        :rtype: bool
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Memory = params.get("Memory")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PauseSandboxInstanceResponse(AbstractModel):
    r"""PauseSandboxInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceStatus: <p>目标沙箱实例当前的状态</p><p>枚举值：</p><ul><li>PAUSING： 正在暂停中</li><li>PAUSED： 已暂停</li><li>PAUSE_FAILED： 暂停失败</li></ul>
        :type InstanceStatus: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceStatus = None
        self._RequestId = None

    @property
    def InstanceStatus(self):
        r"""<p>目标沙箱实例当前的状态</p><p>枚举值：</p><ul><li>PAUSING： 正在暂停中</li><li>PAUSED： 已暂停</li><li>PAUSE_FAILED： 暂停失败</li></ul>
        :rtype: str
        """
        return self._InstanceStatus

    @InstanceStatus.setter
    def InstanceStatus(self, InstanceStatus):
        self._InstanceStatus = InstanceStatus

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._InstanceStatus = params.get("InstanceStatus")
        self._RequestId = params.get("RequestId")


class PortConfiguration(AbstractModel):
    r"""端口配置

    """

    def __init__(self):
        r"""
        :param _Name: 端口名
        :type Name: str
        :param _Port: 端口
        :type Port: int
        :param _Protocol: 协议
        :type Protocol: str
        """
        self._Name = None
        self._Port = None
        self._Protocol = None

    @property
    def Name(self):
        r"""端口名
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Port(self):
        r"""端口
        :rtype: int
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def Protocol(self):
        r"""协议
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Port = params.get("Port")
        self._Protocol = params.get("Protocol")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PreCacheImage(AbstractModel):
    r"""镜像预热产物

    """

    def __init__(self):
        r"""
        :param _Image: <p>镜像地址</p>
        :type Image: str
        :param _ImageDigest: <p>镜像 Digest</p>
        :type ImageDigest: str
        :param _ImageRegistryType: <p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code> 。</p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :type ImageRegistryType: str
        :param _Status: <p>镜像预热状态</p>
        :type Status: str
        :param _CreateTime: <p>镜像预热创建时间</p>
        :type CreateTime: str
        :param _PreCacheImageId: <p>镜像预热ID</p>
        :type PreCacheImageId: str
        :param _SourceType: <p>镜像预热来源</p><p>枚举值：</p><ul><li>AUTO： Sandbox Tool / Instance 自动预热</li><li>EXPLICIT： 手动预热</li><li>TCR_AUTO： TCR自动预热</li></ul>
        :type SourceType: str
        :param _CachedImageSizeBytes: <p>镜像预热存储大小</p><p>单位：Byte</p>
        :type CachedImageSizeBytes: int
        :param _ReadyTime: <p>镜像预热完成时间</p>
        :type ReadyTime: str
        :param _LastUsedTime: <p>该预热镜像最近一次被沙箱实例使用时间</p>
        :type LastUsedTime: str
        :param _IdleTTL: <p>镜像预热闲置过期清理配置</p>
        :type IdleTTL: str
        :param _ExpireTime: <p>预计镜像预热过期清理时间</p>
        :type ExpireTime: str
        :param _PreCacheImageRepositoryId: <p>镜像仓库ID</p>
        :type PreCacheImageRepositoryId: str
        """
        self._Image = None
        self._ImageDigest = None
        self._ImageRegistryType = None
        self._Status = None
        self._CreateTime = None
        self._PreCacheImageId = None
        self._SourceType = None
        self._CachedImageSizeBytes = None
        self._ReadyTime = None
        self._LastUsedTime = None
        self._IdleTTL = None
        self._ExpireTime = None
        self._PreCacheImageRepositoryId = None

    @property
    def Image(self):
        r"""<p>镜像地址</p>
        :rtype: str
        """
        return self._Image

    @Image.setter
    def Image(self, Image):
        self._Image = Image

    @property
    def ImageDigest(self):
        r"""<p>镜像 Digest</p>
        :rtype: str
        """
        return self._ImageDigest

    @ImageDigest.setter
    def ImageDigest(self, ImageDigest):
        self._ImageDigest = ImageDigest

    @property
    def ImageRegistryType(self):
        r"""<p>镜像仓库类型：<code>enterprise</code>、<code>personal</code>、<code>custom</code> 。</p><p>枚举值：</p><ul><li>enterprise： tcr 企业容器镜像服务</li><li>personal： ccr 个人容器镜像服务</li></ul>
        :rtype: str
        """
        return self._ImageRegistryType

    @ImageRegistryType.setter
    def ImageRegistryType(self, ImageRegistryType):
        self._ImageRegistryType = ImageRegistryType

    @property
    def Status(self):
        r"""<p>镜像预热状态</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreateTime(self):
        r"""<p>镜像预热创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def PreCacheImageId(self):
        r"""<p>镜像预热ID</p>
        :rtype: str
        """
        return self._PreCacheImageId

    @PreCacheImageId.setter
    def PreCacheImageId(self, PreCacheImageId):
        self._PreCacheImageId = PreCacheImageId

    @property
    def SourceType(self):
        r"""<p>镜像预热来源</p><p>枚举值：</p><ul><li>AUTO： Sandbox Tool / Instance 自动预热</li><li>EXPLICIT： 手动预热</li><li>TCR_AUTO： TCR自动预热</li></ul>
        :rtype: str
        """
        return self._SourceType

    @SourceType.setter
    def SourceType(self, SourceType):
        self._SourceType = SourceType

    @property
    def CachedImageSizeBytes(self):
        r"""<p>镜像预热存储大小</p><p>单位：Byte</p>
        :rtype: int
        """
        return self._CachedImageSizeBytes

    @CachedImageSizeBytes.setter
    def CachedImageSizeBytes(self, CachedImageSizeBytes):
        self._CachedImageSizeBytes = CachedImageSizeBytes

    @property
    def ReadyTime(self):
        r"""<p>镜像预热完成时间</p>
        :rtype: str
        """
        return self._ReadyTime

    @ReadyTime.setter
    def ReadyTime(self, ReadyTime):
        self._ReadyTime = ReadyTime

    @property
    def LastUsedTime(self):
        r"""<p>该预热镜像最近一次被沙箱实例使用时间</p>
        :rtype: str
        """
        return self._LastUsedTime

    @LastUsedTime.setter
    def LastUsedTime(self, LastUsedTime):
        self._LastUsedTime = LastUsedTime

    @property
    def IdleTTL(self):
        r"""<p>镜像预热闲置过期清理配置</p>
        :rtype: str
        """
        return self._IdleTTL

    @IdleTTL.setter
    def IdleTTL(self, IdleTTL):
        self._IdleTTL = IdleTTL

    @property
    def ExpireTime(self):
        r"""<p>预计镜像预热过期清理时间</p>
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def PreCacheImageRepositoryId(self):
        r"""<p>镜像仓库ID</p>
        :rtype: str
        """
        return self._PreCacheImageRepositoryId

    @PreCacheImageRepositoryId.setter
    def PreCacheImageRepositoryId(self, PreCacheImageRepositoryId):
        self._PreCacheImageRepositoryId = PreCacheImageRepositoryId


    def _deserialize(self, params):
        self._Image = params.get("Image")
        self._ImageDigest = params.get("ImageDigest")
        self._ImageRegistryType = params.get("ImageRegistryType")
        self._Status = params.get("Status")
        self._CreateTime = params.get("CreateTime")
        self._PreCacheImageId = params.get("PreCacheImageId")
        self._SourceType = params.get("SourceType")
        self._CachedImageSizeBytes = params.get("CachedImageSizeBytes")
        self._ReadyTime = params.get("ReadyTime")
        self._LastUsedTime = params.get("LastUsedTime")
        self._IdleTTL = params.get("IdleTTL")
        self._ExpireTime = params.get("ExpireTime")
        self._PreCacheImageRepositoryId = params.get("PreCacheImageRepositoryId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PreCacheImageCleanupPolicy(AbstractModel):
    r"""预热镜像自动清理策略

    """

    def __init__(self):
        r"""
        :param _CleanupPolicyId: <p>自动清理策略ID</p>
        :type CleanupPolicyId: str
        :param _Name: <p>自动清理策略名</p>
        :type Name: str
        :param _Enabled: <p>策略启用配置</p>
        :type Enabled: bool
        :param _RegistryHost: <p>镜像仓库地址</p><p>精准匹配，空串表示不限域名</p>
        :type RegistryHost: str
        :param _RepoPattern: <p>镜像仓库名</p><p>正则匹配，匹配 命名空间/仓库 完整路径，非锚定子串匹配，语法与 TCR 预热触发器一致；空串表示全部 Repo</p>
        :type RepoPattern: str
        :param _IdleTTL: <p>闲置过期清理时间</p><p>规范化正数时长，例如 7d</p>
        :type IdleTTL: str
        :param _CreateTime: <p>策略创建时间</p>
        :type CreateTime: str
        :param _UpdateTime: <p>策略最近更新时间</p>
        :type UpdateTime: str
        """
        self._CleanupPolicyId = None
        self._Name = None
        self._Enabled = None
        self._RegistryHost = None
        self._RepoPattern = None
        self._IdleTTL = None
        self._CreateTime = None
        self._UpdateTime = None

    @property
    def CleanupPolicyId(self):
        r"""<p>自动清理策略ID</p>
        :rtype: str
        """
        return self._CleanupPolicyId

    @CleanupPolicyId.setter
    def CleanupPolicyId(self, CleanupPolicyId):
        self._CleanupPolicyId = CleanupPolicyId

    @property
    def Name(self):
        r"""<p>自动清理策略名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Enabled(self):
        r"""<p>策略启用配置</p>
        :rtype: bool
        """
        return self._Enabled

    @Enabled.setter
    def Enabled(self, Enabled):
        self._Enabled = Enabled

    @property
    def RegistryHost(self):
        r"""<p>镜像仓库地址</p><p>精准匹配，空串表示不限域名</p>
        :rtype: str
        """
        return self._RegistryHost

    @RegistryHost.setter
    def RegistryHost(self, RegistryHost):
        self._RegistryHost = RegistryHost

    @property
    def RepoPattern(self):
        r"""<p>镜像仓库名</p><p>正则匹配，匹配 命名空间/仓库 完整路径，非锚定子串匹配，语法与 TCR 预热触发器一致；空串表示全部 Repo</p>
        :rtype: str
        """
        return self._RepoPattern

    @RepoPattern.setter
    def RepoPattern(self, RepoPattern):
        self._RepoPattern = RepoPattern

    @property
    def IdleTTL(self):
        r"""<p>闲置过期清理时间</p><p>规范化正数时长，例如 7d</p>
        :rtype: str
        """
        return self._IdleTTL

    @IdleTTL.setter
    def IdleTTL(self, IdleTTL):
        self._IdleTTL = IdleTTL

    @property
    def CreateTime(self):
        r"""<p>策略创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>策略最近更新时间</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime


    def _deserialize(self, params):
        self._CleanupPolicyId = params.get("CleanupPolicyId")
        self._Name = params.get("Name")
        self._Enabled = params.get("Enabled")
        self._RegistryHost = params.get("RegistryHost")
        self._RepoPattern = params.get("RepoPattern")
        self._IdleTTL = params.get("IdleTTL")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PreviewRegistryRecordRequest(AbstractModel):
    r"""PreviewRegistryRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _VersionId: <p>可选。指定要预览的目标 Version；与 Label 互斥；均省略时使用 Stable。</p>
        :type VersionId: str
        :param _Label: <p>可选。指定要预览的目标 Label；与 VersionId 互斥；均省略时使用 Stable。</p>
        :type Label: str
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None
        self._Label = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>可选。指定要预览的目标 Version；与 Label 互斥；均省略时使用 Stable。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Label(self):
        r"""<p>可选。指定要预览的目标 Label；与 VersionId 互斥；均省略时使用 Stable。</p>
        :rtype: str
        """
        return self._Label

    @Label.setter
    def Label(self, Label):
        self._Label = Label


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        self._Label = params.get("Label")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PreviewRegistryRecordResponse(AbstractModel):
    r"""PreviewRegistryRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _PreviewResult: <p>只读元数据预览结果对象（JSON 字符串形式）。字段：StatusCode（远端 HTTP 状态码，必返）、Body（远端响应体截断字符串，必返）、HasUpdate（Boolean，必返；远端内容按 Sync 相同的规范化规则处理后是否与请求 Version 配置不同；Error 非空时固定返回 false，此时不表示远端没有变化）、Error（调用错误信息，可选）。</p>
        :type PreviewResult: str
        :param _ResolvedVersionId: <p>实际预览的 Version ID（由 VersionId / Label 解析得到）。</p>
        :type ResolvedVersionId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._PreviewResult = None
        self._ResolvedVersionId = None
        self._RequestId = None

    @property
    def PreviewResult(self):
        r"""<p>只读元数据预览结果对象（JSON 字符串形式）。字段：StatusCode（远端 HTTP 状态码，必返）、Body（远端响应体截断字符串，必返）、HasUpdate（Boolean，必返；远端内容按 Sync 相同的规范化规则处理后是否与请求 Version 配置不同；Error 非空时固定返回 false，此时不表示远端没有变化）、Error（调用错误信息，可选）。</p>
        :rtype: str
        """
        return self._PreviewResult

    @PreviewResult.setter
    def PreviewResult(self, PreviewResult):
        self._PreviewResult = PreviewResult

    @property
    def ResolvedVersionId(self):
        r"""<p>实际预览的 Version ID（由 VersionId / Label 解析得到）。</p>
        :rtype: str
        """
        return self._ResolvedVersionId

    @ResolvedVersionId.setter
    def ResolvedVersionId(self, ResolvedVersionId):
        self._ResolvedVersionId = ResolvedVersionId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._PreviewResult = params.get("PreviewResult")
        self._ResolvedVersionId = params.get("ResolvedVersionId")
        self._RequestId = params.get("RequestId")


class ProbeConfiguration(AbstractModel):
    r"""健康检查探针配置

    """

    def __init__(self):
        r"""
        :param _HttpGet: HTTP GET 探测配置
        :type HttpGet: :class:`tencentcloud.ags.v20250920.models.HttpGetAction`
        :param _ReadyTimeoutMs: 健康检查就绪超时
        :type ReadyTimeoutMs: int
        :param _ProbeTimeoutMs: 健康检查单次探测超时
        :type ProbeTimeoutMs: int
        :param _ProbePeriodMs: 健康检查间隔
        :type ProbePeriodMs: int
        :param _SuccessThreshold: 健康检查成功阈值
        :type SuccessThreshold: int
        :param _FailureThreshold: 健康检查失败阈值
        :type FailureThreshold: int
        """
        self._HttpGet = None
        self._ReadyTimeoutMs = None
        self._ProbeTimeoutMs = None
        self._ProbePeriodMs = None
        self._SuccessThreshold = None
        self._FailureThreshold = None

    @property
    def HttpGet(self):
        r"""HTTP GET 探测配置
        :rtype: :class:`tencentcloud.ags.v20250920.models.HttpGetAction`
        """
        return self._HttpGet

    @HttpGet.setter
    def HttpGet(self, HttpGet):
        self._HttpGet = HttpGet

    @property
    def ReadyTimeoutMs(self):
        r"""健康检查就绪超时
        :rtype: int
        """
        return self._ReadyTimeoutMs

    @ReadyTimeoutMs.setter
    def ReadyTimeoutMs(self, ReadyTimeoutMs):
        self._ReadyTimeoutMs = ReadyTimeoutMs

    @property
    def ProbeTimeoutMs(self):
        r"""健康检查单次探测超时
        :rtype: int
        """
        return self._ProbeTimeoutMs

    @ProbeTimeoutMs.setter
    def ProbeTimeoutMs(self, ProbeTimeoutMs):
        self._ProbeTimeoutMs = ProbeTimeoutMs

    @property
    def ProbePeriodMs(self):
        r"""健康检查间隔
        :rtype: int
        """
        return self._ProbePeriodMs

    @ProbePeriodMs.setter
    def ProbePeriodMs(self, ProbePeriodMs):
        self._ProbePeriodMs = ProbePeriodMs

    @property
    def SuccessThreshold(self):
        r"""健康检查成功阈值
        :rtype: int
        """
        return self._SuccessThreshold

    @SuccessThreshold.setter
    def SuccessThreshold(self, SuccessThreshold):
        self._SuccessThreshold = SuccessThreshold

    @property
    def FailureThreshold(self):
        r"""健康检查失败阈值
        :rtype: int
        """
        return self._FailureThreshold

    @FailureThreshold.setter
    def FailureThreshold(self, FailureThreshold):
        self._FailureThreshold = FailureThreshold


    def _deserialize(self, params):
        if params.get("HttpGet") is not None:
            self._HttpGet = HttpGetAction()
            self._HttpGet._deserialize(params.get("HttpGet"))
        self._ReadyTimeoutMs = params.get("ReadyTimeoutMs")
        self._ProbeTimeoutMs = params.get("ProbeTimeoutMs")
        self._ProbePeriodMs = params.get("ProbePeriodMs")
        self._SuccessThreshold = params.get("SuccessThreshold")
        self._FailureThreshold = params.get("FailureThreshold")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QuotaGroupOverview(AbstractModel):
    r"""配额组资源信息

    """

    def __init__(self):
        r"""
        :param _Tag: <p>配额组关联的标签键值</p>
        :type Tag: :class:`tencentcloud.ags.v20250920.models.Tag`
        :param _Name: <p>配额组名称</p>
        :type Name: str
        :param _Quota: <p>配额组各资源维度的配额上限</p>
        :type Quota: :class:`tencentcloud.ags.v20250920.models.QuotaResourceInfo`
        :param _Usage: <p>配额组各资源维度的当前用量</p>
        :type Usage: :class:`tencentcloud.ags.v20250920.models.QuotaResourceInfo`
        :param _CreateTime: <p>创建时间</p><p>参数格式：RFC3339 格式</p>
        :type CreateTime: str
        :param _UpdateTime: <p>最后更新时间</p><p>参数格式：RFC3339 格式</p>
        :type UpdateTime: str
        """
        self._Tag = None
        self._Name = None
        self._Quota = None
        self._Usage = None
        self._CreateTime = None
        self._UpdateTime = None

    @property
    def Tag(self):
        r"""<p>配额组关联的标签键值</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.Tag`
        """
        return self._Tag

    @Tag.setter
    def Tag(self, Tag):
        self._Tag = Tag

    @property
    def Name(self):
        r"""<p>配额组名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Quota(self):
        r"""<p>配额组各资源维度的配额上限</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.QuotaResourceInfo`
        """
        return self._Quota

    @Quota.setter
    def Quota(self, Quota):
        self._Quota = Quota

    @property
    def Usage(self):
        r"""<p>配额组各资源维度的当前用量</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.QuotaResourceInfo`
        """
        return self._Usage

    @Usage.setter
    def Usage(self, Usage):
        self._Usage = Usage

    @property
    def CreateTime(self):
        r"""<p>创建时间</p><p>参数格式：RFC3339 格式</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>最后更新时间</p><p>参数格式：RFC3339 格式</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime


    def _deserialize(self, params):
        if params.get("Tag") is not None:
            self._Tag = Tag()
            self._Tag._deserialize(params.get("Tag"))
        self._Name = params.get("Name")
        if params.get("Quota") is not None:
            self._Quota = QuotaResourceInfo()
            self._Quota._deserialize(params.get("Quota"))
        if params.get("Usage") is not None:
            self._Usage = QuotaResourceInfo()
            self._Usage._deserialize(params.get("Usage"))
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QuotaResourceInfo(AbstractModel):
    r"""主账号资源信息

    """

    def __init__(self):
        r"""
        :param _SandboxTools: <p>沙箱工具配额或当前用量</p><p>单位：个</p>
        :type SandboxTools: int
        :param _SandboxInstances: <p>沙箱实例配额或当前用量</p><p>单位：个</p>
        :type SandboxInstances: int
        :param _PausedInstances: <p>暂停实例配额或当前用量</p><p>单位：个</p>
        :type PausedInstances: int
        :param _CPUCores: <p>暂停实例配额或当前用量。目前只在主账号中返回</p><p>单位：核</p>
        :type CPUCores: float
        :param _MemoryGiB: <p>内存配额或当前用量</p><p>单位：GiB</p>
        :type MemoryGiB: float
        :param _PreCacheImageConcurrency: <p>最大镜像预热并发处理数量</p><p>单位：个</p>
        :type PreCacheImageConcurrency: int
        """
        self._SandboxTools = None
        self._SandboxInstances = None
        self._PausedInstances = None
        self._CPUCores = None
        self._MemoryGiB = None
        self._PreCacheImageConcurrency = None

    @property
    def SandboxTools(self):
        r"""<p>沙箱工具配额或当前用量</p><p>单位：个</p>
        :rtype: int
        """
        return self._SandboxTools

    @SandboxTools.setter
    def SandboxTools(self, SandboxTools):
        self._SandboxTools = SandboxTools

    @property
    def SandboxInstances(self):
        r"""<p>沙箱实例配额或当前用量</p><p>单位：个</p>
        :rtype: int
        """
        return self._SandboxInstances

    @SandboxInstances.setter
    def SandboxInstances(self, SandboxInstances):
        self._SandboxInstances = SandboxInstances

    @property
    def PausedInstances(self):
        r"""<p>暂停实例配额或当前用量</p><p>单位：个</p>
        :rtype: int
        """
        return self._PausedInstances

    @PausedInstances.setter
    def PausedInstances(self, PausedInstances):
        self._PausedInstances = PausedInstances

    @property
    def CPUCores(self):
        r"""<p>暂停实例配额或当前用量。目前只在主账号中返回</p><p>单位：核</p>
        :rtype: float
        """
        return self._CPUCores

    @CPUCores.setter
    def CPUCores(self, CPUCores):
        self._CPUCores = CPUCores

    @property
    def MemoryGiB(self):
        r"""<p>内存配额或当前用量</p><p>单位：GiB</p>
        :rtype: float
        """
        return self._MemoryGiB

    @MemoryGiB.setter
    def MemoryGiB(self, MemoryGiB):
        self._MemoryGiB = MemoryGiB

    @property
    def PreCacheImageConcurrency(self):
        r"""<p>最大镜像预热并发处理数量</p><p>单位：个</p>
        :rtype: int
        """
        return self._PreCacheImageConcurrency

    @PreCacheImageConcurrency.setter
    def PreCacheImageConcurrency(self, PreCacheImageConcurrency):
        self._PreCacheImageConcurrency = PreCacheImageConcurrency


    def _deserialize(self, params):
        self._SandboxTools = params.get("SandboxTools")
        self._SandboxInstances = params.get("SandboxInstances")
        self._PausedInstances = params.get("PausedInstances")
        self._CPUCores = params.get("CPUCores")
        self._MemoryGiB = params.get("MemoryGiB")
        self._PreCacheImageConcurrency = params.get("PreCacheImageConcurrency")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RejectRegistryRecordRequest(AbstractModel):
    r"""RejectRegistryRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _VersionId: <p>Version ID。</p>
        :type VersionId: str
        :param _Comment: <p>动作留言；非空。</p>
        :type Comment: str
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None
        self._Comment = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>Version ID。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Comment(self):
        r"""<p>动作留言；非空。</p>
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        self._Comment = params.get("Comment")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RejectRegistryRecordResponse(AbstractModel):
    r"""RejectRegistryRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Version: <p>更新后的 Version。</p>
        :type Version: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Version = None
        self._RequestId = None

    @property
    def Version(self):
        r"""<p>更新后的 Version。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Version") is not None:
            self._Version = CloudRecordVersion()
            self._Version._deserialize(params.get("Version"))
        self._RequestId = params.get("RequestId")


class ResizeResources(AbstractModel):
    r"""自定义沙箱实例需要调整的 CPU 和内存规格配置。
    - CPU 配置。例如 2 表示 2 核，2000m 表示 2000 毫核
    - 内存配置。例如 4Gi 或 4096Mi

    """

    def __init__(self):
        r"""
        :param _CPU: <p>沙箱实例主容器的 CPU 规格。可按核或毫核指定，例如 2 和 2000m 均表示 2 核。</p>
        :type CPU: str
        :param _Memory: <p>沙箱实例主容器的内存规格。使用 Gi 或 Mi 指定，例如 4Gi 和 4096Mi 均表示 4 GiB。</p>
        :type Memory: str
        """
        self._CPU = None
        self._Memory = None

    @property
    def CPU(self):
        r"""<p>沙箱实例主容器的 CPU 规格。可按核或毫核指定，例如 2 和 2000m 均表示 2 核。</p>
        :rtype: str
        """
        return self._CPU

    @CPU.setter
    def CPU(self, CPU):
        self._CPU = CPU

    @property
    def Memory(self):
        r"""<p>沙箱实例主容器的内存规格。使用 Gi 或 Mi 指定，例如 4Gi 和 4096Mi 均表示 4 GiB。</p>
        :rtype: str
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory


    def _deserialize(self, params):
        self._CPU = params.get("CPU")
        self._Memory = params.get("Memory")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResizeSandboxInstanceRequest(AbstractModel):
    r"""ResizeSandboxInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>待变配的自定义沙箱实例 ID。</p>
        :type InstanceId: str
        :param _Resources: <p>主容器的目标规格。需同时指定 CPU 和内存。</p>
        :type Resources: :class:`tencentcloud.ags.v20250920.models.ResizeResources`
        :param _PreserveMemory: <p>是否保留进程内存。当前仅支持传入 false，运行中的实例会重启，进程内存不会保留。</p>
        :type PreserveMemory: bool
        :param _ClientToken: <p>用于保证请求幂等性的客户端令牌，区分大小写，最长 64 个字符。重试同一请求时请保持令牌和请求参数不变。</p>
        :type ClientToken: str
        """
        self._InstanceId = None
        self._Resources = None
        self._PreserveMemory = None
        self._ClientToken = None

    @property
    def InstanceId(self):
        r"""<p>待变配的自定义沙箱实例 ID。</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Resources(self):
        r"""<p>主容器的目标规格。需同时指定 CPU 和内存。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ResizeResources`
        """
        return self._Resources

    @Resources.setter
    def Resources(self, Resources):
        self._Resources = Resources

    @property
    def PreserveMemory(self):
        r"""<p>是否保留进程内存。当前仅支持传入 false，运行中的实例会重启，进程内存不会保留。</p>
        :rtype: bool
        """
        return self._PreserveMemory

    @PreserveMemory.setter
    def PreserveMemory(self, PreserveMemory):
        self._PreserveMemory = PreserveMemory

    @property
    def ClientToken(self):
        r"""<p>用于保证请求幂等性的客户端令牌，区分大小写，最长 64 个字符。重试同一请求时请保持令牌和请求参数不变。</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        if params.get("Resources") is not None:
            self._Resources = ResizeResources()
            self._Resources._deserialize(params.get("Resources"))
        self._PreserveMemory = params.get("PreserveMemory")
        self._ClientToken = params.get("ClientToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResizeSandboxInstanceResponse(AbstractModel):
    r"""ResizeSandboxInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ResizeTaskId: <p>变配任务 ID。返回该 ID 表示请求已受理。将其作为 TaskId 传给 DescribeAsyncTask 可查询执行结果。</p>
        :type ResizeTaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ResizeTaskId = None
        self._RequestId = None

    @property
    def ResizeTaskId(self):
        r"""<p>变配任务 ID。返回该 ID 表示请求已受理。将其作为 TaskId 传给 DescribeAsyncTask 可查询执行结果。</p>
        :rtype: str
        """
        return self._ResizeTaskId

    @ResizeTaskId.setter
    def ResizeTaskId(self, ResizeTaskId):
        self._ResizeTaskId = ResizeTaskId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ResizeTaskId = params.get("ResizeTaskId")
        self._RequestId = params.get("RequestId")


class Resolution(AbstractModel):
    r"""分辨率配置

    """

    def __init__(self):
        r"""
        :param _Width: <p>桌面分辨率的宽度，单位为像素。取值范围为 640–4096，含边界。</p><p>单位：像素</p>
        :type Width: int
        :param _Height: <p>桌面分辨率的高度，单位为像素。取值范围为 480–2160，含边界。</p><p>单位：像素</p>
        :type Height: int
        """
        self._Width = None
        self._Height = None

    @property
    def Width(self):
        r"""<p>桌面分辨率的宽度，单位为像素。取值范围为 640–4096，含边界。</p><p>单位：像素</p>
        :rtype: int
        """
        return self._Width

    @Width.setter
    def Width(self, Width):
        self._Width = Width

    @property
    def Height(self):
        r"""<p>桌面分辨率的高度，单位为像素。取值范围为 480–2160，含边界。</p><p>单位：像素</p>
        :rtype: int
        """
        return self._Height

    @Height.setter
    def Height(self, Height):
        self._Height = Height


    def _deserialize(self, params):
        self._Width = params.get("Width")
        self._Height = params.get("Height")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceConfiguration(AbstractModel):
    r"""资源配置

    """

    def __init__(self):
        r"""
        :param _CPU: <p>cpu 资源量</p>
        :type CPU: str
        :param _Memory: <p>内存资源量</p>
        :type Memory: str
        :param _Storage: <p>自定义磁盘大小</p><p>枚举值：</p><ul><li>1Gi： 1Gi</li><li>5Gi： 5Gi</li><li>10Gi： 10Gi</li><li>20Gi： 20Gi</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type Storage: str
        :param _GPUResourceGroupId: <p>关联的GPU资源组ID</p>
        :type GPUResourceGroupId: str
        """
        self._CPU = None
        self._Memory = None
        self._Storage = None
        self._GPUResourceGroupId = None

    @property
    def CPU(self):
        r"""<p>cpu 资源量</p>
        :rtype: str
        """
        return self._CPU

    @CPU.setter
    def CPU(self, CPU):
        self._CPU = CPU

    @property
    def Memory(self):
        r"""<p>内存资源量</p>
        :rtype: str
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def Storage(self):
        r"""<p>自定义磁盘大小</p><p>枚举值：</p><ul><li>1Gi： 1Gi</li><li>5Gi： 5Gi</li><li>10Gi： 10Gi</li><li>20Gi： 20Gi</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Storage

    @Storage.setter
    def Storage(self, Storage):
        self._Storage = Storage

    @property
    def GPUResourceGroupId(self):
        r"""<p>关联的GPU资源组ID</p>
        :rtype: str
        """
        return self._GPUResourceGroupId

    @GPUResourceGroupId.setter
    def GPUResourceGroupId(self, GPUResourceGroupId):
        self._GPUResourceGroupId = GPUResourceGroupId


    def _deserialize(self, params):
        self._CPU = params.get("CPU")
        self._Memory = params.get("Memory")
        self._Storage = params.get("Storage")
        self._GPUResourceGroupId = params.get("GPUResourceGroupId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RestartConfiguration(AbstractModel):
    r"""沙箱自动重启配置，用于设置最大重启次数、重启计数重置间隔和最大基础退避间隔。各字段均为可选，启动实例时按字段覆盖工具配置；未指定的字段继承工具配置或使用服务默认策略。仅在重启策略允许自动重启时生效。

    """

    def __init__(self):
        r"""
        :param _MaxRestarts: <p>业务容器连续异常时允许的最大自动重启次数</p><p>取值范围：[0, 2147483647]</p><p>默认值：5</p><p>0 表示不限次数。启动实例时优先继承工具配置。显式启用自动重启且实例和工具均未设置此项时，默认最多重启 5 次。每次判断是否重启前，若距上次记录的重启时间已达到 StableDurationSeconds，则先将重启计数清零。</p>
        :type MaxRestarts: int
        :param _StableDurationSeconds: <p>自动重启计数的重置间隔</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>判断是否重启时，若距上次记录的重启时间已达到该间隔，则先将重启计数清零。此间隔按经过的时间计算，不要求期间每次探测都成功。实例和工具均未设置时，使用运行节点的配置。</p>
        :type StableDurationSeconds: int
        :param _MaxIntervalSeconds: <p>连续自动重启时基础退避间隔的上限</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>该上限在加入随机抖动前生效，实际等待时间可能超过该值。初始退避间隔由运行节点配置决定，不受该上限限制。首次重启前若没有历史重启记录，无需等待退避间隔。实例和工具均未设置时，使用运行节点的配置。</p>
        :type MaxIntervalSeconds: int
        """
        self._MaxRestarts = None
        self._StableDurationSeconds = None
        self._MaxIntervalSeconds = None

    @property
    def MaxRestarts(self):
        r"""<p>业务容器连续异常时允许的最大自动重启次数</p><p>取值范围：[0, 2147483647]</p><p>默认值：5</p><p>0 表示不限次数。启动实例时优先继承工具配置。显式启用自动重启且实例和工具均未设置此项时，默认最多重启 5 次。每次判断是否重启前，若距上次记录的重启时间已达到 StableDurationSeconds，则先将重启计数清零。</p>
        :rtype: int
        """
        return self._MaxRestarts

    @MaxRestarts.setter
    def MaxRestarts(self, MaxRestarts):
        self._MaxRestarts = MaxRestarts

    @property
    def StableDurationSeconds(self):
        r"""<p>自动重启计数的重置间隔</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>判断是否重启时，若距上次记录的重启时间已达到该间隔，则先将重启计数清零。此间隔按经过的时间计算，不要求期间每次探测都成功。实例和工具均未设置时，使用运行节点的配置。</p>
        :rtype: int
        """
        return self._StableDurationSeconds

    @StableDurationSeconds.setter
    def StableDurationSeconds(self, StableDurationSeconds):
        self._StableDurationSeconds = StableDurationSeconds

    @property
    def MaxIntervalSeconds(self):
        r"""<p>连续自动重启时基础退避间隔的上限</p><p>取值范围：[1, 2147483647]</p><p>单位：秒</p><p>该上限在加入随机抖动前生效，实际等待时间可能超过该值。初始退避间隔由运行节点配置决定，不受该上限限制。首次重启前若没有历史重启记录，无需等待退避间隔。实例和工具均未设置时，使用运行节点的配置。</p>
        :rtype: int
        """
        return self._MaxIntervalSeconds

    @MaxIntervalSeconds.setter
    def MaxIntervalSeconds(self, MaxIntervalSeconds):
        self._MaxIntervalSeconds = MaxIntervalSeconds


    def _deserialize(self, params):
        self._MaxRestarts = params.get("MaxRestarts")
        self._StableDurationSeconds = params.get("StableDurationSeconds")
        self._MaxIntervalSeconds = params.get("MaxIntervalSeconds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResumeSandboxInstanceRequest(AbstractModel):
    r"""ResumeSandboxInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>沙箱实例ID</p>
        :type InstanceId: str
        :param _Timeout: <p>超时时间，超过这个时间就自动回收实例。支持格式：5m、300s、1h 等，默认 5m。最小 30s，最大 24h</p>
        :type Timeout: str
        """
        self._InstanceId = None
        self._Timeout = None

    @property
    def InstanceId(self):
        r"""<p>沙箱实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Timeout(self):
        r"""<p>超时时间，超过这个时间就自动回收实例。支持格式：5m、300s、1h 等，默认 5m。最小 30s，最大 24h</p>
        :rtype: str
        """
        return self._Timeout

    @Timeout.setter
    def Timeout(self, Timeout):
        self._Timeout = Timeout


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Timeout = params.get("Timeout")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResumeSandboxInstanceResponse(AbstractModel):
    r"""ResumeSandboxInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class SandboxInstance(AbstractModel):
    r"""沙箱实例结构体信息

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>沙箱实例唯一标识符</p>
        :type InstanceId: str
        :param _ToolId: <p>所属沙箱工具 ID</p>
        :type ToolId: str
        :param _ToolName: <p>所属沙箱工具名称</p>
        :type ToolName: str
        :param _Status: <p>实例状态：STARTING（启动中）、RUNNING（运行中）、STOPPING（停止中）、STOPPED（已停止）、STOP_FAILED（停止失败）、FAILED（失败状态）、RESIZING（规格配置更新中）</p><p>枚举值：</p><ul><li>STARTING： 启动中</li><li>RUNNING： 运行中</li><li>STOPPING： 停止中</li><li>STOPPED： 已停止</li><li>STOP_FAILED： 停止失败</li><li>FAILED： 失败状态</li><li>RESIZING： 规格配置更新中</li></ul>
        :type Status: str
        :param _Persistent: <p>是否常驻实例</p>
        :type Persistent: bool
        :param _TimeoutSeconds: <p>超时时间（秒），null 表示无超时设置</p>
        :type TimeoutSeconds: int
        :param _ExpiresAt: <p>过期时间（ISO 8601 格式），null 表示无过期时间</p>
        :type ExpiresAt: str
        :param _StopReason: <p>停止原因：manual（手动）、timeout（超时）、error（错误）、system（系统），仅在状态为 STOPPED、STOP_FAILED 或 FAILED 时有值。当 provider 停止失败时，状态为 STOP_FAILED，原因为 error</p>
        :type StopReason: str
        :param _CreateTime: <p>创建时间（ISO 8601 格式）</p>
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间（ISO 8601 格式）</p>
        :type UpdateTime: str
        :param _MountOptions: <p>存储挂载选项</p>
        :type MountOptions: list of MountOption
        :param _CustomConfiguration: <p>沙箱实例自定义配置</p>
        :type CustomConfiguration: :class:`tencentcloud.ags.v20250920.models.CustomConfigurationDetail`
        :param _ComputerConfiguration: <p>桌面电脑环境类沙箱配置</p>
        :type ComputerConfiguration: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        :param _NetworkMode: <p>网络模式</p><p>枚举值：</p><ul><li>PUBLIC： 公网访问</li><li>SANDBOX： 无网络</li><li>INTERNAL_SERVICE： 腾讯云内部公共服务</li></ul><p>可以覆盖工具级别的网络配置。但如果一个工具本身就不支持 VPC 网络，那么即便在实例设置里选了 VPC 模式，也是无效的</p>
        :type NetworkMode: str
        :param _Metadata: <p>沙箱实例元数据</p>
        :type Metadata: list of MetadataVar
        :param _AuthMode: <p>沙箱访问认证模式</p><p>枚举值：</p><ul><li>DEFAULT： 默认，即 TOKEN 认证</li><li>TOKEN： Token认证，即所有端口访问都需携带TOKEN</li><li>NONE： 免认证，即所有端口访问无需携带TOKEN</li><li>PUBLIC： 公开模式，即ENVD管理端口（49983）访问需携带TOKEN，其他端口无需携带TOKEN</li></ul><p>默认值：DEFAULT</p>
        :type AuthMode: str
        :param _SubAccountUin: <p>表示发起实例启动并取得该实例的账号 UIN</p>
        :type SubAccountUin: str
        """
        self._InstanceId = None
        self._ToolId = None
        self._ToolName = None
        self._Status = None
        self._Persistent = None
        self._TimeoutSeconds = None
        self._ExpiresAt = None
        self._StopReason = None
        self._CreateTime = None
        self._UpdateTime = None
        self._MountOptions = None
        self._CustomConfiguration = None
        self._ComputerConfiguration = None
        self._NetworkMode = None
        self._Metadata = None
        self._AuthMode = None
        self._SubAccountUin = None

    @property
    def InstanceId(self):
        r"""<p>沙箱实例唯一标识符</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def ToolId(self):
        r"""<p>所属沙箱工具 ID</p>
        :rtype: str
        """
        return self._ToolId

    @ToolId.setter
    def ToolId(self, ToolId):
        self._ToolId = ToolId

    @property
    def ToolName(self):
        r"""<p>所属沙箱工具名称</p>
        :rtype: str
        """
        return self._ToolName

    @ToolName.setter
    def ToolName(self, ToolName):
        self._ToolName = ToolName

    @property
    def Status(self):
        r"""<p>实例状态：STARTING（启动中）、RUNNING（运行中）、STOPPING（停止中）、STOPPED（已停止）、STOP_FAILED（停止失败）、FAILED（失败状态）、RESIZING（规格配置更新中）</p><p>枚举值：</p><ul><li>STARTING： 启动中</li><li>RUNNING： 运行中</li><li>STOPPING： 停止中</li><li>STOPPED： 已停止</li><li>STOP_FAILED： 停止失败</li><li>FAILED： 失败状态</li><li>RESIZING： 规格配置更新中</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Persistent(self):
        r"""<p>是否常驻实例</p>
        :rtype: bool
        """
        return self._Persistent

    @Persistent.setter
    def Persistent(self, Persistent):
        self._Persistent = Persistent

    @property
    def TimeoutSeconds(self):
        r"""<p>超时时间（秒），null 表示无超时设置</p>
        :rtype: int
        """
        return self._TimeoutSeconds

    @TimeoutSeconds.setter
    def TimeoutSeconds(self, TimeoutSeconds):
        self._TimeoutSeconds = TimeoutSeconds

    @property
    def ExpiresAt(self):
        r"""<p>过期时间（ISO 8601 格式），null 表示无过期时间</p>
        :rtype: str
        """
        return self._ExpiresAt

    @ExpiresAt.setter
    def ExpiresAt(self, ExpiresAt):
        self._ExpiresAt = ExpiresAt

    @property
    def StopReason(self):
        r"""<p>停止原因：manual（手动）、timeout（超时）、error（错误）、system（系统），仅在状态为 STOPPED、STOP_FAILED 或 FAILED 时有值。当 provider 停止失败时，状态为 STOP_FAILED，原因为 error</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def CreateTime(self):
        r"""<p>创建时间（ISO 8601 格式）</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间（ISO 8601 格式）</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def MountOptions(self):
        r"""<p>存储挂载选项</p>
        :rtype: list of MountOption
        """
        return self._MountOptions

    @MountOptions.setter
    def MountOptions(self, MountOptions):
        self._MountOptions = MountOptions

    @property
    def CustomConfiguration(self):
        r"""<p>沙箱实例自定义配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CustomConfigurationDetail`
        """
        return self._CustomConfiguration

    @CustomConfiguration.setter
    def CustomConfiguration(self, CustomConfiguration):
        self._CustomConfiguration = CustomConfiguration

    @property
    def ComputerConfiguration(self):
        r"""<p>桌面电脑环境类沙箱配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        """
        return self._ComputerConfiguration

    @ComputerConfiguration.setter
    def ComputerConfiguration(self, ComputerConfiguration):
        self._ComputerConfiguration = ComputerConfiguration

    @property
    def NetworkMode(self):
        r"""<p>网络模式</p><p>枚举值：</p><ul><li>PUBLIC： 公网访问</li><li>SANDBOX： 无网络</li><li>INTERNAL_SERVICE： 腾讯云内部公共服务</li></ul><p>可以覆盖工具级别的网络配置。但如果一个工具本身就不支持 VPC 网络，那么即便在实例设置里选了 VPC 模式，也是无效的</p>
        :rtype: str
        """
        return self._NetworkMode

    @NetworkMode.setter
    def NetworkMode(self, NetworkMode):
        self._NetworkMode = NetworkMode

    @property
    def Metadata(self):
        r"""<p>沙箱实例元数据</p>
        :rtype: list of MetadataVar
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata

    @property
    def AuthMode(self):
        r"""<p>沙箱访问认证模式</p><p>枚举值：</p><ul><li>DEFAULT： 默认，即 TOKEN 认证</li><li>TOKEN： Token认证，即所有端口访问都需携带TOKEN</li><li>NONE： 免认证，即所有端口访问无需携带TOKEN</li><li>PUBLIC： 公开模式，即ENVD管理端口（49983）访问需携带TOKEN，其他端口无需携带TOKEN</li></ul><p>默认值：DEFAULT</p>
        :rtype: str
        """
        return self._AuthMode

    @AuthMode.setter
    def AuthMode(self, AuthMode):
        self._AuthMode = AuthMode

    @property
    def SubAccountUin(self):
        r"""<p>表示发起实例启动并取得该实例的账号 UIN</p>
        :rtype: str
        """
        return self._SubAccountUin

    @SubAccountUin.setter
    def SubAccountUin(self, SubAccountUin):
        self._SubAccountUin = SubAccountUin


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._ToolId = params.get("ToolId")
        self._ToolName = params.get("ToolName")
        self._Status = params.get("Status")
        self._Persistent = params.get("Persistent")
        self._TimeoutSeconds = params.get("TimeoutSeconds")
        self._ExpiresAt = params.get("ExpiresAt")
        self._StopReason = params.get("StopReason")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        if params.get("MountOptions") is not None:
            self._MountOptions = []
            for item in params.get("MountOptions"):
                obj = MountOption()
                obj._deserialize(item)
                self._MountOptions.append(obj)
        if params.get("CustomConfiguration") is not None:
            self._CustomConfiguration = CustomConfigurationDetail()
            self._CustomConfiguration._deserialize(params.get("CustomConfiguration"))
        if params.get("ComputerConfiguration") is not None:
            self._ComputerConfiguration = ComputerConfiguration()
            self._ComputerConfiguration._deserialize(params.get("ComputerConfiguration"))
        self._NetworkMode = params.get("NetworkMode")
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = MetadataVar()
                obj._deserialize(item)
                self._Metadata.append(obj)
        self._AuthMode = params.get("AuthMode")
        self._SubAccountUin = params.get("SubAccountUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SandboxSnapshot(AbstractModel):
    r"""沙箱快照

    """

    def __init__(self):
        r"""
        :param _SnapshotId: <p>沙箱快照 ID</p>
        :type SnapshotId: str
        :param _SnapshotName: <p>沙箱快照名称</p>
        :type SnapshotName: str
        :param _SourceInstanceId: <p>源沙箱实例 ID，沙箱快照由其派生</p>
        :type SourceInstanceId: str
        :param _MemoryIncluded: <p>制作快照时是否包含内存状态</p>
        :type MemoryIncluded: bool
        :param _Status: <p>沙箱快照状态</p><p>枚举值：</p><ul><li>ACTIVE： 可用</li><li>DELETING： 删除中</li><li>DELETED： 已删除</li></ul>
        :type Status: str
        :param _StatusReason: <p>用于说明沙箱快照处于该状态的原因</p>
        :type StatusReason: str
        :param _Tags: <p>云资源标签</p>
        :type Tags: list of Tag
        :param _CreateTime: <p>创建时间</p><p>参数格式：ISO8601</p>
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间</p><p>参数格式：ISO8601</p>
        :type UpdateTime: str
        """
        self._SnapshotId = None
        self._SnapshotName = None
        self._SourceInstanceId = None
        self._MemoryIncluded = None
        self._Status = None
        self._StatusReason = None
        self._Tags = None
        self._CreateTime = None
        self._UpdateTime = None

    @property
    def SnapshotId(self):
        r"""<p>沙箱快照 ID</p>
        :rtype: str
        """
        return self._SnapshotId

    @SnapshotId.setter
    def SnapshotId(self, SnapshotId):
        self._SnapshotId = SnapshotId

    @property
    def SnapshotName(self):
        r"""<p>沙箱快照名称</p>
        :rtype: str
        """
        return self._SnapshotName

    @SnapshotName.setter
    def SnapshotName(self, SnapshotName):
        self._SnapshotName = SnapshotName

    @property
    def SourceInstanceId(self):
        r"""<p>源沙箱实例 ID，沙箱快照由其派生</p>
        :rtype: str
        """
        return self._SourceInstanceId

    @SourceInstanceId.setter
    def SourceInstanceId(self, SourceInstanceId):
        self._SourceInstanceId = SourceInstanceId

    @property
    def MemoryIncluded(self):
        r"""<p>制作快照时是否包含内存状态</p>
        :rtype: bool
        """
        return self._MemoryIncluded

    @MemoryIncluded.setter
    def MemoryIncluded(self, MemoryIncluded):
        self._MemoryIncluded = MemoryIncluded

    @property
    def Status(self):
        r"""<p>沙箱快照状态</p><p>枚举值：</p><ul><li>ACTIVE： 可用</li><li>DELETING： 删除中</li><li>DELETED： 已删除</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StatusReason(self):
        r"""<p>用于说明沙箱快照处于该状态的原因</p>
        :rtype: str
        """
        return self._StatusReason

    @StatusReason.setter
    def StatusReason(self, StatusReason):
        self._StatusReason = StatusReason

    @property
    def Tags(self):
        r"""<p>云资源标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def CreateTime(self):
        r"""<p>创建时间</p><p>参数格式：ISO8601</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间</p><p>参数格式：ISO8601</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime


    def _deserialize(self, params):
        self._SnapshotId = params.get("SnapshotId")
        self._SnapshotName = params.get("SnapshotName")
        self._SourceInstanceId = params.get("SourceInstanceId")
        self._MemoryIncluded = params.get("MemoryIncluded")
        self._Status = params.get("Status")
        self._StatusReason = params.get("StatusReason")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SandboxTool(AbstractModel):
    r"""沙箱工具结构体

    """

    def __init__(self):
        r"""
        :param _ToolId: <p>沙箱工具唯一标识符</p>
        :type ToolId: str
        :param _ToolName: <p>沙箱工具名称，长度 1-50 字符，支持中英文、数字、下划线。同一 AppId 下沙箱工具名称必须唯一</p>
        :type ToolName: str
        :param _ToolType: <p>沙箱工具类型，取值：browser（浏览器工具）、code-interpreter（代码解释器工具）、computer（计算机控制工具）、mobile（移动设备工具）</p>
        :type ToolType: str
        :param _Status: <p>沙箱工具状态，取值：CREATING（创建中）、ACTIVE（可用）、DELETING（删除中）、FAILED（失败）</p>
        :type Status: str
        :param _Description: <p>沙箱工具描述信息，最大长度 200 字符</p>
        :type Description: str
        :param _Persistent: <p>是否常驻沙箱</p>
        :type Persistent: bool
        :param _DefaultTimeoutSeconds: <p>默认超时时间，支持格式：5m、300s、1h 等，不指定则使用系统默认值（5 分钟）。最大 24 小时</p>
        :type DefaultTimeoutSeconds: int
        :param _NetworkConfiguration: <p>网络配置</p>
        :type NetworkConfiguration: :class:`tencentcloud.ags.v20250920.models.NetworkConfiguration`
        :param _Tags: <p>标签规格，包含资源标签绑定关系。用于为沙箱工具绑定标签，支持多种资源类型的标签绑定</p>
        :type Tags: list of Tag
        :param _CreateTime: <p>沙箱工具创建时间，格式：ISO8601</p>
        :type CreateTime: str
        :param _UpdateTime: <p>沙箱工具更新时间，格式：ISO8601</p>
        :type UpdateTime: str
        :param _RoleArn: <p>沙箱工具绑定角色ARN</p>
        :type RoleArn: str
        :param _StorageMounts: <p>沙箱工具中实例存储挂载配置</p>
        :type StorageMounts: list of StorageMount
        :param _CustomConfiguration: <p>沙箱工具自定义配置</p>
        :type CustomConfiguration: :class:`tencentcloud.ags.v20250920.models.CustomConfigurationDetail`
        :param _LogConfiguration: <p>沙箱工具日志推送相关配置</p>
        :type LogConfiguration: :class:`tencentcloud.ags.v20250920.models.LogConfiguration`
        :param _ComputerConfiguration: <p>桌面电脑环境类沙箱配置</p>
        :type ComputerConfiguration: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        :param _StatusReason: <p>用于说明沙箱工具处于该状态的原因</p>
        :type StatusReason: str
        """
        self._ToolId = None
        self._ToolName = None
        self._ToolType = None
        self._Status = None
        self._Description = None
        self._Persistent = None
        self._DefaultTimeoutSeconds = None
        self._NetworkConfiguration = None
        self._Tags = None
        self._CreateTime = None
        self._UpdateTime = None
        self._RoleArn = None
        self._StorageMounts = None
        self._CustomConfiguration = None
        self._LogConfiguration = None
        self._ComputerConfiguration = None
        self._StatusReason = None

    @property
    def ToolId(self):
        r"""<p>沙箱工具唯一标识符</p>
        :rtype: str
        """
        return self._ToolId

    @ToolId.setter
    def ToolId(self, ToolId):
        self._ToolId = ToolId

    @property
    def ToolName(self):
        r"""<p>沙箱工具名称，长度 1-50 字符，支持中英文、数字、下划线。同一 AppId 下沙箱工具名称必须唯一</p>
        :rtype: str
        """
        return self._ToolName

    @ToolName.setter
    def ToolName(self, ToolName):
        self._ToolName = ToolName

    @property
    def ToolType(self):
        r"""<p>沙箱工具类型，取值：browser（浏览器工具）、code-interpreter（代码解释器工具）、computer（计算机控制工具）、mobile（移动设备工具）</p>
        :rtype: str
        """
        return self._ToolType

    @ToolType.setter
    def ToolType(self, ToolType):
        self._ToolType = ToolType

    @property
    def Status(self):
        r"""<p>沙箱工具状态，取值：CREATING（创建中）、ACTIVE（可用）、DELETING（删除中）、FAILED（失败）</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Description(self):
        r"""<p>沙箱工具描述信息，最大长度 200 字符</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Persistent(self):
        r"""<p>是否常驻沙箱</p>
        :rtype: bool
        """
        return self._Persistent

    @Persistent.setter
    def Persistent(self, Persistent):
        self._Persistent = Persistent

    @property
    def DefaultTimeoutSeconds(self):
        r"""<p>默认超时时间，支持格式：5m、300s、1h 等，不指定则使用系统默认值（5 分钟）。最大 24 小时</p>
        :rtype: int
        """
        return self._DefaultTimeoutSeconds

    @DefaultTimeoutSeconds.setter
    def DefaultTimeoutSeconds(self, DefaultTimeoutSeconds):
        self._DefaultTimeoutSeconds = DefaultTimeoutSeconds

    @property
    def NetworkConfiguration(self):
        r"""<p>网络配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.NetworkConfiguration`
        """
        return self._NetworkConfiguration

    @NetworkConfiguration.setter
    def NetworkConfiguration(self, NetworkConfiguration):
        self._NetworkConfiguration = NetworkConfiguration

    @property
    def Tags(self):
        r"""<p>标签规格，包含资源标签绑定关系。用于为沙箱工具绑定标签，支持多种资源类型的标签绑定</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def CreateTime(self):
        r"""<p>沙箱工具创建时间，格式：ISO8601</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>沙箱工具更新时间，格式：ISO8601</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def RoleArn(self):
        r"""<p>沙箱工具绑定角色ARN</p>
        :rtype: str
        """
        return self._RoleArn

    @RoleArn.setter
    def RoleArn(self, RoleArn):
        self._RoleArn = RoleArn

    @property
    def StorageMounts(self):
        r"""<p>沙箱工具中实例存储挂载配置</p>
        :rtype: list of StorageMount
        """
        return self._StorageMounts

    @StorageMounts.setter
    def StorageMounts(self, StorageMounts):
        self._StorageMounts = StorageMounts

    @property
    def CustomConfiguration(self):
        r"""<p>沙箱工具自定义配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CustomConfigurationDetail`
        """
        return self._CustomConfiguration

    @CustomConfiguration.setter
    def CustomConfiguration(self, CustomConfiguration):
        self._CustomConfiguration = CustomConfiguration

    @property
    def LogConfiguration(self):
        r"""<p>沙箱工具日志推送相关配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.LogConfiguration`
        """
        return self._LogConfiguration

    @LogConfiguration.setter
    def LogConfiguration(self, LogConfiguration):
        self._LogConfiguration = LogConfiguration

    @property
    def ComputerConfiguration(self):
        r"""<p>桌面电脑环境类沙箱配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        """
        return self._ComputerConfiguration

    @ComputerConfiguration.setter
    def ComputerConfiguration(self, ComputerConfiguration):
        self._ComputerConfiguration = ComputerConfiguration

    @property
    def StatusReason(self):
        r"""<p>用于说明沙箱工具处于该状态的原因</p>
        :rtype: str
        """
        return self._StatusReason

    @StatusReason.setter
    def StatusReason(self, StatusReason):
        self._StatusReason = StatusReason


    def _deserialize(self, params):
        self._ToolId = params.get("ToolId")
        self._ToolName = params.get("ToolName")
        self._ToolType = params.get("ToolType")
        self._Status = params.get("Status")
        self._Description = params.get("Description")
        self._Persistent = params.get("Persistent")
        self._DefaultTimeoutSeconds = params.get("DefaultTimeoutSeconds")
        if params.get("NetworkConfiguration") is not None:
            self._NetworkConfiguration = NetworkConfiguration()
            self._NetworkConfiguration._deserialize(params.get("NetworkConfiguration"))
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._RoleArn = params.get("RoleArn")
        if params.get("StorageMounts") is not None:
            self._StorageMounts = []
            for item in params.get("StorageMounts"):
                obj = StorageMount()
                obj._deserialize(item)
                self._StorageMounts.append(obj)
        if params.get("CustomConfiguration") is not None:
            self._CustomConfiguration = CustomConfigurationDetail()
            self._CustomConfiguration._deserialize(params.get("CustomConfiguration"))
        if params.get("LogConfiguration") is not None:
            self._LogConfiguration = LogConfiguration()
            self._LogConfiguration._deserialize(params.get("LogConfiguration"))
        if params.get("ComputerConfiguration") is not None:
            self._ComputerConfiguration = ComputerConfiguration()
            self._ComputerConfiguration._deserialize(params.get("ComputerConfiguration"))
        self._StatusReason = params.get("StatusReason")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ScalingConfiguration(AbstractModel):
    r"""Deployment 活跃容量配置

    """

    def __init__(self):
        r"""
        :param _MinInstanceCount: <p>活跃 Sandbox Instance 下限，必须大于等于 0。</p>
        :type MinInstanceCount: int
        :param _MaxInstanceCount: <p>活跃 Sandbox Instance 上限，必须大于等于 1，并且不小于 MinInstanceCount。</p>
        :type MaxInstanceCount: int
        :param _MaxInstanceRequestConcurrency: <p>每个活跃 Sandbox Instance 同时持有的 Deployment 请求或连接 Lease 上限，必须大于等于 1。</p>
        :type MaxInstanceRequestConcurrency: int
        """
        self._MinInstanceCount = None
        self._MaxInstanceCount = None
        self._MaxInstanceRequestConcurrency = None

    @property
    def MinInstanceCount(self):
        r"""<p>活跃 Sandbox Instance 下限，必须大于等于 0。</p>
        :rtype: int
        """
        return self._MinInstanceCount

    @MinInstanceCount.setter
    def MinInstanceCount(self, MinInstanceCount):
        self._MinInstanceCount = MinInstanceCount

    @property
    def MaxInstanceCount(self):
        r"""<p>活跃 Sandbox Instance 上限，必须大于等于 1，并且不小于 MinInstanceCount。</p>
        :rtype: int
        """
        return self._MaxInstanceCount

    @MaxInstanceCount.setter
    def MaxInstanceCount(self, MaxInstanceCount):
        self._MaxInstanceCount = MaxInstanceCount

    @property
    def MaxInstanceRequestConcurrency(self):
        r"""<p>每个活跃 Sandbox Instance 同时持有的 Deployment 请求或连接 Lease 上限，必须大于等于 1。</p>
        :rtype: int
        """
        return self._MaxInstanceRequestConcurrency

    @MaxInstanceRequestConcurrency.setter
    def MaxInstanceRequestConcurrency(self, MaxInstanceRequestConcurrency):
        self._MaxInstanceRequestConcurrency = MaxInstanceRequestConcurrency


    def _deserialize(self, params):
        self._MinInstanceCount = params.get("MinInstanceCount")
        self._MaxInstanceCount = params.get("MaxInstanceCount")
        self._MaxInstanceRequestConcurrency = params.get("MaxInstanceRequestConcurrency")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SecurityContext(AbstractModel):
    r"""SecurityContext 包含将应用于容器的安全配置。

    """

    def __init__(self):
        r"""
        :param _Privileged: <p>是否开启特权</p><p>默认值：true</p>
        :type Privileged: bool
        :param _Capabilities: <p>Capabilities 指的是可以添加到正在运行的容器中或从中移除的 POSIX capabilities。</p>
        :type Capabilities: :class:`tencentcloud.ags.v20250920.models.Capabilities`
        """
        self._Privileged = None
        self._Capabilities = None

    @property
    def Privileged(self):
        r"""<p>是否开启特权</p><p>默认值：true</p>
        :rtype: bool
        """
        return self._Privileged

    @Privileged.setter
    def Privileged(self, Privileged):
        self._Privileged = Privileged

    @property
    def Capabilities(self):
        r"""<p>Capabilities 指的是可以添加到正在运行的容器中或从中移除的 POSIX capabilities。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.Capabilities`
        """
        return self._Capabilities

    @Capabilities.setter
    def Capabilities(self, Capabilities):
        self._Capabilities = Capabilities


    def _deserialize(self, params):
        self._Privileged = params.get("Privileged")
        if params.get("Capabilities") is not None:
            self._Capabilities = Capabilities()
            self._Capabilities._deserialize(params.get("Capabilities"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionInfo(AbstractModel):
    r"""会话信息

    """

    def __init__(self):
        r"""
        :param _SessionId: <p>会话 ID。</p>
        :type SessionId: str
        :param _SpaceId: <p>会话所属空间 ID。</p>
        :type SpaceId: str
        :param _State: <p>Session 快照状态</p>
        :type State: :class:`tencentcloud.ags.v20250920.models.SessionState`
        :param _Metadata: <p>会话元数据，以键值对数组形式表示。每个元素包含 Metadata 名称和对应值，最多支持 64 项。</p>
        :type Metadata: list of MetadataVar
        :param _AgentId: <p>Agent ID。</p>
        :type AgentId: str
        :param _UserId: <p>用户 ID。</p>
        :type UserId: str
        :param _Title: <p>会话标题。</p>
        :type Title: str
        :param _EventCount: <p>事件数量。</p>
        :type EventCount: int
        :param _CreateTime: <p>创建时间。</p>
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间。</p>
        :type UpdateTime: str
        """
        self._SessionId = None
        self._SpaceId = None
        self._State = None
        self._Metadata = None
        self._AgentId = None
        self._UserId = None
        self._Title = None
        self._EventCount = None
        self._CreateTime = None
        self._UpdateTime = None

    @property
    def SessionId(self):
        r"""<p>会话 ID。</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def SpaceId(self):
        r"""<p>会话所属空间 ID。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def State(self):
        r"""<p>Session 快照状态</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SessionState`
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def Metadata(self):
        r"""<p>会话元数据，以键值对数组形式表示。每个元素包含 Metadata 名称和对应值，最多支持 64 项。</p>
        :rtype: list of MetadataVar
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata

    @property
    def AgentId(self):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        r"""<p>Agent ID。</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        warnings.warn("parameter `AgentId` is deprecated", DeprecationWarning) 

        self._AgentId = AgentId

    @property
    def UserId(self):
        r"""<p>用户 ID。</p>
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId

    @property
    def Title(self):
        r"""<p>会话标题。</p>
        :rtype: str
        """
        return self._Title

    @Title.setter
    def Title(self, Title):
        self._Title = Title

    @property
    def EventCount(self):
        r"""<p>事件数量。</p>
        :rtype: int
        """
        return self._EventCount

    @EventCount.setter
    def EventCount(self, EventCount):
        self._EventCount = EventCount

    @property
    def CreateTime(self):
        r"""<p>创建时间。</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间。</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._SpaceId = params.get("SpaceId")
        if params.get("State") is not None:
            self._State = SessionState()
            self._State._deserialize(params.get("State"))
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = MetadataVar()
                obj._deserialize(item)
                self._Metadata.append(obj)
        self._AgentId = params.get("AgentId")
        self._UserId = params.get("UserId")
        self._Title = params.get("Title")
        self._EventCount = params.get("EventCount")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionSpaceInfo(AbstractModel):
    r"""描述会话空间的完整信息。会话空间是用户状态、会话和事件的上级资源及隔离边界，同一个会话只能属于一个会话空间。

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>会话空间唯一标识，由服务端生成，最大长度为 128 个字符。调用方不应自行构造或解析。</p>
        :type SpaceId: str
        :param _Name: <p>会话空间名称，用于标识会话空间的业务用途，最大长度为 128 个字符。</p>
        :type Name: str
        :param _Description: <p>会话空间描述，用于说明业务用途和使用范围，最大长度为 512 个字符。为空时该字段可能不返回</p>
        :type Description: str
        :param _Status: <p>会话空间当前状态。</p><p>枚举值：</p><ul><li>Active： 正常可用</li><li>Deleting： 正在删除</li></ul>
        :type Status: str
        :param _Default: <p>是否为系统默认会话空间。true 表示默认会话空间，false 表示普通会话空间。默认会话空间不允许删除。</p>
        :type Default: bool
        :param _CreateTime: <p>会话空间创建时间，采用 ISO 8601/RFC 3339 格式。</p>
        :type CreateTime: str
        :param _UpdateTime: <p>会话空间最后更新时间，采用 ISO 8601/RFC 3339 格式。</p>
        :type UpdateTime: str
        """
        self._SpaceId = None
        self._Name = None
        self._Description = None
        self._Status = None
        self._Default = None
        self._CreateTime = None
        self._UpdateTime = None

    @property
    def SpaceId(self):
        r"""<p>会话空间唯一标识，由服务端生成，最大长度为 128 个字符。调用方不应自行构造或解析。</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def Name(self):
        r"""<p>会话空间名称，用于标识会话空间的业务用途，最大长度为 128 个字符。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>会话空间描述，用于说明业务用途和使用范围，最大长度为 512 个字符。为空时该字段可能不返回</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Status(self):
        r"""<p>会话空间当前状态。</p><p>枚举值：</p><ul><li>Active： 正常可用</li><li>Deleting： 正在删除</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Default(self):
        r"""<p>是否为系统默认会话空间。true 表示默认会话空间，false 表示普通会话空间。默认会话空间不允许删除。</p>
        :rtype: bool
        """
        return self._Default

    @Default.setter
    def Default(self, Default):
        self._Default = Default

    @property
    def CreateTime(self):
        r"""<p>会话空间创建时间，采用 ISO 8601/RFC 3339 格式。</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>会话空间最后更新时间，采用 ISO 8601/RFC 3339 格式。</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._Status = params.get("Status")
        self._Default = params.get("Default")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionState(AbstractModel):
    r"""Session 快照状态

    """

    def __init__(self):
        r"""
        :param _CustomState: <p>自定义状态 JSON 对象字符串</p>
        :type CustomState: str
        """
        self._CustomState = None

    @property
    def CustomState(self):
        r"""<p>自定义状态 JSON 对象字符串</p>
        :rtype: str
        """
        return self._CustomState

    @CustomState.setter
    def CustomState(self, CustomState):
        self._CustomState = CustomState


    def _deserialize(self, params):
        self._CustomState = params.get("CustomState")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StartSandboxInstanceRequest(AbstractModel):
    r"""StartSandboxInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ToolId: <p>沙箱工具 ID，与 ToolName 至少有一个要填</p>
        :type ToolId: str
        :param _ToolName: <p>沙箱工具名称，与 ToolId 至少有一个要填</p>
        :type ToolName: str
        :param _SourceInstanceId: <p>待克隆的源沙箱 ID</p>
        :type SourceInstanceId: str
        :param _SnapshotId: <p>待启动的沙箱快照 ID</p>
        :type SnapshotId: str
        :param _Timeout: <p>超时时间，超过这个时间就自动回收实例。支持格式：5m、300s、1h 等，默认 5m。最小 30s，最大 24h</p>
        :type Timeout: str
        :param _ClientToken: <p>幂等性 Token，长度不超过 64 字符</p>
        :type ClientToken: str
        :param _MountOptions: <p>沙箱实例存储挂载配置</p>
        :type MountOptions: list of MountOption
        :param _CustomConfiguration: <p>沙箱实例自定义配置</p>
        :type CustomConfiguration: :class:`tencentcloud.ags.v20250920.models.CustomConfiguration`
        :param _AuthMode: <p>沙箱访问认证模式</p><p>枚举值：</p><ul><li>DEFAULT： 默认，即TOKEN认证</li><li>TOKEN： Token认证，即所有端口访问都需携带Token</li><li>NONE： 免认证，即所有端口访问无需携带Token</li><li>PUBLIC： 公开模式，即ENVD管理端口（49983）访问需携带Token，其他端口无需携带Token</li></ul><p>默认值：DEFAULT</p>
        :type AuthMode: str
        :param _Metadata: <p>沙箱元数据</p>
        :type Metadata: list of MetadataVar
        :param _StorageMounts: <p>启动沙箱实例时追加挂载规则，仅支持 volume、cfs、cos、image</p>
        :type StorageMounts: list of StorageMount
        :param _StartMode: <p>实例启动模式。DEFAULT：使用原有同步创建流程，为默认值；WAIT_UNTIL_HEALTHY：使用持久化后台创建流程，受理后可能返回 STARTING，需查询实例状态确认最终结果，当前仅支持WAA沙箱和GPU沙箱。</p>
        :type StartMode: str
        :param _ComputerConfiguration: <p>桌面电脑环境类沙箱配置</p>
        :type ComputerConfiguration: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        :param _QuotaGroupId: <p>指定配额组</p>
        :type QuotaGroupId: str
        """
        self._ToolId = None
        self._ToolName = None
        self._SourceInstanceId = None
        self._SnapshotId = None
        self._Timeout = None
        self._ClientToken = None
        self._MountOptions = None
        self._CustomConfiguration = None
        self._AuthMode = None
        self._Metadata = None
        self._StorageMounts = None
        self._StartMode = None
        self._ComputerConfiguration = None
        self._QuotaGroupId = None

    @property
    def ToolId(self):
        r"""<p>沙箱工具 ID，与 ToolName 至少有一个要填</p>
        :rtype: str
        """
        return self._ToolId

    @ToolId.setter
    def ToolId(self, ToolId):
        self._ToolId = ToolId

    @property
    def ToolName(self):
        r"""<p>沙箱工具名称，与 ToolId 至少有一个要填</p>
        :rtype: str
        """
        return self._ToolName

    @ToolName.setter
    def ToolName(self, ToolName):
        self._ToolName = ToolName

    @property
    def SourceInstanceId(self):
        r"""<p>待克隆的源沙箱 ID</p>
        :rtype: str
        """
        return self._SourceInstanceId

    @SourceInstanceId.setter
    def SourceInstanceId(self, SourceInstanceId):
        self._SourceInstanceId = SourceInstanceId

    @property
    def SnapshotId(self):
        r"""<p>待启动的沙箱快照 ID</p>
        :rtype: str
        """
        return self._SnapshotId

    @SnapshotId.setter
    def SnapshotId(self, SnapshotId):
        self._SnapshotId = SnapshotId

    @property
    def Timeout(self):
        r"""<p>超时时间，超过这个时间就自动回收实例。支持格式：5m、300s、1h 等，默认 5m。最小 30s，最大 24h</p>
        :rtype: str
        """
        return self._Timeout

    @Timeout.setter
    def Timeout(self, Timeout):
        self._Timeout = Timeout

    @property
    def ClientToken(self):
        r"""<p>幂等性 Token，长度不超过 64 字符</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken

    @property
    def MountOptions(self):
        r"""<p>沙箱实例存储挂载配置</p>
        :rtype: list of MountOption
        """
        return self._MountOptions

    @MountOptions.setter
    def MountOptions(self, MountOptions):
        self._MountOptions = MountOptions

    @property
    def CustomConfiguration(self):
        r"""<p>沙箱实例自定义配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CustomConfiguration`
        """
        return self._CustomConfiguration

    @CustomConfiguration.setter
    def CustomConfiguration(self, CustomConfiguration):
        self._CustomConfiguration = CustomConfiguration

    @property
    def AuthMode(self):
        r"""<p>沙箱访问认证模式</p><p>枚举值：</p><ul><li>DEFAULT： 默认，即TOKEN认证</li><li>TOKEN： Token认证，即所有端口访问都需携带Token</li><li>NONE： 免认证，即所有端口访问无需携带Token</li><li>PUBLIC： 公开模式，即ENVD管理端口（49983）访问需携带Token，其他端口无需携带Token</li></ul><p>默认值：DEFAULT</p>
        :rtype: str
        """
        return self._AuthMode

    @AuthMode.setter
    def AuthMode(self, AuthMode):
        self._AuthMode = AuthMode

    @property
    def Metadata(self):
        r"""<p>沙箱元数据</p>
        :rtype: list of MetadataVar
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata

    @property
    def StorageMounts(self):
        r"""<p>启动沙箱实例时追加挂载规则，仅支持 volume、cfs、cos、image</p>
        :rtype: list of StorageMount
        """
        return self._StorageMounts

    @StorageMounts.setter
    def StorageMounts(self, StorageMounts):
        self._StorageMounts = StorageMounts

    @property
    def StartMode(self):
        r"""<p>实例启动模式。DEFAULT：使用原有同步创建流程，为默认值；WAIT_UNTIL_HEALTHY：使用持久化后台创建流程，受理后可能返回 STARTING，需查询实例状态确认最终结果，当前仅支持WAA沙箱和GPU沙箱。</p>
        :rtype: str
        """
        return self._StartMode

    @StartMode.setter
    def StartMode(self, StartMode):
        self._StartMode = StartMode

    @property
    def ComputerConfiguration(self):
        r"""<p>桌面电脑环境类沙箱配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        """
        return self._ComputerConfiguration

    @ComputerConfiguration.setter
    def ComputerConfiguration(self, ComputerConfiguration):
        self._ComputerConfiguration = ComputerConfiguration

    @property
    def QuotaGroupId(self):
        r"""<p>指定配额组</p>
        :rtype: str
        """
        return self._QuotaGroupId

    @QuotaGroupId.setter
    def QuotaGroupId(self, QuotaGroupId):
        self._QuotaGroupId = QuotaGroupId


    def _deserialize(self, params):
        self._ToolId = params.get("ToolId")
        self._ToolName = params.get("ToolName")
        self._SourceInstanceId = params.get("SourceInstanceId")
        self._SnapshotId = params.get("SnapshotId")
        self._Timeout = params.get("Timeout")
        self._ClientToken = params.get("ClientToken")
        if params.get("MountOptions") is not None:
            self._MountOptions = []
            for item in params.get("MountOptions"):
                obj = MountOption()
                obj._deserialize(item)
                self._MountOptions.append(obj)
        if params.get("CustomConfiguration") is not None:
            self._CustomConfiguration = CustomConfiguration()
            self._CustomConfiguration._deserialize(params.get("CustomConfiguration"))
        self._AuthMode = params.get("AuthMode")
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = MetadataVar()
                obj._deserialize(item)
                self._Metadata.append(obj)
        if params.get("StorageMounts") is not None:
            self._StorageMounts = []
            for item in params.get("StorageMounts"):
                obj = StorageMount()
                obj._deserialize(item)
                self._StorageMounts.append(obj)
        self._StartMode = params.get("StartMode")
        if params.get("ComputerConfiguration") is not None:
            self._ComputerConfiguration = ComputerConfiguration()
            self._ComputerConfiguration._deserialize(params.get("ComputerConfiguration"))
        self._QuotaGroupId = params.get("QuotaGroupId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StartSandboxInstanceResponse(AbstractModel):
    r"""StartSandboxInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Instance: <p>创建的沙箱实例完整信息</p>
        :type Instance: :class:`tencentcloud.ags.v20250920.models.SandboxInstance`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Instance = None
        self._RequestId = None

    @property
    def Instance(self):
        r"""<p>创建的沙箱实例完整信息</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.SandboxInstance`
        """
        return self._Instance

    @Instance.setter
    def Instance(self, Instance):
        self._Instance = Instance

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Instance") is not None:
            self._Instance = SandboxInstance()
            self._Instance._deserialize(params.get("Instance"))
        self._RequestId = params.get("RequestId")


class StopSandboxInstanceRequest(AbstractModel):
    r"""StopSandboxInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 沙箱实例ID
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""沙箱实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StopSandboxInstanceResponse(AbstractModel):
    r"""StopSandboxInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class Storage(AbstractModel):
    r"""Volume 真实存储信息；Cos、Cfs 等类型字段必须且只能设置一个

    """

    def __init__(self):
        r"""
        :param _Cos: <p>真实 COS 存储来源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Cos: :class:`tencentcloud.ags.v20250920.models.CosSource`
        :param _Cfs: <p>真实 CFS 存储来源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Cfs: :class:`tencentcloud.ags.v20250920.models.CfsSource`
        :param _AgentCbs: <p>AgentCBS 配置</p>
        :type AgentCbs: :class:`tencentcloud.ags.v20250920.models.AgentCbsSource`
        """
        self._Cos = None
        self._Cfs = None
        self._AgentCbs = None

    @property
    def Cos(self):
        r"""<p>真实 COS 存储来源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.CosSource`
        """
        return self._Cos

    @Cos.setter
    def Cos(self, Cos):
        self._Cos = Cos

    @property
    def Cfs(self):
        r"""<p>真实 CFS 存储来源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.CfsSource`
        """
        return self._Cfs

    @Cfs.setter
    def Cfs(self, Cfs):
        self._Cfs = Cfs

    @property
    def AgentCbs(self):
        r"""<p>AgentCBS 配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AgentCbsSource`
        """
        return self._AgentCbs

    @AgentCbs.setter
    def AgentCbs(self, AgentCbs):
        self._AgentCbs = AgentCbs


    def _deserialize(self, params):
        if params.get("Cos") is not None:
            self._Cos = CosSource()
            self._Cos._deserialize(params.get("Cos"))
        if params.get("Cfs") is not None:
            self._Cfs = CfsSource()
            self._Cfs._deserialize(params.get("Cfs"))
        if params.get("AgentCbs") is not None:
            self._AgentCbs = AgentCbsSource()
            self._AgentCbs._deserialize(params.get("AgentCbs"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StorageMount(AbstractModel):
    r"""沙箱工具中实例存储挂载配置

    """

    def __init__(self):
        r"""
        :param _Name: <p>存储挂载配置名称</p>
        :type Name: str
        :param _StorageSource: <p>存储配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageSource: :class:`tencentcloud.ags.v20250920.models.StorageSource`
        :param _MountPath: <p>沙箱实例本地挂载路径</p>
        :type MountPath: str
        :param _ReadOnly: <p>存储挂载读写权限配置，默认为false</p>
        :type ReadOnly: bool
        :param _Volume: <p>Volume的引用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Volume: :class:`tencentcloud.ags.v20250920.models.VolumeRef`
        :param _VolumeTemplate: <p>VolumeTemplate 的引用以及派生规则</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeTemplate: :class:`tencentcloud.ags.v20250920.models.VolumeTemplateRef`
        """
        self._Name = None
        self._StorageSource = None
        self._MountPath = None
        self._ReadOnly = None
        self._Volume = None
        self._VolumeTemplate = None

    @property
    def Name(self):
        r"""<p>存储挂载配置名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def StorageSource(self):
        r"""<p>存储配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.StorageSource`
        """
        return self._StorageSource

    @StorageSource.setter
    def StorageSource(self, StorageSource):
        self._StorageSource = StorageSource

    @property
    def MountPath(self):
        r"""<p>沙箱实例本地挂载路径</p>
        :rtype: str
        """
        return self._MountPath

    @MountPath.setter
    def MountPath(self, MountPath):
        self._MountPath = MountPath

    @property
    def ReadOnly(self):
        r"""<p>存储挂载读写权限配置，默认为false</p>
        :rtype: bool
        """
        return self._ReadOnly

    @ReadOnly.setter
    def ReadOnly(self, ReadOnly):
        self._ReadOnly = ReadOnly

    @property
    def Volume(self):
        r"""<p>Volume的引用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.VolumeRef`
        """
        return self._Volume

    @Volume.setter
    def Volume(self, Volume):
        self._Volume = Volume

    @property
    def VolumeTemplate(self):
        r"""<p>VolumeTemplate 的引用以及派生规则</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.VolumeTemplateRef`
        """
        return self._VolumeTemplate

    @VolumeTemplate.setter
    def VolumeTemplate(self, VolumeTemplate):
        self._VolumeTemplate = VolumeTemplate


    def _deserialize(self, params):
        self._Name = params.get("Name")
        if params.get("StorageSource") is not None:
            self._StorageSource = StorageSource()
            self._StorageSource._deserialize(params.get("StorageSource"))
        self._MountPath = params.get("MountPath")
        self._ReadOnly = params.get("ReadOnly")
        if params.get("Volume") is not None:
            self._Volume = VolumeRef()
            self._Volume._deserialize(params.get("Volume"))
        if params.get("VolumeTemplate") is not None:
            self._VolumeTemplate = VolumeTemplateRef()
            self._VolumeTemplate._deserialize(params.get("VolumeTemplate"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StorageSource(AbstractModel):
    r"""挂载存储配置

    """

    def __init__(self):
        r"""
        :param _Cos: <p>对象存储桶配置</p>
        :type Cos: :class:`tencentcloud.ags.v20250920.models.CosStorageSource`
        :param _Image: <p>镜像卷配置</p>
        :type Image: :class:`tencentcloud.ags.v20250920.models.ImageStorageSource`
        :param _Cfs: <p>文件存储配置</p>
        :type Cfs: :class:`tencentcloud.ags.v20250920.models.CfsStorageSource`
        :param _AgentBucket: <p>AgentBucket 存储配置</p>
        :type AgentBucket: :class:`tencentcloud.ags.v20250920.models.AgentBucketStorageSource`
        """
        self._Cos = None
        self._Image = None
        self._Cfs = None
        self._AgentBucket = None

    @property
    def Cos(self):
        r"""<p>对象存储桶配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CosStorageSource`
        """
        return self._Cos

    @Cos.setter
    def Cos(self, Cos):
        self._Cos = Cos

    @property
    def Image(self):
        r"""<p>镜像卷配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ImageStorageSource`
        """
        return self._Image

    @Image.setter
    def Image(self, Image):
        self._Image = Image

    @property
    def Cfs(self):
        r"""<p>文件存储配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CfsStorageSource`
        """
        return self._Cfs

    @Cfs.setter
    def Cfs(self, Cfs):
        self._Cfs = Cfs

    @property
    def AgentBucket(self):
        r"""<p>AgentBucket 存储配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AgentBucketStorageSource`
        """
        return self._AgentBucket

    @AgentBucket.setter
    def AgentBucket(self, AgentBucket):
        self._AgentBucket = AgentBucket


    def _deserialize(self, params):
        if params.get("Cos") is not None:
            self._Cos = CosStorageSource()
            self._Cos._deserialize(params.get("Cos"))
        if params.get("Image") is not None:
            self._Image = ImageStorageSource()
            self._Image._deserialize(params.get("Image"))
        if params.get("Cfs") is not None:
            self._Cfs = CfsStorageSource()
            self._Cfs._deserialize(params.get("Cfs"))
        if params.get("AgentBucket") is not None:
            self._AgentBucket = AgentBucketStorageSource()
            self._AgentBucket._deserialize(params.get("AgentBucket"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StorageSpec(AbstractModel):
    r"""VolumeTemplate 存储规格；Cos、Cfs 等类型字段必须且只能设置一个

    """

    def __init__(self):
        r"""
        :param _Cos: <p>COS 模板存储规格。</p><p>入参限制：StorageType 为 Cos 时使用，与 Cfs、AgentCbs 互斥。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Cos: :class:`tencentcloud.ags.v20250920.models.CosSpec`
        :param _Cfs: <p>CFS 模板存储规格。</p><p>入参限制：StorageType 为 Cfs 时使用，与 Cos、AgentCbs 互斥。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Cfs: :class:`tencentcloud.ags.v20250920.models.CfsSpec`
        :param _AgentCbs: <p>AgentCBS 模板存储规格。</p><p>入参限制：StorageType 为 AgentCbs 时使用，与 Cos、Cfs 互斥。</p>
        :type AgentCbs: :class:`tencentcloud.ags.v20250920.models.AgentCbsSpec`
        """
        self._Cos = None
        self._Cfs = None
        self._AgentCbs = None

    @property
    def Cos(self):
        r"""<p>COS 模板存储规格。</p><p>入参限制：StorageType 为 Cos 时使用，与 Cfs、AgentCbs 互斥。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.CosSpec`
        """
        return self._Cos

    @Cos.setter
    def Cos(self, Cos):
        self._Cos = Cos

    @property
    def Cfs(self):
        r"""<p>CFS 模板存储规格。</p><p>入参限制：StorageType 为 Cfs 时使用，与 Cos、AgentCbs 互斥。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.CfsSpec`
        """
        return self._Cfs

    @Cfs.setter
    def Cfs(self, Cfs):
        self._Cfs = Cfs

    @property
    def AgentCbs(self):
        r"""<p>AgentCBS 模板存储规格。</p><p>入参限制：StorageType 为 AgentCbs 时使用，与 Cos、Cfs 互斥。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.AgentCbsSpec`
        """
        return self._AgentCbs

    @AgentCbs.setter
    def AgentCbs(self, AgentCbs):
        self._AgentCbs = AgentCbs


    def _deserialize(self, params):
        if params.get("Cos") is not None:
            self._Cos = CosSpec()
            self._Cos._deserialize(params.get("Cos"))
        if params.get("Cfs") is not None:
            self._Cfs = CfsSpec()
            self._Cfs._deserialize(params.get("Cfs"))
        if params.get("AgentCbs") is not None:
            self._AgentCbs = AgentCbsSpec()
            self._AgentCbs._deserialize(params.get("AgentCbs"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SyncRegistryRecordRequest(AbstractModel):
    r"""SyncRegistryRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>父 Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _VersionId: <p>可选。指定要同步的目标 Version；与 Label 互斥；均省略时使用 Stable。</p>
        :type VersionId: str
        :param _Label: <p>可选。指定要同步的目标 Label；与 VersionId 互斥；均省略时使用 Stable。Label 在请求开始时只解析一次。</p>
        :type Label: str
        :param _ChangeLog: <p>可选，最大 4096 字符。若同步创建新 Version，将写入新 Version 的 ChangeLog；省略时保存为空。</p>
        :type ChangeLog: str
        """
        self._RegistryId = None
        self._RecordId = None
        self._VersionId = None
        self._Label = None
        self._ChangeLog = None

    @property
    def RegistryId(self):
        r"""<p>父 Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def VersionId(self):
        r"""<p>可选。指定要同步的目标 Version；与 Label 互斥；均省略时使用 Stable。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Label(self):
        r"""<p>可选。指定要同步的目标 Label；与 VersionId 互斥；均省略时使用 Stable。Label 在请求开始时只解析一次。</p>
        :rtype: str
        """
        return self._Label

    @Label.setter
    def Label(self, Label):
        self._Label = Label

    @property
    def ChangeLog(self):
        r"""<p>可选，最大 4096 字符。若同步创建新 Version，将写入新 Version 的 ChangeLog；省略时保存为空。</p>
        :rtype: str
        """
        return self._ChangeLog

    @ChangeLog.setter
    def ChangeLog(self, ChangeLog):
        self._ChangeLog = ChangeLog


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._VersionId = params.get("VersionId")
        self._Label = params.get("Label")
        self._ChangeLog = params.get("ChangeLog")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SyncRegistryRecordResponse(AbstractModel):
    r"""SyncRegistryRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SyncStatus: <p>同步结果：UNCHANGED（远端无变化）/ VERSION_CREATED（远端有变化，已生成新 Version）/ FAILED（同步失败）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SyncStatus: str
        :param _ResolvedVersionId: <p>作为同步来源解析出的 Version ID（可能由 Label 解析而来）；不为空。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResolvedVersionId: str
        :param _CreatedVersion: <p>SyncStatus=VERSION_CREATED 时返回：本次新建的 Version。</p>
        :type CreatedVersion: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        :param _Record: <p>SyncStatus=VERSION_CREATED 时返回：同步后的最新 Record。</p>
        :type Record: :class:`tencentcloud.ags.v20250920.models.CloudRecord`
        :param _LastSyncTime: <p>最后一次同步时间，ISO 8601 UTC。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LastSyncTime: str
        :param _ErrorCode: <p>失败错误码；SyncStatus=FAILED 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorCode: str
        :param _ErrorMessage: <p>失败错误信息；SyncStatus=FAILED 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorMessage: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SyncStatus = None
        self._ResolvedVersionId = None
        self._CreatedVersion = None
        self._Record = None
        self._LastSyncTime = None
        self._ErrorCode = None
        self._ErrorMessage = None
        self._RequestId = None

    @property
    def SyncStatus(self):
        r"""<p>同步结果：UNCHANGED（远端无变化）/ VERSION_CREATED（远端有变化，已生成新 Version）/ FAILED（同步失败）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SyncStatus

    @SyncStatus.setter
    def SyncStatus(self, SyncStatus):
        self._SyncStatus = SyncStatus

    @property
    def ResolvedVersionId(self):
        r"""<p>作为同步来源解析出的 Version ID（可能由 Label 解析而来）；不为空。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ResolvedVersionId

    @ResolvedVersionId.setter
    def ResolvedVersionId(self, ResolvedVersionId):
        self._ResolvedVersionId = ResolvedVersionId

    @property
    def CreatedVersion(self):
        r"""<p>SyncStatus=VERSION_CREATED 时返回：本次新建的 Version。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        """
        return self._CreatedVersion

    @CreatedVersion.setter
    def CreatedVersion(self, CreatedVersion):
        self._CreatedVersion = CreatedVersion

    @property
    def Record(self):
        r"""<p>SyncStatus=VERSION_CREATED 时返回：同步后的最新 Record。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecord`
        """
        return self._Record

    @Record.setter
    def Record(self, Record):
        self._Record = Record

    @property
    def LastSyncTime(self):
        r"""<p>最后一次同步时间，ISO 8601 UTC。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LastSyncTime

    @LastSyncTime.setter
    def LastSyncTime(self, LastSyncTime):
        self._LastSyncTime = LastSyncTime

    @property
    def ErrorCode(self):
        r"""<p>失败错误码；SyncStatus=FAILED 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ErrorCode

    @ErrorCode.setter
    def ErrorCode(self, ErrorCode):
        self._ErrorCode = ErrorCode

    @property
    def ErrorMessage(self):
        r"""<p>失败错误信息；SyncStatus=FAILED 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ErrorMessage

    @ErrorMessage.setter
    def ErrorMessage(self, ErrorMessage):
        self._ErrorMessage = ErrorMessage

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SyncStatus = params.get("SyncStatus")
        self._ResolvedVersionId = params.get("ResolvedVersionId")
        if params.get("CreatedVersion") is not None:
            self._CreatedVersion = CloudRecordVersion()
            self._CreatedVersion._deserialize(params.get("CreatedVersion"))
        if params.get("Record") is not None:
            self._Record = CloudRecord()
            self._Record._deserialize(params.get("Record"))
        self._LastSyncTime = params.get("LastSyncTime")
        self._ErrorCode = params.get("ErrorCode")
        self._ErrorMessage = params.get("ErrorMessage")
        self._RequestId = params.get("RequestId")


class Tag(AbstractModel):
    r"""标签

    """

    def __init__(self):
        r"""
        :param _Key: 标签键
        :type Key: str
        :param _Value: 标签值
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""标签键
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""标签值
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdatePreCacheImageCleanupPolicyRequest(AbstractModel):
    r"""UpdatePreCacheImageCleanupPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CleanupPolicyId: <p>清理策略ID</p>
        :type CleanupPolicyId: str
        :param _Name: <p>清理策略名</p>
        :type Name: str
        :param _RegistryHost: <p>镜像仓库地址</p><p>入参限制：精准匹配，不传或空串表示不限，最多 255 字符</p>
        :type RegistryHost: str
        :param _RepoPattern: <p>镜像仓库名</p><p>入参限制：正则匹配，最多 256 字符，编译后指令数不超过 128，账号全部启用策略合计不超过 1280。不传或空串表示全部 Repo。</p>
        :type RepoPattern: str
        :param _IdleTTL: <p>闲置过期时间</p><p>参数格式：正数 m/h/d</p>
        :type IdleTTL: str
        :param _Enabled: <p>策略启用配置</p><p>枚举值：</p><ul><li>true： 启用策略</li><li>false： 禁用策略</li></ul><p>默认值：true</p>
        :type Enabled: bool
        """
        self._CleanupPolicyId = None
        self._Name = None
        self._RegistryHost = None
        self._RepoPattern = None
        self._IdleTTL = None
        self._Enabled = None

    @property
    def CleanupPolicyId(self):
        r"""<p>清理策略ID</p>
        :rtype: str
        """
        return self._CleanupPolicyId

    @CleanupPolicyId.setter
    def CleanupPolicyId(self, CleanupPolicyId):
        self._CleanupPolicyId = CleanupPolicyId

    @property
    def Name(self):
        r"""<p>清理策略名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def RegistryHost(self):
        r"""<p>镜像仓库地址</p><p>入参限制：精准匹配，不传或空串表示不限，最多 255 字符</p>
        :rtype: str
        """
        return self._RegistryHost

    @RegistryHost.setter
    def RegistryHost(self, RegistryHost):
        self._RegistryHost = RegistryHost

    @property
    def RepoPattern(self):
        r"""<p>镜像仓库名</p><p>入参限制：正则匹配，最多 256 字符，编译后指令数不超过 128，账号全部启用策略合计不超过 1280。不传或空串表示全部 Repo。</p>
        :rtype: str
        """
        return self._RepoPattern

    @RepoPattern.setter
    def RepoPattern(self, RepoPattern):
        self._RepoPattern = RepoPattern

    @property
    def IdleTTL(self):
        r"""<p>闲置过期时间</p><p>参数格式：正数 m/h/d</p>
        :rtype: str
        """
        return self._IdleTTL

    @IdleTTL.setter
    def IdleTTL(self, IdleTTL):
        self._IdleTTL = IdleTTL

    @property
    def Enabled(self):
        r"""<p>策略启用配置</p><p>枚举值：</p><ul><li>true： 启用策略</li><li>false： 禁用策略</li></ul><p>默认值：true</p>
        :rtype: bool
        """
        return self._Enabled

    @Enabled.setter
    def Enabled(self, Enabled):
        self._Enabled = Enabled


    def _deserialize(self, params):
        self._CleanupPolicyId = params.get("CleanupPolicyId")
        self._Name = params.get("Name")
        self._RegistryHost = params.get("RegistryHost")
        self._RepoPattern = params.get("RepoPattern")
        self._IdleTTL = params.get("IdleTTL")
        self._Enabled = params.get("Enabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdatePreCacheImageCleanupPolicyResponse(AbstractModel):
    r"""UpdatePreCacheImageCleanupPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CleanupPolicy: <p>清理策略详情</p>
        :type CleanupPolicy: :class:`tencentcloud.ags.v20250920.models.PreCacheImageCleanupPolicy`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CleanupPolicy = None
        self._RequestId = None

    @property
    def CleanupPolicy(self):
        r"""<p>清理策略详情</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.PreCacheImageCleanupPolicy`
        """
        return self._CleanupPolicy

    @CleanupPolicy.setter
    def CleanupPolicy(self, CleanupPolicy):
        self._CleanupPolicy = CleanupPolicy

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("CleanupPolicy") is not None:
            self._CleanupPolicy = PreCacheImageCleanupPolicy()
            self._CleanupPolicy._deserialize(params.get("CleanupPolicy"))
        self._RequestId = params.get("RequestId")


class UpdateRegistryRecordRequest(AbstractModel):
    r"""UpdateRegistryRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>Registry ID。</p>
        :type RegistryId: str
        :param _RecordId: <p>Record ID。</p>
        :type RecordId: str
        :param _Description: <p>Record 描述，可选。Record 更新模式下允许，允许空字符串清空；Version 创建模式禁止。</p>
        :type Description: str
        :param _VersionName: <p>新 Version 的展示名，可选。仅 Version 创建模式允许。</p>
        :type VersionName: str
        :param _ChangeLog: <p>新 Version 的变更原因，最大 4096 字符，可选。仅 Version 创建模式允许。</p>
        :type ChangeLog: str
        :param _MCPSource: <p>Version 创建模式：现有 Record 的 DescriptorType=MCP 时可提交。</p>
        :type MCPSource: :class:`tencentcloud.ags.v20250920.models.CloudMCPSourceInput`
        :param _AgentSource: <p>Version 创建模式：现有 Record 的 DescriptorType=A2A 或 AGUI 时可提交。</p>
        :type AgentSource: :class:`tencentcloud.ags.v20250920.models.CloudAgentSourceInput`
        :param _SkillSource: <p>Version 创建模式：现有 Record 的 DescriptorType=AGENT_SKILLS 时可提交。</p>
        :type SkillSource: :class:`tencentcloud.ags.v20250920.models.CloudSkillSourceInput`
        :param _CustomDescriptors: <p>Version 创建模式：现有 Record 的 DescriptorType=CUSTOM 时可提交，必须是 JSON object 字符串。</p>
        :type CustomDescriptors: str
        :param _LabelMutations: <p>Record 更新模式：Label 变更列表，最多 32 条，同一次请求中 Label Name 不可重复。</p>
        :type LabelMutations: list of CloudRecordLabelMutation
        :param _FileSource: <p>Skill 或 Plugin 后续版本的文件来源。PLUGIN 可使用 FILE 上传新文件，或使用 VERSION 复用同一 Record 的 READY 制品；Skill 仅通过 VERSION 复用现有文件。与其他内容来源互斥。</p><p>VERSION 只提交 Type、SourceVersionId；Metadata 和 SupportedHarnessVersions 由本次请求单独声明，不继承来源版本。</p>
        :type FileSource: :class:`tencentcloud.ags.v20250920.models.CloudFileSourceInput`
        :param _SupportedHarnessVersions: <p>资产版本支持的 Harness 引擎与具体版本列表。每个元素同时包含 HarnessEngine 和 HarnessEngineVersion，取值原样使用 DescribeHarnessEngineList 返回的选项。</p><p>入参限制：最多 128 个元素；两个字段均必填，长度 1～128，区分大小写，不允许空白、通配符或版本范围。按完整配对去重；不接受字符串数组或 null。</p><p>省略或空数组表示未声明兼容性，不表示兼容全部。仅随新 Version 写入，后续修改需创建新 Version。筛选时 supported_harness_engine 与 supported_harness_version 必须同时传入，并在同一元素中精确匹配。</p>
        :type SupportedHarnessVersions: list of HarnessVersionReference
        :param _Metadata: <p>版本元数据的 Name/Value 对象数组。</p><p>参数格式：每项仅包含必填的 Name、Value 两个字符串字段。Name 非空、小写且数组内唯一，不自动转换；重复 Name 即使 Value 相同也返回 InvalidParameter。Value 允许空字符串，保留大小写；不接受嵌套对象、数组或非字符串值。</p><p>默认值：空数组 []。创建新版本时省略或 [] 均为空，不继承；null、JSON 字符串和原生对象非法。响应按 Name 升序返回，旧 SQL NULL 归一为 []。服务内部使用 map[string]string，数据库 JSON 列保存对象。publisher 表示发布者展示名称；metadata.&lt;key&gt; 按完整小写名称精确筛选，规则不变。</p>
        :type Metadata: list of MetadataEntry
        """
        self._RegistryId = None
        self._RecordId = None
        self._Description = None
        self._VersionName = None
        self._ChangeLog = None
        self._MCPSource = None
        self._AgentSource = None
        self._SkillSource = None
        self._CustomDescriptors = None
        self._LabelMutations = None
        self._FileSource = None
        self._SupportedHarnessVersions = None
        self._Metadata = None

    @property
    def RegistryId(self):
        r"""<p>Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def RecordId(self):
        r"""<p>Record ID。</p>
        :rtype: str
        """
        return self._RecordId

    @RecordId.setter
    def RecordId(self, RecordId):
        self._RecordId = RecordId

    @property
    def Description(self):
        r"""<p>Record 描述，可选。Record 更新模式下允许，允许空字符串清空；Version 创建模式禁止。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def VersionName(self):
        r"""<p>新 Version 的展示名，可选。仅 Version 创建模式允许。</p>
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def ChangeLog(self):
        r"""<p>新 Version 的变更原因，最大 4096 字符，可选。仅 Version 创建模式允许。</p>
        :rtype: str
        """
        return self._ChangeLog

    @ChangeLog.setter
    def ChangeLog(self, ChangeLog):
        self._ChangeLog = ChangeLog

    @property
    def MCPSource(self):
        r"""<p>Version 创建模式：现有 Record 的 DescriptorType=MCP 时可提交。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudMCPSourceInput`
        """
        return self._MCPSource

    @MCPSource.setter
    def MCPSource(self, MCPSource):
        self._MCPSource = MCPSource

    @property
    def AgentSource(self):
        r"""<p>Version 创建模式：现有 Record 的 DescriptorType=A2A 或 AGUI 时可提交。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudAgentSourceInput`
        """
        return self._AgentSource

    @AgentSource.setter
    def AgentSource(self, AgentSource):
        self._AgentSource = AgentSource

    @property
    def SkillSource(self):
        r"""<p>Version 创建模式：现有 Record 的 DescriptorType=AGENT_SKILLS 时可提交。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudSkillSourceInput`
        """
        return self._SkillSource

    @SkillSource.setter
    def SkillSource(self, SkillSource):
        self._SkillSource = SkillSource

    @property
    def CustomDescriptors(self):
        r"""<p>Version 创建模式：现有 Record 的 DescriptorType=CUSTOM 时可提交，必须是 JSON object 字符串。</p>
        :rtype: str
        """
        return self._CustomDescriptors

    @CustomDescriptors.setter
    def CustomDescriptors(self, CustomDescriptors):
        self._CustomDescriptors = CustomDescriptors

    @property
    def LabelMutations(self):
        r"""<p>Record 更新模式：Label 变更列表，最多 32 条，同一次请求中 Label Name 不可重复。</p>
        :rtype: list of CloudRecordLabelMutation
        """
        return self._LabelMutations

    @LabelMutations.setter
    def LabelMutations(self, LabelMutations):
        self._LabelMutations = LabelMutations

    @property
    def FileSource(self):
        r"""<p>Skill 或 Plugin 后续版本的文件来源。PLUGIN 可使用 FILE 上传新文件，或使用 VERSION 复用同一 Record 的 READY 制品；Skill 仅通过 VERSION 复用现有文件。与其他内容来源互斥。</p><p>VERSION 只提交 Type、SourceVersionId；Metadata 和 SupportedHarnessVersions 由本次请求单独声明，不继承来源版本。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudFileSourceInput`
        """
        return self._FileSource

    @FileSource.setter
    def FileSource(self, FileSource):
        self._FileSource = FileSource

    @property
    def SupportedHarnessVersions(self):
        r"""<p>资产版本支持的 Harness 引擎与具体版本列表。每个元素同时包含 HarnessEngine 和 HarnessEngineVersion，取值原样使用 DescribeHarnessEngineList 返回的选项。</p><p>入参限制：最多 128 个元素；两个字段均必填，长度 1～128，区分大小写，不允许空白、通配符或版本范围。按完整配对去重；不接受字符串数组或 null。</p><p>省略或空数组表示未声明兼容性，不表示兼容全部。仅随新 Version 写入，后续修改需创建新 Version。筛选时 supported_harness_engine 与 supported_harness_version 必须同时传入，并在同一元素中精确匹配。</p>
        :rtype: list of HarnessVersionReference
        """
        return self._SupportedHarnessVersions

    @SupportedHarnessVersions.setter
    def SupportedHarnessVersions(self, SupportedHarnessVersions):
        self._SupportedHarnessVersions = SupportedHarnessVersions

    @property
    def Metadata(self):
        r"""<p>版本元数据的 Name/Value 对象数组。</p><p>参数格式：每项仅包含必填的 Name、Value 两个字符串字段。Name 非空、小写且数组内唯一，不自动转换；重复 Name 即使 Value 相同也返回 InvalidParameter。Value 允许空字符串，保留大小写；不接受嵌套对象、数组或非字符串值。</p><p>默认值：空数组 []。创建新版本时省略或 [] 均为空，不继承；null、JSON 字符串和原生对象非法。响应按 Name 升序返回，旧 SQL NULL 归一为 []。服务内部使用 map[string]string，数据库 JSON 列保存对象。publisher 表示发布者展示名称；metadata.&lt;key&gt; 按完整小写名称精确筛选，规则不变。</p>
        :rtype: list of MetadataEntry
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._RecordId = params.get("RecordId")
        self._Description = params.get("Description")
        self._VersionName = params.get("VersionName")
        self._ChangeLog = params.get("ChangeLog")
        if params.get("MCPSource") is not None:
            self._MCPSource = CloudMCPSourceInput()
            self._MCPSource._deserialize(params.get("MCPSource"))
        if params.get("AgentSource") is not None:
            self._AgentSource = CloudAgentSourceInput()
            self._AgentSource._deserialize(params.get("AgentSource"))
        if params.get("SkillSource") is not None:
            self._SkillSource = CloudSkillSourceInput()
            self._SkillSource._deserialize(params.get("SkillSource"))
        self._CustomDescriptors = params.get("CustomDescriptors")
        if params.get("LabelMutations") is not None:
            self._LabelMutations = []
            for item in params.get("LabelMutations"):
                obj = CloudRecordLabelMutation()
                obj._deserialize(item)
                self._LabelMutations.append(obj)
        if params.get("FileSource") is not None:
            self._FileSource = CloudFileSourceInput()
            self._FileSource._deserialize(params.get("FileSource"))
        if params.get("SupportedHarnessVersions") is not None:
            self._SupportedHarnessVersions = []
            for item in params.get("SupportedHarnessVersions"):
                obj = HarnessVersionReference()
                obj._deserialize(item)
                self._SupportedHarnessVersions.append(obj)
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = MetadataEntry()
                obj._deserialize(item)
                self._Metadata.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRegistryRecordResponse(AbstractModel):
    r"""UpdateRegistryRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Record: <p>更新后的 Record。</p>
        :type Record: :class:`tencentcloud.ags.v20250920.models.CloudRecord`
        :param _Version: <p>Version 创建模式返回：本次创建的新 Version。</p>
        :type Version: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        :param _UploadURL: <p>Version 创建模式且 SkillSource.Type=TAR_PACKAGE 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UploadURL: str
        :param _ExpireTime: <p>Version 创建模式且 SkillSource.Type=TAR_PACKAGE 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpireTime: str
        :param _ContentStatus: <p>Version 创建模式且 SkillSource.Type=TAR_PACKAGE 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ContentStatus: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Record = None
        self._Version = None
        self._UploadURL = None
        self._ExpireTime = None
        self._ContentStatus = None
        self._RequestId = None

    @property
    def Record(self):
        r"""<p>更新后的 Record。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecord`
        """
        return self._Record

    @Record.setter
    def Record(self, Record):
        self._Record = Record

    @property
    def Version(self):
        r"""<p>Version 创建模式返回：本次创建的新 Version。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRecordVersion`
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def UploadURL(self):
        r"""<p>Version 创建模式且 SkillSource.Type=TAR_PACKAGE 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UploadURL

    @UploadURL.setter
    def UploadURL(self, UploadURL):
        self._UploadURL = UploadURL

    @property
    def ExpireTime(self):
        r"""<p>Version 创建模式且 SkillSource.Type=TAR_PACKAGE 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def ContentStatus(self):
        r"""<p>Version 创建模式且 SkillSource.Type=TAR_PACKAGE 时返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ContentStatus

    @ContentStatus.setter
    def ContentStatus(self, ContentStatus):
        self._ContentStatus = ContentStatus

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Record") is not None:
            self._Record = CloudRecord()
            self._Record._deserialize(params.get("Record"))
        if params.get("Version") is not None:
            self._Version = CloudRecordVersion()
            self._Version._deserialize(params.get("Version"))
        self._UploadURL = params.get("UploadURL")
        self._ExpireTime = params.get("ExpireTime")
        self._ContentStatus = params.get("ContentStatus")
        self._RequestId = params.get("RequestId")


class UpdateRegistryRequest(AbstractModel):
    r"""UpdateRegistry请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RegistryId: <p>Registry ID。</p>
        :type RegistryId: str
        :param _Description: <p>新的描述；必填；最长 4096。</p>
        :type Description: str
        """
        self._RegistryId = None
        self._Description = None

    @property
    def RegistryId(self):
        r"""<p>Registry ID。</p>
        :rtype: str
        """
        return self._RegistryId

    @RegistryId.setter
    def RegistryId(self, RegistryId):
        self._RegistryId = RegistryId

    @property
    def Description(self):
        r"""<p>新的描述；必填；最长 4096。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._RegistryId = params.get("RegistryId")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRegistryResponse(AbstractModel):
    r"""UpdateRegistry返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Registry: <p>更新后的 Registry 详情。</p>
        :type Registry: :class:`tencentcloud.ags.v20250920.models.CloudRegistry`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Registry = None
        self._RequestId = None

    @property
    def Registry(self):
        r"""<p>更新后的 Registry 详情。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CloudRegistry`
        """
        return self._Registry

    @Registry.setter
    def Registry(self, Registry):
        self._Registry = Registry

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Registry") is not None:
            self._Registry = CloudRegistry()
            self._Registry._deserialize(params.get("Registry"))
        self._RequestId = params.get("RequestId")


class UpdateSandboxInstanceRequest(AbstractModel):
    r"""UpdateSandboxInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>沙箱实例ID</p>
        :type InstanceId: str
        :param _Timeout: 手动设置实例还需运行多久，如 5m、300s、1h。未传入时保持原设置；传入后从本次设置开始重新计时。仅正在运行、且未设置为永久运行的实例可修改。修改时不会缩短已获得的自动续期时间。
        :type Timeout: str
        :param _Metadata: 实例元数据。
        :type Metadata: list of MetadataVar
        """
        self._InstanceId = None
        self._Timeout = None
        self._Metadata = None

    @property
    def InstanceId(self):
        r"""<p>沙箱实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Timeout(self):
        r"""手动设置实例还需运行多久，如 5m、300s、1h。未传入时保持原设置；传入后从本次设置开始重新计时。仅正在运行、且未设置为永久运行的实例可修改。修改时不会缩短已获得的自动续期时间。
        :rtype: str
        """
        return self._Timeout

    @Timeout.setter
    def Timeout(self, Timeout):
        self._Timeout = Timeout

    @property
    def Metadata(self):
        r"""实例元数据。
        :rtype: list of MetadataVar
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Timeout = params.get("Timeout")
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = MetadataVar()
                obj._deserialize(item)
                self._Metadata.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateSandboxInstanceResponse(AbstractModel):
    r"""UpdateSandboxInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class UpdateSandboxToolRequest(AbstractModel):
    r"""UpdateSandboxTool请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ToolId: <p>沙箱工具ID</p>
        :type ToolId: str
        :param _Description: <p>沙箱工具描述，最大长度200字符</p>
        :type Description: str
        :param _NetworkConfiguration: <p>网络配置</p>
        :type NetworkConfiguration: :class:`tencentcloud.ags.v20250920.models.NetworkConfiguration`
        :param _Tags: <p>标签</p>
        :type Tags: list of Tag
        :param _CustomConfiguration: <p>沙箱工具自定义配置</p>
        :type CustomConfiguration: :class:`tencentcloud.ags.v20250920.models.CustomConfiguration`
        :param _ComputerConfiguration: <p>桌面电脑环境类沙箱配置</p>
        :type ComputerConfiguration: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        :param _StorageMounts: <p>按挂载名称更新沙箱工具已有镜像卷的镜像来源和镜像内目录。</p><p>入参限制：每项须提供已有镜像卷的 Name，以及 StorageSource.Image 中的 Reference 和 ImageRegistryType。同一请求中的 Name 须唯一。Reference 须包含镜像标签或 SHA-256 摘要。</p><p>取值参考：[{&quot;Name&quot;:&quot;runtime&quot;,&quot;StorageSource&quot;:{&quot;Image&quot;:{&quot;Reference&quot;:&quot;ccr.ccs.tencentyun.com/example/runtime:v2&quot;,&quot;ImageRegistryType&quot;:&quot;personal&quot;,&quot;SubPath&quot;:&quot;assets&quot;}}}]</p><p>省略本参数或传空数组时保留原配置。SubPath 省略时保留原目录，传空字符串时使用镜像根目录，传非空路径时使用指定目录。工具沿用原有 MountPath 和 ReadOnly，镜像摘要由服务解析。</p>
        :type StorageMounts: list of StorageMount
        :param _LogConfiguration: 
        :type LogConfiguration: :class:`tencentcloud.ags.v20250920.models.LogConfiguration`
        """
        self._ToolId = None
        self._Description = None
        self._NetworkConfiguration = None
        self._Tags = None
        self._CustomConfiguration = None
        self._ComputerConfiguration = None
        self._StorageMounts = None
        self._LogConfiguration = None

    @property
    def ToolId(self):
        r"""<p>沙箱工具ID</p>
        :rtype: str
        """
        return self._ToolId

    @ToolId.setter
    def ToolId(self, ToolId):
        self._ToolId = ToolId

    @property
    def Description(self):
        r"""<p>沙箱工具描述，最大长度200字符</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def NetworkConfiguration(self):
        r"""<p>网络配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.NetworkConfiguration`
        """
        return self._NetworkConfiguration

    @NetworkConfiguration.setter
    def NetworkConfiguration(self, NetworkConfiguration):
        self._NetworkConfiguration = NetworkConfiguration

    @property
    def Tags(self):
        r"""<p>标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def CustomConfiguration(self):
        r"""<p>沙箱工具自定义配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.CustomConfiguration`
        """
        return self._CustomConfiguration

    @CustomConfiguration.setter
    def CustomConfiguration(self, CustomConfiguration):
        self._CustomConfiguration = CustomConfiguration

    @property
    def ComputerConfiguration(self):
        r"""<p>桌面电脑环境类沙箱配置</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.ComputerConfiguration`
        """
        return self._ComputerConfiguration

    @ComputerConfiguration.setter
    def ComputerConfiguration(self, ComputerConfiguration):
        self._ComputerConfiguration = ComputerConfiguration

    @property
    def StorageMounts(self):
        r"""<p>按挂载名称更新沙箱工具已有镜像卷的镜像来源和镜像内目录。</p><p>入参限制：每项须提供已有镜像卷的 Name，以及 StorageSource.Image 中的 Reference 和 ImageRegistryType。同一请求中的 Name 须唯一。Reference 须包含镜像标签或 SHA-256 摘要。</p><p>取值参考：[{&quot;Name&quot;:&quot;runtime&quot;,&quot;StorageSource&quot;:{&quot;Image&quot;:{&quot;Reference&quot;:&quot;ccr.ccs.tencentyun.com/example/runtime:v2&quot;,&quot;ImageRegistryType&quot;:&quot;personal&quot;,&quot;SubPath&quot;:&quot;assets&quot;}}}]</p><p>省略本参数或传空数组时保留原配置。SubPath 省略时保留原目录，传空字符串时使用镜像根目录，传非空路径时使用指定目录。工具沿用原有 MountPath 和 ReadOnly，镜像摘要由服务解析。</p>
        :rtype: list of StorageMount
        """
        return self._StorageMounts

    @StorageMounts.setter
    def StorageMounts(self, StorageMounts):
        self._StorageMounts = StorageMounts

    @property
    def LogConfiguration(self):
        r"""
        :rtype: :class:`tencentcloud.ags.v20250920.models.LogConfiguration`
        """
        return self._LogConfiguration

    @LogConfiguration.setter
    def LogConfiguration(self, LogConfiguration):
        self._LogConfiguration = LogConfiguration


    def _deserialize(self, params):
        self._ToolId = params.get("ToolId")
        self._Description = params.get("Description")
        if params.get("NetworkConfiguration") is not None:
            self._NetworkConfiguration = NetworkConfiguration()
            self._NetworkConfiguration._deserialize(params.get("NetworkConfiguration"))
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        if params.get("CustomConfiguration") is not None:
            self._CustomConfiguration = CustomConfiguration()
            self._CustomConfiguration._deserialize(params.get("CustomConfiguration"))
        if params.get("ComputerConfiguration") is not None:
            self._ComputerConfiguration = ComputerConfiguration()
            self._ComputerConfiguration._deserialize(params.get("ComputerConfiguration"))
        if params.get("StorageMounts") is not None:
            self._StorageMounts = []
            for item in params.get("StorageMounts"):
                obj = StorageMount()
                obj._deserialize(item)
                self._StorageMounts.append(obj)
        if params.get("LogConfiguration") is not None:
            self._LogConfiguration = LogConfiguration()
            self._LogConfiguration._deserialize(params.get("LogConfiguration"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateSandboxToolResponse(AbstractModel):
    r"""UpdateSandboxTool返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class UpdateVolumeRequest(AbstractModel):
    r"""UpdateVolume请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeId: <p>稳定 Volume ID，格式 vol-xxxxxxxx</p>
        :type VolumeId: str
        :param _Tags: <p>标签</p>
        :type Tags: list of Tag
        :param _VolumeName: <p>volume 名称</p><p> 和 VolumeId 二选一</p>
        :type VolumeName: str
        """
        self._VolumeId = None
        self._Tags = None
        self._VolumeName = None

    @property
    def VolumeId(self):
        r"""<p>稳定 Volume ID，格式 vol-xxxxxxxx</p>
        :rtype: str
        """
        return self._VolumeId

    @VolumeId.setter
    def VolumeId(self, VolumeId):
        self._VolumeId = VolumeId

    @property
    def Tags(self):
        r"""<p>标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def VolumeName(self):
        r"""<p>volume 名称</p><p> 和 VolumeId 二选一</p>
        :rtype: str
        """
        return self._VolumeName

    @VolumeName.setter
    def VolumeName(self, VolumeName):
        self._VolumeName = VolumeName


    def _deserialize(self, params):
        self._VolumeId = params.get("VolumeId")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._VolumeName = params.get("VolumeName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateVolumeResponse(AbstractModel):
    r"""UpdateVolume返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class UpdateVolumeTemplateRequest(AbstractModel):
    r"""UpdateVolumeTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VolumeTemplateId: <p>稳定 VolumeTemplate ID，格式 volt-xxxxxxxx</p>
        :type VolumeTemplateId: str
        :param _Tags: <p>标签</p>
        :type Tags: list of Tag
        :param _DefaultCapacity: <p>默认容量</p>
        :type DefaultCapacity: str
        :param _VolumeTemplateName: <p>Template 名称</p><p>和VolumeTemplateId 二选一</p>
        :type VolumeTemplateName: str
        """
        self._VolumeTemplateId = None
        self._Tags = None
        self._DefaultCapacity = None
        self._VolumeTemplateName = None

    @property
    def VolumeTemplateId(self):
        r"""<p>稳定 VolumeTemplate ID，格式 volt-xxxxxxxx</p>
        :rtype: str
        """
        return self._VolumeTemplateId

    @VolumeTemplateId.setter
    def VolumeTemplateId(self, VolumeTemplateId):
        self._VolumeTemplateId = VolumeTemplateId

    @property
    def Tags(self):
        r"""<p>标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def DefaultCapacity(self):
        r"""<p>默认容量</p>
        :rtype: str
        """
        return self._DefaultCapacity

    @DefaultCapacity.setter
    def DefaultCapacity(self, DefaultCapacity):
        self._DefaultCapacity = DefaultCapacity

    @property
    def VolumeTemplateName(self):
        r"""<p>Template 名称</p><p>和VolumeTemplateId 二选一</p>
        :rtype: str
        """
        return self._VolumeTemplateName

    @VolumeTemplateName.setter
    def VolumeTemplateName(self, VolumeTemplateName):
        self._VolumeTemplateName = VolumeTemplateName


    def _deserialize(self, params):
        self._VolumeTemplateId = params.get("VolumeTemplateId")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._DefaultCapacity = params.get("DefaultCapacity")
        self._VolumeTemplateName = params.get("VolumeTemplateName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateVolumeTemplateResponse(AbstractModel):
    r"""UpdateVolumeTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class VPCConfig(AbstractModel):
    r"""沙箱工具VPC相关配置

    """

    def __init__(self):
        r"""
        :param _SubnetIds: <p>VPC子网ID列表</p>
        :type SubnetIds: list of str
        :param _SecurityGroupIds: <p>安全组ID列表</p>
        :type SecurityGroupIds: list of str
        """
        self._SubnetIds = None
        self._SecurityGroupIds = None

    @property
    def SubnetIds(self):
        r"""<p>VPC子网ID列表</p>
        :rtype: list of str
        """
        return self._SubnetIds

    @SubnetIds.setter
    def SubnetIds(self, SubnetIds):
        self._SubnetIds = SubnetIds

    @property
    def SecurityGroupIds(self):
        r"""<p>安全组ID列表</p>
        :rtype: list of str
        """
        return self._SecurityGroupIds

    @SecurityGroupIds.setter
    def SecurityGroupIds(self, SecurityGroupIds):
        self._SecurityGroupIds = SecurityGroupIds


    def _deserialize(self, params):
        self._SubnetIds = params.get("SubnetIds")
        self._SecurityGroupIds = params.get("SecurityGroupIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Volume(AbstractModel):
    r"""沙箱存储

    """

    def __init__(self):
        r"""
        :param _VolumeId: <p>数据卷唯一标识。</p><p>参数格式：以 vol- 开头，后接 UUID 字符串。</p><p>请使用接口返回的完整 ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeId: str
        :param _VolumeName: <p>Volume 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeName: str
        :param _AccessMode: <p>数据卷访问模式。</p><p>枚举值：</p><ul><li>ReadWriteOnce： 同一个数据卷同一时间仅允许一个沙箱实例读写挂载。</li><li>ReadWriteMany： 允许多个沙箱实例同时读写挂载同一个数据卷。</li><li>ReadOnlyMany： 允许多个沙箱实例同时只读挂载同一个数据卷。</li></ul><p>访问模式约束同一个数据卷的并发挂载能力。AgentCBS 数据卷使用 ReadWriteOnce。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AccessMode: str
        :param _ReclaimPolicy: <p>数据卷回收策略。</p><p>枚举值：</p><ul><li>Retain： 沙箱实例停止后保留数据卷。</li><li>Delete： 沙箱实例停止后自动删除模板派生的 ReadWriteOnce 数据卷记录；不会删除 COS/CFS 底层数据。</li></ul><p>独立创建的数据卷使用 Retain；模板派生数据卷继承模板策略。ReadWriteMany 和 ReadOnlyMany 数据卷不会因单个实例停止而自动回收。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ReclaimPolicy: str
        :param _Status: <p>数据卷生命周期状态。</p><p>枚举值：</p><ul><li>CREATING： 创建中。</li><li>ACTIVE： 可供引用和挂载。</li><li>DELETING： 删除中。</li><li>DELETED： 已删除。</li><li>FAILED： 创建失败。</li></ul><p>该字段不区分已挂载和未挂载；ReadWriteOnce 数据卷的当前挂载实例见 MountedInstanceId。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _StorageType: <p>数据卷存储类型。</p><p>枚举值：</p><ul><li>Cos： COS 对象存储。</li><li>Cfs： CFS 文件存储，包含 AgentCFS。</li><li>AgentCbs： AgentCBS 数据盘。</li></ul><p>Storage 中的对应成员与该值一致。AgentCFS 使用 Cfs 类型。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageType: str
        :param _Storage: <p>真实存储信息；内部类型字段与 StorageType 一致</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Storage: :class:`tencentcloud.ags.v20250920.models.Storage`
        :param _VolumeTemplateId: <p>派生数据卷的来源存储模板 ID。</p><p>参数格式：volt-xxxxxxxx。</p><p>仅模板派生的数据卷返回；独立创建的数据卷不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeTemplateId: str
        :param _ReuseKey: <p>模板派生数据卷实际使用的复用键。</p><p>与来源模板共同标识派生卷的复用身份，独立创建的数据卷不返回。未显式指定复用键时，ReadWriteOnce 使用系统生成的唯一键，ReadWriteMany 和 ReadOnlyMany 使用 <code>__shared__</code>。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ReuseKey: str
        :param _Capacity: <p>AgentCBS 数据盘容量。</p><p>参数格式：正整数后接 Gi，不包含前导零。</p><p>仅 AgentCbs 类型使用该字段；COS/CFS 数据卷不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Capacity: str
        :param _Tags: <p>Standalone 自有标签；派生 Volume 投影模板标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of Tag
        :param _CreatedAt: <p>数据卷创建时间。</p><p>参数格式：UTC 时间，格式为 YYYY-MM-DDTHH:mm:ssZ。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedAt: str
        :param _UpdatedAt: <p>数据卷更新时间。</p><p>参数格式：UTC 时间，格式为 YYYY-MM-DDTHH:mm:ssZ。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdatedAt: str
        :param _StorageRoleArn: <p>数据卷预留的存储访问角色 ARN。</p><p>当前仅保存并返回该配置，不作为数据卷存储凭证来源；实际凭证仍使用 SandboxTool.RoleArn。未配置时不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageRoleArn: str
        :param _MountedInstanceId: <p>当前挂载该 ReadWriteOnce 数据卷的沙箱实例 ID。</p><p>未挂载或访问模式不是 ReadWriteOnce 时不返回。</p>
        :type MountedInstanceId: str
        """
        self._VolumeId = None
        self._VolumeName = None
        self._AccessMode = None
        self._ReclaimPolicy = None
        self._Status = None
        self._StorageType = None
        self._Storage = None
        self._VolumeTemplateId = None
        self._ReuseKey = None
        self._Capacity = None
        self._Tags = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._StorageRoleArn = None
        self._MountedInstanceId = None

    @property
    def VolumeId(self):
        r"""<p>数据卷唯一标识。</p><p>参数格式：以 vol- 开头，后接 UUID 字符串。</p><p>请使用接口返回的完整 ID。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VolumeId

    @VolumeId.setter
    def VolumeId(self, VolumeId):
        self._VolumeId = VolumeId

    @property
    def VolumeName(self):
        r"""<p>Volume 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VolumeName

    @VolumeName.setter
    def VolumeName(self, VolumeName):
        self._VolumeName = VolumeName

    @property
    def AccessMode(self):
        r"""<p>数据卷访问模式。</p><p>枚举值：</p><ul><li>ReadWriteOnce： 同一个数据卷同一时间仅允许一个沙箱实例读写挂载。</li><li>ReadWriteMany： 允许多个沙箱实例同时读写挂载同一个数据卷。</li><li>ReadOnlyMany： 允许多个沙箱实例同时只读挂载同一个数据卷。</li></ul><p>访问模式约束同一个数据卷的并发挂载能力。AgentCBS 数据卷使用 ReadWriteOnce。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AccessMode

    @AccessMode.setter
    def AccessMode(self, AccessMode):
        self._AccessMode = AccessMode

    @property
    def ReclaimPolicy(self):
        r"""<p>数据卷回收策略。</p><p>枚举值：</p><ul><li>Retain： 沙箱实例停止后保留数据卷。</li><li>Delete： 沙箱实例停止后自动删除模板派生的 ReadWriteOnce 数据卷记录；不会删除 COS/CFS 底层数据。</li></ul><p>独立创建的数据卷使用 Retain；模板派生数据卷继承模板策略。ReadWriteMany 和 ReadOnlyMany 数据卷不会因单个实例停止而自动回收。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ReclaimPolicy

    @ReclaimPolicy.setter
    def ReclaimPolicy(self, ReclaimPolicy):
        self._ReclaimPolicy = ReclaimPolicy

    @property
    def Status(self):
        r"""<p>数据卷生命周期状态。</p><p>枚举值：</p><ul><li>CREATING： 创建中。</li><li>ACTIVE： 可供引用和挂载。</li><li>DELETING： 删除中。</li><li>DELETED： 已删除。</li><li>FAILED： 创建失败。</li></ul><p>该字段不区分已挂载和未挂载；ReadWriteOnce 数据卷的当前挂载实例见 MountedInstanceId。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StorageType(self):
        r"""<p>数据卷存储类型。</p><p>枚举值：</p><ul><li>Cos： COS 对象存储。</li><li>Cfs： CFS 文件存储，包含 AgentCFS。</li><li>AgentCbs： AgentCBS 数据盘。</li></ul><p>Storage 中的对应成员与该值一致。AgentCFS 使用 Cfs 类型。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def Storage(self):
        r"""<p>真实存储信息；内部类型字段与 StorageType 一致</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.Storage`
        """
        return self._Storage

    @Storage.setter
    def Storage(self, Storage):
        self._Storage = Storage

    @property
    def VolumeTemplateId(self):
        r"""<p>派生数据卷的来源存储模板 ID。</p><p>参数格式：volt-xxxxxxxx。</p><p>仅模板派生的数据卷返回；独立创建的数据卷不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VolumeTemplateId

    @VolumeTemplateId.setter
    def VolumeTemplateId(self, VolumeTemplateId):
        self._VolumeTemplateId = VolumeTemplateId

    @property
    def ReuseKey(self):
        r"""<p>模板派生数据卷实际使用的复用键。</p><p>与来源模板共同标识派生卷的复用身份，独立创建的数据卷不返回。未显式指定复用键时，ReadWriteOnce 使用系统生成的唯一键，ReadWriteMany 和 ReadOnlyMany 使用 <code>__shared__</code>。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ReuseKey

    @ReuseKey.setter
    def ReuseKey(self, ReuseKey):
        self._ReuseKey = ReuseKey

    @property
    def Capacity(self):
        r"""<p>AgentCBS 数据盘容量。</p><p>参数格式：正整数后接 Gi，不包含前导零。</p><p>仅 AgentCbs 类型使用该字段；COS/CFS 数据卷不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Capacity

    @Capacity.setter
    def Capacity(self, Capacity):
        self._Capacity = Capacity

    @property
    def Tags(self):
        r"""<p>Standalone 自有标签；派生 Volume 投影模板标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def CreatedAt(self):
        r"""<p>数据卷创建时间。</p><p>参数格式：UTC 时间，格式为 YYYY-MM-DDTHH:mm:ssZ。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>数据卷更新时间。</p><p>参数格式：UTC 时间，格式为 YYYY-MM-DDTHH:mm:ssZ。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def StorageRoleArn(self):
        r"""<p>数据卷预留的存储访问角色 ARN。</p><p>当前仅保存并返回该配置，不作为数据卷存储凭证来源；实际凭证仍使用 SandboxTool.RoleArn。未配置时不返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StorageRoleArn

    @StorageRoleArn.setter
    def StorageRoleArn(self, StorageRoleArn):
        self._StorageRoleArn = StorageRoleArn

    @property
    def MountedInstanceId(self):
        r"""<p>当前挂载该 ReadWriteOnce 数据卷的沙箱实例 ID。</p><p>未挂载或访问模式不是 ReadWriteOnce 时不返回。</p>
        :rtype: str
        """
        return self._MountedInstanceId

    @MountedInstanceId.setter
    def MountedInstanceId(self, MountedInstanceId):
        self._MountedInstanceId = MountedInstanceId


    def _deserialize(self, params):
        self._VolumeId = params.get("VolumeId")
        self._VolumeName = params.get("VolumeName")
        self._AccessMode = params.get("AccessMode")
        self._ReclaimPolicy = params.get("ReclaimPolicy")
        self._Status = params.get("Status")
        self._StorageType = params.get("StorageType")
        if params.get("Storage") is not None:
            self._Storage = Storage()
            self._Storage._deserialize(params.get("Storage"))
        self._VolumeTemplateId = params.get("VolumeTemplateId")
        self._ReuseKey = params.get("ReuseKey")
        self._Capacity = params.get("Capacity")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        self._StorageRoleArn = params.get("StorageRoleArn")
        self._MountedInstanceId = params.get("MountedInstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VolumeRef(AbstractModel):
    r"""对 Volume 的引用，其中 Name 或 Id 之一必须不为空

    """

    def __init__(self):
        r"""
        :param _VolumeName: <p>Volume 名称；服务端在当前认证 AppId 下解析为稳定 VolumeId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeName: str
        :param _VolumeId: <p>稳定 Volume ID，格式 vol-xxxxxxxx</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeId: str
        """
        self._VolumeName = None
        self._VolumeId = None

    @property
    def VolumeName(self):
        r"""<p>Volume 名称；服务端在当前认证 AppId 下解析为稳定 VolumeId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VolumeName

    @VolumeName.setter
    def VolumeName(self, VolumeName):
        self._VolumeName = VolumeName

    @property
    def VolumeId(self):
        r"""<p>稳定 Volume ID，格式 vol-xxxxxxxx</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VolumeId

    @VolumeId.setter
    def VolumeId(self, VolumeId):
        self._VolumeId = VolumeId


    def _deserialize(self, params):
        self._VolumeName = params.get("VolumeName")
        self._VolumeId = params.get("VolumeId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VolumeTemplate(AbstractModel):
    r"""沙箱存储模板

    """

    def __init__(self):
        r"""
        :param _VolumeTemplateId: <p>存储模板 ID。</p><p>参数格式：volt-xxxxxxxx。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeTemplateId: str
        :param _VolumeTemplateName: <p>存储模板名称。</p><p>参数格式：仅支持小写字母、数字、连字符（-）和下划线（_），且必须以小写字母或数字开头。</p><p>入参限制：长度为 1～128 个字符；同一账号内未删除的模板名称不可重复。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeTemplateName: str
        :param _AccessMode: <p>派生数据卷的访问模式。</p><p>入参限制：AgentCBS 仅支持 ReadWriteOnce。</p><p>枚举值：</p><ul><li>ReadWriteOnce： 同一数据卷同一时间仅允许一个沙箱实例挂载，可读写。</li><li>ReadWriteMany： 支持多个沙箱实例读写。</li><li>ReadOnlyMany： 支持多个沙箱实例只读挂载。</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type AccessMode: str
        :param _ReclaimPolicy: <p>派生数据卷的回收策略。</p><p>入参限制：AgentCBS 仅支持 Retain。</p><p>枚举值：</p><ul><li>Retain： 实例停止后保留数据卷。</li><li>Delete： 实例停止后回收其使用的派生 ReadWriteOnce 数据卷记录，不删除 COS/CFS 中的实际数据。</li></ul><p>ReadWriteMany 和 ReadOnlyMany 数据卷不随单个实例停止自动回收。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ReclaimPolicy: str
        :param _Status: <p>存储模板状态。</p><p>枚举值：</p><ul><li>CREATING： 创建中。</li><li>ACTIVE： 可用。</li><li>DELETING： 删除中。</li><li>FAILED： 创建失败。</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _StorageSpec: <p>存储模板的存储规格。</p><p>入参限制：Cos、Cfs、AgentCbs 必须且只能设置一个，并与 StorageType 对应。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageSpec: :class:`tencentcloud.ags.v20250920.models.StorageSpec`
        :param _StorageType: <p>存储类型。</p><p>入参限制：StorageSpec 中对应类型的字段必须与本字段一致。</p><p>枚举值：</p><ul><li>Cos： COS 对象存储。</li><li>Cfs： CFS 文件存储。</li><li>AgentCbs： AgentCBS 数据盘。</li></ul><p>Agent CFS 同样使用 Cfs 类型。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageType: str
        :param _VolumeNamePattern: <p>派生数据卷的名称模板。</p><p>参数格式：支持 ${reuse_key} 变量，不支持其他变量。新建模板的派生卷名称为“模板名称-替换复用键后的名称模板”。</p><p>入参限制：最长 256 个字符。新建存储模板时必须且只能包含一次 ${reuse_key}；最终派生的数据卷名称不得超过 128 个字符。</p><p>历史模板仍兼容原有命名规则。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeNamePattern: str
        :param _DefaultCapacity: <p>AgentCBS 模板的兼容容量字段。</p><p>参数格式：AgentCBS 容量使用无前导零的正整数加 Gi 后缀。</p><p>入参限制：创建 AgentCBS 模板时应使用 StorageSpec.AgentCbs.Capacity；同时填写本字段时，两者必须一致。</p><p>更新时可通过本字段调整模板容量，仅影响此后新生成的数据卷，复用已有数据卷时容量不变。COS/CFS 不使用本字段限制容量。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DefaultCapacity: str
        :param _StorageRoleArn: <p>预留的存储访问角色 ARN。</p><p>入参限制：AgentCBS 不支持填写本字段。</p><p>当前不作为挂载鉴权角色的来源。COS 挂载使用沙箱工具的 RoleArn。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageRoleArn: str
        :param _Tags: <p>存储模板的资源标签。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of Tag
        :param _CreatedAt: <p>存储模板创建时间。</p><p>参数格式：采用 UTC 时间，格式为 YYYY-MM-DDTHH:mm:ssZ。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedAt: str
        :param _UpdatedAt: <p>存储模板更新时间。</p><p>参数格式：采用 UTC 时间，格式为 YYYY-MM-DDTHH:mm:ssZ。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdatedAt: str
        """
        self._VolumeTemplateId = None
        self._VolumeTemplateName = None
        self._AccessMode = None
        self._ReclaimPolicy = None
        self._Status = None
        self._StorageSpec = None
        self._StorageType = None
        self._VolumeNamePattern = None
        self._DefaultCapacity = None
        self._StorageRoleArn = None
        self._Tags = None
        self._CreatedAt = None
        self._UpdatedAt = None

    @property
    def VolumeTemplateId(self):
        r"""<p>存储模板 ID。</p><p>参数格式：volt-xxxxxxxx。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VolumeTemplateId

    @VolumeTemplateId.setter
    def VolumeTemplateId(self, VolumeTemplateId):
        self._VolumeTemplateId = VolumeTemplateId

    @property
    def VolumeTemplateName(self):
        r"""<p>存储模板名称。</p><p>参数格式：仅支持小写字母、数字、连字符（-）和下划线（_），且必须以小写字母或数字开头。</p><p>入参限制：长度为 1～128 个字符；同一账号内未删除的模板名称不可重复。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VolumeTemplateName

    @VolumeTemplateName.setter
    def VolumeTemplateName(self, VolumeTemplateName):
        self._VolumeTemplateName = VolumeTemplateName

    @property
    def AccessMode(self):
        r"""<p>派生数据卷的访问模式。</p><p>入参限制：AgentCBS 仅支持 ReadWriteOnce。</p><p>枚举值：</p><ul><li>ReadWriteOnce： 同一数据卷同一时间仅允许一个沙箱实例挂载，可读写。</li><li>ReadWriteMany： 支持多个沙箱实例读写。</li><li>ReadOnlyMany： 支持多个沙箱实例只读挂载。</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AccessMode

    @AccessMode.setter
    def AccessMode(self, AccessMode):
        self._AccessMode = AccessMode

    @property
    def ReclaimPolicy(self):
        r"""<p>派生数据卷的回收策略。</p><p>入参限制：AgentCBS 仅支持 Retain。</p><p>枚举值：</p><ul><li>Retain： 实例停止后保留数据卷。</li><li>Delete： 实例停止后回收其使用的派生 ReadWriteOnce 数据卷记录，不删除 COS/CFS 中的实际数据。</li></ul><p>ReadWriteMany 和 ReadOnlyMany 数据卷不随单个实例停止自动回收。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ReclaimPolicy

    @ReclaimPolicy.setter
    def ReclaimPolicy(self, ReclaimPolicy):
        self._ReclaimPolicy = ReclaimPolicy

    @property
    def Status(self):
        r"""<p>存储模板状态。</p><p>枚举值：</p><ul><li>CREATING： 创建中。</li><li>ACTIVE： 可用。</li><li>DELETING： 删除中。</li><li>FAILED： 创建失败。</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StorageSpec(self):
        r"""<p>存储模板的存储规格。</p><p>入参限制：Cos、Cfs、AgentCbs 必须且只能设置一个，并与 StorageType 对应。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.ags.v20250920.models.StorageSpec`
        """
        return self._StorageSpec

    @StorageSpec.setter
    def StorageSpec(self, StorageSpec):
        self._StorageSpec = StorageSpec

    @property
    def StorageType(self):
        r"""<p>存储类型。</p><p>入参限制：StorageSpec 中对应类型的字段必须与本字段一致。</p><p>枚举值：</p><ul><li>Cos： COS 对象存储。</li><li>Cfs： CFS 文件存储。</li><li>AgentCbs： AgentCBS 数据盘。</li></ul><p>Agent CFS 同样使用 Cfs 类型。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def VolumeNamePattern(self):
        r"""<p>派生数据卷的名称模板。</p><p>参数格式：支持 ${reuse_key} 变量，不支持其他变量。新建模板的派生卷名称为“模板名称-替换复用键后的名称模板”。</p><p>入参限制：最长 256 个字符。新建存储模板时必须且只能包含一次 ${reuse_key}；最终派生的数据卷名称不得超过 128 个字符。</p><p>历史模板仍兼容原有命名规则。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VolumeNamePattern

    @VolumeNamePattern.setter
    def VolumeNamePattern(self, VolumeNamePattern):
        self._VolumeNamePattern = VolumeNamePattern

    @property
    def DefaultCapacity(self):
        r"""<p>AgentCBS 模板的兼容容量字段。</p><p>参数格式：AgentCBS 容量使用无前导零的正整数加 Gi 后缀。</p><p>入参限制：创建 AgentCBS 模板时应使用 StorageSpec.AgentCbs.Capacity；同时填写本字段时，两者必须一致。</p><p>更新时可通过本字段调整模板容量，仅影响此后新生成的数据卷，复用已有数据卷时容量不变。COS/CFS 不使用本字段限制容量。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DefaultCapacity

    @DefaultCapacity.setter
    def DefaultCapacity(self, DefaultCapacity):
        self._DefaultCapacity = DefaultCapacity

    @property
    def StorageRoleArn(self):
        r"""<p>预留的存储访问角色 ARN。</p><p>入参限制：AgentCBS 不支持填写本字段。</p><p>当前不作为挂载鉴权角色的来源。COS 挂载使用沙箱工具的 RoleArn。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StorageRoleArn

    @StorageRoleArn.setter
    def StorageRoleArn(self, StorageRoleArn):
        self._StorageRoleArn = StorageRoleArn

    @property
    def Tags(self):
        r"""<p>存储模板的资源标签。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def CreatedAt(self):
        r"""<p>存储模板创建时间。</p><p>参数格式：采用 UTC 时间，格式为 YYYY-MM-DDTHH:mm:ssZ。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>存储模板更新时间。</p><p>参数格式：采用 UTC 时间，格式为 YYYY-MM-DDTHH:mm:ssZ。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt


    def _deserialize(self, params):
        self._VolumeTemplateId = params.get("VolumeTemplateId")
        self._VolumeTemplateName = params.get("VolumeTemplateName")
        self._AccessMode = params.get("AccessMode")
        self._ReclaimPolicy = params.get("ReclaimPolicy")
        self._Status = params.get("Status")
        if params.get("StorageSpec") is not None:
            self._StorageSpec = StorageSpec()
            self._StorageSpec._deserialize(params.get("StorageSpec"))
        self._StorageType = params.get("StorageType")
        self._VolumeNamePattern = params.get("VolumeNamePattern")
        self._DefaultCapacity = params.get("DefaultCapacity")
        self._StorageRoleArn = params.get("StorageRoleArn")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VolumeTemplateRef(AbstractModel):
    r"""对 VolumeTemplate 的引用

    """

    def __init__(self):
        r"""
        :param _VolumeTemplateName: <p>VolumeTemplate 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VolumeTemplateName: str
        :param _ReuseKey: <p>复用键，可为字面量或 ${metadata.xxx}</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ReuseKey: str
        """
        self._VolumeTemplateName = None
        self._ReuseKey = None

    @property
    def VolumeTemplateName(self):
        r"""<p>VolumeTemplate 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VolumeTemplateName

    @VolumeTemplateName.setter
    def VolumeTemplateName(self, VolumeTemplateName):
        self._VolumeTemplateName = VolumeTemplateName

    @property
    def ReuseKey(self):
        r"""<p>复用键，可为字面量或 ${metadata.xxx}</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ReuseKey

    @ReuseKey.setter
    def ReuseKey(self, ReuseKey):
        self._ReuseKey = ReuseKey


    def _deserialize(self, params):
        self._VolumeTemplateName = params.get("VolumeTemplateName")
        self._ReuseKey = params.get("ReuseKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class WAAConfiguration(AbstractModel):
    r"""waa自定义配置项

    """

    def __init__(self):
        r"""
        :param _ImageId: <p>自定义waa镜像ID</p>
        :type ImageId: str
        :param _Resolution: <p>WAA 沙箱的桌面分辨率配置，单位为像素。</p>
        :type Resolution: :class:`tencentcloud.ags.v20250920.models.Resolution`
        :param _InitScript: <p>WAA 沙箱实例的一次性初始化脚本，在实例交付前执行。</p>
        :type InitScript: :class:`tencentcloud.ags.v20250920.models.InitScript`
        """
        self._ImageId = None
        self._Resolution = None
        self._InitScript = None

    @property
    def ImageId(self):
        r"""<p>自定义waa镜像ID</p>
        :rtype: str
        """
        return self._ImageId

    @ImageId.setter
    def ImageId(self, ImageId):
        self._ImageId = ImageId

    @property
    def Resolution(self):
        r"""<p>WAA 沙箱的桌面分辨率配置，单位为像素。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.Resolution`
        """
        return self._Resolution

    @Resolution.setter
    def Resolution(self, Resolution):
        self._Resolution = Resolution

    @property
    def InitScript(self):
        r"""<p>WAA 沙箱实例的一次性初始化脚本，在实例交付前执行。</p>
        :rtype: :class:`tencentcloud.ags.v20250920.models.InitScript`
        """
        return self._InitScript

    @InitScript.setter
    def InitScript(self, InitScript):
        self._InitScript = InitScript


    def _deserialize(self, params):
        self._ImageId = params.get("ImageId")
        if params.get("Resolution") is not None:
            self._Resolution = Resolution()
            self._Resolution._deserialize(params.get("Resolution"))
        if params.get("InitScript") is not None:
            self._InitScript = InitScript()
            self._InitScript._deserialize(params.get("InitScript"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        