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


class CreditUsage(AbstractModel):
    r"""Credit使用情况。该结构用于 CreditUsageSet 数组中的逐周期用量。

    """

    def __init__(self):
        r"""
        :param _BudgetDuration: <p>Budget刷新周期。</p><p>枚举值：</p><ul><li>1d：按天刷新</li><li>7d：按周刷新</li><li>30d：按月刷新</li></ul><p>仅在 CreditUsageSet 数组元素中返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BudgetDuration: str
        :param _BudgetResetAt: <p>下次刷新时间。</p><p>用户组关联Budget且Budget设置重置周期时返回；未关联Budget或未设置重置周期时为空。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BudgetResetAt: str
        :param _Limit: <p>Credit上限。</p><p>用户组关联Budget且Budget设置最大预算时返回；未设置最大预算时为空。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Limit: float
        :param _Used: <p>用户组已使用的Credit数量。</p>
        :type Used: float
        """
        self._BudgetDuration = None
        self._BudgetResetAt = None
        self._Limit = None
        self._Used = None

    @property
    def BudgetDuration(self):
        r"""<p>Budget刷新周期。</p><p>枚举值：</p><ul><li>1d：按天刷新</li><li>7d：按周刷新</li><li>30d：按月刷新</li></ul><p>仅在 CreditUsageSet 数组元素中返回。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BudgetDuration

    @BudgetDuration.setter
    def BudgetDuration(self, BudgetDuration):
        self._BudgetDuration = BudgetDuration

    @property
    def BudgetResetAt(self):
        r"""<p>下次刷新时间。</p><p>用户组关联Budget且Budget设置重置周期时返回；未关联Budget或未设置重置周期时为空。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BudgetResetAt

    @BudgetResetAt.setter
    def BudgetResetAt(self, BudgetResetAt):
        self._BudgetResetAt = BudgetResetAt

    @property
    def Limit(self):
        r"""<p>Credit上限。</p><p>用户组关联Budget且Budget设置最大预算时返回；未设置最大预算时为空。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Used(self):
        r"""<p>用户组已使用的Credit数量。</p>
        :rtype: float
        """
        return self._Used

    @Used.setter
    def Used(self, Used):
        self._Used = Used


    def _deserialize(self, params):
        self._BudgetDuration = params.get("BudgetDuration")
        self._BudgetResetAt = params.get("BudgetResetAt")
        self._Limit = params.get("Limit")
        self._Used = params.get("Used")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKeysRequest(AbstractModel):
    r"""DescribeKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ModelRouterId: <p>模型路由实例ID</p>
        :type ModelRouterId: str
        :param _Filters: <p>过滤列表</p><p>支持：KeyName、BudgetId、tag-key、tag:&lt;tag-key&gt;。</p>
        :type Filters: list of Filter
        :param _KeyIds: <p>API Key的ID列表</p>
        :type KeyIds: list of str
        :param _Limit: <p>本次查询限制的数量</p><p>取值范围：[1, 100]</p><p>默认值：20</p>
        :type Limit: int
        :param _Offset: <p>本次查询偏移量</p>
        :type Offset: int
        """
        self._ModelRouterId = None
        self._Filters = None
        self._KeyIds = None
        self._Limit = None
        self._Offset = None

    @property
    def ModelRouterId(self):
        r"""<p>模型路由实例ID</p>
        :rtype: str
        """
        return self._ModelRouterId

    @ModelRouterId.setter
    def ModelRouterId(self, ModelRouterId):
        self._ModelRouterId = ModelRouterId

    @property
    def Filters(self):
        r"""<p>过滤列表</p><p>支持：KeyName、BudgetId、tag-key、tag:&lt;tag-key&gt;。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def KeyIds(self):
        r"""<p>API Key的ID列表</p>
        :rtype: list of str
        """
        return self._KeyIds

    @KeyIds.setter
    def KeyIds(self, KeyIds):
        self._KeyIds = KeyIds

    @property
    def Limit(self):
        r"""<p>本次查询限制的数量</p><p>取值范围：[1, 100]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>本次查询偏移量</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset


    def _deserialize(self, params):
        self._ModelRouterId = params.get("ModelRouterId")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._KeyIds = params.get("KeyIds")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKeysResponse(AbstractModel):
    r"""DescribeKeys返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Keys: <p>API Key列表</p>
        :type Keys: list of KeyInfo
        :param _TotalCount: <p>符合条件的总数</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Keys = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Keys(self):
        r"""<p>API Key列表</p>
        :rtype: list of KeyInfo
        """
        return self._Keys

    @Keys.setter
    def Keys(self, Keys):
        self._Keys = Keys

    @property
    def TotalCount(self):
        r"""<p>符合条件的总数</p>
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
        if params.get("Keys") is not None:
            self._Keys = []
            for item in params.get("Keys"):
                obj = KeyInfo()
                obj._deserialize(item)
                self._Keys.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class Filter(AbstractModel):
    r"""过滤器条件

    """

    def __init__(self):
        r"""
        :param _Name: <p>过滤器的名称</p>
        :type Name: str
        :param _Values: <p>过滤器的值数组</p>
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""<p>过滤器的名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""<p>过滤器的值数组</p>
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
        


