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


class ApiKeyDetail(AbstractModel):
    r"""API 密钥详情

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API 密钥 ID。</p>
        :type ApiKeyId: str
        :param _Name: <p>名称。</p>
        :type Name: str
        :param _ApiKey: <p>API 密钥值。接口返回脱敏值</p>
        :type ApiKey: str
        :param _Remark: <p>备注。</p>
        :type Remark: str
        :param _Platform: <p>平台类型。当前支持填值：maas</p>
        :type Platform: str
        :param _Uin: <p>主账号。</p>
        :type Uin: str
        :param _SubUin: <p>子账号。</p>
        :type SubUin: str
        :param _Status: <p>状态。取值：enable（启用）、disable（禁用）。</p>
        :type Status: str
        :param _BindType: <p>绑定类型。取值：all（全部模型和服务）、model_all_endpoint_custom（全部模型+自定义服务）、model_custom_endpoint_all（自定义模型+全部服务）、model_custom_endpoint_custom（自定义模型+自定义服务）。</p>
        :type BindType: str
        :param _CreateTime: <p>创建时间。格式：YYYY-MM-DD HH:mm:ss。</p>
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间。格式：YYYY-MM-DD HH:mm:ss。</p>
        :type UpdateTime: str
        :param _AppId: <p>应用 ID。</p>
        :type AppId: str
        :param _Editable: <p>是否可编辑。true 表示可编辑，false 表示不可编辑。</p>
        :type Editable: bool
        :param _BindingItems: <p>绑定资源列表，区分 endpoint 和 model 类型。</p>
        :type BindingItems: list of BindingItem
        :param _IpWhitelist: <p>IP 白名单列表。支持 IPv4 和 CIDR 格式。空数组表示不限制 IP。</p>
        :type IpWhitelist: list of str
        :param _Creator: <p>当Platform为maas时该字段为空</p>
        :type Creator: str
        :param _QuotaSet: <p>Token 限额信息多维度列表。未配置限额时不返回该字段。</p>
        :type QuotaSet: list of QuotaInfo
        :param _QuotaStatus: <p>Token 限额状态。空字符串表示未配置任何限额包；active 表示已配置且当前可用；inactive 表示已配置但额度耗尽</p>
        :type QuotaStatus: str
        :param _WorkspaceId: <p>所属企业空间 ID。</p>
        :type WorkspaceId: str
        """
        self._ApiKeyId = None
        self._Name = None
        self._ApiKey = None
        self._Remark = None
        self._Platform = None
        self._Uin = None
        self._SubUin = None
        self._Status = None
        self._BindType = None
        self._CreateTime = None
        self._UpdateTime = None
        self._AppId = None
        self._Editable = None
        self._BindingItems = None
        self._IpWhitelist = None
        self._Creator = None
        self._QuotaSet = None
        self._QuotaStatus = None
        self._WorkspaceId = None

    @property
    def ApiKeyId(self):
        r"""<p>API 密钥 ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Name(self):
        r"""<p>名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ApiKey(self):
        r"""<p>API 密钥值。接口返回脱敏值</p>
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Remark(self):
        r"""<p>备注。</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Platform(self):
        r"""<p>平台类型。当前支持填值：maas</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def Uin(self):
        r"""<p>主账号。</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def SubUin(self):
        r"""<p>子账号。</p>
        :rtype: str
        """
        return self._SubUin

    @SubUin.setter
    def SubUin(self, SubUin):
        self._SubUin = SubUin

    @property
    def Status(self):
        r"""<p>状态。取值：enable（启用）、disable（禁用）。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def BindType(self):
        r"""<p>绑定类型。取值：all（全部模型和服务）、model_all_endpoint_custom（全部模型+自定义服务）、model_custom_endpoint_all（自定义模型+全部服务）、model_custom_endpoint_custom（自定义模型+自定义服务）。</p>
        :rtype: str
        """
        return self._BindType

    @BindType.setter
    def BindType(self, BindType):
        self._BindType = BindType

    @property
    def CreateTime(self):
        r"""<p>创建时间。格式：YYYY-MM-DD HH:mm:ss。</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间。格式：YYYY-MM-DD HH:mm:ss。</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def AppId(self):
        r"""<p>应用 ID。</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Editable(self):
        r"""<p>是否可编辑。true 表示可编辑，false 表示不可编辑。</p>
        :rtype: bool
        """
        return self._Editable

    @Editable.setter
    def Editable(self, Editable):
        self._Editable = Editable

    @property
    def BindingItems(self):
        r"""<p>绑定资源列表，区分 endpoint 和 model 类型。</p>
        :rtype: list of BindingItem
        """
        return self._BindingItems

    @BindingItems.setter
    def BindingItems(self, BindingItems):
        self._BindingItems = BindingItems

    @property
    def IpWhitelist(self):
        r"""<p>IP 白名单列表。支持 IPv4 和 CIDR 格式。空数组表示不限制 IP。</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def Creator(self):
        r"""<p>当Platform为maas时该字段为空</p>
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def QuotaSet(self):
        r"""<p>Token 限额信息多维度列表。未配置限额时不返回该字段。</p>
        :rtype: list of QuotaInfo
        """
        return self._QuotaSet

    @QuotaSet.setter
    def QuotaSet(self, QuotaSet):
        self._QuotaSet = QuotaSet

    @property
    def QuotaStatus(self):
        r"""<p>Token 限额状态。空字符串表示未配置任何限额包；active 表示已配置且当前可用；inactive 表示已配置但额度耗尽</p>
        :rtype: str
        """
        return self._QuotaStatus

    @QuotaStatus.setter
    def QuotaStatus(self, QuotaStatus):
        self._QuotaStatus = QuotaStatus

    @property
    def WorkspaceId(self):
        r"""<p>所属企业空间 ID。</p>
        :rtype: str
        """
        return self._WorkspaceId

    @WorkspaceId.setter
    def WorkspaceId(self, WorkspaceId):
        self._WorkspaceId = WorkspaceId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Name = params.get("Name")
        self._ApiKey = params.get("ApiKey")
        self._Remark = params.get("Remark")
        self._Platform = params.get("Platform")
        self._Uin = params.get("Uin")
        self._SubUin = params.get("SubUin")
        self._Status = params.get("Status")
        self._BindType = params.get("BindType")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._AppId = params.get("AppId")
        self._Editable = params.get("Editable")
        if params.get("BindingItems") is not None:
            self._BindingItems = []
            for item in params.get("BindingItems"):
                obj = BindingItem()
                obj._deserialize(item)
                self._BindingItems.append(obj)
        self._IpWhitelist = params.get("IpWhitelist")
        self._Creator = params.get("Creator")
        if params.get("QuotaSet") is not None:
            self._QuotaSet = []
            for item in params.get("QuotaSet"):
                obj = QuotaInfo()
                obj._deserialize(item)
                self._QuotaSet.append(obj)
        self._QuotaStatus = params.get("QuotaStatus")
        self._WorkspaceId = params.get("WorkspaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchCreateFailedItem(AbstractModel):
    r"""批量创建失败项

    """

    def __init__(self):
        r"""
        :param _Index: 失败项的序号（从 1 开始，对应后缀编号）。
        :type Index: int
        :param _Name: 失败项的名称。
        :type Name: str
        :param _Reason: 失败原因。
        :type Reason: str
        """
        self._Index = None
        self._Name = None
        self._Reason = None

    @property
    def Index(self):
        r"""失败项的序号（从 1 开始，对应后缀编号）。
        :rtype: int
        """
        return self._Index

    @Index.setter
    def Index(self, Index):
        self._Index = Index

    @property
    def Name(self):
        r"""失败项的名称。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Reason(self):
        r"""失败原因。
        :rtype: str
        """
        return self._Reason

    @Reason.setter
    def Reason(self, Reason):
        self._Reason = Reason


    def _deserialize(self, params):
        self._Index = params.get("Index")
        self._Name = params.get("Name")
        self._Reason = params.get("Reason")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindingItem(AbstractModel):
    r"""绑定资源项

    """

    def __init__(self):
        r"""
        :param _ResourceId: <p>资源 ID（模型 ID 或服务 ID）。</p>
        :type ResourceId: str
        :param _ResourceType: <p>资源类型。取值：endpoint（推理服务）、model（模型）。推荐绑定endpoint，绑定model即将下线。已绑定model的apikey仍可使用，但控制台回显将不会展示模型绑定列表。</p><p>枚举值：</p><ul><li>endpoint： 绑定到endpoint（默认推理服务或自定义推理服务）</li></ul>
        :type ResourceType: str
        :param _Status: <p>资源状态</p>
        :type Status: str
        """
        self._ResourceId = None
        self._ResourceType = None
        self._Status = None

    @property
    def ResourceId(self):
        r"""<p>资源 ID（模型 ID 或服务 ID）。</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def ResourceType(self):
        r"""<p>资源类型。取值：endpoint（推理服务）、model（模型）。推荐绑定endpoint，绑定model即将下线。已绑定model的apikey仍可使用，但控制台回显将不会展示模型绑定列表。</p><p>枚举值：</p><ul><li>endpoint： 绑定到endpoint（默认推理服务或自定义推理服务）</li></ul>
        :rtype: str
        """
        return self._ResourceType

    @ResourceType.setter
    def ResourceType(self, ResourceType):
        self._ResourceType = ResourceType

    @property
    def Status(self):
        r"""<p>资源状态</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._ResourceType = params.get("ResourceType")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateApiKeyRequest(AbstractModel):
    r"""CreateApiKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyName: <p>API 密钥名称，创建后不可修改。</p>
        :type ApiKeyName: str
        :param _Platform: <p>平台类型。取值：maas</p>
        :type Platform: str
        :param _BindType: <p>绑定类型。取值：all（全部模型和接入点）、model_custom_endpoint_custom（自定义模型+自定义接入点）。</p><p>枚举值：</p><ul><li>all： 全部模型和接入点</li><li>model_custom_endpoint_custom： 自定义模型+自定义接入点</li></ul>
        :type BindType: str
        :param _Remark: <p>备注信息</p>
        :type Remark: str
        :param _Status: <p>初始状态。取值：enable（启用）、disable（禁用）。不传默认 enable。</p>
        :type Status: str
        :param _Bindings: <p>资源绑定列表（model 和 endpoint 混合），每项需显式指定 ResourceType。BindType 为 all 时不填；BindType 为model_custom_endpoint_custom时必填。</p>
        :type Bindings: list of BindingItem
        :param _IpWhitelist: <p>IP 白名单列表。支持 IPv4（如 1.2.3.4）和 CIDR（如 10.0.0.0/24）格式，IPv6暂不支持。最多 50 个条目，不支持重复。不传或传空数组表示不限制 IP。</p>
        :type IpWhitelist: list of str
        :param _Quotas: <p>Token 限额配置多维度列表。可选，不传表示不开启限额。</p>
        :type Quotas: list of QuotaCreateItem
        """
        self._ApiKeyName = None
        self._Platform = None
        self._BindType = None
        self._Remark = None
        self._Status = None
        self._Bindings = None
        self._IpWhitelist = None
        self._Quotas = None

    @property
    def ApiKeyName(self):
        r"""<p>API 密钥名称，创建后不可修改。</p>
        :rtype: str
        """
        return self._ApiKeyName

    @ApiKeyName.setter
    def ApiKeyName(self, ApiKeyName):
        self._ApiKeyName = ApiKeyName

    @property
    def Platform(self):
        r"""<p>平台类型。取值：maas</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def BindType(self):
        r"""<p>绑定类型。取值：all（全部模型和接入点）、model_custom_endpoint_custom（自定义模型+自定义接入点）。</p><p>枚举值：</p><ul><li>all： 全部模型和接入点</li><li>model_custom_endpoint_custom： 自定义模型+自定义接入点</li></ul>
        :rtype: str
        """
        return self._BindType

    @BindType.setter
    def BindType(self, BindType):
        self._BindType = BindType

    @property
    def Remark(self):
        r"""<p>备注信息</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Status(self):
        r"""<p>初始状态。取值：enable（启用）、disable（禁用）。不传默认 enable。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Bindings(self):
        r"""<p>资源绑定列表（model 和 endpoint 混合），每项需显式指定 ResourceType。BindType 为 all 时不填；BindType 为model_custom_endpoint_custom时必填。</p>
        :rtype: list of BindingItem
        """
        return self._Bindings

    @Bindings.setter
    def Bindings(self, Bindings):
        self._Bindings = Bindings

    @property
    def IpWhitelist(self):
        r"""<p>IP 白名单列表。支持 IPv4（如 1.2.3.4）和 CIDR（如 10.0.0.0/24）格式，IPv6暂不支持。最多 50 个条目，不支持重复。不传或传空数组表示不限制 IP。</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def Quotas(self):
        r"""<p>Token 限额配置多维度列表。可选，不传表示不开启限额。</p>
        :rtype: list of QuotaCreateItem
        """
        return self._Quotas

    @Quotas.setter
    def Quotas(self, Quotas):
        self._Quotas = Quotas


    def _deserialize(self, params):
        self._ApiKeyName = params.get("ApiKeyName")
        self._Platform = params.get("Platform")
        self._BindType = params.get("BindType")
        self._Remark = params.get("Remark")
        self._Status = params.get("Status")
        if params.get("Bindings") is not None:
            self._Bindings = []
            for item in params.get("Bindings"):
                obj = BindingItem()
                obj._deserialize(item)
                self._Bindings.append(obj)
        self._IpWhitelist = params.get("IpWhitelist")
        if params.get("Quotas") is not None:
            self._Quotas = []
            for item in params.get("Quotas"):
                obj = QuotaCreateItem()
                obj._deserialize(item)
                self._Quotas.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateApiKeyResponse(AbstractModel):
    r"""CreateApiKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>apikey id</p>
        :type ApiKeyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApiKeyId = None
        self._RequestId = None

    @property
    def ApiKeyId(self):
        r"""<p>apikey id</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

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
        self._ApiKeyId = params.get("ApiKeyId")
        self._RequestId = params.get("RequestId")


