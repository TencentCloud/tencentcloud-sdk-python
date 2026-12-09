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


class DescribeCloudappLicenseRequest(AbstractModel):
    r"""DescribeCloudappLicense请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CloudappId: <p>云应用实例 ID</p>
        :type CloudappId: str
        """
        self._CloudappId = None

    @property
    def CloudappId(self):
        r"""<p>云应用实例 ID</p>
        :rtype: str
        """
        return self._CloudappId

    @CloudappId.setter
    def CloudappId(self, CloudappId):
        self._CloudappId = CloudappId


    def _deserialize(self, params):
        self._CloudappId = params.get("CloudappId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCloudappLicenseResponse(AbstractModel):
    r"""DescribeCloudappLicense返回参数结构体

    """

    def __init__(self):
        r"""
        :param _MainLicense: <p>主商品 License 信息</p>
        :type MainLicense: :class:`tencentcloud.cloudapp.v20220530.models.License`
        :param _AdditionLicenseList: <p>增购项 License 信息</p>
        :type AdditionLicenseList: list of License
        :param _DosageItems: <p>按量计费项信息</p>
        :type DosageItems: list of DosageInfo
        :param _ResourcePacks: <p>资源包信息</p>
        :type ResourcePacks: list of ResourcePackLicense
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._MainLicense = None
        self._AdditionLicenseList = None
        self._DosageItems = None
        self._ResourcePacks = None
        self._RequestId = None

    @property
    def MainLicense(self):
        r"""<p>主商品 License 信息</p>
        :rtype: :class:`tencentcloud.cloudapp.v20220530.models.License`
        """
        return self._MainLicense

    @MainLicense.setter
    def MainLicense(self, MainLicense):
        self._MainLicense = MainLicense

    @property
    def AdditionLicenseList(self):
        r"""<p>增购项 License 信息</p>
        :rtype: list of License
        """
        return self._AdditionLicenseList

    @AdditionLicenseList.setter
    def AdditionLicenseList(self, AdditionLicenseList):
        self._AdditionLicenseList = AdditionLicenseList

    @property
    def DosageItems(self):
        r"""<p>按量计费项信息</p>
        :rtype: list of DosageInfo
        """
        return self._DosageItems

    @DosageItems.setter
    def DosageItems(self, DosageItems):
        self._DosageItems = DosageItems

    @property
    def ResourcePacks(self):
        r"""<p>资源包信息</p>
        :rtype: list of ResourcePackLicense
        """
        return self._ResourcePacks

    @ResourcePacks.setter
    def ResourcePacks(self, ResourcePacks):
        self._ResourcePacks = ResourcePacks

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
        if params.get("MainLicense") is not None:
            self._MainLicense = License()
            self._MainLicense._deserialize(params.get("MainLicense"))
        if params.get("AdditionLicenseList") is not None:
            self._AdditionLicenseList = []
            for item in params.get("AdditionLicenseList"):
                obj = License()
                obj._deserialize(item)
                self._AdditionLicenseList.append(obj)
        if params.get("DosageItems") is not None:
            self._DosageItems = []
            for item in params.get("DosageItems"):
                obj = DosageInfo()
                obj._deserialize(item)
                self._DosageItems.append(obj)
        if params.get("ResourcePacks") is not None:
            self._ResourcePacks = []
            for item in params.get("ResourcePacks"):
                obj = ResourcePackLicense()
                obj._deserialize(item)
                self._ResourcePacks.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeLicenseRequest(AbstractModel):
    r"""DescribeLicense请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Filters: 可选过滤器
        :type Filters: list of Filter
        """
        self._Filters = None

    @property
    def Filters(self):
        r"""可选过滤器
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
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
        


class DescribeLicenseResponse(AbstractModel):
    r"""DescribeLicense返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Token: 针对上面raw的签名
        :type Token: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Token = None
        self._RequestId = None

    @property
    def Token(self):
        r"""针对上面raw的签名
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token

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
        self._RequestId = params.get("RequestId")


class DisplayMetadata(AbstractModel):
    r"""元数据展示信息

    """

    def __init__(self):
        r"""
        :param _Name: <p>展示的名称</p>
        :type Name: str
        :param _Value: <p>展示的值</p>
        :type Value: str
        """
        self._Name = None
        self._Value = None

    @property
    def Name(self):
        r"""<p>展示的名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Value(self):
        r"""<p>展示的值</p>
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
        


class DosageAttribute(AbstractModel):
    r"""按量计费推量数据属性

    """

    def __init__(self):
        r"""
        :param _AttributeKey: <p>属性 KEY</p>
        :type AttributeKey: str
        :param _AttributeValue: <p>属性值</p>
        :type AttributeValue: str
        """
        self._AttributeKey = None
        self._AttributeValue = None

    @property
    def AttributeKey(self):
        r"""<p>属性 KEY</p>
        :rtype: str
        """
        return self._AttributeKey

    @AttributeKey.setter
    def AttributeKey(self, AttributeKey):
        self._AttributeKey = AttributeKey

    @property
    def AttributeValue(self):
        r"""<p>属性值</p>
        :rtype: str
        """
        return self._AttributeValue

    @AttributeValue.setter
    def AttributeValue(self, AttributeValue):
        self._AttributeValue = AttributeValue


    def _deserialize(self, params):
        self._AttributeKey = params.get("AttributeKey")
        self._AttributeValue = params.get("AttributeValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DosageData(AbstractModel):
    r"""按量计费推量数据

    """

    def __init__(self):
        r"""
        :param _DosageId: <p>用量唯一ID，用来标识唯一一条用量</p>
        :type DosageId: str
        :param _Dosage: <p>用量值（长整型数值）。需要小数数值时，可按用量单位缩放(小时-&gt;秒)，或者按10^8放大。dosage&gt;=0</p>
        :type Dosage: int
        :param _StartTime: <p>开始时间，格式固定为：yyyy-MM-dd HH:mm:ss。以北京时间为时区。</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间，格式固定为：yyyy-MM-dd HH:mm:ss。以北京时间为时区。</p><p>如果是时长类型用量，Dosage取值需和 EndTime、StartTime的间隔时间保持一致，即满足 Dosage = EndTime - StartTime。EndTime不能低于计量的时间窗口</p>
        :type EndTime: str
        :param _Attributes: <p>推量数据属性</p>
        :type Attributes: list of DosageAttribute
        """
        self._DosageId = None
        self._Dosage = None
        self._StartTime = None
        self._EndTime = None
        self._Attributes = None

    @property
    def DosageId(self):
        r"""<p>用量唯一ID，用来标识唯一一条用量</p>
        :rtype: str
        """
        return self._DosageId

    @DosageId.setter
    def DosageId(self, DosageId):
        self._DosageId = DosageId

    @property
    def Dosage(self):
        r"""<p>用量值（长整型数值）。需要小数数值时，可按用量单位缩放(小时-&gt;秒)，或者按10^8放大。dosage&gt;=0</p>
        :rtype: int
        """
        return self._Dosage

    @Dosage.setter
    def Dosage(self, Dosage):
        self._Dosage = Dosage

    @property
    def StartTime(self):
        r"""<p>开始时间，格式固定为：yyyy-MM-dd HH:mm:ss。以北京时间为时区。</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间，格式固定为：yyyy-MM-dd HH:mm:ss。以北京时间为时区。</p><p>如果是时长类型用量，Dosage取值需和 EndTime、StartTime的间隔时间保持一致，即满足 Dosage = EndTime - StartTime。EndTime不能低于计量的时间窗口</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Attributes(self):
        r"""<p>推量数据属性</p>
        :rtype: list of DosageAttribute
        """
        return self._Attributes

    @Attributes.setter
    def Attributes(self, Attributes):
        self._Attributes = Attributes


    def _deserialize(self, params):
        self._DosageId = params.get("DosageId")
        self._Dosage = params.get("Dosage")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("Attributes") is not None:
            self._Attributes = []
            for item in params.get("Attributes"):
                obj = DosageAttribute()
                obj._deserialize(item)
                self._Attributes.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DosageInfo(AbstractModel):
    r"""按量计费开通信息

    """

    def __init__(self):
        r"""
        :param _DosageType: <p>推量参数</p>
        :type DosageType: str
        :param _Status: <p>按量计费项状态</p>
        :type Status: str
        :param _ActivationDate: <p>按量计费项激活时间</p><p>参数格式：2025-11-28T18:10:00+08:00</p>
        :type ActivationDate: str
        :param _DeactivationDate: <p>按量计费项失活时间</p><p>参数格式：2025-11-28T18:10:00+08:00</p>
        :type DeactivationDate: str
        """
        self._DosageType = None
        self._Status = None
        self._ActivationDate = None
        self._DeactivationDate = None

    @property
    def DosageType(self):
        r"""<p>推量参数</p>
        :rtype: str
        """
        return self._DosageType

    @DosageType.setter
    def DosageType(self, DosageType):
        self._DosageType = DosageType

    @property
    def Status(self):
        r"""<p>按量计费项状态</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ActivationDate(self):
        r"""<p>按量计费项激活时间</p><p>参数格式：2025-11-28T18:10:00+08:00</p>
        :rtype: str
        """
        return self._ActivationDate

    @ActivationDate.setter
    def ActivationDate(self, ActivationDate):
        self._ActivationDate = ActivationDate

    @property
    def DeactivationDate(self):
        r"""<p>按量计费项失活时间</p><p>参数格式：2025-11-28T18:10:00+08:00</p>
        :rtype: str
        """
        return self._DeactivationDate

    @DeactivationDate.setter
    def DeactivationDate(self, DeactivationDate):
        self._DeactivationDate = DeactivationDate


    def _deserialize(self, params):
        self._DosageType = params.get("DosageType")
        self._Status = params.get("Status")
        self._ActivationDate = params.get("ActivationDate")
        self._DeactivationDate = params.get("DeactivationDate")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Filter(AbstractModel):
    r"""描述键值对过滤器，用于条件过滤查询。例如过滤 ID、名称、状态等

    - 若存在多个 Filter 时，Filter间的关系为逻辑与（AND）关系。
    - 若同一个 Filter 存在多个 Values，同一 Filter 下 Values 间的关系为逻辑或（OR）关系。

    """

    def __init__(self):
        r"""
        :param _Name: 需要过滤的字段
        :type Name: str
        :param _Values: 字段的过滤值
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""需要过滤的字段
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""字段的过滤值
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
        


class IssueLicenseRequest(AbstractModel):
    r"""IssueLicense请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CloudappId: <p>云应用实例 ID</p>
        :type CloudappId: str
        :param _LicenseId: <p>云应用颁发的 License 授权 ID。系统中唯一，伙伴可通过 License 颁发的订阅接口中获取</p>
        :type LicenseId: str
        :param _LicenseData: <p>License 的详细数据</p>
        :type LicenseData: :class:`tencentcloud.cloudapp.v20220530.models.PartnerLicenseData`
        :param _ActivateMode: <p>License 的激活模式</p>枚举值：<ul><li> immediate ： 立即激活</li><li> scheduled： 指定时间激活</li></ul>
        :type ActivateMode: str
        :param _ActivateAt: <p>激活时间，指定时间激活时需要传该字段</p>
        :type ActivateAt: str
        """
        self._CloudappId = None
        self._LicenseId = None
        self._LicenseData = None
        self._ActivateMode = None
        self._ActivateAt = None

    @property
    def CloudappId(self):
        r"""<p>云应用实例 ID</p>
        :rtype: str
        """
        return self._CloudappId

    @CloudappId.setter
    def CloudappId(self, CloudappId):
        self._CloudappId = CloudappId

    @property
    def LicenseId(self):
        r"""<p>云应用颁发的 License 授权 ID。系统中唯一，伙伴可通过 License 颁发的订阅接口中获取</p>
        :rtype: str
        """
        return self._LicenseId

    @LicenseId.setter
    def LicenseId(self, LicenseId):
        self._LicenseId = LicenseId

    @property
    def LicenseData(self):
        r"""<p>License 的详细数据</p>
        :rtype: :class:`tencentcloud.cloudapp.v20220530.models.PartnerLicenseData`
        """
        return self._LicenseData

    @LicenseData.setter
    def LicenseData(self, LicenseData):
        self._LicenseData = LicenseData

    @property
    def ActivateMode(self):
        r"""<p>License 的激活模式</p>枚举值：<ul><li> immediate ： 立即激活</li><li> scheduled： 指定时间激活</li></ul>
        :rtype: str
        """
        return self._ActivateMode

    @ActivateMode.setter
    def ActivateMode(self, ActivateMode):
        self._ActivateMode = ActivateMode

    @property
    def ActivateAt(self):
        r"""<p>激活时间，指定时间激活时需要传该字段</p>
        :rtype: str
        """
        return self._ActivateAt

    @ActivateAt.setter
    def ActivateAt(self, ActivateAt):
        self._ActivateAt = ActivateAt


    def _deserialize(self, params):
        self._CloudappId = params.get("CloudappId")
        self._LicenseId = params.get("LicenseId")
        if params.get("LicenseData") is not None:
            self._LicenseData = PartnerLicenseData()
            self._LicenseData._deserialize(params.get("LicenseData"))
        self._ActivateMode = params.get("ActivateMode")
        self._ActivateAt = params.get("ActivateAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IssueLicenseResponse(AbstractModel):
    r"""IssueLicense返回参数结构体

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


class License(AbstractModel):
    r"""表示应用实例的软件授权，包含颁发信息、激活信息等内容。

    """

    def __init__(self):
        r"""
        :param _LicenseId: <p>License ID</p>
        :type LicenseId: str
        :param _LicenseMode: <p>软件授权模式。<table><thead><tr><th>枚举值</th><th>说明</th></tr></thead><tbody><tr><td>Permanent</td><td>永久授权。该授权不受有效期限制。</td></tr><tr><td>Subscription</td><td>订阅授权。授权如果过了有效期，则会进入过期状态。</td></tr><tr><td>Accept</td><td>验收期授权。用于需要验收的软件处于验收期间的授权，授权如果过了验收有效期，则会进入过期状态。</td></tr></tbody></table></p>
        :type LicenseMode: str
        :param _LicenseStatus: <p>软件的授权状态。<table><thead><tr><th>枚举值</th><th>说明</th></tr></thead><tbody><tr><td>Issued</td><td>已颁发，等待激活。一般来说，如果软件已经在运行，不会出现该状态。</td></tr><tr><td>Active</td><td>授权在有效期内，这是软件运行期间最常见的状态。</td></tr><tr><td>Expired</td><td>授权已过期。订阅类的软件授权有有效期，如果服务器时间已晚于有效期，则会进入过期状态。</td></tr><tr><td>Isolated</td><td>授权已隔离。有截止日期的授权，当用户授权到期时，先进入此状态，用户可以去续费，超过7天不续费则授权进入Destroyed状态。</td></tr><tr><td>Destroyed</td><td>授权已失效/销毁。用户如果退货软件，则授权会自动失效。</td></tr></tbody></table></p>
        :type LicenseStatus: str
        :param _ProviderId: <p>软件供应方 ID。</p>
        :type ProviderId: int
        :param _SoftwarePackageId: <p>软件包 ID。</p>
        :type SoftwarePackageId: str
        :param _SoftwarePackageVersion: <p>软件包版本。</p>
        :type SoftwarePackageVersion: str
        :param _AuthorizedUserUin: <p>被授权的用户 UIN。</p>
        :type AuthorizedUserUin: str
        :param _AuthorizedCloudappId: <p>被授权的应用实例 ID。</p>
        :type AuthorizedCloudappId: str
        :param _AuthorizedCloudappRoleId: <p>被授权的角色 ID。</p>
        :type AuthorizedCloudappRoleId: str
        :param _AuthorizedSpecification: <p>被授权的软件规格，具体字段请参考结构SaleParam</p>
        :type AuthorizedSpecification: list of SaleParam
        :param _BillingMode: <p>被授权的软件的计费模式。<table><thead><tr><th>枚举值</th><th>说明</th></tr></thead><tbody><tr><td>1</td><td>线上计费，软件的授权从腾讯云线上购买，支持续费、退款等操作。</td></tr><tr><td>2</td><td>线下计费，软件的授权线下签订合同购买，定向客户交付，无法从线上续费和退款。</td></tr><tr><td>4</td><td>免费</td></tr></tbody></table></p>
        :type BillingMode: int
        :param _LifeSpan: <p>授权时长（单位由LifeSpanUnit确定，枚举值有Y年/M月/D日三种）</p>
        :type LifeSpan: int
        :param _IssueDate: <p>授权颁发时间。</p>
        :type IssueDate: str
        :param _ActivationDate: <p>授权激活时间，如从未激活则返回 null。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ActivationDate: str
        :param _ExpirationDate: <p>授权过期时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpirationDate: str
        :param _LifeSpanUnit: <p>授权时长单位，枚举值有Y年/M月/D日三种</p>
        :type LifeSpanUnit: str
        :param _LicenseType: <p>授权的类型：Standard正式版/Development开发版/Trial体验版</p>
        :type LicenseType: str
        :param _LicenseLevel: <p>授权的层级：Master 主授权；Child 子授权/增强型授权</p>
        :type LicenseLevel: str
        :param _LicenseData: <p>License 内容信息</p>
        :type LicenseData: :class:`tencentcloud.cloudapp.v20220530.models.LicenseData`
        :param _IssueURL: <p>License 颁发地址</p>
        :type IssueURL: str
        :param _ProviderUin: <p>商品供应商 UIN</p>
        :type ProviderUin: str
        :param _CreateSource: <p>License 创建来源 ID</p>
        :type CreateSource: str
        """
        self._LicenseId = None
        self._LicenseMode = None
        self._LicenseStatus = None
        self._ProviderId = None
        self._SoftwarePackageId = None
        self._SoftwarePackageVersion = None
        self._AuthorizedUserUin = None
        self._AuthorizedCloudappId = None
        self._AuthorizedCloudappRoleId = None
        self._AuthorizedSpecification = None
        self._BillingMode = None
        self._LifeSpan = None
        self._IssueDate = None
        self._ActivationDate = None
        self._ExpirationDate = None
        self._LifeSpanUnit = None
        self._LicenseType = None
        self._LicenseLevel = None
        self._LicenseData = None
        self._IssueURL = None
        self._ProviderUin = None
        self._CreateSource = None

    @property
    def LicenseId(self):
        r"""<p>License ID</p>
        :rtype: str
        """
        return self._LicenseId

    @LicenseId.setter
    def LicenseId(self, LicenseId):
        self._LicenseId = LicenseId

    @property
    def LicenseMode(self):
        r"""<p>软件授权模式。<table><thead><tr><th>枚举值</th><th>说明</th></tr></thead><tbody><tr><td>Permanent</td><td>永久授权。该授权不受有效期限制。</td></tr><tr><td>Subscription</td><td>订阅授权。授权如果过了有效期，则会进入过期状态。</td></tr><tr><td>Accept</td><td>验收期授权。用于需要验收的软件处于验收期间的授权，授权如果过了验收有效期，则会进入过期状态。</td></tr></tbody></table></p>
        :rtype: str
        """
        return self._LicenseMode

    @LicenseMode.setter
    def LicenseMode(self, LicenseMode):
        self._LicenseMode = LicenseMode

    @property
    def LicenseStatus(self):
        r"""<p>软件的授权状态。<table><thead><tr><th>枚举值</th><th>说明</th></tr></thead><tbody><tr><td>Issued</td><td>已颁发，等待激活。一般来说，如果软件已经在运行，不会出现该状态。</td></tr><tr><td>Active</td><td>授权在有效期内，这是软件运行期间最常见的状态。</td></tr><tr><td>Expired</td><td>授权已过期。订阅类的软件授权有有效期，如果服务器时间已晚于有效期，则会进入过期状态。</td></tr><tr><td>Isolated</td><td>授权已隔离。有截止日期的授权，当用户授权到期时，先进入此状态，用户可以去续费，超过7天不续费则授权进入Destroyed状态。</td></tr><tr><td>Destroyed</td><td>授权已失效/销毁。用户如果退货软件，则授权会自动失效。</td></tr></tbody></table></p>
        :rtype: str
        """
        return self._LicenseStatus

    @LicenseStatus.setter
    def LicenseStatus(self, LicenseStatus):
        self._LicenseStatus = LicenseStatus

    @property
    def ProviderId(self):
        r"""<p>软件供应方 ID。</p>
        :rtype: int
        """
        return self._ProviderId

    @ProviderId.setter
    def ProviderId(self, ProviderId):
        self._ProviderId = ProviderId

    @property
    def SoftwarePackageId(self):
        r"""<p>软件包 ID。</p>
        :rtype: str
        """
        return self._SoftwarePackageId

    @SoftwarePackageId.setter
    def SoftwarePackageId(self, SoftwarePackageId):
        self._SoftwarePackageId = SoftwarePackageId

    @property
    def SoftwarePackageVersion(self):
        r"""<p>软件包版本。</p>
        :rtype: str
        """
        return self._SoftwarePackageVersion

    @SoftwarePackageVersion.setter
    def SoftwarePackageVersion(self, SoftwarePackageVersion):
        self._SoftwarePackageVersion = SoftwarePackageVersion

    @property
    def AuthorizedUserUin(self):
        r"""<p>被授权的用户 UIN。</p>
        :rtype: str
        """
        return self._AuthorizedUserUin

    @AuthorizedUserUin.setter
    def AuthorizedUserUin(self, AuthorizedUserUin):
        self._AuthorizedUserUin = AuthorizedUserUin

    @property
    def AuthorizedCloudappId(self):
        r"""<p>被授权的应用实例 ID。</p>
        :rtype: str
        """
        return self._AuthorizedCloudappId

    @AuthorizedCloudappId.setter
    def AuthorizedCloudappId(self, AuthorizedCloudappId):
        self._AuthorizedCloudappId = AuthorizedCloudappId

    @property
    def AuthorizedCloudappRoleId(self):
        r"""<p>被授权的角色 ID。</p>
        :rtype: str
        """
        return self._AuthorizedCloudappRoleId

    @AuthorizedCloudappRoleId.setter
    def AuthorizedCloudappRoleId(self, AuthorizedCloudappRoleId):
        self._AuthorizedCloudappRoleId = AuthorizedCloudappRoleId

    @property
    def AuthorizedSpecification(self):
        r"""<p>被授权的软件规格，具体字段请参考结构SaleParam</p>
        :rtype: list of SaleParam
        """
        return self._AuthorizedSpecification

    @AuthorizedSpecification.setter
    def AuthorizedSpecification(self, AuthorizedSpecification):
        self._AuthorizedSpecification = AuthorizedSpecification

    @property
    def BillingMode(self):
        r"""<p>被授权的软件的计费模式。<table><thead><tr><th>枚举值</th><th>说明</th></tr></thead><tbody><tr><td>1</td><td>线上计费，软件的授权从腾讯云线上购买，支持续费、退款等操作。</td></tr><tr><td>2</td><td>线下计费，软件的授权线下签订合同购买，定向客户交付，无法从线上续费和退款。</td></tr><tr><td>4</td><td>免费</td></tr></tbody></table></p>
        :rtype: int
        """
        return self._BillingMode

    @BillingMode.setter
    def BillingMode(self, BillingMode):
        self._BillingMode = BillingMode

    @property
    def LifeSpan(self):
        r"""<p>授权时长（单位由LifeSpanUnit确定，枚举值有Y年/M月/D日三种）</p>
        :rtype: int
        """
        return self._LifeSpan

    @LifeSpan.setter
    def LifeSpan(self, LifeSpan):
        self._LifeSpan = LifeSpan

    @property
    def IssueDate(self):
        r"""<p>授权颁发时间。</p>
        :rtype: str
        """
        return self._IssueDate

    @IssueDate.setter
    def IssueDate(self, IssueDate):
        self._IssueDate = IssueDate

    @property
    def ActivationDate(self):
        r"""<p>授权激活时间，如从未激活则返回 null。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ActivationDate

    @ActivationDate.setter
    def ActivationDate(self, ActivationDate):
        self._ActivationDate = ActivationDate

    @property
    def ExpirationDate(self):
        r"""<p>授权过期时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpirationDate

    @ExpirationDate.setter
    def ExpirationDate(self, ExpirationDate):
        self._ExpirationDate = ExpirationDate

    @property
    def LifeSpanUnit(self):
        r"""<p>授权时长单位，枚举值有Y年/M月/D日三种</p>
        :rtype: str
        """
        return self._LifeSpanUnit

    @LifeSpanUnit.setter
    def LifeSpanUnit(self, LifeSpanUnit):
        self._LifeSpanUnit = LifeSpanUnit

    @property
    def LicenseType(self):
        r"""<p>授权的类型：Standard正式版/Development开发版/Trial体验版</p>
        :rtype: str
        """
        return self._LicenseType

    @LicenseType.setter
    def LicenseType(self, LicenseType):
        self._LicenseType = LicenseType

    @property
    def LicenseLevel(self):
        r"""<p>授权的层级：Master 主授权；Child 子授权/增强型授权</p>
        :rtype: str
        """
        return self._LicenseLevel

    @LicenseLevel.setter
    def LicenseLevel(self, LicenseLevel):
        self._LicenseLevel = LicenseLevel

    @property
    def LicenseData(self):
        r"""<p>License 内容信息</p>
        :rtype: :class:`tencentcloud.cloudapp.v20220530.models.LicenseData`
        """
        return self._LicenseData

    @LicenseData.setter
    def LicenseData(self, LicenseData):
        self._LicenseData = LicenseData

    @property
    def IssueURL(self):
        r"""<p>License 颁发地址</p>
        :rtype: str
        """
        return self._IssueURL

    @IssueURL.setter
    def IssueURL(self, IssueURL):
        self._IssueURL = IssueURL

    @property
    def ProviderUin(self):
        r"""<p>商品供应商 UIN</p>
        :rtype: str
        """
        return self._ProviderUin

    @ProviderUin.setter
    def ProviderUin(self, ProviderUin):
        self._ProviderUin = ProviderUin

    @property
    def CreateSource(self):
        r"""<p>License 创建来源 ID</p>
        :rtype: str
        """
        return self._CreateSource

    @CreateSource.setter
    def CreateSource(self, CreateSource):
        self._CreateSource = CreateSource


    def _deserialize(self, params):
        self._LicenseId = params.get("LicenseId")
        self._LicenseMode = params.get("LicenseMode")
        self._LicenseStatus = params.get("LicenseStatus")
        self._ProviderId = params.get("ProviderId")
        self._SoftwarePackageId = params.get("SoftwarePackageId")
        self._SoftwarePackageVersion = params.get("SoftwarePackageVersion")
        self._AuthorizedUserUin = params.get("AuthorizedUserUin")
        self._AuthorizedCloudappId = params.get("AuthorizedCloudappId")
        self._AuthorizedCloudappRoleId = params.get("AuthorizedCloudappRoleId")
        if params.get("AuthorizedSpecification") is not None:
            self._AuthorizedSpecification = []
            for item in params.get("AuthorizedSpecification"):
                obj = SaleParam()
                obj._deserialize(item)
                self._AuthorizedSpecification.append(obj)
        self._BillingMode = params.get("BillingMode")
        self._LifeSpan = params.get("LifeSpan")
        self._IssueDate = params.get("IssueDate")
        self._ActivationDate = params.get("ActivationDate")
        self._ExpirationDate = params.get("ExpirationDate")
        self._LifeSpanUnit = params.get("LifeSpanUnit")
        self._LicenseType = params.get("LicenseType")
        self._LicenseLevel = params.get("LicenseLevel")
        if params.get("LicenseData") is not None:
            self._LicenseData = LicenseData()
            self._LicenseData._deserialize(params.get("LicenseData"))
        self._IssueURL = params.get("IssueURL")
        self._ProviderUin = params.get("ProviderUin")
        self._CreateSource = params.get("CreateSource")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LicenseData(AbstractModel):
    r"""License 内容信息

    """

    def __init__(self):
        r"""
        :param _Text: <p>License 文本内容。支持密钥、证书等文本形式，二进制的密钥需要伙伴进行 base64 转码</p>
        :type Text: str
        :param _DeploymentOutput: <p>部署服务输出信息，基于部署签发 License 时需要该参数。</p>
        :type DeploymentOutput: str
        :param _Metadata: <p>License 前端展示信息。key、value 形式，比如可传入，颁发机构：XXXX 有限公司</p>
        :type Metadata: list of DisplayMetadata
        :param _DosageType: <p>用量类型</p>
        :type DosageType: str
        """
        self._Text = None
        self._DeploymentOutput = None
        self._Metadata = None
        self._DosageType = None

    @property
    def Text(self):
        r"""<p>License 文本内容。支持密钥、证书等文本形式，二进制的密钥需要伙伴进行 base64 转码</p>
        :rtype: str
        """
        return self._Text

    @Text.setter
    def Text(self, Text):
        self._Text = Text

    @property
    def DeploymentOutput(self):
        r"""<p>部署服务输出信息，基于部署签发 License 时需要该参数。</p>
        :rtype: str
        """
        return self._DeploymentOutput

    @DeploymentOutput.setter
    def DeploymentOutput(self, DeploymentOutput):
        self._DeploymentOutput = DeploymentOutput

    @property
    def Metadata(self):
        r"""<p>License 前端展示信息。key、value 形式，比如可传入，颁发机构：XXXX 有限公司</p>
        :rtype: list of DisplayMetadata
        """
        return self._Metadata

    @Metadata.setter
    def Metadata(self, Metadata):
        self._Metadata = Metadata

    @property
    def DosageType(self):
        r"""<p>用量类型</p>
        :rtype: str
        """
        return self._DosageType

    @DosageType.setter
    def DosageType(self, DosageType):
        self._DosageType = DosageType


    def _deserialize(self, params):
        self._Text = params.get("Text")
        self._DeploymentOutput = params.get("DeploymentOutput")
        if params.get("Metadata") is not None:
            self._Metadata = []
            for item in params.get("Metadata"):
                obj = DisplayMetadata()
                obj._deserialize(item)
                self._Metadata.append(obj)
        self._DosageType = params.get("DosageType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PartnerLicenseData(AbstractModel):
    r"""License 内容信息

    """

    def __init__(self):
        r"""
        :param _Text: <p>License 文本内容。可传入密钥、证书等文本型 License 内容，二进制内容请进行 base64 编码</p>
        :type Text: str
        :param _ExtraData: <p>License 的额外信息，JSON 字符串格式</p>
        :type ExtraData: str
        """
        self._Text = None
        self._ExtraData = None

    @property
    def Text(self):
        r"""<p>License 文本内容。可传入密钥、证书等文本型 License 内容，二进制内容请进行 base64 编码</p>
        :rtype: str
        """
        return self._Text

    @Text.setter
    def Text(self, Text):
        self._Text = Text

    @property
    def ExtraData(self):
        r"""<p>License 的额外信息，JSON 字符串格式</p>
        :rtype: str
        """
        return self._ExtraData

    @ExtraData.setter
    def ExtraData(self, ExtraData):
        self._ExtraData = ExtraData


    def _deserialize(self, params):
        self._Text = params.get("Text")
        self._ExtraData = params.get("ExtraData")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourcePackLicense(AbstractModel):
    r"""资源包license信息

    """

    def __init__(self):
        r"""
        :param _LicenseId: <p>licenseID</p>
        :type LicenseId: str
        :param _ActivationDate: <p>激活时间</p>
        :type ActivationDate: str
        :param _ExpirationDate: <p>过期时间</p>
        :type ExpirationDate: str
        :param _Status: <p>license状态</p><p>枚举值：</p><ul><li>Active： 已激活</li><li>Expired： 已过期</li><li>Isolated： 已隔离</li><li>Destroyed： 已销毁</li></ul>
        :type Status: str
        :param _AuthorizedSpecification: <p>license规格</p>
        :type AuthorizedSpecification: list of SaleParam
        :param _ResourceId: <p>资源ID</p>
        :type ResourceId: str
        """
        self._LicenseId = None
        self._ActivationDate = None
        self._ExpirationDate = None
        self._Status = None
        self._AuthorizedSpecification = None
        self._ResourceId = None

    @property
    def LicenseId(self):
        r"""<p>licenseID</p>
        :rtype: str
        """
        return self._LicenseId

    @LicenseId.setter
    def LicenseId(self, LicenseId):
        self._LicenseId = LicenseId

    @property
    def ActivationDate(self):
        r"""<p>激活时间</p>
        :rtype: str
        """
        return self._ActivationDate

    @ActivationDate.setter
    def ActivationDate(self, ActivationDate):
        self._ActivationDate = ActivationDate

    @property
    def ExpirationDate(self):
        r"""<p>过期时间</p>
        :rtype: str
        """
        return self._ExpirationDate

    @ExpirationDate.setter
    def ExpirationDate(self, ExpirationDate):
        self._ExpirationDate = ExpirationDate

    @property
    def Status(self):
        r"""<p>license状态</p><p>枚举值：</p><ul><li>Active： 已激活</li><li>Expired： 已过期</li><li>Isolated： 已隔离</li><li>Destroyed： 已销毁</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def AuthorizedSpecification(self):
        r"""<p>license规格</p>
        :rtype: list of SaleParam
        """
        return self._AuthorizedSpecification

    @AuthorizedSpecification.setter
    def AuthorizedSpecification(self, AuthorizedSpecification):
        self._AuthorizedSpecification = AuthorizedSpecification

    @property
    def ResourceId(self):
        r"""<p>资源ID</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId


    def _deserialize(self, params):
        self._LicenseId = params.get("LicenseId")
        self._ActivationDate = params.get("ActivationDate")
        self._ExpirationDate = params.get("ExpirationDate")
        self._Status = params.get("Status")
        if params.get("AuthorizedSpecification") is not None:
            self._AuthorizedSpecification = []
            for item in params.get("AuthorizedSpecification"):
                obj = SaleParam()
                obj._deserialize(item)
                self._AuthorizedSpecification.append(obj)
        self._ResourceId = params.get("ResourceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SaleParam(AbstractModel):
    r"""表示商品 SKU 的单个售卖参数

    """

    def __init__(self):
        r"""
        :param _ParamKey: <p>售卖参数标识</p>
        :type ParamKey: str
        :param _ParamKeyName: <p>售卖参数的展示名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ParamKeyName: str
        :param _ParamId: <p>参数 Id</p>
        :type ParamId: str
        :param _ParamValueId: <p>参数值 Id</p>
        :type ParamValueId: str
        :param _ParamValue: <p>售卖参数值，当ParamType=Quant时，该值有可能为Null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ParamValue: str
        :param _ParamValueName: <p>售卖参数值的展示名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ParamValueName: str
        :param _ParamType: <p>售卖参数的类型，目前支持枚举类Enum/数量类Quant</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ParamType: str
        :param _ModuleId: <p>模块ID</p>
        :type ModuleId: str
        :param _ModuleKey: <p>模块key</p>
        :type ModuleKey: str
        :param _ModuleName: <p>模块名称</p>
        :type ModuleName: str
        :param _ParamUnit: <p>规格单位</p>
        :type ParamUnit: str
        """
        self._ParamKey = None
        self._ParamKeyName = None
        self._ParamId = None
        self._ParamValueId = None
        self._ParamValue = None
        self._ParamValueName = None
        self._ParamType = None
        self._ModuleId = None
        self._ModuleKey = None
        self._ModuleName = None
        self._ParamUnit = None

    @property
    def ParamKey(self):
        r"""<p>售卖参数标识</p>
        :rtype: str
        """
        return self._ParamKey

    @ParamKey.setter
    def ParamKey(self, ParamKey):
        self._ParamKey = ParamKey

    @property
    def ParamKeyName(self):
        r"""<p>售卖参数的展示名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ParamKeyName

    @ParamKeyName.setter
    def ParamKeyName(self, ParamKeyName):
        self._ParamKeyName = ParamKeyName

    @property
    def ParamId(self):
        r"""<p>参数 Id</p>
        :rtype: str
        """
        return self._ParamId

    @ParamId.setter
    def ParamId(self, ParamId):
        self._ParamId = ParamId

    @property
    def ParamValueId(self):
        r"""<p>参数值 Id</p>
        :rtype: str
        """
        return self._ParamValueId

    @ParamValueId.setter
    def ParamValueId(self, ParamValueId):
        self._ParamValueId = ParamValueId

    @property
    def ParamValue(self):
        r"""<p>售卖参数值，当ParamType=Quant时，该值有可能为Null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ParamValue

    @ParamValue.setter
    def ParamValue(self, ParamValue):
        self._ParamValue = ParamValue

    @property
    def ParamValueName(self):
        r"""<p>售卖参数值的展示名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ParamValueName

    @ParamValueName.setter
    def ParamValueName(self, ParamValueName):
        self._ParamValueName = ParamValueName

    @property
    def ParamType(self):
        r"""<p>售卖参数的类型，目前支持枚举类Enum/数量类Quant</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ParamType

    @ParamType.setter
    def ParamType(self, ParamType):
        self._ParamType = ParamType

    @property
    def ModuleId(self):
        r"""<p>模块ID</p>
        :rtype: str
        """
        return self._ModuleId

    @ModuleId.setter
    def ModuleId(self, ModuleId):
        self._ModuleId = ModuleId

    @property
    def ModuleKey(self):
        r"""<p>模块key</p>
        :rtype: str
        """
        return self._ModuleKey

    @ModuleKey.setter
    def ModuleKey(self, ModuleKey):
        self._ModuleKey = ModuleKey

    @property
    def ModuleName(self):
        r"""<p>模块名称</p>
        :rtype: str
        """
        return self._ModuleName

    @ModuleName.setter
    def ModuleName(self, ModuleName):
        self._ModuleName = ModuleName

    @property
    def ParamUnit(self):
        r"""<p>规格单位</p>
        :rtype: str
        """
        return self._ParamUnit

    @ParamUnit.setter
    def ParamUnit(self, ParamUnit):
        self._ParamUnit = ParamUnit


    def _deserialize(self, params):
        self._ParamKey = params.get("ParamKey")
        self._ParamKeyName = params.get("ParamKeyName")
        self._ParamId = params.get("ParamId")
        self._ParamValueId = params.get("ParamValueId")
        self._ParamValue = params.get("ParamValue")
        self._ParamValueName = params.get("ParamValueName")
        self._ParamType = params.get("ParamType")
        self._ModuleId = params.get("ModuleId")
        self._ModuleKey = params.get("ModuleKey")
        self._ModuleName = params.get("ModuleName")
        self._ParamUnit = params.get("ParamUnit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SendMeasuresRequest(AbstractModel):
    r"""SendMeasures请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CloudappId: <p>云应用实例 ID</p>
        :type CloudappId: str
        :param _ReportDate: <p>用量推送时间</p>
        :type ReportDate: str
        :param _DosageList: <p>用量明细列表</p>
        :type DosageList: list of DosageData
        :param _DosageType: <p>用量推送参数，取值为云应用商品后付费项定义的推量参数（ID）</p>
        :type DosageType: str
        """
        self._CloudappId = None
        self._ReportDate = None
        self._DosageList = None
        self._DosageType = None

    @property
    def CloudappId(self):
        r"""<p>云应用实例 ID</p>
        :rtype: str
        """
        return self._CloudappId

    @CloudappId.setter
    def CloudappId(self, CloudappId):
        self._CloudappId = CloudappId

    @property
    def ReportDate(self):
        r"""<p>用量推送时间</p>
        :rtype: str
        """
        return self._ReportDate

    @ReportDate.setter
    def ReportDate(self, ReportDate):
        self._ReportDate = ReportDate

    @property
    def DosageList(self):
        r"""<p>用量明细列表</p>
        :rtype: list of DosageData
        """
        return self._DosageList

    @DosageList.setter
    def DosageList(self, DosageList):
        self._DosageList = DosageList

    @property
    def DosageType(self):
        r"""<p>用量推送参数，取值为云应用商品后付费项定义的推量参数（ID）</p>
        :rtype: str
        """
        return self._DosageType

    @DosageType.setter
    def DosageType(self, DosageType):
        self._DosageType = DosageType


    def _deserialize(self, params):
        self._CloudappId = params.get("CloudappId")
        self._ReportDate = params.get("ReportDate")
        if params.get("DosageList") is not None:
            self._DosageList = []
            for item in params.get("DosageList"):
                obj = DosageData()
                obj._deserialize(item)
                self._DosageList.append(obj)
        self._DosageType = params.get("DosageType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SendMeasuresResponse(AbstractModel):
    r"""SendMeasures返回参数结构体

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


class VerifyLicenseRequest(AbstractModel):
    r"""VerifyLicense请求参数结构体

    """


class VerifyLicenseResponse(AbstractModel):
    r"""VerifyLicense返回参数结构体

    """

    def __init__(self):
        r"""
        :param _License: 软件的详细授权信息。
        :type License: :class:`tencentcloud.cloudapp.v20220530.models.License`
        :param _Timestamp: 当前请求服务端的时间戳，格式为RFC3339
        :type Timestamp: str
        :param _Signature: 对License字段对应的json数据的签名
        :type Signature: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._License = None
        self._Timestamp = None
        self._Signature = None
        self._RequestId = None

    @property
    def License(self):
        r"""软件的详细授权信息。
        :rtype: :class:`tencentcloud.cloudapp.v20220530.models.License`
        """
        return self._License

    @License.setter
    def License(self, License):
        self._License = License

    @property
    def Timestamp(self):
        r"""当前请求服务端的时间戳，格式为RFC3339
        :rtype: str
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp

    @property
    def Signature(self):
        r"""对License字段对应的json数据的签名
        :rtype: str
        """
        return self._Signature

    @Signature.setter
    def Signature(self, Signature):
        self._Signature = Signature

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
        if params.get("License") is not None:
            self._License = License()
            self._License._deserialize(params.get("License"))
        self._Timestamp = params.get("Timestamp")
        self._Signature = params.get("Signature")
        self._RequestId = params.get("RequestId")