class KeyInfo(AbstractModel):
    r"""Key信息

    """

    def __init__(self):
        r"""
        :param _Blocked: <p>是否禁用Key</p>
        :type Blocked: bool
        :param _BudgetId: <p>Key关联的Budget ID。</p><p>未关联Budget时返回空字符串。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BudgetId: str
        :param _BudgetName: <p>Key关联的Budget名称。</p><p>未关联Budget时返回空字符串。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BudgetName: str
        :param _CreatedTime: <p>创建时间</p>
        :type CreatedTime: str
        :param _CreditUsageSet: <p>Key按Budget刷新周期划分的Credit使用情况。</p><p>当关联Budget配置多个刷新周期时，按1d、7d、30d顺序返回各周期用量；未关联Budget时返回空数组。</p>
        :type CreditUsageSet: list of CreditUsage
        :param _Key: <p>Key的值</p>
        :type Key: str
        :param _KeyId: <p>Key的ID</p>
        :type KeyId: str
        :param _KeyName: <p>Key名称</p>
        :type KeyName: str
        :param _ModifiedTime: <p>修改时间</p>
        :type ModifiedTime: str
        :param _RateLimitConfig: <p>限速信息</p>
        :type RateLimitConfig: :class:`tencentcloud.cmr.v20180317.models.RateLimitConfigForKey`
        :param _Status: <p>Key状态</p><p>枚举值：</p><ul><li>Active： 正常</li></ul>
        :type Status: str
        :param _Tags: <p>标签</p>
        :type Tags: list of TagInfo
        :param _UserGroupId: <p>所属的用户组ID</p>
        :type UserGroupId: str
        :param _UserGroupName: <p>所属的用户组名称</p>
        :type UserGroupName: str
        """
        self._Blocked = None
        self._BudgetId = None
        self._BudgetName = None
        self._CreatedTime = None
        self._CreditUsageSet = None
        self._Key = None
        self._KeyId = None
        self._KeyName = None
        self._ModifiedTime = None
        self._RateLimitConfig = None
        self._Status = None
        self._Tags = None
        self._UserGroupId = None
        self._UserGroupName = None

    @property
    def Blocked(self):
        r"""<p>是否禁用Key</p>
        :rtype: bool
        """
        return self._Blocked

    @Blocked.setter
    def Blocked(self, Blocked):
        self._Blocked = Blocked

    @property
    def BudgetId(self):
        r"""<p>Key关联的Budget ID。</p><p>未关联Budget时返回空字符串。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BudgetId

    @BudgetId.setter
    def BudgetId(self, BudgetId):
        self._BudgetId = BudgetId

    @property
    def BudgetName(self):
        r"""<p>Key关联的Budget名称。</p><p>未关联Budget时返回空字符串。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BudgetName

    @BudgetName.setter
    def BudgetName(self, BudgetName):
        self._BudgetName = BudgetName

    @property
    def CreatedTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def CreditUsageSet(self):
        r"""<p>Key按Budget刷新周期划分的Credit使用情况。</p><p>当关联Budget配置多个刷新周期时，按1d、7d、30d顺序返回各周期用量；未关联Budget时返回空数组。</p>
        :rtype: list of CreditUsage
        """
        return self._CreditUsageSet

    @CreditUsageSet.setter
    def CreditUsageSet(self, CreditUsageSet):
        self._CreditUsageSet = CreditUsageSet

    @property
    def Key(self):
        r"""<p>Key的值</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def KeyId(self):
        r"""<p>Key的ID</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def KeyName(self):
        r"""<p>Key名称</p>
        :rtype: str
        """
        return self._KeyName

    @KeyName.setter
    def KeyName(self, KeyName):
        self._KeyName = KeyName

    @property
    def ModifiedTime(self):
        r"""<p>修改时间</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def RateLimitConfig(self):
        r"""<p>限速信息</p>
        :rtype: :class:`tencentcloud.cmr.v20180317.models.RateLimitConfigForKey`
        """
        return self._RateLimitConfig

    @RateLimitConfig.setter
    def RateLimitConfig(self, RateLimitConfig):
        self._RateLimitConfig = RateLimitConfig

    @property
    def Status(self):
        r"""<p>Key状态</p><p>枚举值：</p><ul><li>Active： 正常</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Tags(self):
        r"""<p>标签</p>
        :rtype: list of TagInfo
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def UserGroupId(self):
        r"""<p>所属的用户组ID</p>
        :rtype: str
        """
        return self._UserGroupId

    @UserGroupId.setter
    def UserGroupId(self, UserGroupId):
        self._UserGroupId = UserGroupId

    @property
    def UserGroupName(self):
        r"""<p>所属的用户组名称</p>
        :rtype: str
        """
        return self._UserGroupName

    @UserGroupName.setter
    def UserGroupName(self, UserGroupName):
        self._UserGroupName = UserGroupName


    def _deserialize(self, params):
        self._Blocked = params.get("Blocked")
        self._BudgetId = params.get("BudgetId")
        self._BudgetName = params.get("BudgetName")
        self._CreatedTime = params.get("CreatedTime")
        if params.get("CreditUsageSet") is not None:
            self._CreditUsageSet = []
            for item in params.get("CreditUsageSet"):
                obj = CreditUsage()
                obj._deserialize(item)
                self._CreditUsageSet.append(obj)
        self._Key = params.get("Key")
        self._KeyId = params.get("KeyId")
        self._KeyName = params.get("KeyName")
        self._ModifiedTime = params.get("ModifiedTime")
        if params.get("RateLimitConfig") is not None:
            self._RateLimitConfig = RateLimitConfigForKey()
            self._RateLimitConfig._deserialize(params.get("RateLimitConfig"))
        self._Status = params.get("Status")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = TagInfo()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._UserGroupId = params.get("UserGroupId")
        self._UserGroupName = params.get("UserGroupName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RateLimitConfigForKey(AbstractModel):
    r"""限速配置

    """

    def __init__(self):
        r"""
        :param _MaxParallelRequest: <p>最大并发请求数量</p><p>单位：次</p>
        :type MaxParallelRequest: int
        :param _RPM: <p>每分钟限制的请求数量</p><p>单位：次/分钟</p>
        :type RPM: int
        :param _TPM: <p>每分钟限制的Token数量</p><p>单位：个/分钟</p>
        :type TPM: int
        """
        self._MaxParallelRequest = None
        self._RPM = None
        self._TPM = None

    @property
    def MaxParallelRequest(self):
        r"""<p>最大并发请求数量</p><p>单位：次</p>
        :rtype: int
        """
        return self._MaxParallelRequest

    @MaxParallelRequest.setter
    def MaxParallelRequest(self, MaxParallelRequest):
        self._MaxParallelRequest = MaxParallelRequest

    @property
    def RPM(self):
        r"""<p>每分钟限制的请求数量</p><p>单位：次/分钟</p>
        :rtype: int
        """
        return self._RPM

    @RPM.setter
    def RPM(self, RPM):
        self._RPM = RPM

    @property
    def TPM(self):
        r"""<p>每分钟限制的Token数量</p><p>单位：个/分钟</p>
        :rtype: int
        """
        return self._TPM

    @TPM.setter
    def TPM(self, TPM):
        self._TPM = TPM


    def _deserialize(self, params):
        self._MaxParallelRequest = params.get("MaxParallelRequest")
        self._RPM = params.get("RPM")
        self._TPM = params.get("TPM")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TagInfo(AbstractModel):
    r"""模型路由实例的标签信息

    """

    def __init__(self):
        r"""
        :param _TagKey: 标签的键
        :type TagKey: str
        :param _TagValue: 标签的值
        :type TagValue: str
        """
        self._TagKey = None
        self._TagValue = None

    @property
    def TagKey(self):
        r"""标签的键
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagValue(self):
        r"""标签的值
        :rtype: str
        """
        return self._TagValue

    @TagValue.setter
    def TagValue(self, TagValue):
        self._TagValue = TagValue


    def _deserialize(self, params):
        self._TagKey = params.get("TagKey")
        self._TagValue = params.get("TagValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        