class CreateApiKeysResultItem(AbstractModel):
    r"""批量创建成功项

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: APIKey ID。
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""APIKey ID。
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateEndpointRequest(AbstractModel):
    r"""CreateEndpoint请求参数结构体

    """

    def __init__(self):
        r"""
        :param _EndpointName: <p>服务名称。最大 64 字符。</p>
        :type EndpointName: str
        :param _ModelId: <p>模型 ID。可通过 DescribeModelList 接口获取。</p>
        :type ModelId: str
        :param _ServiceType: <p>服务类型。取值：TEXT_GENERATION（文本生成）、IMAGE_GENERATION（图片生成）、VIDEO_GENERATION（视频生成）。</p>
        :type ServiceType: str
        :param _ChargeType: <p>计费方式。取值：FREE（免费体验）、TOKEN（按 Token 计费）、TPM（TPM 保障）、COMPUTE_UNIT（按算力单元计费）。</p>
        :type ChargeType: str
        :param _RPM: <p>RPM（每分钟请求数）限流上限。可选。必须大于 0，且不能超过用户在该模型上的 RPM 上限。不传则使用默认值（60）。</p>
        :type RPM: int
        :param _TPM: <p>TPM（每分钟 Token 数）限流上限，单位为 tokens/min。可选。必须大于 0，且不能超过用户在该模型上的 TPM 上限。设置后会同时作用于输入 TPM 和输出 TPM。不传则使用默认值（0 表示不限流）。</p>
        :type TPM: int
        :param _AutoAdjustQuota: <p>自动调整配额</p>
        :type AutoAdjustQuota: int
        :param _EndpointId: <p>自定义推理服务 id</p>
        :type EndpointId: str
        """
        self._EndpointName = None
        self._ModelId = None
        self._ServiceType = None
        self._ChargeType = None
        self._RPM = None
        self._TPM = None
        self._AutoAdjustQuota = None
        self._EndpointId = None

    @property
    def EndpointName(self):
        r"""<p>服务名称。最大 64 字符。</p>
        :rtype: str
        """
        return self._EndpointName

    @EndpointName.setter
    def EndpointName(self, EndpointName):
        self._EndpointName = EndpointName

    @property
    def ModelId(self):
        r"""<p>模型 ID。可通过 DescribeModelList 接口获取。</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def ServiceType(self):
        r"""<p>服务类型。取值：TEXT_GENERATION（文本生成）、IMAGE_GENERATION（图片生成）、VIDEO_GENERATION（视频生成）。</p>
        :rtype: str
        """
        return self._ServiceType

    @ServiceType.setter
    def ServiceType(self, ServiceType):
        self._ServiceType = ServiceType

    @property
    def ChargeType(self):
        r"""<p>计费方式。取值：FREE（免费体验）、TOKEN（按 Token 计费）、TPM（TPM 保障）、COMPUTE_UNIT（按算力单元计费）。</p>
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def RPM(self):
        r"""<p>RPM（每分钟请求数）限流上限。可选。必须大于 0，且不能超过用户在该模型上的 RPM 上限。不传则使用默认值（60）。</p>
        :rtype: int
        """
        return self._RPM

    @RPM.setter
    def RPM(self, RPM):
        self._RPM = RPM

    @property
    def TPM(self):
        r"""<p>TPM（每分钟 Token 数）限流上限，单位为 tokens/min。可选。必须大于 0，且不能超过用户在该模型上的 TPM 上限。设置后会同时作用于输入 TPM 和输出 TPM。不传则使用默认值（0 表示不限流）。</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def AutoAdjustQuota(self):
        r"""<p>自动调整配额</p>
        :rtype: int
        """
        return self._AutoAdjustQuota

    @AutoAdjustQuota.setter
    def AutoAdjustQuota(self, AutoAdjustQuota):
        self._AutoAdjustQuota = AutoAdjustQuota

    @property
    def EndpointId(self):
        r"""<p>自定义推理服务 id</p>
        :rtype: str
        """
        return self._EndpointId

    @EndpointId.setter
    def EndpointId(self, EndpointId):
        self._EndpointId = EndpointId


    def _deserialize(self, params):
        self._EndpointName = params.get("EndpointName")
        self._ModelId = params.get("ModelId")
        self._ServiceType = params.get("ServiceType")
        self._ChargeType = params.get("ChargeType")
        self._RPM = params.get("RPM")
        self._TPM = params.get("TPM")
        self._AutoAdjustQuota = params.get("AutoAdjustQuota")
        self._EndpointId = params.get("EndpointId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateEndpointResponse(AbstractModel):
    r"""CreateEndpoint返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EndpointId: <p>推理服务 ID。</p>
        :type EndpointId: str
        :param _Endpoint: <p>推理服务详情信息。</p>
        :type Endpoint: :class:`tencentcloud.tokenhub.v20260322.models.EndpointCreateDetail`
        :param _StopReason: <p>停止原因。当推理服务状态为已停止时返回。取值：FREE_QUOTA_EXHAUSTED（免费额度已用尽）、NO_FREE_PACKAGE（无可用免费包）、INSUFFICIENT_BALANCE（余额不足）、BILLING_ISOLATED（账户欠费隔离）、INTERNAL_ERROR（内部错误）。</p>
        :type StopReason: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EndpointId = None
        self._Endpoint = None
        self._StopReason = None
        self._RequestId = None

    @property
    def EndpointId(self):
        r"""<p>推理服务 ID。</p>
        :rtype: str
        """
        return self._EndpointId

    @EndpointId.setter
    def EndpointId(self, EndpointId):
        self._EndpointId = EndpointId

    @property
    def Endpoint(self):
        r"""<p>推理服务详情信息。</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.EndpointCreateDetail`
        """
        return self._Endpoint

    @Endpoint.setter
    def Endpoint(self, Endpoint):
        self._Endpoint = Endpoint

    @property
    def StopReason(self):
        r"""<p>停止原因。当推理服务状态为已停止时返回。取值：FREE_QUOTA_EXHAUSTED（免费额度已用尽）、NO_FREE_PACKAGE（无可用免费包）、INSUFFICIENT_BALANCE（余额不足）、BILLING_ISOLATED（账户欠费隔离）、INTERNAL_ERROR（内部错误）。</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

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
        self._EndpointId = params.get("EndpointId")
        if params.get("Endpoint") is not None:
            self._Endpoint = EndpointCreateDetail()
            self._Endpoint._deserialize(params.get("Endpoint"))
        self._StopReason = params.get("StopReason")
        self._RequestId = params.get("RequestId")


class CreateGlossaryEntriesRequest(AbstractModel):
    r"""CreateGlossaryEntries请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlossaryId: 术语库 ID。可通过 DescribeGlossaries 接口获取。
        :type GlossaryId: str
        :param _Entries: 术语条目列表。单次最多 100 个。
        :type Entries: list of GlossaryEntryInput
        """
        self._GlossaryId = None
        self._Entries = None

    @property
    def GlossaryId(self):
        r"""术语库 ID。可通过 DescribeGlossaries 接口获取。
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Entries(self):
        r"""术语条目列表。单次最多 100 个。
        :rtype: list of GlossaryEntryInput
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = GlossaryEntryInput()
                obj._deserialize(item)
                self._Entries.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateGlossaryEntriesResponse(AbstractModel):
    r"""CreateGlossaryEntries返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Entries: 创建成功的术语条目列表。
        :type Entries: list of GlossaryEntryItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Entries = None
        self._RequestId = None

    @property
    def Entries(self):
        r"""创建成功的术语条目列表。
        :rtype: list of GlossaryEntryItem
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries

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
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = GlossaryEntryItem()
                obj._deserialize(item)
                self._Entries.append(obj)
        self._RequestId = params.get("RequestId")


class CreateGlossaryRequest(AbstractModel):
    r"""CreateGlossary请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: 术语库名称。最大 50 字符。
        :type Name: str
        :param _Source: 源语言代码。最大 16 字符。例如：zh（中文）、en（英文）。
        :type Source: str
        :param _Target: 目标语言代码。最大 16 字符。例如：zh（中文）、en（英文）。
        :type Target: str
        :param _Description: 术语库描述。最大 255 字符。
        :type Description: str
        """
        self._Name = None
        self._Source = None
        self._Target = None
        self._Description = None

    @property
    def Name(self):
        r"""术语库名称。最大 50 字符。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Source(self):
        r"""源语言代码。最大 16 字符。例如：zh（中文）、en（英文）。
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Target(self):
        r"""目标语言代码。最大 16 字符。例如：zh（中文）、en（英文）。
        :rtype: str
        """
        return self._Target

    @Target.setter
    def Target(self, Target):
        self._Target = Target

    @property
    def Description(self):
        r"""术语库描述。最大 255 字符。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Source = params.get("Source")
        self._Target = params.get("Target")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateGlossaryResponse(AbstractModel):
    r"""CreateGlossary返回参数结构体

    """

    def __init__(self):
        r"""
        :param _GlossaryId: 术语库 ID。
        :type GlossaryId: str
        :param _Name: 术语库名称。
        :type Name: str
        :param _CreatedAt: 创建时间。Unix 时间戳（毫秒）。
        :type CreatedAt: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._GlossaryId = None
        self._Name = None
        self._CreatedAt = None
        self._RequestId = None

    @property
    def GlossaryId(self):
        r"""术语库 ID。
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Name(self):
        r"""术语库名称。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def CreatedAt(self):
        r"""创建时间。Unix 时间戳（毫秒）。
        :rtype: int
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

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
        self._GlossaryId = params.get("GlossaryId")
        self._Name = params.get("Name")
        self._CreatedAt = params.get("CreatedAt")
        self._RequestId = params.get("RequestId")


class CreateLogUsageDetailExportRequest(AbstractModel):
    r"""CreateLogUsageDetailExport请求参数结构体

    """

    def __init__(self):
        r"""
        :param _From: <p>起始时间，RFC3339 格式（例如：2026-10-01T00:00:00+08:00）。最大 32 字符。必填。</p>
        :type From: str
        :param _To: <p>结束时间，RFC3339 格式（例如：2026-10-02T00:00:00+08:00）。最大 32 字符。必填，且必须晚于 From。</p>
        :type To: str
        :param _ServiceType: <p>服务类型。必填。取值：</p><ul><li>tokenhub：TokenHub 按量付费</li><li>token_plan_personal_common：TokenPlan 个人版</li><li>token_plan_personal_hy：TokenPlan 个人版（混元）</li><li>token_plan_enterprise：TokenPlan 企业版</li></ul>
        :type ServiceType: str
        :param _Sort: <p>排序方向。取值：</p><ul><li>asc：按时间升序</li><li>desc：按时间降序（默认）</li></ul>
        :type Sort: str
        :param _ServiceId: <p>在线推理服务 ID（endpoint id）。选填，仅 tokenhub 场景生效。可通过 DescribeEndpointList 接口获取。</p>
        :type ServiceId: str
        :param _TeamId: <p>套餐 ID。选填，仅 token_plan_enterprise 场景生效。可通过 DescribeTokenPlanList 接口获取。</p>
        :type TeamId: str
        :param _ApiKeyId: <p>APIKey ID 精确过滤。选填。可通过 DescribeApiKeyList 或 DescribeTokenPlanApiKeyList 接口获取。</p>
        :type ApiKeyId: str
        :param _Status: <p>HTTP 状态码过滤（如 200、429）。选填，仅 tokenhub 场景生效。取值为三位数字字符串。</p>
        :type Status: str
        :param _Keyword: <p>模糊搜索关键字（匹配 request_id / api_key_id 等）。选填。支持字母、数字、点、下划线和中划线，最大 128 字符。</p>
        :type Keyword: str
        :param _ModelType: <p>模型分类过滤。选填。取值：llm / embedding / multimodal / vision / speech。</p>
        :type ModelType: str
        :param _ModelId: <p>模型 ID 精确过滤（如 glm-4.5-turbo）。选填。可通过 DescribeModelList 接口获取。</p>
        :type ModelId: str
        """
        self._From = None
        self._To = None
        self._ServiceType = None
        self._Sort = None
        self._ServiceId = None
        self._TeamId = None
        self._ApiKeyId = None
        self._Status = None
        self._Keyword = None
        self._ModelType = None
        self._ModelId = None

    @property
    def From(self):
        r"""<p>起始时间，RFC3339 格式（例如：2026-10-01T00:00:00+08:00）。最大 32 字符。必填。</p>
        :rtype: str
        """
        return self._From

    @From.setter
    def From(self, From):
        self._From = From

    @property
    def To(self):
        r"""<p>结束时间，RFC3339 格式（例如：2026-10-02T00:00:00+08:00）。最大 32 字符。必填，且必须晚于 From。</p>
        :rtype: str
        """
        return self._To

    @To.setter
    def To(self, To):
        self._To = To

    @property
    def ServiceType(self):
        r"""<p>服务类型。必填。取值：</p><ul><li>tokenhub：TokenHub 按量付费</li><li>token_plan_personal_common：TokenPlan 个人版</li><li>token_plan_personal_hy：TokenPlan 个人版（混元）</li><li>token_plan_enterprise：TokenPlan 企业版</li></ul>
        :rtype: str
        """
        return self._ServiceType

    @ServiceType.setter
    def ServiceType(self, ServiceType):
        self._ServiceType = ServiceType

    @property
    def Sort(self):
        r"""<p>排序方向。取值：</p><ul><li>asc：按时间升序</li><li>desc：按时间降序（默认）</li></ul>
        :rtype: str
        """
        return self._Sort

    @Sort.setter
    def Sort(self, Sort):
        self._Sort = Sort

    @property
    def ServiceId(self):
        r"""<p>在线推理服务 ID（endpoint id）。选填，仅 tokenhub 场景生效。可通过 DescribeEndpointList 接口获取。</p>
        :rtype: str
        """
        return self._ServiceId

    @ServiceId.setter
    def ServiceId(self, ServiceId):
        self._ServiceId = ServiceId

    @property
    def TeamId(self):
        r"""<p>套餐 ID。选填，仅 token_plan_enterprise 场景生效。可通过 DescribeTokenPlanList 接口获取。</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def ApiKeyId(self):
        r"""<p>APIKey ID 精确过滤。选填。可通过 DescribeApiKeyList 或 DescribeTokenPlanApiKeyList 接口获取。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Status(self):
        r"""<p>HTTP 状态码过滤（如 200、429）。选填，仅 tokenhub 场景生效。取值为三位数字字符串。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Keyword(self):
        r"""<p>模糊搜索关键字（匹配 request_id / api_key_id 等）。选填。支持字母、数字、点、下划线和中划线，最大 128 字符。</p>
        :rtype: str
        """
        return self._Keyword

    @Keyword.setter
    def Keyword(self, Keyword):
        self._Keyword = Keyword

    @property
    def ModelType(self):
        r"""<p>模型分类过滤。选填。取值：llm / embedding / multimodal / vision / speech。</p>
        :rtype: str
        """
        return self._ModelType

    @ModelType.setter
    def ModelType(self, ModelType):
        self._ModelType = ModelType

    @property
    def ModelId(self):
        r"""<p>模型 ID 精确过滤（如 glm-4.5-turbo）。选填。可通过 DescribeModelList 接口获取。</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId


    def _deserialize(self, params):
        self._From = params.get("From")
        self._To = params.get("To")
        self._ServiceType = params.get("ServiceType")
        self._Sort = params.get("Sort")
        self._ServiceId = params.get("ServiceId")
        self._TeamId = params.get("TeamId")
        self._ApiKeyId = params.get("ApiKeyId")
        self._Status = params.get("Status")
        self._Keyword = params.get("Keyword")
        self._ModelType = params.get("ModelType")
        self._ModelId = params.get("ModelId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateLogUsageDetailExportResponse(AbstractModel):
    r"""CreateLogUsageDetailExport返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ExportId: <p>导出任务 ID。</p>
        :type ExportId: str
        :param _Status: <p>任务状态。取值：</p><ul><li>pending：排队中，等待后台推进</li><li>exporting：CLS 导出中</li><li>merging：CLS 已完成，正在回填结算状态并生成文件</li><li>completed：已完成，DownloadUrl 可用</li><li>failed：失败</li><li>expired：已过期</li></ul>
        :type Status: str
        :param _EffectiveFrom: <p>实际生效的起始时间，RFC3339 格式。若请求的 From 早于日志保留期，会被裁剪到此值，此时 Truncated 为 true。</p>
        :type EffectiveFrom: str
        :param _RetentionDays: <p>日志主题当前保留天数。由 CLS 主题配置动态读取，非固定值。</p>
        :type RetentionDays: int
        :param _Truncated: <p>是否因超出日志保留期被裁剪。为 true 表示请求的起始时间早于保留期，仅导出了保留期内的数据。</p>
        :type Truncated: bool
        :param _EstimatedRows: <p>预估导出条数。预检为强制步骤，创建前必定执行；本字段为预检得到的精确行数。</p>
        :type EstimatedRows: int
        :param _ShardCount: <p>实际创建的分片数。CLS 单任务有 5000 万条上限，数据量较大时会自动分片。</p>
        :type ShardCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ExportId = None
        self._Status = None
        self._EffectiveFrom = None
        self._RetentionDays = None
        self._Truncated = None
        self._EstimatedRows = None
        self._ShardCount = None
        self._RequestId = None

    @property
    def ExportId(self):
        r"""<p>导出任务 ID。</p>
        :rtype: str
        """
        return self._ExportId

    @ExportId.setter
    def ExportId(self, ExportId):
        self._ExportId = ExportId

    @property
    def Status(self):
        r"""<p>任务状态。取值：</p><ul><li>pending：排队中，等待后台推进</li><li>exporting：CLS 导出中</li><li>merging：CLS 已完成，正在回填结算状态并生成文件</li><li>completed：已完成，DownloadUrl 可用</li><li>failed：失败</li><li>expired：已过期</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def EffectiveFrom(self):
        r"""<p>实际生效的起始时间，RFC3339 格式。若请求的 From 早于日志保留期，会被裁剪到此值，此时 Truncated 为 true。</p>
        :rtype: str
        """
        return self._EffectiveFrom

    @EffectiveFrom.setter
    def EffectiveFrom(self, EffectiveFrom):
        self._EffectiveFrom = EffectiveFrom

    @property
    def RetentionDays(self):
        r"""<p>日志主题当前保留天数。由 CLS 主题配置动态读取，非固定值。</p>
        :rtype: int
        """
        return self._RetentionDays

    @RetentionDays.setter
    def RetentionDays(self, RetentionDays):
        self._RetentionDays = RetentionDays

    @property
    def Truncated(self):
        r"""<p>是否因超出日志保留期被裁剪。为 true 表示请求的起始时间早于保留期，仅导出了保留期内的数据。</p>
        :rtype: bool
        """
        return self._Truncated

    @Truncated.setter
    def Truncated(self, Truncated):
        self._Truncated = Truncated

    @property
    def EstimatedRows(self):
        r"""<p>预估导出条数。预检为强制步骤，创建前必定执行；本字段为预检得到的精确行数。</p>
        :rtype: int
        """
        return self._EstimatedRows

    @EstimatedRows.setter
    def EstimatedRows(self, EstimatedRows):
        self._EstimatedRows = EstimatedRows

    @property
    def ShardCount(self):
        r"""<p>实际创建的分片数。CLS 单任务有 5000 万条上限，数据量较大时会自动分片。</p>
        :rtype: int
        """
        return self._ShardCount

    @ShardCount.setter
    def ShardCount(self, ShardCount):
        self._ShardCount = ShardCount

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
        self._ExportId = params.get("ExportId")
        self._Status = params.get("Status")
        self._EffectiveFrom = params.get("EffectiveFrom")
        self._RetentionDays = params.get("RetentionDays")
        self._Truncated = params.get("Truncated")
        self._EstimatedRows = params.get("EstimatedRows")
        self._ShardCount = params.get("ShardCount")
        self._RequestId = params.get("RequestId")


class CreateTokenPlanApiKeysRequest(AbstractModel):
    r"""CreateTokenPlanApiKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TeamId: <p>套餐 ID。可通过DescribeTokenPlanList接口获取。</p>
        :type TeamId: str
        :param _ApiKeyName: <p>API Key 名称，最大 128 字符。如果创建 API Key 的数量超过1个，实际名称格式为 {ApiKeyName}-{序号}（如 mykey-1, mykey-2）。</p>
        :type ApiKeyName: str
        :param _Count: <p>创建数量。取值范围：1 ~ 10。</p>
        :type Count: int
        :param _AllowedModels: <p>可用模型列表。如果套餐类型为企业版专业套餐，该字段必传！可以指定模型，也可以传入“all”，传入 “all“表示可以使用套餐支持的所有模型，如果要指定具体模型，传入 Model ID，“all“和具体的 Model ID 不能同时传入。如果套餐类型为企业版轻享套餐，则无论是否传入该字段，以及该字段传入什么值，都会被强制覆盖为[&quot;auto&quot;]。</p>
        :type AllowedModels: list of str
        :param _ExclusiveQuota: <p>独占额度。不传则为0，代表该 API Key 不被分配任何独占配额。单位说明如下：</p><ul><li>套餐类型为专业，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type ExclusiveQuota: int
        :param _TotalQuota: <p>总额度上限。-1 表示不限，必须为 -1 或 &gt;= API Key 当前的 ExclusiveQuota（独占额度）。不传表示不设置上限。单位说明如下：</p><ul><li>套餐类型为专业，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type TotalQuota: int
        :param _TPM: <p>TPM（Tokens Per Minute）限制。不传使用套餐级别 TPM。必须 &gt;= 0 且 &lt;= 套餐 TPM。</p>
        :type TPM: int
        :param _IpWhitelist: <p>IP 白名单列表。支持 IPv4 单地址（如 1.2.3.4）和 IPv4 CIDR（如 10.0.0.0/24）格式。最多 50 个条目，不允许重复；不支持 IPv6 与 IP 范围。不传或传空数组表示不限制。批量创建时所有 APIKey 共用同一份白名单。</p>
        :type IpWhitelist: list of str
        :param _OverageEnabled: <p>是否开启超额按量计费。默认值为 false。开启后，若 APIKey 用量达到总额度上限，并且使用的模型已开启按量计费，将自动切换至按量计费模式，该部分将按所用模型的按量计费定价额外计费；未开启时用量达上限后调用报错。</p>
        :type OverageEnabled: bool
        """
        self._TeamId = None
        self._ApiKeyName = None
        self._Count = None
        self._AllowedModels = None
        self._ExclusiveQuota = None
        self._TotalQuota = None
        self._TPM = None
        self._IpWhitelist = None
        self._OverageEnabled = None

    @property
    def TeamId(self):
        r"""<p>套餐 ID。可通过DescribeTokenPlanList接口获取。</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def ApiKeyName(self):
        r"""<p>API Key 名称，最大 128 字符。如果创建 API Key 的数量超过1个，实际名称格式为 {ApiKeyName}-{序号}（如 mykey-1, mykey-2）。</p>
        :rtype: str
        """
        return self._ApiKeyName

    @ApiKeyName.setter
    def ApiKeyName(self, ApiKeyName):
        self._ApiKeyName = ApiKeyName

    @property
    def Count(self):
        r"""<p>创建数量。取值范围：1 ~ 10。</p>
        :rtype: int
        """
        return self._Count

    @Count.setter
    def Count(self, Count):
        self._Count = Count

    @property
    def AllowedModels(self):
        r"""<p>可用模型列表。如果套餐类型为企业版专业套餐，该字段必传！可以指定模型，也可以传入“all”，传入 “all“表示可以使用套餐支持的所有模型，如果要指定具体模型，传入 Model ID，“all“和具体的 Model ID 不能同时传入。如果套餐类型为企业版轻享套餐，则无论是否传入该字段，以及该字段传入什么值，都会被强制覆盖为[&quot;auto&quot;]。</p>
        :rtype: list of str
        """
        return self._AllowedModels

    @AllowedModels.setter
    def AllowedModels(self, AllowedModels):
        self._AllowedModels = AllowedModels

    @property
    def ExclusiveQuota(self):
        r"""<p>独占额度。不传则为0，代表该 API Key 不被分配任何独占配额。单位说明如下：</p><ul><li>套餐类型为专业，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: int
        """
        return self._ExclusiveQuota

    @ExclusiveQuota.setter
    def ExclusiveQuota(self, ExclusiveQuota):
        self._ExclusiveQuota = ExclusiveQuota

    @property
    def TotalQuota(self):
        r"""<p>总额度上限。-1 表示不限，必须为 -1 或 &gt;= API Key 当前的 ExclusiveQuota（独占额度）。不传表示不设置上限。单位说明如下：</p><ul><li>套餐类型为专业，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: int
        """
        return self._TotalQuota

    @TotalQuota.setter
    def TotalQuota(self, TotalQuota):
        self._TotalQuota = TotalQuota

    @property
    def TPM(self):
        r"""<p>TPM（Tokens Per Minute）限制。不传使用套餐级别 TPM。必须 &gt;= 0 且 &lt;= 套餐 TPM。</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def IpWhitelist(self):
        r"""<p>IP 白名单列表。支持 IPv4 单地址（如 1.2.3.4）和 IPv4 CIDR（如 10.0.0.0/24）格式。最多 50 个条目，不允许重复；不支持 IPv6 与 IP 范围。不传或传空数组表示不限制。批量创建时所有 APIKey 共用同一份白名单。</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def OverageEnabled(self):
        r"""<p>是否开启超额按量计费。默认值为 false。开启后，若 APIKey 用量达到总额度上限，并且使用的模型已开启按量计费，将自动切换至按量计费模式，该部分将按所用模型的按量计费定价额外计费；未开启时用量达上限后调用报错。</p>
        :rtype: bool
        """
        return self._OverageEnabled

    @OverageEnabled.setter
    def OverageEnabled(self, OverageEnabled):
        self._OverageEnabled = OverageEnabled


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._ApiKeyName = params.get("ApiKeyName")
        self._Count = params.get("Count")
        self._AllowedModels = params.get("AllowedModels")
        self._ExclusiveQuota = params.get("ExclusiveQuota")
        self._TotalQuota = params.get("TotalQuota")
        self._TPM = params.get("TPM")
        self._IpWhitelist = params.get("IpWhitelist")
        self._OverageEnabled = params.get("OverageEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateTokenPlanApiKeysResponse(AbstractModel):
    r"""CreateTokenPlanApiKeys返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Items: <p>成功创建的项列表。</p>
        :type Items: list of CreateApiKeysResultItem
        :param _FailedItems: <p>创建失败的项列表。</p>
        :type FailedItems: list of BatchCreateFailedItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Items = None
        self._FailedItems = None
        self._RequestId = None

    @property
    def Items(self):
        r"""<p>成功创建的项列表。</p>
        :rtype: list of CreateApiKeysResultItem
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

    @property
    def FailedItems(self):
        r"""<p>创建失败的项列表。</p>
        :rtype: list of BatchCreateFailedItem
        """
        return self._FailedItems

    @FailedItems.setter
    def FailedItems(self, FailedItems):
        self._FailedItems = FailedItems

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
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = CreateApiKeysResultItem()
                obj._deserialize(item)
                self._Items.append(obj)
        if params.get("FailedItems") is not None:
            self._FailedItems = []
            for item in params.get("FailedItems"):
                obj = BatchCreateFailedItem()
                obj._deserialize(item)
                self._FailedItems.append(obj)
        self._RequestId = params.get("RequestId")


class CreateTokenPlanTeamOrderAndBuyRequest(AbstractModel):
    r"""CreateTokenPlanTeamOrderAndBuy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ProductType: <p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）。</p>
        :type ProductType: str
        :param _TeamName: <p>套餐名称。只能包含中文、字母、数字、下划线、连字符，以中文或者字母开头，以中文或字母或数字结尾，2~50个字符</p>
        :type TeamName: str
        :param _TimeSpan: <p>购买时长。单位：月。必须大于 0，支持1个月～12个月。</p>
        :type TimeSpan: int
        :param _CreditOrToken: <p>购买的套餐规格。套餐类型为专业套餐（enterprise），单位取值为积分；轻享套餐（enterprise-auto），单位取值为 tokens。</p>
        :type CreditOrToken: int
        :param _EnableAutoRenew: <p>是否开启自动续费。默认不开启。</p>
        :type EnableAutoRenew: bool
        :param _TeamId: <p>已有套餐 ID（非空时走过期续费，空时走新购）</p>
        :type TeamId: str
        """
        self._ProductType = None
        self._TeamName = None
        self._TimeSpan = None
        self._CreditOrToken = None
        self._EnableAutoRenew = None
        self._TeamId = None

    @property
    def ProductType(self):
        r"""<p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）。</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def TeamName(self):
        r"""<p>套餐名称。只能包含中文、字母、数字、下划线、连字符，以中文或者字母开头，以中文或字母或数字结尾，2~50个字符</p>
        :rtype: str
        """
        return self._TeamName

    @TeamName.setter
    def TeamName(self, TeamName):
        self._TeamName = TeamName

    @property
    def TimeSpan(self):
        r"""<p>购买时长。单位：月。必须大于 0，支持1个月～12个月。</p>
        :rtype: int
        """
        return self._TimeSpan

    @TimeSpan.setter
    def TimeSpan(self, TimeSpan):
        self._TimeSpan = TimeSpan

    @property
    def CreditOrToken(self):
        r"""<p>购买的套餐规格。套餐类型为专业套餐（enterprise），单位取值为积分；轻享套餐（enterprise-auto），单位取值为 tokens。</p>
        :rtype: int
        """
        return self._CreditOrToken

    @CreditOrToken.setter
    def CreditOrToken(self, CreditOrToken):
        self._CreditOrToken = CreditOrToken

    @property
    def EnableAutoRenew(self):
        r"""<p>是否开启自动续费。默认不开启。</p>
        :rtype: bool
        """
        return self._EnableAutoRenew

    @EnableAutoRenew.setter
    def EnableAutoRenew(self, EnableAutoRenew):
        self._EnableAutoRenew = EnableAutoRenew

    @property
    def TeamId(self):
        r"""<p>已有套餐 ID（非空时走过期续费，空时走新购）</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId


    def _deserialize(self, params):
        self._ProductType = params.get("ProductType")
        self._TeamName = params.get("TeamName")
        self._TimeSpan = params.get("TimeSpan")
        self._CreditOrToken = params.get("CreditOrToken")
        self._EnableAutoRenew = params.get("EnableAutoRenew")
        self._TeamId = params.get("TeamId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateTokenPlanTeamOrderAndBuyResponse(AbstractModel):
    r"""CreateTokenPlanTeamOrderAndBuy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _BigOrderId: <p>腾讯云订单 ID。用于关联一次购买操作下的所有子订单。</p>
        :type BigOrderId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._BigOrderId = None
        self._RequestId = None

    @property
    def BigOrderId(self):
        r"""<p>腾讯云订单 ID。用于关联一次购买操作下的所有子订单。</p>
        :rtype: str
        """
        return self._BigOrderId

    @BigOrderId.setter
    def BigOrderId(self, BigOrderId):
        self._BigOrderId = BigOrderId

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
        self._BigOrderId = params.get("BigOrderId")
        self._RequestId = params.get("RequestId")


class DeleteApiKeyRequest(AbstractModel):
    r"""DeleteApiKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API 密钥 ID。</p>
        :type ApiKeyId: str
        :param _Platform: <p>平台类型。取值：maas。</p>
        :type Platform: str
        """
        self._ApiKeyId = None
        self._Platform = None

    @property
    def ApiKeyId(self):
        r"""<p>API 密钥 ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Platform(self):
        r"""<p>平台类型。取值：maas。</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Platform = params.get("Platform")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteApiKeyResponse(AbstractModel):
    r"""DeleteApiKey返回参数结构体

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


class DeleteEndpointRequest(AbstractModel):
    r"""DeleteEndpoint请求参数结构体

    """


class DeleteEndpointResponse(AbstractModel):
    r"""DeleteEndpoint返回参数结构体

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


class DeleteGlossaryEntriesRequest(AbstractModel):
    r"""DeleteGlossaryEntries请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlossaryId: 术语库 ID。可通过 DescribeGlossaries 接口获取。
        :type GlossaryId: str
        :param _Entries: 待删除的术语条目列表。单次最多 200 个。
        :type Entries: list of DeleteGlossaryEntryInput
        """
        self._GlossaryId = None
        self._Entries = None

    @property
    def GlossaryId(self):
        r"""术语库 ID。可通过 DescribeGlossaries 接口获取。
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Entries(self):
        r"""待删除的术语条目列表。单次最多 200 个。
        :rtype: list of DeleteGlossaryEntryInput
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = DeleteGlossaryEntryInput()
                obj._deserialize(item)
                self._Entries.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlossaryEntriesResponse(AbstractModel):
    r"""DeleteGlossaryEntries返回参数结构体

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


class DeleteGlossaryEntryInput(AbstractModel):
    r"""删除术语条目项

    """

    def __init__(self):
        r"""
        :param _EntryId: 术语条目 ID。可通过 DescribeGlossaryEntries 接口获取。
        :type EntryId: str
        """
        self._EntryId = None

    @property
    def EntryId(self):
        r"""术语条目 ID。可通过 DescribeGlossaryEntries 接口获取。
        :rtype: str
        """
        return self._EntryId

    @EntryId.setter
    def EntryId(self, EntryId):
        self._EntryId = EntryId


    def _deserialize(self, params):
        self._EntryId = params.get("EntryId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlossaryRequest(AbstractModel):
    r"""DeleteGlossary请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlossaryId: 术语库 ID。可通过 DescribeGlossaries 接口获取。
        :type GlossaryId: str
        """
        self._GlossaryId = None

    @property
    def GlossaryId(self):
        r"""术语库 ID。可通过 DescribeGlossaries 接口获取。
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlossaryResponse(AbstractModel):
    r"""DeleteGlossary返回参数结构体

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


class DeleteTokenPlanApiKeyRequest(AbstractModel):
    r"""DeleteTokenPlanApiKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID。可通过DescribeTokenPlanApiKeyList接口获取。
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID。可通过DescribeTokenPlanApiKeyList接口获取。
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteTokenPlanApiKeyResponse(AbstractModel):
    r"""DeleteTokenPlanApiKey返回参数结构体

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


class DescribeApiKeyListRequest(AbstractModel):
    r"""DescribeApiKeyList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Platform: <p>平台类型。当前支持填值：maas</p>
        :type Platform: str
        :param _Limit: <p>返回数量，默认为 20，最大值为 100。</p>
        :type Limit: int
        :param _Offset: <p>偏移量，默认为 0。</p>
        :type Offset: int
        :param _Filters: <p>过滤条件列表。支持的过滤字段：apikeyId（API 密钥 ID）、apiKeyName（名称）、platform（平台类型）、status（状态）、bindType（绑定类型）。</p>
        :type Filters: list of RequestFilter
        :param _Sorts: <p>排序条件列表。支持的排序字段：apiKeyName</p>
        :type Sorts: list of RequestSort
        """
        self._Platform = None
        self._Limit = None
        self._Offset = None
        self._Filters = None
        self._Sorts = None

    @property
    def Platform(self):
        r"""<p>平台类型。当前支持填值：maas</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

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
    def Offset(self):
        r"""<p>偏移量，默认为 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Filters(self):
        r"""<p>过滤条件列表。支持的过滤字段：apikeyId（API 密钥 ID）、apiKeyName（名称）、platform（平台类型）、status（状态）、bindType（绑定类型）。</p>
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""<p>排序条件列表。支持的排序字段：apiKeyName</p>
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Platform = params.get("Platform")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApiKeyListResponse(AbstractModel):
    r"""DescribeApiKeyList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeySet: <p>API 密钥列表。</p>
        :type ApiKeySet: list of ApiKeyDetail
        :param _TotalCount: <p>符合条件的 API 密钥总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApiKeySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ApiKeySet(self):
        r"""<p>API 密钥列表。</p>
        :rtype: list of ApiKeyDetail
        """
        return self._ApiKeySet

    @ApiKeySet.setter
    def ApiKeySet(self, ApiKeySet):
        self._ApiKeySet = ApiKeySet

    @property
    def TotalCount(self):
        r"""<p>符合条件的 API 密钥总数。</p>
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
        if params.get("ApiKeySet") is not None:
            self._ApiKeySet = []
            for item in params.get("ApiKeySet"):
                obj = ApiKeyDetail()
                obj._deserialize(item)
                self._ApiKeySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeApiKeyRequest(AbstractModel):
    r"""DescribeApiKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Platform: <p>平台类型。当前支持填值：maas</p>
        :type Platform: str
        :param _ApiKeyId: <p>API 密钥 ID，与 ApiKey 至少需传入其一，优先使用 ApiKeyId。</p>
        :type ApiKeyId: str
        :param _ApiKey: <p>API 密钥明文，与 ApiKeyId 至少需传入其一。</p>
        :type ApiKey: str
        """
        self._Platform = None
        self._ApiKeyId = None
        self._ApiKey = None

    @property
    def Platform(self):
        r"""<p>平台类型。当前支持填值：maas</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def ApiKeyId(self):
        r"""<p>API 密钥 ID，与 ApiKey 至少需传入其一，优先使用 ApiKeyId。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKey(self):
        r"""<p>API 密钥明文，与 ApiKeyId 至少需传入其一。</p>
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey


    def _deserialize(self, params):
        self._Platform = params.get("Platform")
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKey = params.get("ApiKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApiKeyResponse(AbstractModel):
    r"""DescribeApiKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API 密钥 ID。</p>
        :type ApiKeyId: str
        :param _Name: <p>名称。</p>
        :type Name: str
        :param _ApiKey: <p>API 密钥值（明文）。</p>
        :type ApiKey: str
        :param _Remark: <p>备注。</p>
        :type Remark: str
        :param _Platform: <p>平台类型。枚举：maas</p>
        :type Platform: str
        :param _Uin: <p>主账号。</p>
        :type Uin: str
        :param _SubUin: <p>子账号。</p>
        :type SubUin: str
        :param _Status: <p>状态。取值：enable（启用）、disable（禁用）。</p>
        :type Status: str
        :param _BindType: <p>绑定类型。取值：all（全部模型和接入点）、model_all_endpoint_custom（全部模型+自定义接入点）、model_custom_endpoint_all（自定义模型+全部接入点）、model_custom_endpoint_custom（自定义模型+自定义接入点）。</p>
        :type BindType: str
        :param _CreateTime: <p>创建时间。格式：YYYY-MM-DD HH:mm:ss。</p>
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间。格式：YYYY-MM-DD HH:mm:ss。</p>
        :type UpdateTime: str
        :param _AppId: <p>应用 ID。</p>
        :type AppId: str
        :param _Editable: <p>是否可编辑。true 表示可编辑，false 表示不可编辑。</p>
        :type Editable: bool
        :param _BindingItems: <p>绑定资源列表，区分 endpoint 和 model 类型。</p>
        :type BindingItems: list of BindingItem
        :param _IpWhitelist: <p>IP 白名单列表。支持 IPv4和 CIDR 格式。空数组表示不限制 IP。</p>
        :type IpWhitelist: list of str
        :param _Creator: <p>当Platform为maas时该字段为空</p>
        :type Creator: str
        :param _QuotaSet: <p>Token 限额多维度信息。未配置限额时不返回该字段。</p>
        :type QuotaSet: list of QuotaInfo
        :param _QuotaStatus: <p>Token 限额状态。空字符串表示未配置任何限额包；active 表示已配置且当前可用；inactive 表示已配置但额度耗尽</p>
        :type QuotaStatus: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApiKeyId = None
        self._Name = None
        self._ApiKey = None
        self._Remark = None
        self._Platform = None
        self._Uin = None
        self._SubUin = None
        self._Status = None
        self._BindType = None
        self._CreateTime = None
        self._UpdateTime = None
        self._AppId = None
        self._Editable = None
        self._BindingItems = None
        self._IpWhitelist = None
        self._Creator = None
        self._QuotaSet = None
        self._QuotaStatus = None
        self._RequestId = None

    @property
    def ApiKeyId(self):
        r"""<p>API 密钥 ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Name(self):
        r"""<p>名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ApiKey(self):
        r"""<p>API 密钥值（明文）。</p>
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Remark(self):
        r"""<p>备注。</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Platform(self):
        r"""<p>平台类型。枚举：maas</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def Uin(self):
        r"""<p>主账号。</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def SubUin(self):
        r"""<p>子账号。</p>
        :rtype: str
        """
        return self._SubUin

    @SubUin.setter
    def SubUin(self, SubUin):
        self._SubUin = SubUin

    @property
    def Status(self):
        r"""<p>状态。取值：enable（启用）、disable（禁用）。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def BindType(self):
        r"""<p>绑定类型。取值：all（全部模型和接入点）、model_all_endpoint_custom（全部模型+自定义接入点）、model_custom_endpoint_all（自定义模型+全部接入点）、model_custom_endpoint_custom（自定义模型+自定义接入点）。</p>
        :rtype: str
        """
        return self._BindType

    @BindType.setter
    def BindType(self, BindType):
        self._BindType = BindType

    @property
    def CreateTime(self):
        r"""<p>创建时间。格式：YYYY-MM-DD HH:mm:ss。</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间。格式：YYYY-MM-DD HH:mm:ss。</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def AppId(self):
        r"""<p>应用 ID。</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Editable(self):
        r"""<p>是否可编辑。true 表示可编辑，false 表示不可编辑。</p>
        :rtype: bool
        """
        return self._Editable

    @Editable.setter
    def Editable(self, Editable):
        self._Editable = Editable

    @property
    def BindingItems(self):
        r"""<p>绑定资源列表，区分 endpoint 和 model 类型。</p>
        :rtype: list of BindingItem
        """
        return self._BindingItems

    @BindingItems.setter
    def BindingItems(self, BindingItems):
        self._BindingItems = BindingItems

    @property
    def IpWhitelist(self):
        r"""<p>IP 白名单列表。支持 IPv4和 CIDR 格式。空数组表示不限制 IP。</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def Creator(self):
        r"""<p>当Platform为maas时该字段为空</p>
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def QuotaSet(self):
        r"""<p>Token 限额多维度信息。未配置限额时不返回该字段。</p>
        :rtype: list of QuotaInfo
        """
        return self._QuotaSet

    @QuotaSet.setter
    def QuotaSet(self, QuotaSet):
        self._QuotaSet = QuotaSet

    @property
    def QuotaStatus(self):
        r"""<p>Token 限额状态。空字符串表示未配置任何限额包；active 表示已配置且当前可用；inactive 表示已配置但额度耗尽</p>
        :rtype: str
        """
        return self._QuotaStatus

    @QuotaStatus.setter
    def QuotaStatus(self, QuotaStatus):
        self._QuotaStatus = QuotaStatus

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
        self._ApiKeyId = params.get("ApiKeyId")
        self._Name = params.get("Name")
        self._ApiKey = params.get("ApiKey")
        self._Remark = params.get("Remark")
        self._Platform = params.get("Platform")
        self._Uin = params.get("Uin")
        self._SubUin = params.get("SubUin")
        self._Status = params.get("Status")
        self._BindType = params.get("BindType")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._AppId = params.get("AppId")
        self._Editable = params.get("Editable")
        if params.get("BindingItems") is not None:
            self._BindingItems = []
            for item in params.get("BindingItems"):
                obj = BindingItem()
                obj._deserialize(item)
                self._BindingItems.append(obj)
        self._IpWhitelist = params.get("IpWhitelist")
        self._Creator = params.get("Creator")
        if params.get("QuotaSet") is not None:
            self._QuotaSet = []
            for item in params.get("QuotaSet"):
                obj = QuotaInfo()
                obj._deserialize(item)
                self._QuotaSet.append(obj)
        self._QuotaStatus = params.get("QuotaStatus")
        self._RequestId = params.get("RequestId")


class DescribeEndpointRequest(AbstractModel):
    r"""DescribeEndpoint请求参数结构体

    """

    def __init__(self):
        r"""
        :param _EndpointId: <p>推理服务 ID。可通过 DescribeEndpointList 接口获取。</p>
        :type EndpointId: str
        """
        self._EndpointId = None

    @property
    def EndpointId(self):
        r"""<p>推理服务 ID。可通过 DescribeEndpointList 接口获取。</p>
        :rtype: str
        """
        return self._EndpointId

    @EndpointId.setter
    def EndpointId(self, EndpointId):
        self._EndpointId = EndpointId


    def _deserialize(self, params):
        self._EndpointId = params.get("EndpointId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEndpointResponse(AbstractModel):
    r"""DescribeEndpoint返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Endpoint: <p>推理服务详情。</p>
        :type Endpoint: :class:`tencentcloud.tokenhub.v20260322.models.EndpointDetail`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Endpoint = None
        self._RequestId = None

    @property
    def Endpoint(self):
        r"""<p>推理服务详情。</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.EndpointDetail`
        """
        return self._Endpoint

    @Endpoint.setter
    def Endpoint(self, Endpoint):
        self._Endpoint = Endpoint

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
        if params.get("Endpoint") is not None:
            self._Endpoint = EndpointDetail()
            self._Endpoint._deserialize(params.get("Endpoint"))
        self._RequestId = params.get("RequestId")


class DescribeGlossariesRequest(AbstractModel):
    r"""DescribeGlossaries请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Limit: 返回数量。默认为 20，最大值为 100。
        :type Limit: int
        :param _Offset: 偏移量。默认为 0。
        :type Offset: int
        :param _Filters: 过滤条件列表。支持的过滤字段：GlossaryId（术语库 ID）、Name（名称）、Source（源语言代码）、Target（目标语言代码）。
        :type Filters: list of RequestFilter
        :param _Sorts: 排序条件列表。支持的排序字段：CreatedTime（创建时间）、UpdatedTime（更新时间）。
        :type Sorts: list of RequestSort
        """
        self._Limit = None
        self._Offset = None
        self._Filters = None
        self._Sorts = None

    @property
    def Limit(self):
        r"""返回数量。默认为 20，最大值为 100。
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""偏移量。默认为 0。
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Filters(self):
        r"""过滤条件列表。支持的过滤字段：GlossaryId（术语库 ID）、Name（名称）、Source（源语言代码）、Target（目标语言代码）。
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""排序条件列表。支持的排序字段：CreatedTime（创建时间）、UpdatedTime（更新时间）。
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGlossariesResponse(AbstractModel):
    r"""DescribeGlossaries返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Items: 术语库列表。
        :type Items: list of GlossaryItem
        :param _TotalCount: 符合条件的术语库总数。
        :type TotalCount: int
        :param _Current: 当前页码。
        :type Current: int
        :param _PageSize: 每页大小。
        :type PageSize: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Items = None
        self._TotalCount = None
        self._Current = None
        self._PageSize = None
        self._RequestId = None

    @property
    def Items(self):
        r"""术语库列表。
        :rtype: list of GlossaryItem
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

    @property
    def TotalCount(self):
        r"""符合条件的术语库总数。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Current(self):
        r"""当前页码。
        :rtype: int
        """
        return self._Current

    @Current.setter
    def Current(self, Current):
        self._Current = Current

    @property
    def PageSize(self):
        r"""每页大小。
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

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
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = GlossaryItem()
                obj._deserialize(item)
                self._Items.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._Current = params.get("Current")
        self._PageSize = params.get("PageSize")
        self._RequestId = params.get("RequestId")


class DescribeGlossaryEntriesRequest(AbstractModel):
    r"""DescribeGlossaryEntries请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlossaryId: 术语库 ID。可通过 DescribeGlossaries 接口获取。
        :type GlossaryId: str
        :param _Page: 页码。默认为 1。
        :type Page: int
        :param _PageSize: 每页大小。默认为 20，最大值为 200。
        :type PageSize: int
        """
        self._GlossaryId = None
        self._Page = None
        self._PageSize = None

    @property
    def GlossaryId(self):
        r"""术语库 ID。可通过 DescribeGlossaries 接口获取。
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Page(self):
        r"""页码。默认为 1。
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""每页大小。默认为 20，最大值为 200。
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGlossaryEntriesResponse(AbstractModel):
    r"""DescribeGlossaryEntries返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Entries: 术语条目列表。
        :type Entries: list of GlossaryEntryItem
        :param _Total: 符合条件的术语条目总数。
        :type Total: int
        :param _Page: 当前页码。
        :type Page: int
        :param _PageSize: 每页大小。
        :type PageSize: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Entries = None
        self._Total = None
        self._Page = None
        self._PageSize = None
        self._RequestId = None

    @property
    def Entries(self):
        r"""术语条目列表。
        :rtype: list of GlossaryEntryItem
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries

    @property
    def Total(self):
        r"""符合条件的术语条目总数。
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Page(self):
        r"""当前页码。
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""每页大小。
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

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
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = GlossaryEntryItem()
                obj._deserialize(item)
                self._Entries.append(obj)
        self._Total = params.get("Total")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._RequestId = params.get("RequestId")


class DescribeModelCapabilityListRequest(AbstractModel):
    r"""DescribeModelCapabilityList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Source: <p>API 来源。取值：Model（模型广场）、ApiKey（推理服务）。默认值为 Model。</p>
        :type Source: str
        :param _ModelId: <p>模型 ID，不传则查询所有能力，传入则查询指定模型的能力。可通过 DescribeModelList 接口获取。</p>
        :type ModelId: str
        :param _Limit: <p>返回数量，默认为 20，最大值为 100。</p>
        :type Limit: int
        :param _Offset: <p>偏移量，默认为 0。</p>
        :type Offset: int
        :param _Filters: <p>过滤条件列表。支持的过滤字段：CapabilityName。</p>
        :type Filters: list of RequestFilter
        :param _Sorts: <p>排序条件列表。</p>
        :type Sorts: list of RequestSort
        """
        self._Source = None
        self._ModelId = None
        self._Limit = None
        self._Offset = None
        self._Filters = None
        self._Sorts = None

    @property
    def Source(self):
        r"""<p>API 来源。取值：Model（模型广场）、ApiKey（推理服务）。默认值为 Model。</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def ModelId(self):
        r"""<p>模型 ID，不传则查询所有能力，传入则查询指定模型的能力。可通过 DescribeModelList 接口获取。</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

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
    def Offset(self):
        r"""<p>偏移量，默认为 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Filters(self):
        r"""<p>过滤条件列表。支持的过滤字段：CapabilityName。</p>
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""<p>排序条件列表。</p>
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Source = params.get("Source")
        self._ModelId = params.get("ModelId")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeModelCapabilityListResponse(AbstractModel):
    r"""DescribeModelCapabilityList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CapabilitySet: <p>能力列表。</p>
        :type CapabilitySet: list of ModelCapability
        :param _TotalCount: <p>符合条件的能力总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CapabilitySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def CapabilitySet(self):
        r"""<p>能力列表。</p>
        :rtype: list of ModelCapability
        """
        return self._CapabilitySet

    @CapabilitySet.setter
    def CapabilitySet(self, CapabilitySet):
        self._CapabilitySet = CapabilitySet

    @property
    def TotalCount(self):
        r"""<p>符合条件的能力总数。</p>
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
        if params.get("CapabilitySet") is not None:
            self._CapabilitySet = []
            for item in params.get("CapabilitySet"):
                obj = ModelCapability()
                obj._deserialize(item)
                self._CapabilitySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeModelEndpointListRequest(AbstractModel):
    r"""DescribeModelEndpointList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>偏移量，从 0 开始，默认为 0。</p>
        :type Offset: int
        :param _Limit: <p>每页返回数量，默认为 20，最大值为 100。</p>
        :type Limit: int
        :param _Filters: <p>过滤条件列表。支持的过滤字段：Status（状态，取值 ACTIVE/INACTIVE）、ChargeType（计费方式，取值 FREE/TOKEN）、RequestSource（创建来源，取值 MC/GW）、ModelName（模型名称）、ModelId（模型 ID）、PaymentEnabled（是否已开启后付费，取值 true/false）。</p>
        :type Filters: list of RequestFilter
        :param _Sorts: <p>排序条件列表。支持的排序字段：CreatedTime、UpdatedTime。不传时使用默认排序规则。</p>
        :type Sorts: list of RequestSort
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._Sorts = None

    @property
    def Offset(self):
        r"""<p>偏移量，从 0 开始，默认为 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页返回数量，默认为 20，最大值为 100。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件列表。支持的过滤字段：Status（状态，取值 ACTIVE/INACTIVE）、ChargeType（计费方式，取值 FREE/TOKEN）、RequestSource（创建来源，取值 MC/GW）、ModelName（模型名称）、ModelId（模型 ID）、PaymentEnabled（是否已开启后付费，取值 true/false）。</p>
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""<p>排序条件列表。支持的排序字段：CreatedTime、UpdatedTime。不传时使用默认排序规则。</p>
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeModelEndpointListResponse(AbstractModel):
    r"""DescribeModelEndpointList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ModelEndpointSet: <p>模型接入点列表。</p>
        :type ModelEndpointSet: list of ModelEndpointView
        :param _TotalCount: <p>符合条件的总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ModelEndpointSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ModelEndpointSet(self):
        r"""<p>模型接入点列表。</p>
        :rtype: list of ModelEndpointView
        """
        return self._ModelEndpointSet

    @ModelEndpointSet.setter
    def ModelEndpointSet(self, ModelEndpointSet):
        self._ModelEndpointSet = ModelEndpointSet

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
        if params.get("ModelEndpointSet") is not None:
            self._ModelEndpointSet = []
            for item in params.get("ModelEndpointSet"):
                obj = ModelEndpointView()
                obj._deserialize(item)
                self._ModelEndpointSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeModelListRequest(AbstractModel):
    r"""DescribeModelList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ModelIds: <p>模型 ID 列表。最多支持 10 个，不支持重复。</p>
        :type ModelIds: list of str
        :param _ModelNames: <p>模型名称列表。最多支持 10 个，不支持重复。</p>
        :type ModelNames: list of str
        :param _ModelTypes: <p>模型类型列表，筛选指定类型的模型。最多支持 10 个，不支持重复。取值：Text（文本）、Vision（视觉）、Multimodal（多模态）、Speech（语音）、Embedding（向量）。</p>
        :type ModelTypes: list of str
        :param _Tags: <p>模型标签</p>
        :type Tags: list of str
        :param _Limit: <p>返回数量，默认为 20，最大值为 100。</p>
        :type Limit: int
        :param _Offset: <p>偏移量，默认为 0。</p>
        :type Offset: int
        """
        self._ModelIds = None
        self._ModelNames = None
        self._ModelTypes = None
        self._Tags = None
        self._Limit = None
        self._Offset = None

    @property
    def ModelIds(self):
        r"""<p>模型 ID 列表。最多支持 10 个，不支持重复。</p>
        :rtype: list of str
        """
        return self._ModelIds

    @ModelIds.setter
    def ModelIds(self, ModelIds):
        self._ModelIds = ModelIds

    @property
    def ModelNames(self):
        r"""<p>模型名称列表。最多支持 10 个，不支持重复。</p>
        :rtype: list of str
        """
        return self._ModelNames

    @ModelNames.setter
    def ModelNames(self, ModelNames):
        self._ModelNames = ModelNames

    @property
    def ModelTypes(self):
        r"""<p>模型类型列表，筛选指定类型的模型。最多支持 10 个，不支持重复。取值：Text（文本）、Vision（视觉）、Multimodal（多模态）、Speech（语音）、Embedding（向量）。</p>
        :rtype: list of str
        """
        return self._ModelTypes

    @ModelTypes.setter
    def ModelTypes(self, ModelTypes):
        self._ModelTypes = ModelTypes

    @property
    def Tags(self):
        r"""<p>模型标签</p>
        :rtype: list of str
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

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
    def Offset(self):
        r"""<p>偏移量，默认为 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset


    def _deserialize(self, params):
        self._ModelIds = params.get("ModelIds")
        self._ModelNames = params.get("ModelNames")
        self._ModelTypes = params.get("ModelTypes")
        self._Tags = params.get("Tags")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeModelListResponse(AbstractModel):
    r"""DescribeModelList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ModelSet: <p>模型列表。</p>
        :type ModelSet: list of Model
        :param _TotalCount: <p>符合条件的模型总数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ModelSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ModelSet(self):
        r"""<p>模型列表。</p>
        :rtype: list of Model
        """
        return self._ModelSet

    @ModelSet.setter
    def ModelSet(self, ModelSet):
        self._ModelSet = ModelSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的模型总数。</p>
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
        if params.get("ModelSet") is not None:
            self._ModelSet = []
            for item in params.get("ModelSet"):
                obj = Model()
                obj._deserialize(item)
                self._ModelSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeModelQuotaRequest(AbstractModel):
    r"""DescribeModelQuota请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ModelId: <p>模型 ID。可通过 DescribeModelList 获取。</p>
        :type ModelId: str
        """
        self._ModelId = None

    @property
    def ModelId(self):
        r"""<p>模型 ID。可通过 DescribeModelList 获取。</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId


    def _deserialize(self, params):
        self._ModelId = params.get("ModelId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeModelQuotaResponse(AbstractModel):
    r"""DescribeModelQuota返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ModelId: <p>模型 ID。</p>
        :type ModelId: str
        :param _TPMLimit: <p>TPM 限制（Tokens Per Minute）。模型无配额配置时不返回此字段。</p>
        :type TPMLimit: int
        :param _RPMLimit: <p>RPM 限制（Request Per Minute）。模型无配额配置时不返回此字段。</p>
        :type RPMLimit: int
        :param _TPMInputQuotaLimit: <p>TPM 保障包 input 配额</p>
        :type TPMInputQuotaLimit: int
        :param _TPMOutputQuotaLimit: <p>TPM 保障包 output 配额</p>
        :type TPMOutputQuotaLimit: int
        :param _TPMInputReserveLimit: <p>TPM 预留 input 配额</p>
        :type TPMInputReserveLimit: int
        :param _TPMOutputReserveLimit: <p>TPM 预留 output 配额</p>
        :type TPMOutputReserveLimit: int
        :param _TPMInputReservePostPaidLimit: <p>TPM 预留后付费 input 配额</p>
        :type TPMInputReservePostPaidLimit: int
        :param _TPMOutputReservePostPaidLimit: <p>TPM 预留后付费 output 配额</p>
        :type TPMOutputReservePostPaidLimit: int
        :param _FlexEnabled: <p>是否开通 Flex 低优模式</p>
        :type FlexEnabled: bool
        :param _FlexTpmLimit: <p>当前用户该模型生效的 Flex TPM 额度</p>
        :type FlexTpmLimit: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ModelId = None
        self._TPMLimit = None
        self._RPMLimit = None
        self._TPMInputQuotaLimit = None
        self._TPMOutputQuotaLimit = None
        self._TPMInputReserveLimit = None
        self._TPMOutputReserveLimit = None
        self._TPMInputReservePostPaidLimit = None
        self._TPMOutputReservePostPaidLimit = None
        self._FlexEnabled = None
        self._FlexTpmLimit = None
        self._RequestId = None

    @property
    def ModelId(self):
        r"""<p>模型 ID。</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def TPMLimit(self):
        r"""<p>TPM 限制（Tokens Per Minute）。模型无配额配置时不返回此字段。</p>
        :rtype: int
        """
        return self._TPMLimit

    @TPMLimit.setter
    def TPMLimit(self, TPMLimit):
        self._TPMLimit = TPMLimit

    @property
    def RPMLimit(self):
        r"""<p>RPM 限制（Request Per Minute）。模型无配额配置时不返回此字段。</p>
        :rtype: int
        """
        return self._RPMLimit

    @RPMLimit.setter
    def RPMLimit(self, RPMLimit):
        self._RPMLimit = RPMLimit

    @property
    def TPMInputQuotaLimit(self):
        r"""<p>TPM 保障包 input 配额</p>
        :rtype: int
        """
        return self._TPMInputQuotaLimit

    @TPMInputQuotaLimit.setter
    def TPMInputQuotaLimit(self, TPMInputQuotaLimit):
        self._TPMInputQuotaLimit = TPMInputQuotaLimit

    @property
    def TPMOutputQuotaLimit(self):
        r"""<p>TPM 保障包 output 配额</p>
        :rtype: int
        """
        return self._TPMOutputQuotaLimit

    @TPMOutputQuotaLimit.setter
    def TPMOutputQuotaLimit(self, TPMOutputQuotaLimit):
        self._TPMOutputQuotaLimit = TPMOutputQuotaLimit

    @property
    def TPMInputReserveLimit(self):
        r"""<p>TPM 预留 input 配额</p>
        :rtype: int
        """
        return self._TPMInputReserveLimit

    @TPMInputReserveLimit.setter
    def TPMInputReserveLimit(self, TPMInputReserveLimit):
        self._TPMInputReserveLimit = TPMInputReserveLimit

    @property
    def TPMOutputReserveLimit(self):
        r"""<p>TPM 预留 output 配额</p>
        :rtype: int
        """
        return self._TPMOutputReserveLimit

    @TPMOutputReserveLimit.setter
    def TPMOutputReserveLimit(self, TPMOutputReserveLimit):
        self._TPMOutputReserveLimit = TPMOutputReserveLimit

    @property
    def TPMInputReservePostPaidLimit(self):
        r"""<p>TPM 预留后付费 input 配额</p>
        :rtype: int
        """
        return self._TPMInputReservePostPaidLimit

    @TPMInputReservePostPaidLimit.setter
    def TPMInputReservePostPaidLimit(self, TPMInputReservePostPaidLimit):
        self._TPMInputReservePostPaidLimit = TPMInputReservePostPaidLimit

    @property
    def TPMOutputReservePostPaidLimit(self):
        r"""<p>TPM 预留后付费 output 配额</p>
        :rtype: int
        """
        return self._TPMOutputReservePostPaidLimit

    @TPMOutputReservePostPaidLimit.setter
    def TPMOutputReservePostPaidLimit(self, TPMOutputReservePostPaidLimit):
        self._TPMOutputReservePostPaidLimit = TPMOutputReservePostPaidLimit

    @property
    def FlexEnabled(self):
        r"""<p>是否开通 Flex 低优模式</p>
        :rtype: bool
        """
        return self._FlexEnabled

    @FlexEnabled.setter
    def FlexEnabled(self, FlexEnabled):
        self._FlexEnabled = FlexEnabled

    @property
    def FlexTpmLimit(self):
        r"""<p>当前用户该模型生效的 Flex TPM 额度</p>
        :rtype: int
        """
        return self._FlexTpmLimit

    @FlexTpmLimit.setter
    def FlexTpmLimit(self, FlexTpmLimit):
        self._FlexTpmLimit = FlexTpmLimit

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
        self._ModelId = params.get("ModelId")
        self._TPMLimit = params.get("TPMLimit")
        self._RPMLimit = params.get("RPMLimit")
        self._TPMInputQuotaLimit = params.get("TPMInputQuotaLimit")
        self._TPMOutputQuotaLimit = params.get("TPMOutputQuotaLimit")
        self._TPMInputReserveLimit = params.get("TPMInputReserveLimit")
        self._TPMOutputReserveLimit = params.get("TPMOutputReserveLimit")
        self._TPMInputReservePostPaidLimit = params.get("TPMInputReservePostPaidLimit")
        self._TPMOutputReservePostPaidLimit = params.get("TPMOutputReservePostPaidLimit")
        self._FlexEnabled = params.get("FlexEnabled")
        self._FlexTpmLimit = params.get("FlexTpmLimit")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanApiKeyListRequest(AbstractModel):
    r"""DescribeTokenPlanApiKeyList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TeamId: 套餐 ID。可通过DescribeTokenPlanList接口获取。
        :type TeamId: str
        :param _Offset: 分页查询偏移量，默认为 0。
        :type Offset: int
        :param _Limit: 分页查询返回数量，默认为 20，最大值为 100。
        :type Limit: int
        :param _Filters: 分页查询过滤条件列表。支持的过滤字段：ApiKeyId （API Key ID）、Name （API Key 名称）、Status （API Key是否可用）、StopReason （API Key停用原因）、UseStatus （API Key用户侧开关）。
        :type Filters: list of RequestFilter
        :param _Sorts: 分页查询排序条件列表。支持的排序字段：CreatedAt（创建时间）、UpdatedAt（更新时间）。默认按 CreatedAt 降序。
        :type Sorts: list of RequestSort
        """
        self._TeamId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._Sorts = None

    @property
    def TeamId(self):
        r"""套餐 ID。可通过DescribeTokenPlanList接口获取。
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def Offset(self):
        r"""分页查询偏移量，默认为 0。
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页查询返回数量，默认为 20，最大值为 100。
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""分页查询过滤条件列表。支持的过滤字段：ApiKeyId （API Key ID）、Name （API Key 名称）、Status （API Key是否可用）、StopReason （API Key停用原因）、UseStatus （API Key用户侧开关）。
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""分页查询排序条件列表。支持的排序字段：CreatedAt（创建时间）、UpdatedAt（更新时间）。默认按 CreatedAt 降序。
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanApiKeyListResponse(AbstractModel):
    r"""DescribeTokenPlanApiKeyList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeySet: API Key 列表。
        :type ApiKeySet: list of TokenPlanApiKeyListItem
        :param _TotalCount: API Key总数量。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApiKeySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ApiKeySet(self):
        r"""API Key 列表。
        :rtype: list of TokenPlanApiKeyListItem
        """
        return self._ApiKeySet

    @ApiKeySet.setter
    def ApiKeySet(self, ApiKeySet):
        self._ApiKeySet = ApiKeySet

    @property
    def TotalCount(self):
        r"""API Key总数量。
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
        if params.get("ApiKeySet") is not None:
            self._ApiKeySet = []
            for item in params.get("ApiKeySet"):
                obj = TokenPlanApiKeyListItem()
                obj._deserialize(item)
                self._ApiKeySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanApiKeyRequest(AbstractModel):
    r"""DescribeTokenPlanApiKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID。可通过DescribeTokenPlanApiKeyList接口获取。
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID。可通过DescribeTokenPlanApiKeyList接口获取。
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanApiKeyResponse(AbstractModel):
    r"""DescribeTokenPlanApiKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKey: API Key 详情信息。
        :type ApiKey: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanApiKeyInfo`
        :param _Balance: API Key 额度及用量信息。
        :type Balance: :class:`tencentcloud.tokenhub.v20260322.models.SubPackageBalance`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApiKey = None
        self._Balance = None
        self._RequestId = None

    @property
    def ApiKey(self):
        r"""API Key 详情信息。
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanApiKeyInfo`
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Balance(self):
        r"""API Key 额度及用量信息。
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.SubPackageBalance`
        """
        return self._Balance

    @Balance.setter
    def Balance(self, Balance):
        self._Balance = Balance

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
        if params.get("ApiKey") is not None:
            self._ApiKey = TokenPlanApiKeyInfo()
            self._ApiKey._deserialize(params.get("ApiKey"))
        if params.get("Balance") is not None:
            self._Balance = SubPackageBalance()
            self._Balance._deserialize(params.get("Balance"))
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanApiKeySecretRequest(AbstractModel):
    r"""DescribeTokenPlanApiKeySecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID。可通过DescribeTokenPlanApiKeyList接口获取。
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID。可通过DescribeTokenPlanApiKeyList接口获取。
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanApiKeySecretResponse(AbstractModel):
    r"""DescribeTokenPlanApiKeySecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: APIKey ID。
        :type ApiKeyId: str
        :param _ApiKey: APIKey 密钥值（明文）。请妥善保管。
        :type ApiKey: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApiKeyId = None
        self._ApiKey = None
        self._RequestId = None

    @property
    def ApiKeyId(self):
        r"""APIKey ID。
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKey(self):
        r"""APIKey 密钥值（明文）。请妥善保管。
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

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
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKey = params.get("ApiKey")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanApiKeyUsageDetailRequest(AbstractModel):
    r"""DescribeTokenPlanApiKeyUsageDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TeamId: 套餐 ID。可通过DescribeTokenPlanList接口获取。
        :type TeamId: str
        :param _From: 起始时间，RFC3339 格式。不传默认为结束时间前 15 分钟。
        :type From: str
        :param _To: 结束时间，RFC3339 格式。不传默认为当前时间。
        :type To: str
        :param _Sort: 排序方式。取值：asc（升序）、desc（降序），默认为 desc。
        :type Sort: str
        :param _Limit: 返回条数，默认为 20，最大值为 100。
        :type Limit: int
        :param _Context: 翻页上下文，首次查询不传，后续传入上次返回的 Context，直到 ListOver 为 true。
        :type Context: str
        :param _ApiKeyId: 按 API Key ID 精确过滤。最大 128 字符。与 ApiKeyName 至少需传入其一，都传时以 ApiKeyId 为准。可通过 DescribeTokenPlanApiKeyList 接口获取。
        :type ApiKeyId: str
        :param _ApiKeyName: 按 API Key 名称模糊过滤。最大 64 字符。与 ApiKeyId 至少需传入其一，都传时以 ApiKeyId 为准。
        :type ApiKeyName: str
        :param _ModelName: 按模型 ID (Model ID) 精确过滤。需要按模型名称过滤时传入该字段。
        :type ModelName: str
        """
        self._TeamId = None
        self._From = None
        self._To = None
        self._Sort = None
        self._Limit = None
        self._Context = None
        self._ApiKeyId = None
        self._ApiKeyName = None
        self._ModelName = None

    @property
    def TeamId(self):
        r"""套餐 ID。可通过DescribeTokenPlanList接口获取。
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def From(self):
        r"""起始时间，RFC3339 格式。不传默认为结束时间前 15 分钟。
        :rtype: str
        """
        return self._From

    @From.setter
    def From(self, From):
        self._From = From

    @property
    def To(self):
        r"""结束时间，RFC3339 格式。不传默认为当前时间。
        :rtype: str
        """
        return self._To

    @To.setter
    def To(self, To):
        self._To = To

    @property
    def Sort(self):
        r"""排序方式。取值：asc（升序）、desc（降序），默认为 desc。
        :rtype: str
        """
        return self._Sort

    @Sort.setter
    def Sort(self, Sort):
        self._Sort = Sort

    @property
    def Limit(self):
        r"""返回条数，默认为 20，最大值为 100。
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Context(self):
        r"""翻页上下文，首次查询不传，后续传入上次返回的 Context，直到 ListOver 为 true。
        :rtype: str
        """
        return self._Context

    @Context.setter
    def Context(self, Context):
        self._Context = Context

    @property
    def ApiKeyId(self):
        r"""按 API Key ID 精确过滤。最大 128 字符。与 ApiKeyName 至少需传入其一，都传时以 ApiKeyId 为准。可通过 DescribeTokenPlanApiKeyList 接口获取。
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKeyName(self):
        r"""按 API Key 名称模糊过滤。最大 64 字符。与 ApiKeyId 至少需传入其一，都传时以 ApiKeyId 为准。
        :rtype: str
        """
        return self._ApiKeyName

    @ApiKeyName.setter
    def ApiKeyName(self, ApiKeyName):
        self._ApiKeyName = ApiKeyName

    @property
    def ModelName(self):
        r"""按模型 ID (Model ID) 精确过滤。需要按模型名称过滤时传入该字段。
        :rtype: str
        """
        return self._ModelName

    @ModelName.setter
    def ModelName(self, ModelName):
        self._ModelName = ModelName


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._From = params.get("From")
        self._To = params.get("To")
        self._Sort = params.get("Sort")
        self._Limit = params.get("Limit")
        self._Context = params.get("Context")
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKeyName = params.get("ApiKeyName")
        self._ModelName = params.get("ModelName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanApiKeyUsageDetailResponse(AbstractModel):
    r"""DescribeTokenPlanApiKeyUsageDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Context: 翻页上下文，传入下一次请求的 Context 参数继续翻页。
        :type Context: str
        :param _ListOver: 是否已到末尾，为 true 时无需继续翻页。
        :type ListOver: bool
        :param _List: 调用明细列表。
        :type List: list of UsageDetailItem
        :param _ProductType: 	 套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）
        :type ProductType: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Context = None
        self._ListOver = None
        self._List = None
        self._ProductType = None
        self._RequestId = None

    @property
    def Context(self):
        r"""翻页上下文，传入下一次请求的 Context 参数继续翻页。
        :rtype: str
        """
        return self._Context

    @Context.setter
    def Context(self, Context):
        self._Context = Context

    @property
    def ListOver(self):
        r"""是否已到末尾，为 true 时无需继续翻页。
        :rtype: bool
        """
        return self._ListOver

    @ListOver.setter
    def ListOver(self, ListOver):
        self._ListOver = ListOver

    @property
    def List(self):
        r"""调用明细列表。
        :rtype: list of UsageDetailItem
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List

    @property
    def ProductType(self):
        r"""	 套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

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
        self._Context = params.get("Context")
        self._ListOver = params.get("ListOver")
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = UsageDetailItem()
                obj._deserialize(item)
                self._List.append(obj)
        self._ProductType = params.get("ProductType")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanListRequest(AbstractModel):
    r"""DescribeTokenPlanList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: 分页查询偏移量，默认为 0。
        :type Offset: int
        :param _Limit: 分页查询返回数量，默认为 20，最大值为 100。
        :type Limit: int
        :param _Filters: 分页查询过滤条件列表。支持的过滤字段：TeamId（套餐 ID）、Name（套餐名称）、StopReason（关停原因）、ProductType（套餐类型）。
        :type Filters: list of RequestFilter
        :param _Sorts: 排序条件列表。支持的排序字段：CreatedAt（创建时间）、UpdatedAt（更新时间）。默认按 CreatedAt 降序。
        :type Sorts: list of RequestSort
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._Sorts = None

    @property
    def Offset(self):
        r"""分页查询偏移量，默认为 0。
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页查询返回数量，默认为 20，最大值为 100。
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""分页查询过滤条件列表。支持的过滤字段：TeamId（套餐 ID）、Name（套餐名称）、StopReason（关停原因）、ProductType（套餐类型）。
        :rtype: list of RequestFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Sorts(self):
        r"""排序条件列表。支持的排序字段：CreatedAt（创建时间）、UpdatedAt（更新时间）。默认按 CreatedAt 降序。
        :rtype: list of RequestSort
        """
        return self._Sorts

    @Sorts.setter
    def Sorts(self, Sorts):
        self._Sorts = Sorts


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = RequestFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("Sorts") is not None:
            self._Sorts = []
            for item in params.get("Sorts"):
                obj = RequestSort()
                obj._deserialize(item)
                self._Sorts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanListResponse(AbstractModel):
    r"""DescribeTokenPlanList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TokenPlanSet: 套餐列表。
        :type TokenPlanSet: list of TokenPlanListItem
        :param _TotalCount: 套餐总数量。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TokenPlanSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def TokenPlanSet(self):
        r"""套餐列表。
        :rtype: list of TokenPlanListItem
        """
        return self._TokenPlanSet

    @TokenPlanSet.setter
    def TokenPlanSet(self, TokenPlanSet):
        self._TokenPlanSet = TokenPlanSet

    @property
    def TotalCount(self):
        r"""套餐总数量。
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
        if params.get("TokenPlanSet") is not None:
            self._TokenPlanSet = []
            for item in params.get("TokenPlanSet"):
                obj = TokenPlanListItem()
                obj._deserialize(item)
                self._TokenPlanSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanPersonalPackageRequest(AbstractModel):
    r"""DescribeTokenPlanPersonalPackage请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ProductType: <p>产品类型。取值：personal（个人版）、personal-hunyuan（个人版混元）。</p>
        :type ProductType: str
        """
        self._ProductType = None

    @property
    def ProductType(self):
        r"""<p>产品类型。取值：personal（个人版）、personal-hunyuan（个人版混元）。</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType


    def _deserialize(self, params):
        self._ProductType = params.get("ProductType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanPersonalPackageResponse(AbstractModel):
    r"""DescribeTokenPlanPersonalPackage返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ProductType: <p>产品类型。</p>
        :type ProductType: str
        :param _PackageStatus: <p>套餐状态。取值：active（生效中）、processing（处理中）、failed（创建失败）、isolated（隔离/欠费）、destroyed（已销毁）、used_up（额度用尽）、stopped（已停止）、unpurchased（未购买）。</p>
        :type PackageStatus: str
        :param _ResourceId: <p>计费资源ID</p>
        :type ResourceId: str
        :param _TotalCredits: <p>总额度，计量单位：积分（Credits）。</p>
        :type TotalCredits: str
        :param _TotalUsed: <p>已使用额度，计量单位：积分（Credits）。</p>
        :type TotalUsed: str
        :param _CycleCredits: <p>单周期额度，计量单位：积分（Credits）。</p>
        :type CycleCredits: str
        :param _TotalCycles: <p>总周期数。</p>
        :type TotalCycles: int
        :param _CurrentCycle: <p>当前周期序号。</p>
        :type CurrentCycle: int
        :param _RemainCycles: <p>剩余周期数。</p>
        :type RemainCycles: int
        :param _StartTime: <p>套餐生效时间，ISO 8601 格式。</p>
        :type StartTime: str
        :param _ExpireTime: <p>套餐过期时间，ISO 8601 格式。</p>
        :type ExpireTime: str
        :param _PeriodEndDate: <p>当前周期到期日，ISO 8601 格式。</p>
        :type PeriodEndDate: str
        :param _AutoRenewFlag: <p>自动续费标识。取值：0（未开启）、1（已开启）。</p>
        :type AutoRenewFlag: int
        :param _OutputToken: <p>输出token数</p><p>单位：tokens</p>
        :type OutputToken: int
        :param _InputToken: <p>输入token数</p><p>单位：token</p>
        :type InputToken: int
        :param _CacheToken: <p>缓存命中token数</p><p>单位：token</p>
        :type CacheToken: int
        :param _CacheWrite5mToken: <p>写缓存（5 分钟 TTL）Token 用量</p>
        :type CacheWrite5mToken: int
        :param _CacheWrite1hToken: <p>写缓存（1 小时 TTL）Token 用量</p>
        :type CacheWrite1hToken: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ProductType = None
        self._PackageStatus = None
        self._ResourceId = None
        self._TotalCredits = None
        self._TotalUsed = None
        self._CycleCredits = None
        self._TotalCycles = None
        self._CurrentCycle = None
        self._RemainCycles = None
        self._StartTime = None
        self._ExpireTime = None
        self._PeriodEndDate = None
        self._AutoRenewFlag = None
        self._OutputToken = None
        self._InputToken = None
        self._CacheToken = None
        self._CacheWrite5mToken = None
        self._CacheWrite1hToken = None
        self._RequestId = None

    @property
    def ProductType(self):
        r"""<p>产品类型。</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def PackageStatus(self):
        r"""<p>套餐状态。取值：active（生效中）、processing（处理中）、failed（创建失败）、isolated（隔离/欠费）、destroyed（已销毁）、used_up（额度用尽）、stopped（已停止）、unpurchased（未购买）。</p>
        :rtype: str
        """
        return self._PackageStatus

    @PackageStatus.setter
    def PackageStatus(self, PackageStatus):
        self._PackageStatus = PackageStatus

    @property
    def ResourceId(self):
        r"""<p>计费资源ID</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def TotalCredits(self):
        r"""<p>总额度，计量单位：积分（Credits）。</p>
        :rtype: str
        """
        return self._TotalCredits

    @TotalCredits.setter
    def TotalCredits(self, TotalCredits):
        self._TotalCredits = TotalCredits

    @property
    def TotalUsed(self):
        r"""<p>已使用额度，计量单位：积分（Credits）。</p>
        :rtype: str
        """
        return self._TotalUsed

    @TotalUsed.setter
    def TotalUsed(self, TotalUsed):
        self._TotalUsed = TotalUsed

    @property
    def CycleCredits(self):
        r"""<p>单周期额度，计量单位：积分（Credits）。</p>
        :rtype: str
        """
        return self._CycleCredits

    @CycleCredits.setter
    def CycleCredits(self, CycleCredits):
        self._CycleCredits = CycleCredits

    @property
    def TotalCycles(self):
        r"""<p>总周期数。</p>
        :rtype: int
        """
        return self._TotalCycles

    @TotalCycles.setter
    def TotalCycles(self, TotalCycles):
        self._TotalCycles = TotalCycles

    @property
    def CurrentCycle(self):
        r"""<p>当前周期序号。</p>
        :rtype: int
        """
        return self._CurrentCycle

    @CurrentCycle.setter
    def CurrentCycle(self, CurrentCycle):
        self._CurrentCycle = CurrentCycle

    @property
    def RemainCycles(self):
        r"""<p>剩余周期数。</p>
        :rtype: int
        """
        return self._RemainCycles

    @RemainCycles.setter
    def RemainCycles(self, RemainCycles):
        self._RemainCycles = RemainCycles

    @property
    def StartTime(self):
        r"""<p>套餐生效时间，ISO 8601 格式。</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def ExpireTime(self):
        r"""<p>套餐过期时间，ISO 8601 格式。</p>
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def PeriodEndDate(self):
        r"""<p>当前周期到期日，ISO 8601 格式。</p>
        :rtype: str
        """
        return self._PeriodEndDate

    @PeriodEndDate.setter
    def PeriodEndDate(self, PeriodEndDate):
        self._PeriodEndDate = PeriodEndDate

    @property
    def AutoRenewFlag(self):
        r"""<p>自动续费标识。取值：0（未开启）、1（已开启）。</p>
        :rtype: int
        """
        return self._AutoRenewFlag

    @AutoRenewFlag.setter
    def AutoRenewFlag(self, AutoRenewFlag):
        self._AutoRenewFlag = AutoRenewFlag

    @property
    def OutputToken(self):
        r"""<p>输出token数</p><p>单位：tokens</p>
        :rtype: int
        """
        return self._OutputToken

    @OutputToken.setter
    def OutputToken(self, OutputToken):
        self._OutputToken = OutputToken

    @property
    def InputToken(self):
        r"""<p>输入token数</p><p>单位：token</p>
        :rtype: int
        """
        return self._InputToken

    @InputToken.setter
    def InputToken(self, InputToken):
        self._InputToken = InputToken

    @property
    def CacheToken(self):
        r"""<p>缓存命中token数</p><p>单位：token</p>
        :rtype: int
        """
        return self._CacheToken

    @CacheToken.setter
    def CacheToken(self, CacheToken):
        self._CacheToken = CacheToken

    @property
    def CacheWrite5mToken(self):
        r"""<p>写缓存（5 分钟 TTL）Token 用量</p>
        :rtype: int
        """
        return self._CacheWrite5mToken

    @CacheWrite5mToken.setter
    def CacheWrite5mToken(self, CacheWrite5mToken):
        self._CacheWrite5mToken = CacheWrite5mToken

    @property
    def CacheWrite1hToken(self):
        r"""<p>写缓存（1 小时 TTL）Token 用量</p>
        :rtype: int
        """
        return self._CacheWrite1hToken

    @CacheWrite1hToken.setter
    def CacheWrite1hToken(self, CacheWrite1hToken):
        self._CacheWrite1hToken = CacheWrite1hToken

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
        self._ProductType = params.get("ProductType")
        self._PackageStatus = params.get("PackageStatus")
        self._ResourceId = params.get("ResourceId")
        self._TotalCredits = params.get("TotalCredits")
        self._TotalUsed = params.get("TotalUsed")
        self._CycleCredits = params.get("CycleCredits")
        self._TotalCycles = params.get("TotalCycles")
        self._CurrentCycle = params.get("CurrentCycle")
        self._RemainCycles = params.get("RemainCycles")
        self._StartTime = params.get("StartTime")
        self._ExpireTime = params.get("ExpireTime")
        self._PeriodEndDate = params.get("PeriodEndDate")
        self._AutoRenewFlag = params.get("AutoRenewFlag")
        self._OutputToken = params.get("OutputToken")
        self._InputToken = params.get("InputToken")
        self._CacheToken = params.get("CacheToken")
        self._CacheWrite5mToken = params.get("CacheWrite5mToken")
        self._CacheWrite1hToken = params.get("CacheWrite1hToken")
        self._RequestId = params.get("RequestId")


class DescribeTokenPlanRequest(AbstractModel):
    r"""DescribeTokenPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TeamId: <p>套餐 ID。可通过 DescribeTokenPlanList 接口获取。</p>
        :type TeamId: str
        """
        self._TeamId = None

    @property
    def TeamId(self):
        r"""<p>套餐 ID。可通过 DescribeTokenPlanList 接口获取。</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTokenPlanResponse(AbstractModel):
    r"""DescribeTokenPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TeamId: <p>套餐 ID。</p>
        :type TeamId: str
        :param _Name: <p>套餐名称。</p>
        :type Name: str
        :param _AppId: <p>主账号 APP ID。</p>
        :type AppId: str
        :param _Uin: <p>主账号 UIN。</p>
        :type Uin: str
        :param _Status: <p>状态。取值：enable（启用）、disable（停用）。</p>
        :type Status: str
        :param _StopReason: <p>关停原因。取值：NORMAL（套餐正常）、ISOLATED（隔离/欠费）、FROZEN（冻结）、EXHAUSTED（额度耗尽）、DESTROYED（已销毁）。</p>
        :type StopReason: str
        :param _ApiKeyMax: <p>可创建APIKey 上限。</p>
        :type ApiKeyMax: int
        :param _PrepayResourceID: <p>云计费预付费资源包 ID。</p>
        :type PrepayResourceID: str
        :param _Creator: <p>创建人，子账号创建的套餐将展示子账号UIN。</p>
        :type Creator: str
        :param _CreatedAt: <p>创建时间。</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>更新时间。</p>
        :type UpdatedAt: str
        :param _PackageInfo: <p>套餐包基本信息</p>
        :type PackageInfo: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanPackageInfo`
        :param _AutoRenewFlag: <p>自动续费标识。取值：0（手动续费）、1（自动续费）、2（明确不自动续费）。未绑定预付费资源时不返回。</p>
        :type AutoRenewFlag: int
        :param _DowngradeSpec: <p>降配预检信息</p>
        :type DowngradeSpec: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanDowngradeSpec`
        :param _ApiKeyCount: <p>当前已创建的 API Key 数量</p>
        :type ApiKeyCount: int
        :param _TokenSummary: <p>当前周期 Token 用量明细</p>
        :type TokenSummary: :class:`tencentcloud.tokenhub.v20260322.models.TokenSummary`
        :param _ProductType: <p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）</p>
        :type ProductType: str
        :param _SpecRuleStatus: <p>套餐规格规则状态。取值：locked（已锁定，用 SpecChargeMin／SpecChargeStep 选档）、legacy（未记录规则，沿用账号配置）、error（读取失败，不得回退账号配置）。</p><p>枚举值：</p><ul><li>locked： 已锁定，用 SpecChargeMin／SpecChargeStep 选档</li><li>legacy： 未记录规则，沿用账号配置</li><li>error： 读取失败，不得回退账号配置</li></ul>
        :type SpecRuleStatus: str
        :param _SpecChargeMin: <p>套餐购买时可锁定的最低规格，即该套餐可购买的最低积分额度。后续运营调整客户配置不影响本套餐。仅当 SpecRuleStatus 为 locked 时返回。</p><p>单位：积分</p>
        :type SpecChargeMin: int
        :param _SpecChargeStep: <p>套餐购买时刻锁定的递增步长，即相邻两个合法档位之间的积分差值。后续运营调整客户配置不影响本套餐。仅当 SpecRuleStatus 为 locked 时返回。</p><p>单位：积分</p>
        :type SpecChargeStep: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TeamId = None
        self._Name = None
        self._AppId = None
        self._Uin = None
        self._Status = None
        self._StopReason = None
        self._ApiKeyMax = None
        self._PrepayResourceID = None
        self._Creator = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._PackageInfo = None
        self._AutoRenewFlag = None
        self._DowngradeSpec = None
        self._ApiKeyCount = None
        self._TokenSummary = None
        self._ProductType = None
        self._SpecRuleStatus = None
        self._SpecChargeMin = None
        self._SpecChargeStep = None
        self._RequestId = None

    @property
    def TeamId(self):
        r"""<p>套餐 ID。</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def Name(self):
        r"""<p>套餐名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def AppId(self):
        r"""<p>主账号 APP ID。</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""<p>主账号 UIN。</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def Status(self):
        r"""<p>状态。取值：enable（启用）、disable（停用）。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StopReason(self):
        r"""<p>关停原因。取值：NORMAL（套餐正常）、ISOLATED（隔离/欠费）、FROZEN（冻结）、EXHAUSTED（额度耗尽）、DESTROYED（已销毁）。</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def ApiKeyMax(self):
        r"""<p>可创建APIKey 上限。</p>
        :rtype: int
        """
        return self._ApiKeyMax

    @ApiKeyMax.setter
    def ApiKeyMax(self, ApiKeyMax):
        self._ApiKeyMax = ApiKeyMax

    @property
    def PrepayResourceID(self):
        r"""<p>云计费预付费资源包 ID。</p>
        :rtype: str
        """
        return self._PrepayResourceID

    @PrepayResourceID.setter
    def PrepayResourceID(self, PrepayResourceID):
        self._PrepayResourceID = PrepayResourceID

    @property
    def Creator(self):
        r"""<p>创建人，子账号创建的套餐将展示子账号UIN。</p>
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def CreatedAt(self):
        r"""<p>创建时间。</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>更新时间。</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def PackageInfo(self):
        r"""<p>套餐包基本信息</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanPackageInfo`
        """
        return self._PackageInfo

    @PackageInfo.setter
    def PackageInfo(self, PackageInfo):
        self._PackageInfo = PackageInfo

    @property
    def AutoRenewFlag(self):
        r"""<p>自动续费标识。取值：0（手动续费）、1（自动续费）、2（明确不自动续费）。未绑定预付费资源时不返回。</p>
        :rtype: int
        """
        return self._AutoRenewFlag

    @AutoRenewFlag.setter
    def AutoRenewFlag(self, AutoRenewFlag):
        self._AutoRenewFlag = AutoRenewFlag

    @property
    def DowngradeSpec(self):
        r"""<p>降配预检信息</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanDowngradeSpec`
        """
        return self._DowngradeSpec

    @DowngradeSpec.setter
    def DowngradeSpec(self, DowngradeSpec):
        self._DowngradeSpec = DowngradeSpec

    @property
    def ApiKeyCount(self):
        r"""<p>当前已创建的 API Key 数量</p>
        :rtype: int
        """
        return self._ApiKeyCount

    @ApiKeyCount.setter
    def ApiKeyCount(self, ApiKeyCount):
        self._ApiKeyCount = ApiKeyCount

    @property
    def TokenSummary(self):
        r"""<p>当前周期 Token 用量明细</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.TokenSummary`
        """
        return self._TokenSummary

    @TokenSummary.setter
    def TokenSummary(self, TokenSummary):
        self._TokenSummary = TokenSummary

    @property
    def ProductType(self):
        r"""<p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def SpecRuleStatus(self):
        r"""<p>套餐规格规则状态。取值：locked（已锁定，用 SpecChargeMin／SpecChargeStep 选档）、legacy（未记录规则，沿用账号配置）、error（读取失败，不得回退账号配置）。</p><p>枚举值：</p><ul><li>locked： 已锁定，用 SpecChargeMin／SpecChargeStep 选档</li><li>legacy： 未记录规则，沿用账号配置</li><li>error： 读取失败，不得回退账号配置</li></ul>
        :rtype: str
        """
        return self._SpecRuleStatus

    @SpecRuleStatus.setter
    def SpecRuleStatus(self, SpecRuleStatus):
        self._SpecRuleStatus = SpecRuleStatus

    @property
    def SpecChargeMin(self):
        r"""<p>套餐购买时可锁定的最低规格，即该套餐可购买的最低积分额度。后续运营调整客户配置不影响本套餐。仅当 SpecRuleStatus 为 locked 时返回。</p><p>单位：积分</p>
        :rtype: int
        """
        return self._SpecChargeMin

    @SpecChargeMin.setter
    def SpecChargeMin(self, SpecChargeMin):
        self._SpecChargeMin = SpecChargeMin

    @property
    def SpecChargeStep(self):
        r"""<p>套餐购买时刻锁定的递增步长，即相邻两个合法档位之间的积分差值。后续运营调整客户配置不影响本套餐。仅当 SpecRuleStatus 为 locked 时返回。</p><p>单位：积分</p>
        :rtype: int
        """
        return self._SpecChargeStep

    @SpecChargeStep.setter
    def SpecChargeStep(self, SpecChargeStep):
        self._SpecChargeStep = SpecChargeStep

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
        self._TeamId = params.get("TeamId")
        self._Name = params.get("Name")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._Status = params.get("Status")
        self._StopReason = params.get("StopReason")
        self._ApiKeyMax = params.get("ApiKeyMax")
        self._PrepayResourceID = params.get("PrepayResourceID")
        self._Creator = params.get("Creator")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        if params.get("PackageInfo") is not None:
            self._PackageInfo = TokenPlanPackageInfo()
            self._PackageInfo._deserialize(params.get("PackageInfo"))
        self._AutoRenewFlag = params.get("AutoRenewFlag")
        if params.get("DowngradeSpec") is not None:
            self._DowngradeSpec = TokenPlanDowngradeSpec()
            self._DowngradeSpec._deserialize(params.get("DowngradeSpec"))
        self._ApiKeyCount = params.get("ApiKeyCount")
        if params.get("TokenSummary") is not None:
            self._TokenSummary = TokenSummary()
            self._TokenSummary._deserialize(params.get("TokenSummary"))
        self._ProductType = params.get("ProductType")
        self._SpecRuleStatus = params.get("SpecRuleStatus")
        self._SpecChargeMin = params.get("SpecChargeMin")
        self._SpecChargeStep = params.get("SpecChargeStep")
        self._RequestId = params.get("RequestId")


class DescribeUsageRankListRequest(AbstractModel):
    r"""DescribeUsageRankList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Dimension: <p>统计维度。取值：apikey（按 APIKey 统计）、endpoint（按接入点统计）、model（按模型统计）。</p>
        :type Dimension: str
        :param _StartTime: <p>起始时间（闭区间），RFC3339 格式。</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间（开区间），RFC3339 格式。与 StartTime 的跨度最大 90 天。</p>
        :type EndTime: str
        :param _MetricType: <p>指标族切换字段。</p><ul><li>tokens（默认）：Token 用量消耗（statistics=sum），支持 Dimension = apikey/endpoint/model</li><li>search：联网搜索调用次数（statistics=sum），仅支持 Dimension = model</li><li>apikey_usage: APIKey 锚定用量统计（某 APIKey 下按模型或接入点展开）（statistics=sum），支持 Dimension = endpoint/model</li><li>其他值返回 InvalidParameter。</li></ul>
        :type MetricType: str
        :param _Anchor: <p>锚定对象，用于缩小统计范围「在哪个具体对象之内」，MetricType 为 apikey_usage 时必填。<br>各 MetricType 是否支持/如何使用 Anchor，见 MetricType 字段说明。</p>
        :type Anchor: str
        :param _Target: <p>维度过滤值。空字符串表示查询全部对象，非空时仅查询指定单个对象（如指定 APIKey ID）。最大 256 字符。</p>
        :type Target: str
        :param _Period: <p>统计粒度（秒）。取值：60、300、3600、86400。必须不小于跨度对应下限：跨度 ≤ 1 天 → 60；1 ~ 5 天 → 300；5 ~ 10 天 → 3600；&gt; 10 天 → 86400。仅 ShowAll=false 时使用。</p>
        :type Period: int
        :param _Offset: <p>翻页起点，从 0 起，默认 0。ShowAll=true 时忽略。页大小固定为 10。</p>
        :type Offset: int
        :param _ShowAll: <p>是否返回全量结果。</p><ul><li>false（默认）：按 Offset 分页返回 TopList（每页 10 条），每个对象包含<br>Series 时序点用于绘制曲线。</li><li>true：忽略 Offset，返回全量对象列表，不返回 Series（CSV 导出场景）。</li></ul>
        :type ShowAll: bool
        :param _SortKey: <p>排序指标键（可选），具体值见响应 MetricKeys。为空时按 <code>MetricKeys[0]</code> 降序排序（tokens/apikey_usage 族为 TotalToken，search 族为 SearchRequestCount）。非法值返回 InvalidParameter。</p>
        :type SortKey: str
        """
        self._Dimension = None
        self._StartTime = None
        self._EndTime = None
        self._MetricType = None
        self._Anchor = None
        self._Target = None
        self._Period = None
        self._Offset = None
        self._ShowAll = None
        self._SortKey = None

    @property
    def Dimension(self):
        r"""<p>统计维度。取值：apikey（按 APIKey 统计）、endpoint（按接入点统计）、model（按模型统计）。</p>
        :rtype: str
        """
        return self._Dimension

    @Dimension.setter
    def Dimension(self, Dimension):
        self._Dimension = Dimension

    @property
    def StartTime(self):
        r"""<p>起始时间（闭区间），RFC3339 格式。</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间（开区间），RFC3339 格式。与 StartTime 的跨度最大 90 天。</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def MetricType(self):
        r"""<p>指标族切换字段。</p><ul><li>tokens（默认）：Token 用量消耗（statistics=sum），支持 Dimension = apikey/endpoint/model</li><li>search：联网搜索调用次数（statistics=sum），仅支持 Dimension = model</li><li>apikey_usage: APIKey 锚定用量统计（某 APIKey 下按模型或接入点展开）（statistics=sum），支持 Dimension = endpoint/model</li><li>其他值返回 InvalidParameter。</li></ul>
        :rtype: str
        """
        return self._MetricType

    @MetricType.setter
    def MetricType(self, MetricType):
        self._MetricType = MetricType

    @property
    def Anchor(self):
        r"""<p>锚定对象，用于缩小统计范围「在哪个具体对象之内」，MetricType 为 apikey_usage 时必填。<br>各 MetricType 是否支持/如何使用 Anchor，见 MetricType 字段说明。</p>
        :rtype: str
        """
        return self._Anchor

    @Anchor.setter
    def Anchor(self, Anchor):
        self._Anchor = Anchor

    @property
    def Target(self):
        r"""<p>维度过滤值。空字符串表示查询全部对象，非空时仅查询指定单个对象（如指定 APIKey ID）。最大 256 字符。</p>
        :rtype: str
        """
        return self._Target

    @Target.setter
    def Target(self, Target):
        self._Target = Target

    @property
    def Period(self):
        r"""<p>统计粒度（秒）。取值：60、300、3600、86400。必须不小于跨度对应下限：跨度 ≤ 1 天 → 60；1 ~ 5 天 → 300；5 ~ 10 天 → 3600；&gt; 10 天 → 86400。仅 ShowAll=false 时使用。</p>
        :rtype: int
        """
        return self._Period

    @Period.setter
    def Period(self, Period):
        self._Period = Period

    @property
    def Offset(self):
        r"""<p>翻页起点，从 0 起，默认 0。ShowAll=true 时忽略。页大小固定为 10。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def ShowAll(self):
        r"""<p>是否返回全量结果。</p><ul><li>false（默认）：按 Offset 分页返回 TopList（每页 10 条），每个对象包含<br>Series 时序点用于绘制曲线。</li><li>true：忽略 Offset，返回全量对象列表，不返回 Series（CSV 导出场景）。</li></ul>
        :rtype: bool
        """
        return self._ShowAll

    @ShowAll.setter
    def ShowAll(self, ShowAll):
        self._ShowAll = ShowAll

    @property
    def SortKey(self):
        r"""<p>排序指标键（可选），具体值见响应 MetricKeys。为空时按 <code>MetricKeys[0]</code> 降序排序（tokens/apikey_usage 族为 TotalToken，search 族为 SearchRequestCount）。非法值返回 InvalidParameter。</p>
        :rtype: str
        """
        return self._SortKey

    @SortKey.setter
    def SortKey(self, SortKey):
        self._SortKey = SortKey


    def _deserialize(self, params):
        self._Dimension = params.get("Dimension")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._MetricType = params.get("MetricType")
        self._Anchor = params.get("Anchor")
        self._Target = params.get("Target")
        self._Period = params.get("Period")
        self._Offset = params.get("Offset")
        self._ShowAll = params.get("ShowAll")
        self._SortKey = params.get("SortKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeUsageRankListResponse(AbstractModel):
    r"""DescribeUsageRankList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Dimension: <p>回填请求的统计维度。</p>
        :type Dimension: str
        :param _MetricType: <p>回填请求的指标族：取值同入参 MetricType（tokens / search / apikey_usage）</p><p>枚举值：</p><ul><li>tokens： tokens</li></ul>
        :type MetricType: str
        :param _MetricKeys: <p>本次响应中 Stats / Series / PageStats / TotalStats 实际包含的 metric key 列表，按MetricType 区分：<br>tokens=[TotalToken, InputTotalToken, OutputTotalToken, CacheTotalToken]<br>search=[SearchRequestCount,SearchCount]<br>apikey_usage=[TotalToken, InputTotalToken, OutputTotalToken, CacheTotalToken, RequestCount, RequestFailCount]</p>
        :type MetricKeys: list of str
        :param _ViewName: <p>视图（数据来源）</p>
        :type ViewName: str
        :param _Period: <p>回填请求的统计粒度（秒）。ShowAll=true 时为 0。</p>
        :type Period: int
        :param _StartTime: <p>回填请求的起始时间。</p>
        :type StartTime: str
        :param _EndTime: <p>回填请求的结束时间。</p>
        :type EndTime: str
        :param _Total: <p>全量对象数。</p>
        :type Total: int
        :param _Offset: <p>回填请求的翻页起点。ShowAll=true 时为 0。</p>
        :type Offset: int
        :param _Limit: <p>页大小，恒为 10。ShowAll=true 时为 Total。</p>
        :type Limit: int
        :param _Timestamps: <p>Series 数组对应的时间戳序列（Unix 秒）。ShowAll=true 时为空数组。</p>
        :type Timestamps: list of int
        :param _TopList: <p>对象排行列表，按 SortKey 降序排序。ShowAll=false 时为当前页 10 个对象（含 Series）；ShowAll=true 时为全量对象（不含 Series，用于 CSV 导出）。</p>
        :type TopList: list of UsageRankItem
        :param _PageStats: <p>分页统计结果</p>
        :type PageStats: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        :param _TotalStats: <p>总统计结果</p>
        :type TotalStats: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        :param _SortKey: <p>排序指标键</p>
        :type SortKey: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Dimension = None
        self._MetricType = None
        self._MetricKeys = None
        self._ViewName = None
        self._Period = None
        self._StartTime = None
        self._EndTime = None
        self._Total = None
        self._Offset = None
        self._Limit = None
        self._Timestamps = None
        self._TopList = None
        self._PageStats = None
        self._TotalStats = None
        self._SortKey = None
        self._RequestId = None

    @property
    def Dimension(self):
        r"""<p>回填请求的统计维度。</p>
        :rtype: str
        """
        return self._Dimension

    @Dimension.setter
    def Dimension(self, Dimension):
        self._Dimension = Dimension

    @property
    def MetricType(self):
        r"""<p>回填请求的指标族：取值同入参 MetricType（tokens / search / apikey_usage）</p><p>枚举值：</p><ul><li>tokens： tokens</li></ul>
        :rtype: str
        """
        return self._MetricType

    @MetricType.setter
    def MetricType(self, MetricType):
        self._MetricType = MetricType

    @property
    def MetricKeys(self):
        r"""<p>本次响应中 Stats / Series / PageStats / TotalStats 实际包含的 metric key 列表，按MetricType 区分：<br>tokens=[TotalToken, InputTotalToken, OutputTotalToken, CacheTotalToken]<br>search=[SearchRequestCount,SearchCount]<br>apikey_usage=[TotalToken, InputTotalToken, OutputTotalToken, CacheTotalToken, RequestCount, RequestFailCount]</p>
        :rtype: list of str
        """
        return self._MetricKeys

    @MetricKeys.setter
    def MetricKeys(self, MetricKeys):
        self._MetricKeys = MetricKeys

    @property
    def ViewName(self):
        r"""<p>视图（数据来源）</p>
        :rtype: str
        """
        return self._ViewName

    @ViewName.setter
    def ViewName(self, ViewName):
        self._ViewName = ViewName

    @property
    def Period(self):
        r"""<p>回填请求的统计粒度（秒）。ShowAll=true 时为 0。</p>
        :rtype: int
        """
        return self._Period

    @Period.setter
    def Period(self, Period):
        self._Period = Period

    @property
    def StartTime(self):
        r"""<p>回填请求的起始时间。</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>回填请求的结束时间。</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Total(self):
        r"""<p>全量对象数。</p>
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Offset(self):
        r"""<p>回填请求的翻页起点。ShowAll=true 时为 0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>页大小，恒为 10。ShowAll=true 时为 Total。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Timestamps(self):
        r"""<p>Series 数组对应的时间戳序列（Unix 秒）。ShowAll=true 时为空数组。</p>
        :rtype: list of int
        """
        return self._Timestamps

    @Timestamps.setter
    def Timestamps(self, Timestamps):
        self._Timestamps = Timestamps

    @property
    def TopList(self):
        r"""<p>对象排行列表，按 SortKey 降序排序。ShowAll=false 时为当前页 10 个对象（含 Series）；ShowAll=true 时为全量对象（不含 Series，用于 CSV 导出）。</p>
        :rtype: list of UsageRankItem
        """
        return self._TopList

    @TopList.setter
    def TopList(self, TopList):
        self._TopList = TopList

    @property
    def PageStats(self):
        r"""<p>分页统计结果</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        """
        return self._PageStats

    @PageStats.setter
    def PageStats(self, PageStats):
        self._PageStats = PageStats

    @property
    def TotalStats(self):
        r"""<p>总统计结果</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        """
        return self._TotalStats

    @TotalStats.setter
    def TotalStats(self, TotalStats):
        self._TotalStats = TotalStats

    @property
    def SortKey(self):
        r"""<p>排序指标键</p>
        :rtype: str
        """
        return self._SortKey

    @SortKey.setter
    def SortKey(self, SortKey):
        self._SortKey = SortKey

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
        self._Dimension = params.get("Dimension")
        self._MetricType = params.get("MetricType")
        self._MetricKeys = params.get("MetricKeys")
        self._ViewName = params.get("ViewName")
        self._Period = params.get("Period")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Total = params.get("Total")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._Timestamps = params.get("Timestamps")
        if params.get("TopList") is not None:
            self._TopList = []
            for item in params.get("TopList"):
                obj = UsageRankItem()
                obj._deserialize(item)
                self._TopList.append(obj)
        if params.get("PageStats") is not None:
            self._PageStats = UsageStats()
            self._PageStats._deserialize(params.get("PageStats"))
        if params.get("TotalStats") is not None:
            self._TotalStats = UsageStats()
            self._TotalStats._deserialize(params.get("TotalStats"))
        self._SortKey = params.get("SortKey")
        self._RequestId = params.get("RequestId")


class EndpointCreateDetail(AbstractModel):
    r"""创建推理服务返回的详情信息

    """

    def __init__(self):
        r"""
        :param _PreResourceId: <p>预付费包 id</p>
        :type PreResourceId: str
        """
        self._PreResourceId = None

    @property
    def PreResourceId(self):
        r"""<p>预付费包 id</p>
        :rtype: str
        """
        return self._PreResourceId

    @PreResourceId.setter
    def PreResourceId(self, PreResourceId):
        self._PreResourceId = PreResourceId


    def _deserialize(self, params):
        self._PreResourceId = params.get("PreResourceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EndpointDetail(AbstractModel):
    r"""推理服务详情

    """

    def __init__(self):
        r"""
        :param _EndpointId: <p>推理服务 ID。</p>
        :type EndpointId: str
        :param _WorkspaceId: <p>所属企业空间 ID。</p>
        :type WorkspaceId: str
        :param _OriginEndpointId: <p>跨空间展开时的原始推理服务 ID；未展开时与 EndpointId 相同。</p>
        :type OriginEndpointId: str
        :param _EndpointName: <p>服务名称。</p>
        :type EndpointName: str
        :param _ModelName: <p>模型名称。</p>
        :type ModelName: str
        :param _ModelId: <p>模型 ID。</p>
        :type ModelId: str
        :param _Status: <p>状态。取值：ACTIVE（使用中）、INACTIVE（停止中）。</p>
        :type Status: str
        :param _ServiceType: <p>服务类型。取值：TEXT_GENERATION（文本生成）、IMAGE_GENERATION（图片生成）、VIDEO_GENERATION（视频生成）。</p>
        :type ServiceType: str
        :param _ChargeType: <p>计费方式。取值：FREE（免费体验）、TOKEN（按 Token 计费）</p><p>枚举值：</p><ul><li>FREE： 免费体验</li><li>TOKEN： 按 Token 计费</li></ul>
        :type ChargeType: str
        :param _PaymentEnabled: <p>是否开启付费计费。true 表示已开启付费资源包，false 表示仅使用免费额度。</p>
        :type PaymentEnabled: bool
        :param _ChargeDetail: <p>计费详情信息，JSON 格式字符串。不同 ChargeType 对应不同的 JSON 结构：</p><ul><li>免费额度信息（所有类型均可能包含）：{&quot;FreeQuota&quot;: {&quot;TotalQuota&quot;: 200, &quot;UsedQuota&quot;: 56, &quot;UsagePercent&quot;: 28, &quot;ExpireTime&quot;: &quot;2026-06-15T00:00:00Z&quot;}}</li><li>TPM 类型额外包含：{&quot;Tpm&quot;: {&quot;TpmInputLimit&quot;: 1000, &quot;TpmOutputLimit&quot;: 1000}}</li><li>其他类型：预留扩展。</li></ul>
        :type ChargeDetail: str
        :param _StopReason: <p>停止原因。当状态为 INACTIVE 时返回。取值：FREE_QUOTA_EXHAUSTED（免费额度已用尽）、NO_FREE_PACKAGE（无可用免费包）、INSUFFICIENT_BALANCE（余额不足，格式为 INSUFFICIENT_BALANCE:&lt;待支付资源ID&gt;）、BILLING_ISOLATED（账户欠费隔离）、INTERNAL_ERROR（内部错误）。当值为 INSUFFICIENT_BALANCE 时，冒号后附带待支付的 TPM 包资源 ID，前端可据此引导用户前往对应订单页完成支付。</p>
        :type StopReason: str
        :param _TPM: <p>TPM（每分钟 Token 限流）。当推理服务未单独设置时，回退为关联模型的默认 TPM 值。</p>
        :type TPM: int
        :param _AutoAdjustQuota: <p>自动调整配额</p>
        :type AutoAdjustQuota: int
        :param _RPM: <p>RPM（每分钟请求数限流）。当推理服务未单独设置时，回退为关联模型的默认 RPM 值。</p>
        :type RPM: int
        :param _ModelStatus: <p>模型状态</p><p>枚举值：</p><ul><li>online： 在线</li><li>pre-offline： 预下线</li><li>discontinued： 停止新购</li><li>maintenance： 维护</li><li>offline： 下线</li></ul>
        :type ModelStatus: str
        :param _NightDiscountEnabled: <p>是否参与夜间折扣。true 表示该接入点参与夜间时段折扣计费，false 表示不参与。</p>
        :type NightDiscountEnabled: bool
        """
        self._EndpointId = None
        self._WorkspaceId = None
        self._OriginEndpointId = None
        self._EndpointName = None
        self._ModelName = None
        self._ModelId = None
        self._Status = None
        self._ServiceType = None
        self._ChargeType = None
        self._PaymentEnabled = None
        self._ChargeDetail = None
        self._StopReason = None
        self._TPM = None
        self._AutoAdjustQuota = None
        self._RPM = None
        self._ModelStatus = None
        self._NightDiscountEnabled = None

    @property
    def EndpointId(self):
        r"""<p>推理服务 ID。</p>
        :rtype: str
        """
        return self._EndpointId

    @EndpointId.setter
    def EndpointId(self, EndpointId):
        self._EndpointId = EndpointId

    @property
    def WorkspaceId(self):
        r"""<p>所属企业空间 ID。</p>
        :rtype: str
        """
        return self._WorkspaceId

    @WorkspaceId.setter
    def WorkspaceId(self, WorkspaceId):
        self._WorkspaceId = WorkspaceId

    @property
    def OriginEndpointId(self):
        r"""<p>跨空间展开时的原始推理服务 ID；未展开时与 EndpointId 相同。</p>
        :rtype: str
        """
        return self._OriginEndpointId

    @OriginEndpointId.setter
    def OriginEndpointId(self, OriginEndpointId):
        self._OriginEndpointId = OriginEndpointId

    @property
    def EndpointName(self):
        r"""<p>服务名称。</p>
        :rtype: str
        """
        return self._EndpointName

    @EndpointName.setter
    def EndpointName(self, EndpointName):
        self._EndpointName = EndpointName

    @property
    def ModelName(self):
        r"""<p>模型名称。</p>
        :rtype: str
        """
        return self._ModelName

    @ModelName.setter
    def ModelName(self, ModelName):
        self._ModelName = ModelName

    @property
    def ModelId(self):
        r"""<p>模型 ID。</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def Status(self):
        r"""<p>状态。取值：ACTIVE（使用中）、INACTIVE（停止中）。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ServiceType(self):
        r"""<p>服务类型。取值：TEXT_GENERATION（文本生成）、IMAGE_GENERATION（图片生成）、VIDEO_GENERATION（视频生成）。</p>
        :rtype: str
        """
        return self._ServiceType

    @ServiceType.setter
    def ServiceType(self, ServiceType):
        self._ServiceType = ServiceType

    @property
    def ChargeType(self):
        r"""<p>计费方式。取值：FREE（免费体验）、TOKEN（按 Token 计费）</p><p>枚举值：</p><ul><li>FREE： 免费体验</li><li>TOKEN： 按 Token 计费</li></ul>
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def PaymentEnabled(self):
        r"""<p>是否开启付费计费。true 表示已开启付费资源包，false 表示仅使用免费额度。</p>
        :rtype: bool
        """
        return self._PaymentEnabled

    @PaymentEnabled.setter
    def PaymentEnabled(self, PaymentEnabled):
        self._PaymentEnabled = PaymentEnabled

    @property
    def ChargeDetail(self):
        r"""<p>计费详情信息，JSON 格式字符串。不同 ChargeType 对应不同的 JSON 结构：</p><ul><li>免费额度信息（所有类型均可能包含）：{&quot;FreeQuota&quot;: {&quot;TotalQuota&quot;: 200, &quot;UsedQuota&quot;: 56, &quot;UsagePercent&quot;: 28, &quot;ExpireTime&quot;: &quot;2026-06-15T00:00:00Z&quot;}}</li><li>TPM 类型额外包含：{&quot;Tpm&quot;: {&quot;TpmInputLimit&quot;: 1000, &quot;TpmOutputLimit&quot;: 1000}}</li><li>其他类型：预留扩展。</li></ul>
        :rtype: str
        """
        return self._ChargeDetail

    @ChargeDetail.setter
    def ChargeDetail(self, ChargeDetail):
        self._ChargeDetail = ChargeDetail

    @property
    def StopReason(self):
        r"""<p>停止原因。当状态为 INACTIVE 时返回。取值：FREE_QUOTA_EXHAUSTED（免费额度已用尽）、NO_FREE_PACKAGE（无可用免费包）、INSUFFICIENT_BALANCE（余额不足，格式为 INSUFFICIENT_BALANCE:&lt;待支付资源ID&gt;）、BILLING_ISOLATED（账户欠费隔离）、INTERNAL_ERROR（内部错误）。当值为 INSUFFICIENT_BALANCE 时，冒号后附带待支付的 TPM 包资源 ID，前端可据此引导用户前往对应订单页完成支付。</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def TPM(self):
        r"""<p>TPM（每分钟 Token 限流）。当推理服务未单独设置时，回退为关联模型的默认 TPM 值。</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def AutoAdjustQuota(self):
        r"""<p>自动调整配额</p>
        :rtype: int
        """
        return self._AutoAdjustQuota

    @AutoAdjustQuota.setter
    def AutoAdjustQuota(self, AutoAdjustQuota):
        self._AutoAdjustQuota = AutoAdjustQuota

    @property
    def RPM(self):
        r"""<p>RPM（每分钟请求数限流）。当推理服务未单独设置时，回退为关联模型的默认 RPM 值。</p>
        :rtype: int
        """
        return self._RPM

    @RPM.setter
    def RPM(self, RPM):
        self._RPM = RPM

    @property
    def ModelStatus(self):
        r"""<p>模型状态</p><p>枚举值：</p><ul><li>online： 在线</li><li>pre-offline： 预下线</li><li>discontinued： 停止新购</li><li>maintenance： 维护</li><li>offline： 下线</li></ul>
        :rtype: str
        """
        return self._ModelStatus

    @ModelStatus.setter
    def ModelStatus(self, ModelStatus):
        self._ModelStatus = ModelStatus

    @property
    def NightDiscountEnabled(self):
        r"""<p>是否参与夜间折扣。true 表示该接入点参与夜间时段折扣计费，false 表示不参与。</p>
        :rtype: bool
        """
        return self._NightDiscountEnabled

    @NightDiscountEnabled.setter
    def NightDiscountEnabled(self, NightDiscountEnabled):
        self._NightDiscountEnabled = NightDiscountEnabled


    def _deserialize(self, params):
        self._EndpointId = params.get("EndpointId")
        self._WorkspaceId = params.get("WorkspaceId")
        self._OriginEndpointId = params.get("OriginEndpointId")
        self._EndpointName = params.get("EndpointName")
        self._ModelName = params.get("ModelName")
        self._ModelId = params.get("ModelId")
        self._Status = params.get("Status")
        self._ServiceType = params.get("ServiceType")
        self._ChargeType = params.get("ChargeType")
        self._PaymentEnabled = params.get("PaymentEnabled")
        self._ChargeDetail = params.get("ChargeDetail")
        self._StopReason = params.get("StopReason")
        self._TPM = params.get("TPM")
        self._AutoAdjustQuota = params.get("AutoAdjustQuota")
        self._RPM = params.get("RPM")
        self._ModelStatus = params.get("ModelStatus")
        self._NightDiscountEnabled = params.get("NightDiscountEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlossaryEntryInput(AbstractModel):
    r"""新建术语条目项

    """

    def __init__(self):
        r"""
        :param _SourceTerm: 源语言术语。最大 1000 字符。
        :type SourceTerm: str
        :param _TargetTerm: 目标语言术语。最大 1000 字符。
        :type TargetTerm: str
        """
        self._SourceTerm = None
        self._TargetTerm = None

    @property
    def SourceTerm(self):
        r"""源语言术语。最大 1000 字符。
        :rtype: str
        """
        return self._SourceTerm

    @SourceTerm.setter
    def SourceTerm(self, SourceTerm):
        self._SourceTerm = SourceTerm

    @property
    def TargetTerm(self):
        r"""目标语言术语。最大 1000 字符。
        :rtype: str
        """
        return self._TargetTerm

    @TargetTerm.setter
    def TargetTerm(self, TargetTerm):
        self._TargetTerm = TargetTerm


    def _deserialize(self, params):
        self._SourceTerm = params.get("SourceTerm")
        self._TargetTerm = params.get("TargetTerm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlossaryEntryItem(AbstractModel):
    r"""术语条目详情

    """

    def __init__(self):
        r"""
        :param _EntryId: 术语条目 ID。
        :type EntryId: str
        :param _SourceTerm: 源语言术语。
        :type SourceTerm: str
        :param _TargetTerm: 目标语言术语。
        :type TargetTerm: str
        :param _UpdatedAt: 更新时间。Unix 时间戳（毫秒）。
        :type UpdatedAt: int
        """
        self._EntryId = None
        self._SourceTerm = None
        self._TargetTerm = None
        self._UpdatedAt = None

    @property
    def EntryId(self):
        r"""术语条目 ID。
        :rtype: str
        """
        return self._EntryId

    @EntryId.setter
    def EntryId(self, EntryId):
        self._EntryId = EntryId

    @property
    def SourceTerm(self):
        r"""源语言术语。
        :rtype: str
        """
        return self._SourceTerm

    @SourceTerm.setter
    def SourceTerm(self, SourceTerm):
        self._SourceTerm = SourceTerm

    @property
    def TargetTerm(self):
        r"""目标语言术语。
        :rtype: str
        """
        return self._TargetTerm

    @TargetTerm.setter
    def TargetTerm(self, TargetTerm):
        self._TargetTerm = TargetTerm

    @property
    def UpdatedAt(self):
        r"""更新时间。Unix 时间戳（毫秒）。
        :rtype: int
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt


    def _deserialize(self, params):
        self._EntryId = params.get("EntryId")
        self._SourceTerm = params.get("SourceTerm")
        self._TargetTerm = params.get("TargetTerm")
        self._UpdatedAt = params.get("UpdatedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlossaryItem(AbstractModel):
    r"""术语库详情

    """

    def __init__(self):
        r"""
        :param _GlossaryId: 术语库 ID。
        :type GlossaryId: str
        :param _Name: 术语库名称。
        :type Name: str
        :param _Description: 术语库描述。
        :type Description: str
        :param _Source: 源语言代码。
        :type Source: str
        :param _Target: 目标语言代码。
        :type Target: str
        :param _CreatedTime: 创建时间。
        :type CreatedTime: str
        :param _UpdatedTime: 更新时间。
        :type UpdatedTime: str
        """
        self._GlossaryId = None
        self._Name = None
        self._Description = None
        self._Source = None
        self._Target = None
        self._CreatedTime = None
        self._UpdatedTime = None

    @property
    def GlossaryId(self):
        r"""术语库 ID。
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Name(self):
        r"""术语库名称。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""术语库描述。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Source(self):
        r"""源语言代码。
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Target(self):
        r"""目标语言代码。
        :rtype: str
        """
        return self._Target

    @Target.setter
    def Target(self, Target):
        self._Target = Target

    @property
    def CreatedTime(self):
        r"""创建时间。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def UpdatedTime(self):
        r"""更新时间。
        :rtype: str
        """
        return self._UpdatedTime

    @UpdatedTime.setter
    def UpdatedTime(self, UpdatedTime):
        self._UpdatedTime = UpdatedTime


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._Source = params.get("Source")
        self._Target = params.get("Target")
        self._CreatedTime = params.get("CreatedTime")
        self._UpdatedTime = params.get("UpdatedTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Model(AbstractModel):
    r"""模型信息

    """

    def __init__(self):
        r"""
        :param _ModelName: <p>模型名称</p>
        :type ModelName: str
        :param _ModelId: <p>模型 ID。</p>
        :type ModelId: str
        :param _ExtraModelIds: <p>模型id别名列表</p>
        :type ExtraModelIds: list of str
        :param _DisplayName: <p>模型显示名称。</p>
        :type DisplayName: str
        :param _Description: <p>模型描述。</p>
        :type Description: str
        :param _Summary: <p>模型概要。</p>
        :type Summary: str
        :param _ModelType: <p>模型类型。取值：Text（文本）、Vision（视觉）、Multimodal（多模态）、Speech（语音）、Embedding（向量）、Tool（多媒体工具）。</p><p>枚举值：</p><ul><li>Text： 语言模型</li><li>Vision： 视觉模型</li><li>Multimodal： 多模态模型</li><li>Speech： 语音模型</li><li>Embedding： 向量模型</li><li>Tool： 多媒体工具</li></ul>
        :type ModelType: str
        :param _Brand: <p>模型品牌。</p>
        :type Brand: str
        :param _ModelImage: <p>模型图标。</p>
        :type ModelImage: :class:`tencentcloud.tokenhub.v20260322.models.ModelImage`
        :param _Provider: <p>模型供应商。</p>
        :type Provider: str
        :param _ProviderIntroduction: <p>markdown 原生内容的模型提供方详情</p>
        :type ProviderIntroduction: str
        :param _Status: <p>模型状态。取值：online（上线）、pre-offline（预下线）、discontinued（停止新购）、maintenance（维护中）、offline（已下线）</p><p>枚举值：</p><ul><li>online ： 上线</li><li>pre-offline： 预下线</li><li>discontinued： 停止新购</li><li>maintenance： 维护中</li><li>offline： 下线</li></ul>
        :type Status: str
        :param _Tags: <p>标签列表。</p>
        :type Tags: list of str
        :param _ModelChargingInfo: <p>计费信息列表。</p>
        :type ModelChargingInfo: list of ModelChargingInfo
        :param _ModelSpec: <p>模型规格。</p>
        :type ModelSpec: :class:`tencentcloud.tokenhub.v20260322.models.ModelSpec`
        :param _ReleaseAt: <p>发布时间。</p>
        :type ReleaseAt: str
        :param _RecommendWeight: <p>推荐顺序，值越小排序越靠前。</p>
        :type RecommendWeight: int
        :param _ModelAccessInfo: <p>模型访问信息。包含模型在各站点和地域的可用性配置。为空时表示未配置地域信息，模型不可用。</p>
        :type ModelAccessInfo: :class:`tencentcloud.tokenhub.v20260322.models.ModelAccessInfo`
        :param _FreeTrialInfo: <p>体验包信息。</p>
        :type FreeTrialInfo: :class:`tencentcloud.tokenhub.v20260322.models.ModelFreeTrialInfo`
        :param _OfflineAt: <p>模型下线时间，Status=pre-offline 时，会配置模型下线时间</p>
        :type OfflineAt: str
        :param _DiscontinuedAt: <p>停止新购时间</p>
        :type DiscontinuedAt: str
        """
        self._ModelName = None
        self._ModelId = None
        self._ExtraModelIds = None
        self._DisplayName = None
        self._Description = None
        self._Summary = None
        self._ModelType = None
        self._Brand = None
        self._ModelImage = None
        self._Provider = None
        self._ProviderIntroduction = None
        self._Status = None
        self._Tags = None
        self._ModelChargingInfo = None
        self._ModelSpec = None
        self._ReleaseAt = None
        self._RecommendWeight = None
        self._ModelAccessInfo = None
        self._FreeTrialInfo = None
        self._OfflineAt = None
        self._DiscontinuedAt = None

    @property
    def ModelName(self):
        r"""<p>模型名称</p>
        :rtype: str
        """
        return self._ModelName

    @ModelName.setter
    def ModelName(self, ModelName):
        self._ModelName = ModelName

    @property
    def ModelId(self):
        r"""<p>模型 ID。</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def ExtraModelIds(self):
        r"""<p>模型id别名列表</p>
        :rtype: list of str
        """
        return self._ExtraModelIds

    @ExtraModelIds.setter
    def ExtraModelIds(self, ExtraModelIds):
        self._ExtraModelIds = ExtraModelIds

    @property
    def DisplayName(self):
        r"""<p>模型显示名称。</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Description(self):
        r"""<p>模型描述。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Summary(self):
        r"""<p>模型概要。</p>
        :rtype: str
        """
        return self._Summary

    @Summary.setter
    def Summary(self, Summary):
        self._Summary = Summary

    @property
    def ModelType(self):
        r"""<p>模型类型。取值：Text（文本）、Vision（视觉）、Multimodal（多模态）、Speech（语音）、Embedding（向量）、Tool（多媒体工具）。</p><p>枚举值：</p><ul><li>Text： 语言模型</li><li>Vision： 视觉模型</li><li>Multimodal： 多模态模型</li><li>Speech： 语音模型</li><li>Embedding： 向量模型</li><li>Tool： 多媒体工具</li></ul>
        :rtype: str
        """
        return self._ModelType

    @ModelType.setter
    def ModelType(self, ModelType):
        self._ModelType = ModelType

    @property
    def Brand(self):
        r"""<p>模型品牌。</p>
        :rtype: str
        """
        return self._Brand

    @Brand.setter
    def Brand(self, Brand):
        self._Brand = Brand

    @property
    def ModelImage(self):
        r"""<p>模型图标。</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelImage`
        """
        return self._ModelImage

    @ModelImage.setter
    def ModelImage(self, ModelImage):
        self._ModelImage = ModelImage

    @property
    def Provider(self):
        r"""<p>模型供应商。</p>
        :rtype: str
        """
        return self._Provider

    @Provider.setter
    def Provider(self, Provider):
        self._Provider = Provider

    @property
    def ProviderIntroduction(self):
        r"""<p>markdown 原生内容的模型提供方详情</p>
        :rtype: str
        """
        return self._ProviderIntroduction

    @ProviderIntroduction.setter
    def ProviderIntroduction(self, ProviderIntroduction):
        self._ProviderIntroduction = ProviderIntroduction

    @property
    def Status(self):
        r"""<p>模型状态。取值：online（上线）、pre-offline（预下线）、discontinued（停止新购）、maintenance（维护中）、offline（已下线）</p><p>枚举值：</p><ul><li>online ： 上线</li><li>pre-offline： 预下线</li><li>discontinued： 停止新购</li><li>maintenance： 维护中</li><li>offline： 下线</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Tags(self):
        r"""<p>标签列表。</p>
        :rtype: list of str
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ModelChargingInfo(self):
        r"""<p>计费信息列表。</p>
        :rtype: list of ModelChargingInfo
        """
        return self._ModelChargingInfo

    @ModelChargingInfo.setter
    def ModelChargingInfo(self, ModelChargingInfo):
        self._ModelChargingInfo = ModelChargingInfo

    @property
    def ModelSpec(self):
        r"""<p>模型规格。</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelSpec`
        """
        return self._ModelSpec

    @ModelSpec.setter
    def ModelSpec(self, ModelSpec):
        self._ModelSpec = ModelSpec

    @property
    def ReleaseAt(self):
        r"""<p>发布时间。</p>
        :rtype: str
        """
        return self._ReleaseAt

    @ReleaseAt.setter
    def ReleaseAt(self, ReleaseAt):
        self._ReleaseAt = ReleaseAt

    @property
    def RecommendWeight(self):
        r"""<p>推荐顺序，值越小排序越靠前。</p>
        :rtype: int
        """
        return self._RecommendWeight

    @RecommendWeight.setter
    def RecommendWeight(self, RecommendWeight):
        self._RecommendWeight = RecommendWeight

    @property
    def ModelAccessInfo(self):
        r"""<p>模型访问信息。包含模型在各站点和地域的可用性配置。为空时表示未配置地域信息，模型不可用。</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelAccessInfo`
        """
        return self._ModelAccessInfo

    @ModelAccessInfo.setter
    def ModelAccessInfo(self, ModelAccessInfo):
        self._ModelAccessInfo = ModelAccessInfo

    @property
    def FreeTrialInfo(self):
        r"""<p>体验包信息。</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelFreeTrialInfo`
        """
        return self._FreeTrialInfo

    @FreeTrialInfo.setter
    def FreeTrialInfo(self, FreeTrialInfo):
        self._FreeTrialInfo = FreeTrialInfo

    @property
    def OfflineAt(self):
        r"""<p>模型下线时间，Status=pre-offline 时，会配置模型下线时间</p>
        :rtype: str
        """
        return self._OfflineAt

    @OfflineAt.setter
    def OfflineAt(self, OfflineAt):
        self._OfflineAt = OfflineAt

    @property
    def DiscontinuedAt(self):
        r"""<p>停止新购时间</p>
        :rtype: str
        """
        return self._DiscontinuedAt

    @DiscontinuedAt.setter
    def DiscontinuedAt(self, DiscontinuedAt):
        self._DiscontinuedAt = DiscontinuedAt


    def _deserialize(self, params):
        self._ModelName = params.get("ModelName")
        self._ModelId = params.get("ModelId")
        self._ExtraModelIds = params.get("ExtraModelIds")
        self._DisplayName = params.get("DisplayName")
        self._Description = params.get("Description")
        self._Summary = params.get("Summary")
        self._ModelType = params.get("ModelType")
        self._Brand = params.get("Brand")
        if params.get("ModelImage") is not None:
            self._ModelImage = ModelImage()
            self._ModelImage._deserialize(params.get("ModelImage"))
        self._Provider = params.get("Provider")
        self._ProviderIntroduction = params.get("ProviderIntroduction")
        self._Status = params.get("Status")
        self._Tags = params.get("Tags")
        if params.get("ModelChargingInfo") is not None:
            self._ModelChargingInfo = []
            for item in params.get("ModelChargingInfo"):
                obj = ModelChargingInfo()
                obj._deserialize(item)
                self._ModelChargingInfo.append(obj)
        if params.get("ModelSpec") is not None:
            self._ModelSpec = ModelSpec()
            self._ModelSpec._deserialize(params.get("ModelSpec"))
        self._ReleaseAt = params.get("ReleaseAt")
        self._RecommendWeight = params.get("RecommendWeight")
        if params.get("ModelAccessInfo") is not None:
            self._ModelAccessInfo = ModelAccessInfo()
            self._ModelAccessInfo._deserialize(params.get("ModelAccessInfo"))
        if params.get("FreeTrialInfo") is not None:
            self._FreeTrialInfo = ModelFreeTrialInfo()
            self._FreeTrialInfo._deserialize(params.get("FreeTrialInfo"))
        self._OfflineAt = params.get("OfflineAt")
        self._DiscontinuedAt = params.get("DiscontinuedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelAccessInfo(AbstractModel):
    r"""模型访问信息

    """

    def __init__(self):
        r"""
        :param _ModelSiteRegions: 各站点的地域可用性列表。为空时表示未配置地域信息，模型不可用。
        :type ModelSiteRegions: list of ModelSiteRegion
        """
        self._ModelSiteRegions = None

    @property
    def ModelSiteRegions(self):
        r"""各站点的地域可用性列表。为空时表示未配置地域信息，模型不可用。
        :rtype: list of ModelSiteRegion
        """
        return self._ModelSiteRegions

    @ModelSiteRegions.setter
    def ModelSiteRegions(self, ModelSiteRegions):
        self._ModelSiteRegions = ModelSiteRegions


    def _deserialize(self, params):
        if params.get("ModelSiteRegions") is not None:
            self._ModelSiteRegions = []
            for item in params.get("ModelSiteRegions"):
                obj = ModelSiteRegion()
                obj._deserialize(item)
                self._ModelSiteRegions.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelCapability(AbstractModel):
    r"""模型能力信息

    """

    def __init__(self):
        r"""
        :param _CapabilityName: <p>能力标识。</p><p>枚举值：</p><ul><li>DeepThink： 深度思考</li><li>StructOutput： 结构化输出</li><li>WebSearch： 联网搜索</li><li>FunctionCall： Function Calling</li><li>InputText： 文本输入</li><li>InputImage： 图片输入</li><li>InputVideo： 视频输入</li><li>InputAudio： 音频输入</li><li>Input3DModelFile： 3D模型文件输入</li><li>InputFile： 文件输入</li><li>OutputText： 文本输出</li><li>OutputImage： 图片输出</li><li>OutputVideo： 视频输出</li><li>OutputAudio： 音频输出</li><li>Output3DModelFile： 3D模型文件输出</li><li>CompletionsAPI： Completions API</li><li>AnthropicAPI： Anthropic API</li><li>ResponsesAPI： Response API</li></ul>
        :type CapabilityName: str
        :param _CapabilityValue: <p>能力值。</p><p>枚举值：</p><ul><li>true： 支持</li></ul>
        :type CapabilityValue: str
        :param _DisplayName: <p>能力显示名称。</p>
        :type DisplayName: str
        :param _Description: <p>能力描述。</p>
        :type Description: str
        """
        self._CapabilityName = None
        self._CapabilityValue = None
        self._DisplayName = None
        self._Description = None

    @property
    def CapabilityName(self):
        r"""<p>能力标识。</p><p>枚举值：</p><ul><li>DeepThink： 深度思考</li><li>StructOutput： 结构化输出</li><li>WebSearch： 联网搜索</li><li>FunctionCall： Function Calling</li><li>InputText： 文本输入</li><li>InputImage： 图片输入</li><li>InputVideo： 视频输入</li><li>InputAudio： 音频输入</li><li>Input3DModelFile： 3D模型文件输入</li><li>InputFile： 文件输入</li><li>OutputText： 文本输出</li><li>OutputImage： 图片输出</li><li>OutputVideo： 视频输出</li><li>OutputAudio： 音频输出</li><li>Output3DModelFile： 3D模型文件输出</li><li>CompletionsAPI： Completions API</li><li>AnthropicAPI： Anthropic API</li><li>ResponsesAPI： Response API</li></ul>
        :rtype: str
        """
        return self._CapabilityName

    @CapabilityName.setter
    def CapabilityName(self, CapabilityName):
        self._CapabilityName = CapabilityName

    @property
    def CapabilityValue(self):
        r"""<p>能力值。</p><p>枚举值：</p><ul><li>true： 支持</li></ul>
        :rtype: str
        """
        return self._CapabilityValue

    @CapabilityValue.setter
    def CapabilityValue(self, CapabilityValue):
        self._CapabilityValue = CapabilityValue

    @property
    def DisplayName(self):
        r"""<p>能力显示名称。</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Description(self):
        r"""<p>能力描述。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._CapabilityName = params.get("CapabilityName")
        self._CapabilityValue = params.get("CapabilityValue")
        self._DisplayName = params.get("DisplayName")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelChargingInfo(AbstractModel):
    r"""模型计费信息

    """

    def __init__(self):
        r"""
        :param _Type: 计费类型。取值：Uniform（统一计费）、Tiered（阶梯计费）。
        :type Type: str
        :param _Name: 计费名称，阶梯计费时表示区间标识，统一计费为空。
        :type Name: str
        :param _Scenario: 计费场景，用于区分同一产品不同功能的计费。
        :type Scenario: str
        :param _ChargingItems: 计费条目列表，顺序即前端展示顺序。
        :type ChargingItems: list of ModelChargingItem
        :param _ChargeUnit: 计费单位。取值：TOKEN（词元）、COUNT（次）、CREDIT（积分）、PICTURE（张）。
        :type ChargeUnit: str
        :param _Reference: 计费参考链接。
        :type Reference: str
        """
        self._Type = None
        self._Name = None
        self._Scenario = None
        self._ChargingItems = None
        self._ChargeUnit = None
        self._Reference = None

    @property
    def Type(self):
        r"""计费类型。取值：Uniform（统一计费）、Tiered（阶梯计费）。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Name(self):
        r"""计费名称，阶梯计费时表示区间标识，统一计费为空。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Scenario(self):
        r"""计费场景，用于区分同一产品不同功能的计费。
        :rtype: str
        """
        return self._Scenario

    @Scenario.setter
    def Scenario(self, Scenario):
        self._Scenario = Scenario

    @property
    def ChargingItems(self):
        r"""计费条目列表，顺序即前端展示顺序。
        :rtype: list of ModelChargingItem
        """
        return self._ChargingItems

    @ChargingItems.setter
    def ChargingItems(self, ChargingItems):
        self._ChargingItems = ChargingItems

    @property
    def ChargeUnit(self):
        r"""计费单位。取值：TOKEN（词元）、COUNT（次）、CREDIT（积分）、PICTURE（张）。
        :rtype: str
        """
        return self._ChargeUnit

    @ChargeUnit.setter
    def ChargeUnit(self, ChargeUnit):
        self._ChargeUnit = ChargeUnit

    @property
    def Reference(self):
        r"""计费参考链接。
        :rtype: str
        """
        return self._Reference

    @Reference.setter
    def Reference(self, Reference):
        self._Reference = Reference


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Name = params.get("Name")
        self._Scenario = params.get("Scenario")
        if params.get("ChargingItems") is not None:
            self._ChargingItems = []
            for item in params.get("ChargingItems"):
                obj = ModelChargingItem()
                obj._deserialize(item)
                self._ChargingItems.append(obj)
        self._ChargeUnit = params.get("ChargeUnit")
        self._Reference = params.get("Reference")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelChargingItem(AbstractModel):
    r"""计费条目

    """

    def __init__(self):
        r"""
        :param _PriceName: <p>价格维度标识。取值：Input（输入）、Output（输出）、Cache（缓存命中）、Thinking（思考）、BatchInput（批量输入）、BatchOutput（批量输出）、BatchCache（批量缓存命中）、ImageInput（输入图片）、ImageOutput（输出图片）、Search（搜索调用）。</p>
        :type PriceName: str
        :param _DisplayName: <p>价格维度展示名，后端直接提供当前语言文本（如 输入、Input），前端无需翻译。</p>
        :type DisplayName: str
        :param _Price: <p>价格数值。</p>
        :type Price: str
        :param _PriceUnit: <p>价格单位，后端直接提供当前语言文本（如 元/百万tokens、元/张、积分/次）。</p>
        :type PriceUnit: str
        :param _PeakPrice: <p>高峰价格，为空表示无高峰定价</p>
        :type PeakPrice: str
        :param _Specification: <p>规格描述，例如视觉/语音类模型有值（如 有参考视频 540P、图生视频 首帧 720P、动作控制 1080P、有声-未指定音色），其他模型为空。</p>
        :type Specification: str
        :param _Usage: <p>Token 用量描述，例如视觉/语音类模型有值（如 第1秒 62,500 Tokens，后续每秒 15,625 Tokens），其他模型为空。</p>
        :type Usage: str
        :param _ReferencePrice: <p>参考费用/预估费用描述，例如视觉/语音类模型有值（如 第1秒 0.625 元，后续每秒 0.15625 元），其他模型为空。</p>
        :type ReferencePrice: str
        """
        self._PriceName = None
        self._DisplayName = None
        self._Price = None
        self._PriceUnit = None
        self._PeakPrice = None
        self._Specification = None
        self._Usage = None
        self._ReferencePrice = None

    @property
    def PriceName(self):
        r"""<p>价格维度标识。取值：Input（输入）、Output（输出）、Cache（缓存命中）、Thinking（思考）、BatchInput（批量输入）、BatchOutput（批量输出）、BatchCache（批量缓存命中）、ImageInput（输入图片）、ImageOutput（输出图片）、Search（搜索调用）。</p>
        :rtype: str
        """
        return self._PriceName

    @PriceName.setter
    def PriceName(self, PriceName):
        self._PriceName = PriceName

    @property
    def DisplayName(self):
        r"""<p>价格维度展示名，后端直接提供当前语言文本（如 输入、Input），前端无需翻译。</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Price(self):
        r"""<p>价格数值。</p>
        :rtype: str
        """
        return self._Price

    @Price.setter
    def Price(self, Price):
        self._Price = Price

    @property
    def PriceUnit(self):
        r"""<p>价格单位，后端直接提供当前语言文本（如 元/百万tokens、元/张、积分/次）。</p>
        :rtype: str
        """
        return self._PriceUnit

    @PriceUnit.setter
    def PriceUnit(self, PriceUnit):
        self._PriceUnit = PriceUnit

    @property
    def PeakPrice(self):
        r"""<p>高峰价格，为空表示无高峰定价</p>
        :rtype: str
        """
        return self._PeakPrice

    @PeakPrice.setter
    def PeakPrice(self, PeakPrice):
        self._PeakPrice = PeakPrice

    @property
    def Specification(self):
        r"""<p>规格描述，例如视觉/语音类模型有值（如 有参考视频 540P、图生视频 首帧 720P、动作控制 1080P、有声-未指定音色），其他模型为空。</p>
        :rtype: str
        """
        return self._Specification

    @Specification.setter
    def Specification(self, Specification):
        self._Specification = Specification

    @property
    def Usage(self):
        r"""<p>Token 用量描述，例如视觉/语音类模型有值（如 第1秒 62,500 Tokens，后续每秒 15,625 Tokens），其他模型为空。</p>
        :rtype: str
        """
        return self._Usage

    @Usage.setter
    def Usage(self, Usage):
        self._Usage = Usage

    @property
    def ReferencePrice(self):
        r"""<p>参考费用/预估费用描述，例如视觉/语音类模型有值（如 第1秒 0.625 元，后续每秒 0.15625 元），其他模型为空。</p>
        :rtype: str
        """
        return self._ReferencePrice

    @ReferencePrice.setter
    def ReferencePrice(self, ReferencePrice):
        self._ReferencePrice = ReferencePrice


    def _deserialize(self, params):
        self._PriceName = params.get("PriceName")
        self._DisplayName = params.get("DisplayName")
        self._Price = params.get("Price")
        self._PriceUnit = params.get("PriceUnit")
        self._PeakPrice = params.get("PeakPrice")
        self._Specification = params.get("Specification")
        self._Usage = params.get("Usage")
        self._ReferencePrice = params.get("ReferencePrice")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelEndpointView(AbstractModel):
    r"""模型接入点概览信息

    """

    def __init__(self):
        r"""
        :param _EndpointId: <p>推理服务 ID。网关默认创建的 id 与模型 id 相同；控制台自定义推理服务以 ep- 开头。</p>
        :type EndpointId: str
        :param _EndpointName: <p>推理服务名称。未激活时与 ModelId 相同。</p>
        :type EndpointName: str
        :param _ModelId: <p>模型 ID。</p>
        :type ModelId: str
        :param _ExtraModelIds: <p>模型id别名列表</p>
        :type ExtraModelIds: list of str
        :param _ModelName: <p>模型名称。</p>
        :type ModelName: str
        :param _Status: <p>状态。取值：ACTIVE（运行中）、INACTIVE（已停止）。</p>
        :type Status: str
        :param _ModelStatus: <p>模型状态</p><p>枚举值：</p><ul><li>online： 在线</li><li>pre-offline： 预下线</li><li>discontinued： 停止新购</li><li>maintenance： 维护中</li><li>offline： 下线</li></ul>
        :type ModelStatus: str
        :param _ModelChargeUnit: <p>模型计费单位（模型维度属性，区别于计费方式 ChargeType）。取值：TOKEN（词元）、COUNT（次）、CREDIT（积分）、PICTURE（张）。未激活时为空。</p>
        :type ModelChargeUnit: str
        :param _ServiceType: <p>服务类型。固定为 TEXT_GENERATION（文本生成）。</p>
        :type ServiceType: str
        :param _ChargeType: <p>计费方式。取值：FREE（免费体验）、TOKEN（按 Token 计费）。未激活时为空。</p>
        :type ChargeType: str
        :param _PaymentEnabled: <p>是否已开启后付费。true 表示已开启，false 表示未开启。未激活时为 false。</p>
        :type PaymentEnabled: bool
        :param _ChargeDetail: <p>计费详情信息，JSON 格式字符串，包含免费额度用量等信息。未激活时为空。</p>
        :type ChargeDetail: str
        :param _StopReason: <p>停止原因。当状态为 INACTIVE 时返回。取值：FREE_QUOTA_EXHAUSTED（免费额度已用尽）、NO_FREE_PACKAGE（无可用免费包）、INSUFFICIENT_BALANCE（余额不足）、BILLING_ISOLATED（账户欠费隔离）、INTERNAL_ERROR（内部错误）。</p>
        :type StopReason: str
        :param _RPM: <p>推理服务的 rpm 限制，没设置就按模型维度 rpm 限制展示</p>
        :type RPM: int
        :param _TPM: <p>推理服务的tpm 限制，没设置就按模型维度 tpm 限制展示</p>
        :type TPM: int
        :param _ModelImage: <p>模型图标。</p>
        :type ModelImage: :class:`tencentcloud.tokenhub.v20260322.models.ModelImage`
        :param _OfflineAt: <p>模型下线时间，Status=pre-offline 时，会配置模型下线时间</p>
        :type OfflineAt: str
        :param _DiscontinuedAt: <p>停止新购时间</p>
        :type DiscontinuedAt: str
        :param _NightDiscountEnabled: <p>是否参与夜间折扣。true 表示该接入点参与夜间时段折扣计费，false 表示不参与。</p>
        :type NightDiscountEnabled: bool
        """
        self._EndpointId = None
        self._EndpointName = None
        self._ModelId = None
        self._ExtraModelIds = None
        self._ModelName = None
        self._Status = None
        self._ModelStatus = None
        self._ModelChargeUnit = None
        self._ServiceType = None
        self._ChargeType = None
        self._PaymentEnabled = None
        self._ChargeDetail = None
        self._StopReason = None
        self._RPM = None
        self._TPM = None
        self._ModelImage = None
        self._OfflineAt = None
        self._DiscontinuedAt = None
        self._NightDiscountEnabled = None

    @property
    def EndpointId(self):
        r"""<p>推理服务 ID。网关默认创建的 id 与模型 id 相同；控制台自定义推理服务以 ep- 开头。</p>
        :rtype: str
        """
        return self._EndpointId

    @EndpointId.setter
    def EndpointId(self, EndpointId):
        self._EndpointId = EndpointId

    @property
    def EndpointName(self):
        r"""<p>推理服务名称。未激活时与 ModelId 相同。</p>
        :rtype: str
        """
        return self._EndpointName

    @EndpointName.setter
    def EndpointName(self, EndpointName):
        self._EndpointName = EndpointName

    @property
    def ModelId(self):
        r"""<p>模型 ID。</p>
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def ExtraModelIds(self):
        r"""<p>模型id别名列表</p>
        :rtype: list of str
        """
        return self._ExtraModelIds

    @ExtraModelIds.setter
    def ExtraModelIds(self, ExtraModelIds):
        self._ExtraModelIds = ExtraModelIds

    @property
    def ModelName(self):
        r"""<p>模型名称。</p>
        :rtype: str
        """
        return self._ModelName

    @ModelName.setter
    def ModelName(self, ModelName):
        self._ModelName = ModelName

    @property
    def Status(self):
        r"""<p>状态。取值：ACTIVE（运行中）、INACTIVE（已停止）。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ModelStatus(self):
        r"""<p>模型状态</p><p>枚举值：</p><ul><li>online： 在线</li><li>pre-offline： 预下线</li><li>discontinued： 停止新购</li><li>maintenance： 维护中</li><li>offline： 下线</li></ul>
        :rtype: str
        """
        return self._ModelStatus

    @ModelStatus.setter
    def ModelStatus(self, ModelStatus):
        self._ModelStatus = ModelStatus

    @property
    def ModelChargeUnit(self):
        r"""<p>模型计费单位（模型维度属性，区别于计费方式 ChargeType）。取值：TOKEN（词元）、COUNT（次）、CREDIT（积分）、PICTURE（张）。未激活时为空。</p>
        :rtype: str
        """
        return self._ModelChargeUnit

    @ModelChargeUnit.setter
    def ModelChargeUnit(self, ModelChargeUnit):
        self._ModelChargeUnit = ModelChargeUnit

    @property
    def ServiceType(self):
        r"""<p>服务类型。固定为 TEXT_GENERATION（文本生成）。</p>
        :rtype: str
        """
        return self._ServiceType

    @ServiceType.setter
    def ServiceType(self, ServiceType):
        self._ServiceType = ServiceType

    @property
    def ChargeType(self):
        r"""<p>计费方式。取值：FREE（免费体验）、TOKEN（按 Token 计费）。未激活时为空。</p>
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def PaymentEnabled(self):
        r"""<p>是否已开启后付费。true 表示已开启，false 表示未开启。未激活时为 false。</p>
        :rtype: bool
        """
        return self._PaymentEnabled

    @PaymentEnabled.setter
    def PaymentEnabled(self, PaymentEnabled):
        self._PaymentEnabled = PaymentEnabled

    @property
    def ChargeDetail(self):
        r"""<p>计费详情信息，JSON 格式字符串，包含免费额度用量等信息。未激活时为空。</p>
        :rtype: str
        """
        return self._ChargeDetail

    @ChargeDetail.setter
    def ChargeDetail(self, ChargeDetail):
        self._ChargeDetail = ChargeDetail

    @property
    def StopReason(self):
        r"""<p>停止原因。当状态为 INACTIVE 时返回。取值：FREE_QUOTA_EXHAUSTED（免费额度已用尽）、NO_FREE_PACKAGE（无可用免费包）、INSUFFICIENT_BALANCE（余额不足）、BILLING_ISOLATED（账户欠费隔离）、INTERNAL_ERROR（内部错误）。</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def RPM(self):
        r"""<p>推理服务的 rpm 限制，没设置就按模型维度 rpm 限制展示</p>
        :rtype: int
        """
        return self._RPM

    @RPM.setter
    def RPM(self, RPM):
        self._RPM = RPM

    @property
    def TPM(self):
        r"""<p>推理服务的tpm 限制，没设置就按模型维度 tpm 限制展示</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def ModelImage(self):
        r"""<p>模型图标。</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModelImage`
        """
        return self._ModelImage

    @ModelImage.setter
    def ModelImage(self, ModelImage):
        self._ModelImage = ModelImage

    @property
    def OfflineAt(self):
        r"""<p>模型下线时间，Status=pre-offline 时，会配置模型下线时间</p>
        :rtype: str
        """
        return self._OfflineAt

    @OfflineAt.setter
    def OfflineAt(self, OfflineAt):
        self._OfflineAt = OfflineAt

    @property
    def DiscontinuedAt(self):
        r"""<p>停止新购时间</p>
        :rtype: str
        """
        return self._DiscontinuedAt

    @DiscontinuedAt.setter
    def DiscontinuedAt(self, DiscontinuedAt):
        self._DiscontinuedAt = DiscontinuedAt

    @property
    def NightDiscountEnabled(self):
        r"""<p>是否参与夜间折扣。true 表示该接入点参与夜间时段折扣计费，false 表示不参与。</p>
        :rtype: bool
        """
        return self._NightDiscountEnabled

    @NightDiscountEnabled.setter
    def NightDiscountEnabled(self, NightDiscountEnabled):
        self._NightDiscountEnabled = NightDiscountEnabled


    def _deserialize(self, params):
        self._EndpointId = params.get("EndpointId")
        self._EndpointName = params.get("EndpointName")
        self._ModelId = params.get("ModelId")
        self._ExtraModelIds = params.get("ExtraModelIds")
        self._ModelName = params.get("ModelName")
        self._Status = params.get("Status")
        self._ModelStatus = params.get("ModelStatus")
        self._ModelChargeUnit = params.get("ModelChargeUnit")
        self._ServiceType = params.get("ServiceType")
        self._ChargeType = params.get("ChargeType")
        self._PaymentEnabled = params.get("PaymentEnabled")
        self._ChargeDetail = params.get("ChargeDetail")
        self._StopReason = params.get("StopReason")
        self._RPM = params.get("RPM")
        self._TPM = params.get("TPM")
        if params.get("ModelImage") is not None:
            self._ModelImage = ModelImage()
            self._ModelImage._deserialize(params.get("ModelImage"))
        self._OfflineAt = params.get("OfflineAt")
        self._DiscontinuedAt = params.get("DiscontinuedAt")
        self._NightDiscountEnabled = params.get("NightDiscountEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelFreeTrialInfo(AbstractModel):
    r"""模型体验包信息

    """

    def __init__(self):
        r"""
        :param _RecommendWeight: 推荐顺序，值越小排序越靠前。为空表示使用模型默认权重。
        :type RecommendWeight: int
        :param _CapacitySize: 体验包容量大小。
        :type CapacitySize: int
        :param _Unit: 容量单位。取值：token。
        :type Unit: str
        :param _ValidityDays: 有效期天数（如90天）。为空表示不限期。
        :type ValidityDays: int
        """
        self._RecommendWeight = None
        self._CapacitySize = None
        self._Unit = None
        self._ValidityDays = None

    @property
    def RecommendWeight(self):
        r"""推荐顺序，值越小排序越靠前。为空表示使用模型默认权重。
        :rtype: int
        """
        return self._RecommendWeight

    @RecommendWeight.setter
    def RecommendWeight(self, RecommendWeight):
        self._RecommendWeight = RecommendWeight

    @property
    def CapacitySize(self):
        r"""体验包容量大小。
        :rtype: int
        """
        return self._CapacitySize

    @CapacitySize.setter
    def CapacitySize(self, CapacitySize):
        self._CapacitySize = CapacitySize

    @property
    def Unit(self):
        r"""容量单位。取值：token。
        :rtype: str
        """
        return self._Unit

    @Unit.setter
    def Unit(self, Unit):
        self._Unit = Unit

    @property
    def ValidityDays(self):
        r"""有效期天数（如90天）。为空表示不限期。
        :rtype: int
        """
        return self._ValidityDays

    @ValidityDays.setter
    def ValidityDays(self, ValidityDays):
        self._ValidityDays = ValidityDays


    def _deserialize(self, params):
        self._RecommendWeight = params.get("RecommendWeight")
        self._CapacitySize = params.get("CapacitySize")
        self._Unit = params.get("Unit")
        self._ValidityDays = params.get("ValidityDays")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelImage(AbstractModel):
    r"""模型图标信息

    """

    def __init__(self):
        r"""
        :param _Url: 图标 URL。
        :type Url: str
        """
        self._Url = None

    @property
    def Url(self):
        r"""图标 URL。
        :rtype: str
        """
        return self._Url

    @Url.setter
    def Url(self, Url):
        self._Url = Url


    def _deserialize(self, params):
        self._Url = params.get("Url")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelSiteRegion(AbstractModel):
    r"""模型上线的站点、地域信息

    """

    def __init__(self):
        r"""
        :param _Site: 站点标识。取值：domestic（国内站）、international（国际站）。
        :type Site: str
        :param _Regions: 该站点下可用的地域列表，遵循腾讯云标准地域编码（如 ap-guangzhou、ap-beijing、ap-singapore、na-siliconvalley 等）。为空数组时表示该站点无可用地域。
        :type Regions: list of str
        """
        self._Site = None
        self._Regions = None

    @property
    def Site(self):
        r"""站点标识。取值：domestic（国内站）、international（国际站）。
        :rtype: str
        """
        return self._Site

    @Site.setter
    def Site(self, Site):
        self._Site = Site

    @property
    def Regions(self):
        r"""该站点下可用的地域列表，遵循腾讯云标准地域编码（如 ap-guangzhou、ap-beijing、ap-singapore、na-siliconvalley 等）。为空数组时表示该站点无可用地域。
        :rtype: list of str
        """
        return self._Regions

    @Regions.setter
    def Regions(self, Regions):
        self._Regions = Regions


    def _deserialize(self, params):
        self._Site = params.get("Site")
        self._Regions = params.get("Regions")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModelSpec(AbstractModel):
    r"""模型规格信息

    """

    def __init__(self):
        r"""
        :param _TPM: 每分钟处理 Token 数（Tokens Per Minute）。
        :type TPM: str
        :param _QPM: 每分钟请求数（Queries Per Minute）。
        :type QPM: str
        :param _MaxInputToken: 最大输入 Token 长度。
        :type MaxInputToken: str
        :param _MaxOutputToken: 最大输出 Token 长度。
        :type MaxOutputToken: str
        :param _ContextLength: 上下文窗口长度。
        :type ContextLength: str
        :param _Concurrency: 并发数。
        :type Concurrency: str
        :param _InputDescription: 输入要求描述。
        :type InputDescription: str
        """
        self._TPM = None
        self._QPM = None
        self._MaxInputToken = None
        self._MaxOutputToken = None
        self._ContextLength = None
        self._Concurrency = None
        self._InputDescription = None

    @property
    def TPM(self):
        r"""每分钟处理 Token 数（Tokens Per Minute）。
        :rtype: str
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def QPM(self):
        r"""每分钟请求数（Queries Per Minute）。
        :rtype: str
        """
        return self._QPM

    @QPM.setter
    def QPM(self, QPM):
        self._QPM = QPM

    @property
    def MaxInputToken(self):
        r"""最大输入 Token 长度。
        :rtype: str
        """
        return self._MaxInputToken

    @MaxInputToken.setter
    def MaxInputToken(self, MaxInputToken):
        self._MaxInputToken = MaxInputToken

    @property
    def MaxOutputToken(self):
        r"""最大输出 Token 长度。
        :rtype: str
        """
        return self._MaxOutputToken

    @MaxOutputToken.setter
    def MaxOutputToken(self, MaxOutputToken):
        self._MaxOutputToken = MaxOutputToken

    @property
    def ContextLength(self):
        r"""上下文窗口长度。
        :rtype: str
        """
        return self._ContextLength

    @ContextLength.setter
    def ContextLength(self, ContextLength):
        self._ContextLength = ContextLength

    @property
    def Concurrency(self):
        r"""并发数。
        :rtype: str
        """
        return self._Concurrency

    @Concurrency.setter
    def Concurrency(self, Concurrency):
        self._Concurrency = Concurrency

    @property
    def InputDescription(self):
        r"""输入要求描述。
        :rtype: str
        """
        return self._InputDescription

    @InputDescription.setter
    def InputDescription(self, InputDescription):
        self._InputDescription = InputDescription


    def _deserialize(self, params):
        self._TPM = params.get("TPM")
        self._QPM = params.get("QPM")
        self._MaxInputToken = params.get("MaxInputToken")
        self._MaxOutputToken = params.get("MaxOutputToken")
        self._ContextLength = params.get("ContextLength")
        self._Concurrency = params.get("Concurrency")
        self._InputDescription = params.get("InputDescription")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApiKeyBindingsRequest(AbstractModel):
    r"""ModifyApiKeyBindings请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API 密钥 ID。</p>
        :type ApiKeyId: str
        :param _Platform: <p>平台类型。取值：maas。</p>
        :type Platform: str
        :param _BindType: <p>绑定类型。取值：all（全部模型和接入点）、model_custom_endpoint_custom（自定义模型+自定义接入点）。</p><p>枚举值：</p><ul><li>model_custom_endpoint_custom： 自定义模型+自定义接入点</li></ul>
        :type BindType: str
        :param _Bindings: <p>修改后的apikey的模型或服务绑定列表</p>
        :type Bindings: list of BindingItem
        """
        self._ApiKeyId = None
        self._Platform = None
        self._BindType = None
        self._Bindings = None

    @property
    def ApiKeyId(self):
        r"""<p>API 密钥 ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Platform(self):
        r"""<p>平台类型。取值：maas。</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def BindType(self):
        r"""<p>绑定类型。取值：all（全部模型和接入点）、model_custom_endpoint_custom（自定义模型+自定义接入点）。</p><p>枚举值：</p><ul><li>model_custom_endpoint_custom： 自定义模型+自定义接入点</li></ul>
        :rtype: str
        """
        return self._BindType

    @BindType.setter
    def BindType(self, BindType):
        self._BindType = BindType

    @property
    def Bindings(self):
        r"""<p>修改后的apikey的模型或服务绑定列表</p>
        :rtype: list of BindingItem
        """
        return self._Bindings

    @Bindings.setter
    def Bindings(self, Bindings):
        self._Bindings = Bindings


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Platform = params.get("Platform")
        self._BindType = params.get("BindType")
        if params.get("Bindings") is not None:
            self._Bindings = []
            for item in params.get("Bindings"):
                obj = BindingItem()
                obj._deserialize(item)
                self._Bindings.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApiKeyBindingsResponse(AbstractModel):
    r"""ModifyApiKeyBindings返回参数结构体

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


class ModifyApiKeyInfoRequest(AbstractModel):
    r"""ModifyApiKeyInfo请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API 密钥 ID。</p>
        :type ApiKeyId: str
        :param _Platform: <p>平台类型。取值：maas。</p>
        :type Platform: str
        :param _ApiKeyName: <p>API 密钥名称。最大 128 字符。不传表示不修改。</p>
        :type ApiKeyName: str
        :param _Remark: <p>备注。</p>
        :type Remark: str
        :param _IpWhitelist: <p>IP 白名单列表。支持 IPv4（如 1.2.3.4）、CIDR（如 10.0.0.0/24）格式，IPv6暂不支持。最多 50 个，不支持重复。传入空数组表示清空白名单（不限制 IP）。不传表示不修改。</p>
        :type IpWhitelist: list of str
        :param _QuotasDesired: <p>【修改限额推荐使用QuotaDesired参数】Token 限额期望状态。可选，不传表示不修改，传入空数组表示清空。和 Quotas（Token限额配置）字段互斥，不支持同时传入</p>
        :type QuotasDesired: list of QuotasDesired
        """
        self._ApiKeyId = None
        self._Platform = None
        self._ApiKeyName = None
        self._Remark = None
        self._IpWhitelist = None
        self._QuotasDesired = None

    @property
    def ApiKeyId(self):
        r"""<p>API 密钥 ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Platform(self):
        r"""<p>平台类型。取值：maas。</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def ApiKeyName(self):
        r"""<p>API 密钥名称。最大 128 字符。不传表示不修改。</p>
        :rtype: str
        """
        return self._ApiKeyName

    @ApiKeyName.setter
    def ApiKeyName(self, ApiKeyName):
        self._ApiKeyName = ApiKeyName

    @property
    def Remark(self):
        r"""<p>备注。</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def IpWhitelist(self):
        r"""<p>IP 白名单列表。支持 IPv4（如 1.2.3.4）、CIDR（如 10.0.0.0/24）格式，IPv6暂不支持。最多 50 个，不支持重复。传入空数组表示清空白名单（不限制 IP）。不传表示不修改。</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def QuotasDesired(self):
        r"""<p>【修改限额推荐使用QuotaDesired参数】Token 限额期望状态。可选，不传表示不修改，传入空数组表示清空。和 Quotas（Token限额配置）字段互斥，不支持同时传入</p>
        :rtype: list of QuotasDesired
        """
        return self._QuotasDesired

    @QuotasDesired.setter
    def QuotasDesired(self, QuotasDesired):
        self._QuotasDesired = QuotasDesired


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Platform = params.get("Platform")
        self._ApiKeyName = params.get("ApiKeyName")
        self._Remark = params.get("Remark")
        self._IpWhitelist = params.get("IpWhitelist")
        if params.get("QuotasDesired") is not None:
            self._QuotasDesired = []
            for item in params.get("QuotasDesired"):
                obj = QuotasDesired()
                obj._deserialize(item)
                self._QuotasDesired.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApiKeyInfoResponse(AbstractModel):
    r"""ModifyApiKeyInfo返回参数结构体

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


class ModifyApiKeyStatusRequest(AbstractModel):
    r"""ModifyApiKeyStatus请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API 密钥 ID。</p>
        :type ApiKeyId: str
        :param _Platform: <p>平台类型。取值：maas。</p>
        :type Platform: str
        :param _Status: <p>状态。取值：enable（启用）、disable（禁用）。</p>
        :type Status: str
        """
        self._ApiKeyId = None
        self._Platform = None
        self._Status = None

    @property
    def ApiKeyId(self):
        r"""<p>API 密钥 ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def Platform(self):
        r"""<p>平台类型。取值：maas。</p>
        :rtype: str
        """
        return self._Platform

    @Platform.setter
    def Platform(self, Platform):
        self._Platform = Platform

    @property
    def Status(self):
        r"""<p>状态。取值：enable（启用）、disable（禁用）。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._Platform = params.get("Platform")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApiKeyStatusResponse(AbstractModel):
    r"""ModifyApiKeyStatus返回参数结构体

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


class ModifyEndpointRequest(AbstractModel):
    r"""ModifyEndpoint请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AutoAdjustQuota: <p>自动调整配额</p>
        :type AutoAdjustQuota: int
        """
        self._AutoAdjustQuota = None

    @property
    def AutoAdjustQuota(self):
        r"""<p>自动调整配额</p>
        :rtype: int
        """
        return self._AutoAdjustQuota

    @AutoAdjustQuota.setter
    def AutoAdjustQuota(self, AutoAdjustQuota):
        self._AutoAdjustQuota = AutoAdjustQuota


    def _deserialize(self, params):
        self._AutoAdjustQuota = params.get("AutoAdjustQuota")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyEndpointResponse(AbstractModel):
    r"""ModifyEndpoint返回参数结构体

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


class ModifyGlossaryEntriesRequest(AbstractModel):
    r"""ModifyGlossaryEntries请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlossaryId: 术语库 ID。可通过 DescribeGlossaries 接口获取。
        :type GlossaryId: str
        :param _Entries: 术语条目列表。单次最多 200 个。
        :type Entries: list of ModifyGlossaryEntryInput
        """
        self._GlossaryId = None
        self._Entries = None

    @property
    def GlossaryId(self):
        r"""术语库 ID。可通过 DescribeGlossaries 接口获取。
        :rtype: str
        """
        return self._GlossaryId

    @GlossaryId.setter
    def GlossaryId(self, GlossaryId):
        self._GlossaryId = GlossaryId

    @property
    def Entries(self):
        r"""术语条目列表。单次最多 200 个。
        :rtype: list of ModifyGlossaryEntryInput
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries


    def _deserialize(self, params):
        self._GlossaryId = params.get("GlossaryId")
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = ModifyGlossaryEntryInput()
                obj._deserialize(item)
                self._Entries.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyGlossaryEntriesResponse(AbstractModel):
    r"""ModifyGlossaryEntries返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Entries: 修改后的术语条目列表。
        :type Entries: list of GlossaryEntryItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Entries = None
        self._RequestId = None

    @property
    def Entries(self):
        r"""修改后的术语条目列表。
        :rtype: list of GlossaryEntryItem
        """
        return self._Entries

    @Entries.setter
    def Entries(self, Entries):
        self._Entries = Entries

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
        if params.get("Entries") is not None:
            self._Entries = []
            for item in params.get("Entries"):
                obj = GlossaryEntryItem()
                obj._deserialize(item)
                self._Entries.append(obj)
        self._RequestId = params.get("RequestId")


class ModifyGlossaryEntryInput(AbstractModel):
    r"""修改术语条目项

    """

    def __init__(self):
        r"""
        :param _EntryId: 术语条目 ID。可通过 DescribeGlossaryEntries 接口获取。
        :type EntryId: str
        :param _SourceTerm: 源语言术语。最大 1000 字符。不传则保持不变。
        :type SourceTerm: str
        :param _TargetTerm: 目标语言术语。最大 1000 字符。不传则保持不变。
        :type TargetTerm: str
        """
        self._EntryId = None
        self._SourceTerm = None
        self._TargetTerm = None

    @property
    def EntryId(self):
        r"""术语条目 ID。可通过 DescribeGlossaryEntries 接口获取。
        :rtype: str
        """
        return self._EntryId

    @EntryId.setter
    def EntryId(self, EntryId):
        self._EntryId = EntryId

    @property
    def SourceTerm(self):
        r"""源语言术语。最大 1000 字符。不传则保持不变。
        :rtype: str
        """
        return self._SourceTerm

    @SourceTerm.setter
    def SourceTerm(self, SourceTerm):
        self._SourceTerm = SourceTerm

    @property
    def TargetTerm(self):
        r"""目标语言术语。最大 1000 字符。不传则保持不变。
        :rtype: str
        """
        return self._TargetTerm

    @TargetTerm.setter
    def TargetTerm(self, TargetTerm):
        self._TargetTerm = TargetTerm


    def _deserialize(self, params):
        self._EntryId = params.get("EntryId")
        self._SourceTerm = params.get("SourceTerm")
        self._TargetTerm = params.get("TargetTerm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyTokenPlanApiKeyRequest(AbstractModel):
    r"""ModifyTokenPlanApiKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API Key ID。</p>
        :type ApiKeyId: str
        :param _AllowedModels: <p>可用模型列表。不传则不修改。</p><ul><li><p>如果套餐类型为企业版专业套餐：<br>1）传入“all“ ：使用套餐支持的所有模型<br>2）传入 Model ID：指定具体模型。“all“和具体的 Model ID 不能同时传入。</p></li><li><p>如果套餐类型为企业版轻享套餐，不允许传该参数。</p></li></ul>
        :type AllowedModels: list of str
        :param _ExclusiveQuota: <p>独占额度，不传则不修改。单位说明：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type ExclusiveQuota: int
        :param _TotalQuota: <p>总额度上限。-1 表示不限，必须为 -1 或 &gt;= API Key 当前的 ExclusiveQuota（独占额度），不传则不修改。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type TotalQuota: int
        :param _UseStatus: <p>是否启用该 API Key。取值：enable（启用）、disable（停用），不传则不修改。</p>
        :type UseStatus: str
        :param _TPM: <p>TPM（Tokens Per Minute）限制。不传则不修改。必须 &gt;= 0 且 &lt;= 套餐 TPM。</p>
        :type TPM: int
        :param _IpWhitelist: <p>IP 白名单列表。不传则不修改；传空数组表示清空（不限制 IP）；传非空数组表示覆盖。支持 IPv4 单地址（如 1.2.3.4）和 IPv4 CIDR（如 10.0.0.0/24）格式，最多 50 个条目，不允许重复；不支持 IPv6 与 IP 范围。</p>
        :type IpWhitelist: list of str
        """
        self._ApiKeyId = None
        self._AllowedModels = None
        self._ExclusiveQuota = None
        self._TotalQuota = None
        self._UseStatus = None
        self._TPM = None
        self._IpWhitelist = None

    @property
    def ApiKeyId(self):
        r"""<p>API Key ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def AllowedModels(self):
        r"""<p>可用模型列表。不传则不修改。</p><ul><li><p>如果套餐类型为企业版专业套餐：<br>1）传入“all“ ：使用套餐支持的所有模型<br>2）传入 Model ID：指定具体模型。“all“和具体的 Model ID 不能同时传入。</p></li><li><p>如果套餐类型为企业版轻享套餐，不允许传该参数。</p></li></ul>
        :rtype: list of str
        """
        return self._AllowedModels

    @AllowedModels.setter
    def AllowedModels(self, AllowedModels):
        self._AllowedModels = AllowedModels

    @property
    def ExclusiveQuota(self):
        r"""<p>独占额度，不传则不修改。单位说明：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: int
        """
        return self._ExclusiveQuota

    @ExclusiveQuota.setter
    def ExclusiveQuota(self, ExclusiveQuota):
        self._ExclusiveQuota = ExclusiveQuota

    @property
    def TotalQuota(self):
        r"""<p>总额度上限。-1 表示不限，必须为 -1 或 &gt;= API Key 当前的 ExclusiveQuota（独占额度），不传则不修改。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: int
        """
        return self._TotalQuota

    @TotalQuota.setter
    def TotalQuota(self, TotalQuota):
        self._TotalQuota = TotalQuota

    @property
    def UseStatus(self):
        r"""<p>是否启用该 API Key。取值：enable（启用）、disable（停用），不传则不修改。</p>
        :rtype: str
        """
        return self._UseStatus

    @UseStatus.setter
    def UseStatus(self, UseStatus):
        self._UseStatus = UseStatus

    @property
    def TPM(self):
        r"""<p>TPM（Tokens Per Minute）限制。不传则不修改。必须 &gt;= 0 且 &lt;= 套餐 TPM。</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def IpWhitelist(self):
        r"""<p>IP 白名单列表。不传则不修改；传空数组表示清空（不限制 IP）；传非空数组表示覆盖。支持 IPv4 单地址（如 1.2.3.4）和 IPv4 CIDR（如 10.0.0.0/24）格式，最多 50 个条目，不允许重复；不支持 IPv6 与 IP 范围。</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._AllowedModels = params.get("AllowedModels")
        self._ExclusiveQuota = params.get("ExclusiveQuota")
        self._TotalQuota = params.get("TotalQuota")
        self._UseStatus = params.get("UseStatus")
        self._TPM = params.get("TPM")
        self._IpWhitelist = params.get("IpWhitelist")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyTokenPlanApiKeyResponse(AbstractModel):
    r"""ModifyTokenPlanApiKey返回参数结构体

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


class ModifyTokenPlanApiKeySecretRequest(AbstractModel):
    r"""ModifyTokenPlanApiKeySecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID。可通过DescribeTokenPlanApiKeyList接口获取。
        :type ApiKeyId: str
        """
        self._ApiKeyId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID。可通过DescribeTokenPlanApiKeyList接口获取。
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyTokenPlanApiKeySecretResponse(AbstractModel):
    r"""ModifyTokenPlanApiKeySecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: API Key ID。
        :type ApiKeyId: str
        :param _KeyVersion: 重置后的密钥版本号。
        :type KeyVersion: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApiKeyId = None
        self._KeyVersion = None
        self._RequestId = None

    @property
    def ApiKeyId(self):
        r"""API Key ID。
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def KeyVersion(self):
        r"""重置后的密钥版本号。
        :rtype: int
        """
        return self._KeyVersion

    @KeyVersion.setter
    def KeyVersion(self, KeyVersion):
        self._KeyVersion = KeyVersion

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
        self._ApiKeyId = params.get("ApiKeyId")
        self._KeyVersion = params.get("KeyVersion")
        self._RequestId = params.get("RequestId")


class QuotaCreateItem(AbstractModel):
    r"""Token 限额配置项（创建 API 密钥时用）

    """

    def __init__(self):
        r"""
        :param _CycleUnit: <p>限额周期。取值：d（按日）、m（按月）、lifetime（总额度，不重置）。</p>
        :type CycleUnit: str
        :param _CycleCredits: <p>维度当期限额总量（Token 数），不能大于10万亿。使用字符串避免大数精度丢失。</p>
        :type CycleCredits: str
        :param _MonthStartDay: <p>月度限额起始日。CycleUnit 为 m 时可选，1~31，默认 1。小月（如 2 月）由下游自动取该月最后一天。</p>
        :type MonthStartDay: int
        """
        self._CycleUnit = None
        self._CycleCredits = None
        self._MonthStartDay = None

    @property
    def CycleUnit(self):
        r"""<p>限额周期。取值：d（按日）、m（按月）、lifetime（总额度，不重置）。</p>
        :rtype: str
        """
        return self._CycleUnit

    @CycleUnit.setter
    def CycleUnit(self, CycleUnit):
        self._CycleUnit = CycleUnit

    @property
    def CycleCredits(self):
        r"""<p>维度当期限额总量（Token 数），不能大于10万亿。使用字符串避免大数精度丢失。</p>
        :rtype: str
        """
        return self._CycleCredits

    @CycleCredits.setter
    def CycleCredits(self, CycleCredits):
        self._CycleCredits = CycleCredits

    @property
    def MonthStartDay(self):
        r"""<p>月度限额起始日。CycleUnit 为 m 时可选，1~31，默认 1。小月（如 2 月）由下游自动取该月最后一天。</p>
        :rtype: int
        """
        return self._MonthStartDay

    @MonthStartDay.setter
    def MonthStartDay(self, MonthStartDay):
        self._MonthStartDay = MonthStartDay


    def _deserialize(self, params):
        self._CycleUnit = params.get("CycleUnit")
        self._CycleCredits = params.get("CycleCredits")
        self._MonthStartDay = params.get("MonthStartDay")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QuotaInfo(AbstractModel):
    r"""Token 限额信息

    """

    def __init__(self):
        r"""
        :param _PkgId: <p>限额包 ID。</p>
        :type PkgId: str
        :param _Status: <p>限额包状态。取值：1（正常）、3（已耗尽）、4（已销毁）。</p>
        :type Status: int
        :param _CycleUnit: <p>限额周期。取值：d（按日）、m（按月）、lifetime（总额度，不重置）。</p>
        :type CycleUnit: str
        :param _CycleCredits: <p>维度当期限额总量（Token 数）。使用字符串避免大数精度丢失。</p>
        :type CycleCredits: str
        :param _CycleUsed: <p>维度当期已使用量（Token 数）。使用字符串避免大数精度丢失。</p>
        :type CycleUsed: str
        :param _StartTime: <p>限额生效起始时间。</p>
        :type StartTime: str
        :param _ExpireTime: <p>限额过期时间。</p>
        :type ExpireTime: str
        :param _MonthStartDay: <p>月度重置日，1–31；仅月度周期返回。</p>
        :type MonthStartDay: int
        """
        self._PkgId = None
        self._Status = None
        self._CycleUnit = None
        self._CycleCredits = None
        self._CycleUsed = None
        self._StartTime = None
        self._ExpireTime = None
        self._MonthStartDay = None

    @property
    def PkgId(self):
        r"""<p>限额包 ID。</p>
        :rtype: str
        """
        return self._PkgId

    @PkgId.setter
    def PkgId(self, PkgId):
        self._PkgId = PkgId

    @property
    def Status(self):
        r"""<p>限额包状态。取值：1（正常）、3（已耗尽）、4（已销毁）。</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CycleUnit(self):
        r"""<p>限额周期。取值：d（按日）、m（按月）、lifetime（总额度，不重置）。</p>
        :rtype: str
        """
        return self._CycleUnit

    @CycleUnit.setter
    def CycleUnit(self, CycleUnit):
        self._CycleUnit = CycleUnit

    @property
    def CycleCredits(self):
        r"""<p>维度当期限额总量（Token 数）。使用字符串避免大数精度丢失。</p>
        :rtype: str
        """
        return self._CycleCredits

    @CycleCredits.setter
    def CycleCredits(self, CycleCredits):
        self._CycleCredits = CycleCredits

    @property
    def CycleUsed(self):
        r"""<p>维度当期已使用量（Token 数）。使用字符串避免大数精度丢失。</p>
        :rtype: str
        """
        return self._CycleUsed

    @CycleUsed.setter
    def CycleUsed(self, CycleUsed):
        self._CycleUsed = CycleUsed

    @property
    def StartTime(self):
        r"""<p>限额生效起始时间。</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def ExpireTime(self):
        r"""<p>限额过期时间。</p>
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def MonthStartDay(self):
        r"""<p>月度重置日，1–31；仅月度周期返回。</p>
        :rtype: int
        """
        return self._MonthStartDay

    @MonthStartDay.setter
    def MonthStartDay(self, MonthStartDay):
        self._MonthStartDay = MonthStartDay


    def _deserialize(self, params):
        self._PkgId = params.get("PkgId")
        self._Status = params.get("Status")
        self._CycleUnit = params.get("CycleUnit")
        self._CycleCredits = params.get("CycleCredits")
        self._CycleUsed = params.get("CycleUsed")
        self._StartTime = params.get("StartTime")
        self._ExpireTime = params.get("ExpireTime")
        self._MonthStartDay = params.get("MonthStartDay")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QuotasDesired(AbstractModel):
    r"""Token 限额期望状态

    """

    def __init__(self):
        r"""
        :param _CycleUnit: <p>限额周期，必填。取值：d（按日）、m（按月）、lifetime（总额度）。</p>
        :type CycleUnit: str
        :param _CycleCredits: <p>单周期额度（Token 数），必填，不能大于10万亿。使用字符串避免大数精度丢失。同维度若与现网不同视为升配/降配。</p>
        :type CycleCredits: str
        :param _MonthStartDay: <p>月度限额起始日。CycleUnit=m 时可选，1~31，默认 1。小月（如 2 月）由下游自动取该月最后一天。已有月度限额包时，更新月起始日视为周期窗口切换，会 delete 旧包后 add 新包，累计额度会重置</p>
        :type MonthStartDay: int
        """
        self._CycleUnit = None
        self._CycleCredits = None
        self._MonthStartDay = None

    @property
    def CycleUnit(self):
        r"""<p>限额周期，必填。取值：d（按日）、m（按月）、lifetime（总额度）。</p>
        :rtype: str
        """
        return self._CycleUnit

    @CycleUnit.setter
    def CycleUnit(self, CycleUnit):
        self._CycleUnit = CycleUnit

    @property
    def CycleCredits(self):
        r"""<p>单周期额度（Token 数），必填，不能大于10万亿。使用字符串避免大数精度丢失。同维度若与现网不同视为升配/降配。</p>
        :rtype: str
        """
        return self._CycleCredits

    @CycleCredits.setter
    def CycleCredits(self, CycleCredits):
        self._CycleCredits = CycleCredits

    @property
    def MonthStartDay(self):
        r"""<p>月度限额起始日。CycleUnit=m 时可选，1~31，默认 1。小月（如 2 月）由下游自动取该月最后一天。已有月度限额包时，更新月起始日视为周期窗口切换，会 delete 旧包后 add 新包，累计额度会重置</p>
        :rtype: int
        """
        return self._MonthStartDay

    @MonthStartDay.setter
    def MonthStartDay(self, MonthStartDay):
        self._MonthStartDay = MonthStartDay


    def _deserialize(self, params):
        self._CycleUnit = params.get("CycleUnit")
        self._CycleCredits = params.get("CycleCredits")
        self._MonthStartDay = params.get("MonthStartDay")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RenewTokenPlanTeamOrderRequest(AbstractModel):
    r"""RenewTokenPlanTeamOrder请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TeamId: 套餐 ID。可通过 DescribeTokenPlanList 接口获取。
        :type TeamId: str
        :param _TimeSpan: 续费时长。单位：月。必须大于 0。
        :type TimeSpan: int
        """
        self._TeamId = None
        self._TimeSpan = None

    @property
    def TeamId(self):
        r"""套餐 ID。可通过 DescribeTokenPlanList 接口获取。
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def TimeSpan(self):
        r"""续费时长。单位：月。必须大于 0。
        :rtype: int
        """
        return self._TimeSpan

    @TimeSpan.setter
    def TimeSpan(self, TimeSpan):
        self._TimeSpan = TimeSpan


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._TimeSpan = params.get("TimeSpan")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RenewTokenPlanTeamOrderResponse(AbstractModel):
    r"""RenewTokenPlanTeamOrder返回参数结构体

    """

    def __init__(self):
        r"""
        :param _BigOrderId: 腾讯云订单 ID。用于关联一次续费操作下的所有子订单。
        :type BigOrderId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._BigOrderId = None
        self._RequestId = None

    @property
    def BigOrderId(self):
        r"""腾讯云订单 ID。用于关联一次续费操作下的所有子订单。
        :rtype: str
        """
        return self._BigOrderId

    @BigOrderId.setter
    def BigOrderId(self, BigOrderId):
        self._BigOrderId = BigOrderId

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
        self._BigOrderId = params.get("BigOrderId")
        self._RequestId = params.get("RequestId")


class RequestFilter(AbstractModel):
    r"""<p>过滤条件</p>

    """

    def __init__(self):
        r"""
        :param _Name: <p>过滤字段名称。</p>
        :type Name: str
        :param _Op: <p>过滤操作符。取值：EXACT（精确匹配）、FUZZY（模糊匹配）、NOT（排除匹配）。</p>
        :type Op: str
        :param _Values: <p>过滤值列表。最多支持 10 个。</p>
        :type Values: list of str
        """
        self._Name = None
        self._Op = None
        self._Values = None

    @property
    def Name(self):
        r"""<p>过滤字段名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Op(self):
        r"""<p>过滤操作符。取值：EXACT（精确匹配）、FUZZY（模糊匹配）、NOT（排除匹配）。</p>
        :rtype: str
        """
        return self._Op

    @Op.setter
    def Op(self, Op):
        self._Op = Op

    @property
    def Values(self):
        r"""<p>过滤值列表。最多支持 10 个。</p>
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Op = params.get("Op")
        self._Values = params.get("Values")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RequestSort(AbstractModel):
    r"""<p>排序条件</p>

    """

    def __init__(self):
        r"""
        :param _Name: <p>排序字段名称。</p>
        :type Name: str
        :param _Order: <p>排序方向。取值：ASC（升序）、DESC（降序）。</p>
        :type Order: str
        """
        self._Name = None
        self._Order = None

    @property
    def Name(self):
        r"""<p>排序字段名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Order(self):
        r"""<p>排序方向。取值：ASC（升序）、DESC（降序）。</p>
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Order = params.get("Order")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SubPackageBalance(AbstractModel):
    r"""API Key 额度及用量信息

    """

    def __init__(self):
        r"""
        :param _ExclusiveQuota: <p>独占额度。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type ExclusiveQuota: str
        :param _ExclusiveUsed: <p>独占额度已用量。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type ExclusiveUsed: str
        :param _ExclusiveRemain: <p>独占额度剩余量。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type ExclusiveRemain: str
        :param _SharedQuota: <p>共享额度上限，-1 表示不限。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type SharedQuota: str
        :param _SharedUsed: <p>共享额度已用量。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type SharedUsed: str
        :param _SharedRemain: <p>共享额度剩余量。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :type SharedRemain: str
        :param _TotalUsed: <p>当前周期已用总量 exclusive_used + shared_used + overflow_used</p>
        :type TotalUsed: str
        :param _Status: <p>API Key 额度包状态。取值：0（正常）、1（耗尽）。</p>
        :type Status: int
        """
        self._ExclusiveQuota = None
        self._ExclusiveUsed = None
        self._ExclusiveRemain = None
        self._SharedQuota = None
        self._SharedUsed = None
        self._SharedRemain = None
        self._TotalUsed = None
        self._Status = None

    @property
    def ExclusiveQuota(self):
        r"""<p>独占额度。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._ExclusiveQuota

    @ExclusiveQuota.setter
    def ExclusiveQuota(self, ExclusiveQuota):
        self._ExclusiveQuota = ExclusiveQuota

    @property
    def ExclusiveUsed(self):
        r"""<p>独占额度已用量。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._ExclusiveUsed

    @ExclusiveUsed.setter
    def ExclusiveUsed(self, ExclusiveUsed):
        self._ExclusiveUsed = ExclusiveUsed

    @property
    def ExclusiveRemain(self):
        r"""<p>独占额度剩余量。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._ExclusiveRemain

    @ExclusiveRemain.setter
    def ExclusiveRemain(self, ExclusiveRemain):
        self._ExclusiveRemain = ExclusiveRemain

    @property
    def SharedQuota(self):
        r"""<p>共享额度上限，-1 表示不限。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._SharedQuota

    @SharedQuota.setter
    def SharedQuota(self, SharedQuota):
        self._SharedQuota = SharedQuota

    @property
    def SharedUsed(self):
        r"""<p>共享额度已用量。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._SharedUsed

    @SharedUsed.setter
    def SharedUsed(self, SharedUsed):
        self._SharedUsed = SharedUsed

    @property
    def SharedRemain(self):
        r"""<p>共享额度剩余量。单位说明如下：</p><ul><li>套餐类型为专业套餐，单位取值为积分；</li><li>套餐类型为轻享套餐，单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._SharedRemain

    @SharedRemain.setter
    def SharedRemain(self, SharedRemain):
        self._SharedRemain = SharedRemain

    @property
    def TotalUsed(self):
        r"""<p>当前周期已用总量 exclusive_used + shared_used + overflow_used</p>
        :rtype: str
        """
        return self._TotalUsed

    @TotalUsed.setter
    def TotalUsed(self, TotalUsed):
        self._TotalUsed = TotalUsed

    @property
    def Status(self):
        r"""<p>API Key 额度包状态。取值：0（正常）、1（耗尽）。</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._ExclusiveQuota = params.get("ExclusiveQuota")
        self._ExclusiveUsed = params.get("ExclusiveUsed")
        self._ExclusiveRemain = params.get("ExclusiveRemain")
        self._SharedQuota = params.get("SharedQuota")
        self._SharedUsed = params.get("SharedUsed")
        self._SharedRemain = params.get("SharedRemain")
        self._TotalUsed = params.get("TotalUsed")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenPlanApiKeyInfo(AbstractModel):
    r"""Token Plan 企业版 API Key 详情

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API Key ID。</p>
        :type ApiKeyId: str
        :param _ApiKey: <p>API Key 密钥值（脱敏）。</p>
        :type ApiKey: str
        :param _Name: <p>API Key 名称。</p>
        :type Name: str
        :param _TeamId: <p>所属套餐 ID。</p>
        :type TeamId: str
        :param _AppId: <p>账号APP ID。</p>
        :type AppId: str
        :param _Uin: <p>主账号 UIN。</p>
        :type Uin: str
        :param _AllowedModels: <p>API Key 可用模型列表（JSON 数组字符串）。</p>
        :type AllowedModels: str
        :param _Status: <p>API Key 是否可用。取值：enable（启用）、disable（停用）。</p>
        :type Status: str
        :param _StopReason: <p>API Key 停用原因。取值：NORMAL（正常，默认值），QUOTA_EXHAUSTED（API Key额度包耗尽），ABNORMAL（异常，需人工介入）</p>
        :type StopReason: str
        :param _UseStatus: <p>用户侧开关。取值：enable（启用）、disable（停用）。</p>
        :type UseStatus: str
        :param _KeyVersion: <p>密钥版本号。</p>
        :type KeyVersion: int
        :param _LastRotatedAt: <p>最近一次重置时间。（ISO 8601）</p>
        :type LastRotatedAt: str
        :param _Creator: <p>创建人，如果是子账号创建，则该值为子账号UIN。</p>
        :type Creator: str
        :param _CreatedAt: <p>创建时间。</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>更新时间。</p>
        :type UpdatedAt: str
        :param _TPM: <p>TPM 限制（Tokens Per Minute）。</p>
        :type TPM: int
        :param _ProductType: <p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）</p>
        :type ProductType: str
        :param _IpWhitelist: <p>IP 白名单列表。支持 IPv4 单地址与 IPv4 CIDR 格式，空数组表示不限制。</p>
        :type IpWhitelist: list of str
        :param _OverageEnabled: <p>是否开启超额按量计费。开启后，若 APIKey 用量达到总额度上限，并且使用的模型已开启按量计费，将自动切换至按量计费模式；未开启时用量达上限后调用报错。</p>
        :type OverageEnabled: bool
        """
        self._ApiKeyId = None
        self._ApiKey = None
        self._Name = None
        self._TeamId = None
        self._AppId = None
        self._Uin = None
        self._AllowedModels = None
        self._Status = None
        self._StopReason = None
        self._UseStatus = None
        self._KeyVersion = None
        self._LastRotatedAt = None
        self._Creator = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._TPM = None
        self._ProductType = None
        self._IpWhitelist = None
        self._OverageEnabled = None

    @property
    def ApiKeyId(self):
        r"""<p>API Key ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKey(self):
        r"""<p>API Key 密钥值（脱敏）。</p>
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Name(self):
        r"""<p>API Key 名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TeamId(self):
        r"""<p>所属套餐 ID。</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def AppId(self):
        r"""<p>账号APP ID。</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""<p>主账号 UIN。</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def AllowedModels(self):
        r"""<p>API Key 可用模型列表（JSON 数组字符串）。</p>
        :rtype: str
        """
        return self._AllowedModels

    @AllowedModels.setter
    def AllowedModels(self, AllowedModels):
        self._AllowedModels = AllowedModels

    @property
    def Status(self):
        r"""<p>API Key 是否可用。取值：enable（启用）、disable（停用）。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StopReason(self):
        r"""<p>API Key 停用原因。取值：NORMAL（正常，默认值），QUOTA_EXHAUSTED（API Key额度包耗尽），ABNORMAL（异常，需人工介入）</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def UseStatus(self):
        r"""<p>用户侧开关。取值：enable（启用）、disable（停用）。</p>
        :rtype: str
        """
        return self._UseStatus

    @UseStatus.setter
    def UseStatus(self, UseStatus):
        self._UseStatus = UseStatus

    @property
    def KeyVersion(self):
        r"""<p>密钥版本号。</p>
        :rtype: int
        """
        return self._KeyVersion

    @KeyVersion.setter
    def KeyVersion(self, KeyVersion):
        self._KeyVersion = KeyVersion

    @property
    def LastRotatedAt(self):
        r"""<p>最近一次重置时间。（ISO 8601）</p>
        :rtype: str
        """
        return self._LastRotatedAt

    @LastRotatedAt.setter
    def LastRotatedAt(self, LastRotatedAt):
        self._LastRotatedAt = LastRotatedAt

    @property
    def Creator(self):
        r"""<p>创建人，如果是子账号创建，则该值为子账号UIN。</p>
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def CreatedAt(self):
        r"""<p>创建时间。</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>更新时间。</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def TPM(self):
        r"""<p>TPM 限制（Tokens Per Minute）。</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM

    @property
    def ProductType(self):
        r"""<p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def IpWhitelist(self):
        r"""<p>IP 白名单列表。支持 IPv4 单地址与 IPv4 CIDR 格式，空数组表示不限制。</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def OverageEnabled(self):
        r"""<p>是否开启超额按量计费。开启后，若 APIKey 用量达到总额度上限，并且使用的模型已开启按量计费，将自动切换至按量计费模式；未开启时用量达上限后调用报错。</p>
        :rtype: bool
        """
        return self._OverageEnabled

    @OverageEnabled.setter
    def OverageEnabled(self, OverageEnabled):
        self._OverageEnabled = OverageEnabled


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKey = params.get("ApiKey")
        self._Name = params.get("Name")
        self._TeamId = params.get("TeamId")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._AllowedModels = params.get("AllowedModels")
        self._Status = params.get("Status")
        self._StopReason = params.get("StopReason")
        self._UseStatus = params.get("UseStatus")
        self._KeyVersion = params.get("KeyVersion")
        self._LastRotatedAt = params.get("LastRotatedAt")
        self._Creator = params.get("Creator")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        self._TPM = params.get("TPM")
        self._ProductType = params.get("ProductType")
        self._IpWhitelist = params.get("IpWhitelist")
        self._OverageEnabled = params.get("OverageEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenPlanApiKeyListItem(AbstractModel):
    r"""Token Plan API Key 列表项

    """

    def __init__(self):
        r"""
        :param _ApiKeyId: <p>API Key ID。</p>
        :type ApiKeyId: str
        :param _ApiKey: <p>API Key 密钥值（脱敏）。</p>
        :type ApiKey: str
        :param _Name: <p>API Key 名称。</p>
        :type Name: str
        :param _TeamId: <p>所属套餐 ID。</p>
        :type TeamId: str
        :param _AppId: <p>账号APP ID。</p>
        :type AppId: str
        :param _Uin: <p>主账号 UIN。最大 128 字符。</p>
        :type Uin: str
        :param _AllowedModels: <p>API Key 可用模型列表（JSON 数组字符串）。</p>
        :type AllowedModels: str
        :param _Status: <p>API Key 是否可用。取值：enable（启用）、disable（停用）。</p>
        :type Status: str
        :param _StopReason: <p>API Key 停用原因。取值：NORMAL（正常，默认值），QUOTA_EXHAUSTED（API Key额度包耗尽），ABNORMAL（异常，需人工介入）</p>
        :type StopReason: str
        :param _UseStatus: <p>用户侧开关。取值：enable（启用）、disable（停用）。</p>
        :type UseStatus: str
        :param _KeyVersion: <p>密钥版本号。</p>
        :type KeyVersion: int
        :param _LastRotatedAt: <p>最近一次重置时间。（ISO 8601）</p>
        :type LastRotatedAt: str
        :param _Creator: <p>创建人，如果是子账号创建，则该值为子账号UIN。</p>
        :type Creator: str
        :param _CreatedAt: <p>创建时间。</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>更新时间。</p>
        :type UpdatedAt: str
        :param _Balance: <p>API Key 额度用量信息</p>
        :type Balance: :class:`tencentcloud.tokenhub.v20260322.models.SubPackageBalance`
        :param _ProductType: <p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）。</p>
        :type ProductType: str
        :param _IpWhitelist: <p>IP 白名单列表。支持 IPv4 单地址与 IPv4 CIDR 格式，空数组表示不限制。</p>
        :type IpWhitelist: list of str
        :param _OverageEnabled: <p>是否开启超额按量计费。开启后，若 APIKey 用量达到总额度上限，并且使用的模型已开启按量计费，将自动切换至按量计费模式；未开启时用量达上限后调用报错。</p>
        :type OverageEnabled: bool
        """
        self._ApiKeyId = None
        self._ApiKey = None
        self._Name = None
        self._TeamId = None
        self._AppId = None
        self._Uin = None
        self._AllowedModels = None
        self._Status = None
        self._StopReason = None
        self._UseStatus = None
        self._KeyVersion = None
        self._LastRotatedAt = None
        self._Creator = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._Balance = None
        self._ProductType = None
        self._IpWhitelist = None
        self._OverageEnabled = None

    @property
    def ApiKeyId(self):
        r"""<p>API Key ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKey(self):
        r"""<p>API Key 密钥值（脱敏）。</p>
        :rtype: str
        """
        return self._ApiKey

    @ApiKey.setter
    def ApiKey(self, ApiKey):
        self._ApiKey = ApiKey

    @property
    def Name(self):
        r"""<p>API Key 名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TeamId(self):
        r"""<p>所属套餐 ID。</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def AppId(self):
        r"""<p>账号APP ID。</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""<p>主账号 UIN。最大 128 字符。</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def AllowedModels(self):
        r"""<p>API Key 可用模型列表（JSON 数组字符串）。</p>
        :rtype: str
        """
        return self._AllowedModels

    @AllowedModels.setter
    def AllowedModels(self, AllowedModels):
        self._AllowedModels = AllowedModels

    @property
    def Status(self):
        r"""<p>API Key 是否可用。取值：enable（启用）、disable（停用）。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StopReason(self):
        r"""<p>API Key 停用原因。取值：NORMAL（正常，默认值），QUOTA_EXHAUSTED（API Key额度包耗尽），ABNORMAL（异常，需人工介入）</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def UseStatus(self):
        r"""<p>用户侧开关。取值：enable（启用）、disable（停用）。</p>
        :rtype: str
        """
        return self._UseStatus

    @UseStatus.setter
    def UseStatus(self, UseStatus):
        self._UseStatus = UseStatus

    @property
    def KeyVersion(self):
        r"""<p>密钥版本号。</p>
        :rtype: int
        """
        return self._KeyVersion

    @KeyVersion.setter
    def KeyVersion(self, KeyVersion):
        self._KeyVersion = KeyVersion

    @property
    def LastRotatedAt(self):
        r"""<p>最近一次重置时间。（ISO 8601）</p>
        :rtype: str
        """
        return self._LastRotatedAt

    @LastRotatedAt.setter
    def LastRotatedAt(self, LastRotatedAt):
        self._LastRotatedAt = LastRotatedAt

    @property
    def Creator(self):
        r"""<p>创建人，如果是子账号创建，则该值为子账号UIN。</p>
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def CreatedAt(self):
        r"""<p>创建时间。</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>更新时间。</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def Balance(self):
        r"""<p>API Key 额度用量信息</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.SubPackageBalance`
        """
        return self._Balance

    @Balance.setter
    def Balance(self, Balance):
        self._Balance = Balance

    @property
    def ProductType(self):
        r"""<p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）。</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def IpWhitelist(self):
        r"""<p>IP 白名单列表。支持 IPv4 单地址与 IPv4 CIDR 格式，空数组表示不限制。</p>
        :rtype: list of str
        """
        return self._IpWhitelist

    @IpWhitelist.setter
    def IpWhitelist(self, IpWhitelist):
        self._IpWhitelist = IpWhitelist

    @property
    def OverageEnabled(self):
        r"""<p>是否开启超额按量计费。开启后，若 APIKey 用量达到总额度上限，并且使用的模型已开启按量计费，将自动切换至按量计费模式；未开启时用量达上限后调用报错。</p>
        :rtype: bool
        """
        return self._OverageEnabled

    @OverageEnabled.setter
    def OverageEnabled(self, OverageEnabled):
        self._OverageEnabled = OverageEnabled


    def _deserialize(self, params):
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKey = params.get("ApiKey")
        self._Name = params.get("Name")
        self._TeamId = params.get("TeamId")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._AllowedModels = params.get("AllowedModels")
        self._Status = params.get("Status")
        self._StopReason = params.get("StopReason")
        self._UseStatus = params.get("UseStatus")
        self._KeyVersion = params.get("KeyVersion")
        self._LastRotatedAt = params.get("LastRotatedAt")
        self._Creator = params.get("Creator")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        if params.get("Balance") is not None:
            self._Balance = SubPackageBalance()
            self._Balance._deserialize(params.get("Balance"))
        self._ProductType = params.get("ProductType")
        self._IpWhitelist = params.get("IpWhitelist")
        self._OverageEnabled = params.get("OverageEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenPlanDowngradeSpec(AbstractModel):
    r"""Token Plan企业版降配预检信息

    """

    def __init__(self):
        r"""
        :param _Enabled: <p>是否可降配</p>
        :type Enabled: bool
        :param _MinDowngradeSpec: <p>最低可降配（步长归整后）的套餐规格，不可降配时为 0。套餐类型为专业套餐（enterprise），单位取值为积分；轻享套餐（enterprise-auto），单位取值为 tokens。</p>
        :type MinDowngradeSpec: int
        :param _Message: <p>降配预检结果原因说明</p>
        :type Message: str
        :param _ReasonCodes: <p>不可降配原因码列表</p>
        :type ReasonCodes: list of int
        """
        self._Enabled = None
        self._MinDowngradeSpec = None
        self._Message = None
        self._ReasonCodes = None

    @property
    def Enabled(self):
        r"""<p>是否可降配</p>
        :rtype: bool
        """
        return self._Enabled

    @Enabled.setter
    def Enabled(self, Enabled):
        self._Enabled = Enabled

    @property
    def MinDowngradeSpec(self):
        r"""<p>最低可降配（步长归整后）的套餐规格，不可降配时为 0。套餐类型为专业套餐（enterprise），单位取值为积分；轻享套餐（enterprise-auto），单位取值为 tokens。</p>
        :rtype: int
        """
        return self._MinDowngradeSpec

    @MinDowngradeSpec.setter
    def MinDowngradeSpec(self, MinDowngradeSpec):
        self._MinDowngradeSpec = MinDowngradeSpec

    @property
    def Message(self):
        r"""<p>降配预检结果原因说明</p>
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def ReasonCodes(self):
        r"""<p>不可降配原因码列表</p>
        :rtype: list of int
        """
        return self._ReasonCodes

    @ReasonCodes.setter
    def ReasonCodes(self, ReasonCodes):
        self._ReasonCodes = ReasonCodes


    def _deserialize(self, params):
        self._Enabled = params.get("Enabled")
        self._MinDowngradeSpec = params.get("MinDowngradeSpec")
        self._Message = params.get("Message")
        self._ReasonCodes = params.get("ReasonCodes")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenPlanListItem(AbstractModel):
    r"""Token Plan 套餐列表项

    """

    def __init__(self):
        r"""
        :param _TeamId: <p>套餐 ID。</p>
        :type TeamId: str
        :param _ProductType: <p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）</p>
        :type ProductType: str
        :param _Name: <p>套餐名称。最大 128 字符。</p>
        :type Name: str
        :param _AppId: <p>账号 APP ID。</p>
        :type AppId: str
        :param _Uin: <p>主账号 UIN。</p>
        :type Uin: str
        :param _Status: <p>套餐状态。取值：enable（启用）、disable（停用）。</p>
        :type Status: str
        :param _StopReason: <p>套餐关停原因。取值：NORMAL（正常）、ISOLATED（隔离/欠费）、FROZEN（冻结）、EXHAUSTED（额度耗尽）、DESTROYED（已销毁）</p>
        :type StopReason: str
        :param _ApiKeyMax: <p>可创建 API Key 上限。</p>
        :type ApiKeyMax: int
        :param _ApiKeyCount: <p>当前已创建的 APIKey 数量</p>
        :type ApiKeyCount: int
        :param _PrepayResourceID: <p>云计费预付费资源包 ID。</p>
        :type PrepayResourceID: str
        :param _Creator: <p>创建人。若为子账号创建的套餐，则该值为子账号UIN。</p>
        :type Creator: str
        :param _CreatedAt: <p>创建时间。</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>更新时间。</p>
        :type UpdatedAt: str
        :param _PackageInfo: <p>套餐包基本信息。</p>
        :type PackageInfo: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanPackageInfo`
        :param _AutoRenewFlag: <p>是否开启自动续费。取值：0（未开启），1（开启）</p>
        :type AutoRenewFlag: int
        """
        self._TeamId = None
        self._ProductType = None
        self._Name = None
        self._AppId = None
        self._Uin = None
        self._Status = None
        self._StopReason = None
        self._ApiKeyMax = None
        self._ApiKeyCount = None
        self._PrepayResourceID = None
        self._Creator = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._PackageInfo = None
        self._AutoRenewFlag = None

    @property
    def TeamId(self):
        r"""<p>套餐 ID。</p>
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def ProductType(self):
        r"""<p>套餐类型。取值：enterprise（企业版专业套餐）、enterprise-auto（企业版轻享套餐）</p>
        :rtype: str
        """
        return self._ProductType

    @ProductType.setter
    def ProductType(self, ProductType):
        self._ProductType = ProductType

    @property
    def Name(self):
        r"""<p>套餐名称。最大 128 字符。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def AppId(self):
        r"""<p>账号 APP ID。</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""<p>主账号 UIN。</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def Status(self):
        r"""<p>套餐状态。取值：enable（启用）、disable（停用）。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StopReason(self):
        r"""<p>套餐关停原因。取值：NORMAL（正常）、ISOLATED（隔离/欠费）、FROZEN（冻结）、EXHAUSTED（额度耗尽）、DESTROYED（已销毁）</p>
        :rtype: str
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def ApiKeyMax(self):
        r"""<p>可创建 API Key 上限。</p>
        :rtype: int
        """
        return self._ApiKeyMax

    @ApiKeyMax.setter
    def ApiKeyMax(self, ApiKeyMax):
        self._ApiKeyMax = ApiKeyMax

    @property
    def ApiKeyCount(self):
        r"""<p>当前已创建的 APIKey 数量</p>
        :rtype: int
        """
        return self._ApiKeyCount

    @ApiKeyCount.setter
    def ApiKeyCount(self, ApiKeyCount):
        self._ApiKeyCount = ApiKeyCount

    @property
    def PrepayResourceID(self):
        r"""<p>云计费预付费资源包 ID。</p>
        :rtype: str
        """
        return self._PrepayResourceID

    @PrepayResourceID.setter
    def PrepayResourceID(self, PrepayResourceID):
        self._PrepayResourceID = PrepayResourceID

    @property
    def Creator(self):
        r"""<p>创建人。若为子账号创建的套餐，则该值为子账号UIN。</p>
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def CreatedAt(self):
        r"""<p>创建时间。</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>更新时间。</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def PackageInfo(self):
        r"""<p>套餐包基本信息。</p>
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.TokenPlanPackageInfo`
        """
        return self._PackageInfo

    @PackageInfo.setter
    def PackageInfo(self, PackageInfo):
        self._PackageInfo = PackageInfo

    @property
    def AutoRenewFlag(self):
        r"""<p>是否开启自动续费。取值：0（未开启），1（开启）</p>
        :rtype: int
        """
        return self._AutoRenewFlag

    @AutoRenewFlag.setter
    def AutoRenewFlag(self, AutoRenewFlag):
        self._AutoRenewFlag = AutoRenewFlag


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._ProductType = params.get("ProductType")
        self._Name = params.get("Name")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._Status = params.get("Status")
        self._StopReason = params.get("StopReason")
        self._ApiKeyMax = params.get("ApiKeyMax")
        self._ApiKeyCount = params.get("ApiKeyCount")
        self._PrepayResourceID = params.get("PrepayResourceID")
        self._Creator = params.get("Creator")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        if params.get("PackageInfo") is not None:
            self._PackageInfo = TokenPlanPackageInfo()
            self._PackageInfo._deserialize(params.get("PackageInfo"))
        self._AutoRenewFlag = params.get("AutoRenewFlag")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenPlanPackageInfo(AbstractModel):
    r"""主额度包信息

    """

    def __init__(self):
        r"""
        :param _TotalQuota: 总额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :type TotalQuota: str
        :param _TotalUsed: 总已使用额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :type TotalUsed: str
        :param _TotalCycles: 总周期数。
        :type TotalCycles: int
        :param _CycleUnit: 周期单位。取值：month（月）
        :type CycleUnit: str
        :param _StartTime: 套餐包生效时间。
        :type StartTime: str
        :param _ExpireTime: 套餐包到期时间。
        :type ExpireTime: str
        :param _ExclusiveAllocated: 独占池已分配额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :type ExclusiveAllocated: str
        :param _ExclusiveUsed: 独占池已用额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :type ExclusiveUsed: str
        :param _SharedPool: 共享池总额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :type SharedPool: str
        :param _SharedUsed: 共享已用额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :type SharedUsed: str
        :param _CycleQuota: 当期额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :type CycleQuota: str
        :param _CurrentCycle: 当前周期。
        :type CurrentCycle: int
        :param _RemainCycles: 剩余周期。
        :type RemainCycles: int
        """
        self._TotalQuota = None
        self._TotalUsed = None
        self._TotalCycles = None
        self._CycleUnit = None
        self._StartTime = None
        self._ExpireTime = None
        self._ExclusiveAllocated = None
        self._ExclusiveUsed = None
        self._SharedPool = None
        self._SharedUsed = None
        self._CycleQuota = None
        self._CurrentCycle = None
        self._RemainCycles = None

    @property
    def TotalQuota(self):
        r"""总额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :rtype: str
        """
        return self._TotalQuota

    @TotalQuota.setter
    def TotalQuota(self, TotalQuota):
        self._TotalQuota = TotalQuota

    @property
    def TotalUsed(self):
        r"""总已使用额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :rtype: str
        """
        return self._TotalUsed

    @TotalUsed.setter
    def TotalUsed(self, TotalUsed):
        self._TotalUsed = TotalUsed

    @property
    def TotalCycles(self):
        r"""总周期数。
        :rtype: int
        """
        return self._TotalCycles

    @TotalCycles.setter
    def TotalCycles(self, TotalCycles):
        self._TotalCycles = TotalCycles

    @property
    def CycleUnit(self):
        r"""周期单位。取值：month（月）
        :rtype: str
        """
        return self._CycleUnit

    @CycleUnit.setter
    def CycleUnit(self, CycleUnit):
        self._CycleUnit = CycleUnit

    @property
    def StartTime(self):
        r"""套餐包生效时间。
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def ExpireTime(self):
        r"""套餐包到期时间。
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def ExclusiveAllocated(self):
        r"""独占池已分配额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :rtype: str
        """
        return self._ExclusiveAllocated

    @ExclusiveAllocated.setter
    def ExclusiveAllocated(self, ExclusiveAllocated):
        self._ExclusiveAllocated = ExclusiveAllocated

    @property
    def ExclusiveUsed(self):
        r"""独占池已用额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :rtype: str
        """
        return self._ExclusiveUsed

    @ExclusiveUsed.setter
    def ExclusiveUsed(self, ExclusiveUsed):
        self._ExclusiveUsed = ExclusiveUsed

    @property
    def SharedPool(self):
        r"""共享池总额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :rtype: str
        """
        return self._SharedPool

    @SharedPool.setter
    def SharedPool(self, SharedPool):
        self._SharedPool = SharedPool

    @property
    def SharedUsed(self):
        r"""共享已用额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :rtype: str
        """
        return self._SharedUsed

    @SharedUsed.setter
    def SharedUsed(self, SharedUsed):
        self._SharedUsed = SharedUsed

    @property
    def CycleQuota(self):
        r"""当期额度。根据套餐类型区分单位：credits（企业版专业套餐），tokens（企业版auto套餐）
        :rtype: str
        """
        return self._CycleQuota

    @CycleQuota.setter
    def CycleQuota(self, CycleQuota):
        self._CycleQuota = CycleQuota

    @property
    def CurrentCycle(self):
        r"""当前周期。
        :rtype: int
        """
        return self._CurrentCycle

    @CurrentCycle.setter
    def CurrentCycle(self, CurrentCycle):
        self._CurrentCycle = CurrentCycle

    @property
    def RemainCycles(self):
        r"""剩余周期。
        :rtype: int
        """
        return self._RemainCycles

    @RemainCycles.setter
    def RemainCycles(self, RemainCycles):
        self._RemainCycles = RemainCycles


    def _deserialize(self, params):
        self._TotalQuota = params.get("TotalQuota")
        self._TotalUsed = params.get("TotalUsed")
        self._TotalCycles = params.get("TotalCycles")
        self._CycleUnit = params.get("CycleUnit")
        self._StartTime = params.get("StartTime")
        self._ExpireTime = params.get("ExpireTime")
        self._ExclusiveAllocated = params.get("ExclusiveAllocated")
        self._ExclusiveUsed = params.get("ExclusiveUsed")
        self._SharedPool = params.get("SharedPool")
        self._SharedUsed = params.get("SharedUsed")
        self._CycleQuota = params.get("CycleQuota")
        self._CurrentCycle = params.get("CurrentCycle")
        self._RemainCycles = params.get("RemainCycles")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenSummary(AbstractModel):
    r"""主包Token总结

    """

    def __init__(self):
        r"""
        :param _CycleSeq: 套餐包当前计费周期序号
        :type CycleSeq: int
        :param _CycleStartTime: 套餐包计费周期开始时间（RFC3339）
        :type CycleStartTime: str
        :param _CycleEndTime: 套餐包当前计费周期结束时间（RFC3339）
        :type CycleEndTime: str
        :param _BillingItems: 按计费项分组的 token 汇总列表
        :type BillingItems: list of TokenSummaryBillingItem
        """
        self._CycleSeq = None
        self._CycleStartTime = None
        self._CycleEndTime = None
        self._BillingItems = None

    @property
    def CycleSeq(self):
        r"""套餐包当前计费周期序号
        :rtype: int
        """
        return self._CycleSeq

    @CycleSeq.setter
    def CycleSeq(self, CycleSeq):
        self._CycleSeq = CycleSeq

    @property
    def CycleStartTime(self):
        r"""套餐包计费周期开始时间（RFC3339）
        :rtype: str
        """
        return self._CycleStartTime

    @CycleStartTime.setter
    def CycleStartTime(self, CycleStartTime):
        self._CycleStartTime = CycleStartTime

    @property
    def CycleEndTime(self):
        r"""套餐包当前计费周期结束时间（RFC3339）
        :rtype: str
        """
        return self._CycleEndTime

    @CycleEndTime.setter
    def CycleEndTime(self, CycleEndTime):
        self._CycleEndTime = CycleEndTime

    @property
    def BillingItems(self):
        r"""按计费项分组的 token 汇总列表
        :rtype: list of TokenSummaryBillingItem
        """
        return self._BillingItems

    @BillingItems.setter
    def BillingItems(self, BillingItems):
        self._BillingItems = BillingItems


    def _deserialize(self, params):
        self._CycleSeq = params.get("CycleSeq")
        self._CycleStartTime = params.get("CycleStartTime")
        self._CycleEndTime = params.get("CycleEndTime")
        if params.get("BillingItems") is not None:
            self._BillingItems = []
            for item in params.get("BillingItems"):
                obj = TokenSummaryBillingItem()
                obj._deserialize(item)
                self._BillingItems.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenSummaryBillingItem(AbstractModel):
    r"""Token 汇总计费项

    """

    def __init__(self):
        r"""
        :param _BillingItem: 计费项。取值：input（输入 Token）、output（输出 Token）、cache（缓存 Token）、call_count（调用次数）。
        :type BillingItem: str
        :param _TotalQty: 该计费项在周期内的原始用量汇总，单位：tokens。
        :type TotalQty: int
        """
        self._BillingItem = None
        self._TotalQty = None

    @property
    def BillingItem(self):
        r"""计费项。取值：input（输入 Token）、output（输出 Token）、cache（缓存 Token）、call_count（调用次数）。
        :rtype: str
        """
        return self._BillingItem

    @BillingItem.setter
    def BillingItem(self, BillingItem):
        self._BillingItem = BillingItem

    @property
    def TotalQty(self):
        r"""该计费项在周期内的原始用量汇总，单位：tokens。
        :rtype: int
        """
        return self._TotalQty

    @TotalQty.setter
    def TotalQty(self, TotalQty):
        self._TotalQty = TotalQty


    def _deserialize(self, params):
        self._BillingItem = params.get("BillingItem")
        self._TotalQty = params.get("TotalQty")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpgradeTokenPlanTeamOrderRequest(AbstractModel):
    r"""UpgradeTokenPlanTeamOrder请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TeamId: 套餐 ID。可通过 DescribeTokenPlanList 接口获取。
        :type TeamId: str
        :param _NewCreditOrToken: 升配后的新规格额度。套餐类型为 enterprise 时表示积分额度，套餐类型为 enterprise-auto 时表示 Token 数。必须大于当前额度。
        :type NewCreditOrToken: int
        """
        self._TeamId = None
        self._NewCreditOrToken = None

    @property
    def TeamId(self):
        r"""套餐 ID。可通过 DescribeTokenPlanList 接口获取。
        :rtype: str
        """
        return self._TeamId

    @TeamId.setter
    def TeamId(self, TeamId):
        self._TeamId = TeamId

    @property
    def NewCreditOrToken(self):
        r"""升配后的新规格额度。套餐类型为 enterprise 时表示积分额度，套餐类型为 enterprise-auto 时表示 Token 数。必须大于当前额度。
        :rtype: int
        """
        return self._NewCreditOrToken

    @NewCreditOrToken.setter
    def NewCreditOrToken(self, NewCreditOrToken):
        self._NewCreditOrToken = NewCreditOrToken


    def _deserialize(self, params):
        self._TeamId = params.get("TeamId")
        self._NewCreditOrToken = params.get("NewCreditOrToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpgradeTokenPlanTeamOrderResponse(AbstractModel):
    r"""UpgradeTokenPlanTeamOrder返回参数结构体

    """

    def __init__(self):
        r"""
        :param _BigOrderId: 腾讯云订单 ID。用于关联一次升配操作下的所有子订单。
        :type BigOrderId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._BigOrderId = None
        self._RequestId = None

    @property
    def BigOrderId(self):
        r"""腾讯云订单 ID。用于关联一次升配操作下的所有子订单。
        :rtype: str
        """
        return self._BigOrderId

    @BigOrderId.setter
    def BigOrderId(self, BigOrderId):
        self._BigOrderId = BigOrderId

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
        self._BigOrderId = params.get("BigOrderId")
        self._RequestId = params.get("RequestId")


class UsageDetailItem(AbstractModel):
    r"""Token Plan 企业版套餐调用明细项（字段与 CLS 日志对齐）

    """

    def __init__(self):
        r"""
        :param _Uin: <p>主账号 UIN。</p>
        :type Uin: str
        :param _ModelName: <p>模型名称。</p>
        :type ModelName: str
        :param _ApiKeyId: <p>APIKey ID。</p>
        :type ApiKeyId: str
        :param _ApiKeyName: <p>APIKey 名称。</p>
        :type ApiKeyName: str
        :param _RequestId: <p>请求 ID。</p>
        :type RequestId: str
        :param _RequestTime: <p>请求时间（RFC3339 格式）。</p>
        :type RequestTime: str
        :param _InputToken: <p>输入 token 数。</p>
        :type InputToken: int
        :param _CacheToken: <p>缓存 token 数。</p>
        :type CacheToken: int
        :param _OutputToken: <p>输出 token 数。</p>
        :type OutputToken: int
        :param _TotalToken: <p>总 token 数。</p>
        :type TotalToken: int
        :param _InputQuota: <p>未命中缓存输入消耗额度。单位说明如下：</p><ul><li>套餐类型为专业套餐（enterprise），单位取值为积分；</li><li>套餐类型轻享套餐（enterprise-auto），单位取值为 token。</li></ul>
        :type InputQuota: str
        :param _CacheQuota: <p>缓存消耗额度。单位说明如下：</p><ul><li>套餐类型为专业套餐（enterprise），单位取值为积分；</li><li>套餐类型轻享套餐（enterprise-auto），单位取值为 token。</li></ul>
        :type CacheQuota: str
        :param _OutputQuota: <p>输出消耗额度。单位说明如下：</p><ul><li>套餐类型为专业套餐（enterprise），单位取值为积分；</li><li>套餐类型轻享套餐（enterprise-auto），单位取值为 token。</li></ul>
        :type OutputQuota: str
        :param _TotalQuota: <p>总消耗额度。单位说明如下：</p><ul><li>套餐类型为专业套餐（enterprise），单位取值为积分；</li><li>套餐类型轻享套餐（enterprise-auto），单位取值为 token。</li></ul>
        :type TotalQuota: str
        :param _Protocol: <p>协议类型，如 /plan/v3/chat/completions</p>
        :type Protocol: str
        :param _SessionId: <p>客户端会话标识（X-Session-ID 原值，≤256 字节）</p>
        :type SessionId: str
        :param _CacheWrite5mQuota: <p>写缓存（5 分钟 TTL）积分</p>
        :type CacheWrite5mQuota: str
        :param _CacheWrite1hQuota: <p>写缓存（1 小时 TTL）积分</p>
        :type CacheWrite1hQuota: str
        :param _CacheWrite5mToken: <p>写缓存（5 分钟 TTL）token 数。</p>
        :type CacheWrite5mToken: int
        :param _CacheWrite1hToken: <p>写缓存（1 小时 TTL）token 数。</p>
        :type CacheWrite1hToken: int
        """
        self._Uin = None
        self._ModelName = None
        self._ApiKeyId = None
        self._ApiKeyName = None
        self._RequestId = None
        self._RequestTime = None
        self._InputToken = None
        self._CacheToken = None
        self._OutputToken = None
        self._TotalToken = None
        self._InputQuota = None
        self._CacheQuota = None
        self._OutputQuota = None
        self._TotalQuota = None
        self._Protocol = None
        self._SessionId = None
        self._CacheWrite5mQuota = None
        self._CacheWrite1hQuota = None
        self._CacheWrite5mToken = None
        self._CacheWrite1hToken = None

    @property
    def Uin(self):
        r"""<p>主账号 UIN。</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def ModelName(self):
        r"""<p>模型名称。</p>
        :rtype: str
        """
        return self._ModelName

    @ModelName.setter
    def ModelName(self, ModelName):
        self._ModelName = ModelName

    @property
    def ApiKeyId(self):
        r"""<p>APIKey ID。</p>
        :rtype: str
        """
        return self._ApiKeyId

    @ApiKeyId.setter
    def ApiKeyId(self, ApiKeyId):
        self._ApiKeyId = ApiKeyId

    @property
    def ApiKeyName(self):
        r"""<p>APIKey 名称。</p>
        :rtype: str
        """
        return self._ApiKeyName

    @ApiKeyName.setter
    def ApiKeyName(self, ApiKeyName):
        self._ApiKeyName = ApiKeyName

    @property
    def RequestId(self):
        r"""<p>请求 ID。</p>
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId

    @property
    def RequestTime(self):
        r"""<p>请求时间（RFC3339 格式）。</p>
        :rtype: str
        """
        return self._RequestTime

    @RequestTime.setter
    def RequestTime(self, RequestTime):
        self._RequestTime = RequestTime

    @property
    def InputToken(self):
        r"""<p>输入 token 数。</p>
        :rtype: int
        """
        return self._InputToken

    @InputToken.setter
    def InputToken(self, InputToken):
        self._InputToken = InputToken

    @property
    def CacheToken(self):
        r"""<p>缓存 token 数。</p>
        :rtype: int
        """
        return self._CacheToken

    @CacheToken.setter
    def CacheToken(self, CacheToken):
        self._CacheToken = CacheToken

    @property
    def OutputToken(self):
        r"""<p>输出 token 数。</p>
        :rtype: int
        """
        return self._OutputToken

    @OutputToken.setter
    def OutputToken(self, OutputToken):
        self._OutputToken = OutputToken

    @property
    def TotalToken(self):
        r"""<p>总 token 数。</p>
        :rtype: int
        """
        return self._TotalToken

    @TotalToken.setter
    def TotalToken(self, TotalToken):
        self._TotalToken = TotalToken

    @property
    def InputQuota(self):
        r"""<p>未命中缓存输入消耗额度。单位说明如下：</p><ul><li>套餐类型为专业套餐（enterprise），单位取值为积分；</li><li>套餐类型轻享套餐（enterprise-auto），单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._InputQuota

    @InputQuota.setter
    def InputQuota(self, InputQuota):
        self._InputQuota = InputQuota

    @property
    def CacheQuota(self):
        r"""<p>缓存消耗额度。单位说明如下：</p><ul><li>套餐类型为专业套餐（enterprise），单位取值为积分；</li><li>套餐类型轻享套餐（enterprise-auto），单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._CacheQuota

    @CacheQuota.setter
    def CacheQuota(self, CacheQuota):
        self._CacheQuota = CacheQuota

    @property
    def OutputQuota(self):
        r"""<p>输出消耗额度。单位说明如下：</p><ul><li>套餐类型为专业套餐（enterprise），单位取值为积分；</li><li>套餐类型轻享套餐（enterprise-auto），单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._OutputQuota

    @OutputQuota.setter
    def OutputQuota(self, OutputQuota):
        self._OutputQuota = OutputQuota

    @property
    def TotalQuota(self):
        r"""<p>总消耗额度。单位说明如下：</p><ul><li>套餐类型为专业套餐（enterprise），单位取值为积分；</li><li>套餐类型轻享套餐（enterprise-auto），单位取值为 token。</li></ul>
        :rtype: str
        """
        return self._TotalQuota

    @TotalQuota.setter
    def TotalQuota(self, TotalQuota):
        self._TotalQuota = TotalQuota

    @property
    def Protocol(self):
        r"""<p>协议类型，如 /plan/v3/chat/completions</p>
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def SessionId(self):
        r"""<p>客户端会话标识（X-Session-ID 原值，≤256 字节）</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def CacheWrite5mQuota(self):
        r"""<p>写缓存（5 分钟 TTL）积分</p>
        :rtype: str
        """
        return self._CacheWrite5mQuota

    @CacheWrite5mQuota.setter
    def CacheWrite5mQuota(self, CacheWrite5mQuota):
        self._CacheWrite5mQuota = CacheWrite5mQuota

    @property
    def CacheWrite1hQuota(self):
        r"""<p>写缓存（1 小时 TTL）积分</p>
        :rtype: str
        """
        return self._CacheWrite1hQuota

    @CacheWrite1hQuota.setter
    def CacheWrite1hQuota(self, CacheWrite1hQuota):
        self._CacheWrite1hQuota = CacheWrite1hQuota

    @property
    def CacheWrite5mToken(self):
        r"""<p>写缓存（5 分钟 TTL）token 数。</p>
        :rtype: int
        """
        return self._CacheWrite5mToken

    @CacheWrite5mToken.setter
    def CacheWrite5mToken(self, CacheWrite5mToken):
        self._CacheWrite5mToken = CacheWrite5mToken

    @property
    def CacheWrite1hToken(self):
        r"""<p>写缓存（1 小时 TTL）token 数。</p>
        :rtype: int
        """
        return self._CacheWrite1hToken

    @CacheWrite1hToken.setter
    def CacheWrite1hToken(self, CacheWrite1hToken):
        self._CacheWrite1hToken = CacheWrite1hToken


    def _deserialize(self, params):
        self._Uin = params.get("Uin")
        self._ModelName = params.get("ModelName")
        self._ApiKeyId = params.get("ApiKeyId")
        self._ApiKeyName = params.get("ApiKeyName")
        self._RequestId = params.get("RequestId")
        self._RequestTime = params.get("RequestTime")
        self._InputToken = params.get("InputToken")
        self._CacheToken = params.get("CacheToken")
        self._OutputToken = params.get("OutputToken")
        self._TotalToken = params.get("TotalToken")
        self._InputQuota = params.get("InputQuota")
        self._CacheQuota = params.get("CacheQuota")
        self._OutputQuota = params.get("OutputQuota")
        self._TotalQuota = params.get("TotalQuota")
        self._Protocol = params.get("Protocol")
        self._SessionId = params.get("SessionId")
        self._CacheWrite5mQuota = params.get("CacheWrite5mQuota")
        self._CacheWrite1hQuota = params.get("CacheWrite1hQuota")
        self._CacheWrite5mToken = params.get("CacheWrite5mToken")
        self._CacheWrite1hToken = params.get("CacheWrite1hToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UsageRankItem(AbstractModel):
    r"""排行列表中的单个对象用量项，含对象标识、时间周期内的统计值（Stats）和时间周期内的时序点列表（Series，仅 ShowAll=false 时返回）。

    """

    def __init__(self):
        r"""
        :param _Rank: 全局排名（从 1 起）。分页场景下仍为全量排序中的位次，非页内序号
        :type Rank: int
        :param _Key: 对象标识。apikey 维度为 APIKey ID；endpoint 维度为接入点；model 维度为模型名。
        :type Key: str
        :param _Name: 对象展示名。apikey 维度返回 APIKey 名称（已删除的 APIKey 仍保留原名）；
endpoint / model 维度等于 Key。
        :type Name: str
        :param _Stats: 时间周期内的统计值
注意：此字段可能返回 null，表示取不到有效值。
        :type Stats: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        :param _Series: 时间周期内的时序点列表
注意：此字段可能返回 null，表示取不到有效值。
        :type Series: :class:`tencentcloud.tokenhub.v20260322.models.UsageSeries`
        """
        self._Rank = None
        self._Key = None
        self._Name = None
        self._Stats = None
        self._Series = None

    @property
    def Rank(self):
        r"""全局排名（从 1 起）。分页场景下仍为全量排序中的位次，非页内序号
        :rtype: int
        """
        return self._Rank

    @Rank.setter
    def Rank(self, Rank):
        self._Rank = Rank

    @property
    def Key(self):
        r"""对象标识。apikey 维度为 APIKey ID；endpoint 维度为接入点；model 维度为模型名。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Name(self):
        r"""对象展示名。apikey 维度返回 APIKey 名称（已删除的 APIKey 仍保留原名）；
endpoint / model 维度等于 Key。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Stats(self):
        r"""时间周期内的统计值
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UsageStats`
        """
        return self._Stats

    @Stats.setter
    def Stats(self, Stats):
        self._Stats = Stats

    @property
    def Series(self):
        r"""时间周期内的时序点列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UsageSeries`
        """
        return self._Series

    @Series.setter
    def Series(self, Series):
        self._Series = Series


    def _deserialize(self, params):
        self._Rank = params.get("Rank")
        self._Key = params.get("Key")
        self._Name = params.get("Name")
        if params.get("Stats") is not None:
            self._Stats = UsageStats()
            self._Stats._deserialize(params.get("Stats"))
        if params.get("Series") is not None:
            self._Series = UsageSeries()
            self._Series._deserialize(params.get("Series"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UsageSeries(AbstractModel):
    r"""用量时间周期内的时序点列表（按 metric key 索引）。为 JSON 数组的字符串形式,数组长度与响应 Timestamps 一致，无数据点处为 null。具体包含哪些 key 由响应 MetricKeys 决定。

    """

    def __init__(self):
        r"""
        :param _TotalToken: <p>[tokens / apikey_usage 族]总 token 数用量时间周期内的 JSON 字符串形式，如 <code>&quot;[12,null,15]&quot;</code>。</p>
        :type TotalToken: str
        :param _InputTotalToken: <p>[tokens / apikey_usage 族]输入 token 数用量时间周期内的 JSON 字符串形式，如 <code>&quot;[7,null,9]&quot;</code>。</p>
        :type InputTotalToken: str
        :param _OutputTotalToken: <p>[tokens / apikey_usage 族]输出 token 数用量时间周期内的 JSON 字符串形式，如 <code>&quot;[5,null,6]&quot;</code>。</p>
        :type OutputTotalToken: str
        :param _CacheTotalToken: <p>[tokens / apikey_usage 族]读缓存 token 数用量时间周期内的 JSON 字符串形式，如<code>&quot;[5,null,6]&quot;</code>。</p>
        :type CacheTotalToken: str
        :param _SearchRequestCount: <p>[search 族] 搜索请求数用量时间周期内的 JSON 字符串形式，如<code>&quot;[5,null,6]&quot;</code>。</p>
        :type SearchRequestCount: str
        :param _SearchCount: <p>[search 族] 搜索引擎调用次数用量时间周期内的 JSON 字符串形式，如<code>&quot;[5,null,6]&quot;</code>。</p>
        :type SearchCount: str
        :param _RequestCount: <p>[apikey_usage 族] 请求次数在时间周期内的 JSON 字符串形式，如 <code>&quot;[12,null,15]&quot;</code>。</p>
        :type RequestCount: str
        :param _RequestFailCount: <p>[apikey_usage 族] 请求失败次数在时间周期内的 JSON 字符串形式，如 &quot;[12,null,15]&quot;。</p>
        :type RequestFailCount: str
        """
        self._TotalToken = None
        self._InputTotalToken = None
        self._OutputTotalToken = None
        self._CacheTotalToken = None
        self._SearchRequestCount = None
        self._SearchCount = None
        self._RequestCount = None
        self._RequestFailCount = None

    @property
    def TotalToken(self):
        r"""<p>[tokens / apikey_usage 族]总 token 数用量时间周期内的 JSON 字符串形式，如 <code>&quot;[12,null,15]&quot;</code>。</p>
        :rtype: str
        """
        return self._TotalToken

    @TotalToken.setter
    def TotalToken(self, TotalToken):
        self._TotalToken = TotalToken

    @property
    def InputTotalToken(self):
        r"""<p>[tokens / apikey_usage 族]输入 token 数用量时间周期内的 JSON 字符串形式，如 <code>&quot;[7,null,9]&quot;</code>。</p>
        :rtype: str
        """
        return self._InputTotalToken

    @InputTotalToken.setter
    def InputTotalToken(self, InputTotalToken):
        self._InputTotalToken = InputTotalToken

    @property
    def OutputTotalToken(self):
        r"""<p>[tokens / apikey_usage 族]输出 token 数用量时间周期内的 JSON 字符串形式，如 <code>&quot;[5,null,6]&quot;</code>。</p>
        :rtype: str
        """
        return self._OutputTotalToken

    @OutputTotalToken.setter
    def OutputTotalToken(self, OutputTotalToken):
        self._OutputTotalToken = OutputTotalToken

    @property
    def CacheTotalToken(self):
        r"""<p>[tokens / apikey_usage 族]读缓存 token 数用量时间周期内的 JSON 字符串形式，如<code>&quot;[5,null,6]&quot;</code>。</p>
        :rtype: str
        """
        return self._CacheTotalToken

    @CacheTotalToken.setter
    def CacheTotalToken(self, CacheTotalToken):
        self._CacheTotalToken = CacheTotalToken

    @property
    def SearchRequestCount(self):
        r"""<p>[search 族] 搜索请求数用量时间周期内的 JSON 字符串形式，如<code>&quot;[5,null,6]&quot;</code>。</p>
        :rtype: str
        """
        return self._SearchRequestCount

    @SearchRequestCount.setter
    def SearchRequestCount(self, SearchRequestCount):
        self._SearchRequestCount = SearchRequestCount

    @property
    def SearchCount(self):
        r"""<p>[search 族] 搜索引擎调用次数用量时间周期内的 JSON 字符串形式，如<code>&quot;[5,null,6]&quot;</code>。</p>
        :rtype: str
        """
        return self._SearchCount

    @SearchCount.setter
    def SearchCount(self, SearchCount):
        self._SearchCount = SearchCount

    @property
    def RequestCount(self):
        r"""<p>[apikey_usage 族] 请求次数在时间周期内的 JSON 字符串形式，如 <code>&quot;[12,null,15]&quot;</code>。</p>
        :rtype: str
        """
        return self._RequestCount

    @RequestCount.setter
    def RequestCount(self, RequestCount):
        self._RequestCount = RequestCount

    @property
    def RequestFailCount(self):
        r"""<p>[apikey_usage 族] 请求失败次数在时间周期内的 JSON 字符串形式，如 &quot;[12,null,15]&quot;。</p>
        :rtype: str
        """
        return self._RequestFailCount

    @RequestFailCount.setter
    def RequestFailCount(self, RequestFailCount):
        self._RequestFailCount = RequestFailCount


    def _deserialize(self, params):
        self._TotalToken = params.get("TotalToken")
        self._InputTotalToken = params.get("InputTotalToken")
        self._OutputTotalToken = params.get("OutputTotalToken")
        self._CacheTotalToken = params.get("CacheTotalToken")
        self._SearchRequestCount = params.get("SearchRequestCount")
        self._SearchCount = params.get("SearchCount")
        self._RequestCount = params.get("RequestCount")
        self._RequestFailCount = params.get("RequestFailCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UsageStats(AbstractModel):
    r"""时间周期内的统计聚合值，按 MetricKeys 实际返回取值，参见响应顶层 `MetricKeys` 字段。

    """

    def __init__(self):
        r"""
        :param _TotalToken: <p>[tokens / apikey_usage 族] 时间周期内的累计总 token 数。</p>
        :type TotalToken: int
        :param _InputTotalToken: <p>[tokens / apikey_usage 族] 时间周期内的累计输入 token 数。</p>
        :type InputTotalToken: int
        :param _OutputTotalToken: <p>[tokens / apikey_usage 族] 时间周期内的累计输出 token 数。</p>
        :type OutputTotalToken: int
        :param _CacheTotalToken: <p>[tokens / apikey_usage 族] 时间周期内的累计读缓存 token 数（命中缓存部分）注意：CacheTotalToken 是 InputTotalToken 的子集（已包含在内）。</p>
        :type CacheTotalToken: int
        :param _SearchRequestCount: <p>[search 族] 时间周期内的累计联网搜索请求数</p>
        :type SearchRequestCount: int
        :param _SearchCount: <p>[search 族] 时间周期内的累计搜索引擎调用次数</p>
        :type SearchCount: int
        :param _RequestCount: <p>[apikey_usage 族] 时间周期内的累计请求次数</p>
        :type RequestCount: int
        :param _RequestFailCount: <p>[apikey_usage 族] 时间周期内的累计请求失败次数</p>
        :type RequestFailCount: int
        """
        self._TotalToken = None
        self._InputTotalToken = None
        self._OutputTotalToken = None
        self._CacheTotalToken = None
        self._SearchRequestCount = None
        self._SearchCount = None
        self._RequestCount = None
        self._RequestFailCount = None

    @property
    def TotalToken(self):
        r"""<p>[tokens / apikey_usage 族] 时间周期内的累计总 token 数。</p>
        :rtype: int
        """
        return self._TotalToken

    @TotalToken.setter
    def TotalToken(self, TotalToken):
        self._TotalToken = TotalToken

    @property
    def InputTotalToken(self):
        r"""<p>[tokens / apikey_usage 族] 时间周期内的累计输入 token 数。</p>
        :rtype: int
        """
        return self._InputTotalToken

    @InputTotalToken.setter
    def InputTotalToken(self, InputTotalToken):
        self._InputTotalToken = InputTotalToken

    @property
    def OutputTotalToken(self):
        r"""<p>[tokens / apikey_usage 族] 时间周期内的累计输出 token 数。</p>
        :rtype: int
        """
        return self._OutputTotalToken

    @OutputTotalToken.setter
    def OutputTotalToken(self, OutputTotalToken):
        self._OutputTotalToken = OutputTotalToken

    @property
    def CacheTotalToken(self):
        r"""<p>[tokens / apikey_usage 族] 时间周期内的累计读缓存 token 数（命中缓存部分）注意：CacheTotalToken 是 InputTotalToken 的子集（已包含在内）。</p>
        :rtype: int
        """
        return self._CacheTotalToken

    @CacheTotalToken.setter
    def CacheTotalToken(self, CacheTotalToken):
        self._CacheTotalToken = CacheTotalToken

    @property
    def SearchRequestCount(self):
        r"""<p>[search 族] 时间周期内的累计联网搜索请求数</p>
        :rtype: int
        """
        return self._SearchRequestCount

    @SearchRequestCount.setter
    def SearchRequestCount(self, SearchRequestCount):
        self._SearchRequestCount = SearchRequestCount

    @property
    def SearchCount(self):
        r"""<p>[search 族] 时间周期内的累计搜索引擎调用次数</p>
        :rtype: int
        """
        return self._SearchCount

    @SearchCount.setter
    def SearchCount(self, SearchCount):
        self._SearchCount = SearchCount

    @property
    def RequestCount(self):
        r"""<p>[apikey_usage 族] 时间周期内的累计请求次数</p>
        :rtype: int
        """
        return self._RequestCount

    @RequestCount.setter
    def RequestCount(self, RequestCount):
        self._RequestCount = RequestCount

    @property
    def RequestFailCount(self):
        r"""<p>[apikey_usage 族] 时间周期内的累计请求失败次数</p>
        :rtype: int
        """
        return self._RequestFailCount

    @RequestFailCount.setter
    def RequestFailCount(self, RequestFailCount):
        self._RequestFailCount = RequestFailCount


    def _deserialize(self, params):
        self._TotalToken = params.get("TotalToken")
        self._InputTotalToken = params.get("InputTotalToken")
        self._OutputTotalToken = params.get("OutputTotalToken")
        self._CacheTotalToken = params.get("CacheTotalToken")
        self._SearchRequestCount = params.get("SearchRequestCount")
        self._SearchCount = params.get("SearchCount")
        self._RequestCount = params.get("RequestCount")
        self._RequestFailCount = params.get("RequestFailCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        