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


class CreateProductSecretRequest(AbstractModel):
    r"""CreateProductSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称，同一region内不可重复，最长128字节，使用字母、数字或者 - _ 的组合，第一个字符必须为字母或者数字。</p>
        :type SecretName: str
        :param _UserNamePrefix: <p>创建的云产品账号名称。</p><p>入参限制：以字母开头，只能包含字母、数字和下划线；长度不能超过对应云产品账号名的最大长度，并需为轮转账号名预留 _r 后缀所占的 2 个字符。</p>
        :type UserNamePrefix: str
        :param _ProductName: <p>凭据所绑定的云产品名称，如Mysql，可以通过DescribeSupportedProducts接口获取所支持的云产品名称。</p>
        :type ProductName: str
        :param _InstanceID: <p>云产品实例ID。</p><p>取值参考：</p><ul><li>DescribeInstanceInfo</li><li><a href="https://cloud.tencent.com/document/api/240/35769">DescribeDBInstances</a></li><li><a href="https://cloud.tencent.com/document/api/239/20018">DescribeInstances</a></li><li>DescribeInstances</li></ul><p>实例ID为凭据所绑定云产品的实例ID，请通过对应云产品的实例查询接口获取；PostgreSQL、TDSQL-C 等产品可在对应产品的控制台实例列表中查看。</p>
        :type InstanceID: str
        :param _Domains: <p>账号的域名，IP形式，支持填入%。</p>
        :type Domains: list of str
        :param _PrivilegesList: <p>将凭据与云产品实例绑定时，需要授予的权限列表。</p>
        :type PrivilegesList: list of ProductPrivilegeUnit
        :param _Description: <p>描述信息，用于详细描述用途等，最大支持2048字节。</p>
        :type Description: str
        :param _KmsKeyId: <p>指定对凭据进行加密的KMS CMK。<br>如果为空则表示使用Secrets Manager为您默认创建的CMK进行加密。<br>您也可以指定在同region 下自行创建的KMS CMK进行加密。</p>
        :type KmsKeyId: str
        :param _Tags: <p>标签列表。</p>
        :type Tags: list of Tag
        :param _RotationBeginTime: <p>用户自定义的开始轮转时间，格式：2006-01-02 15:04:05。<br>当EnableRotation为True时，此参数必填。</p>
        :type RotationBeginTime: str
        :param _EnableRotation: <p>是否开启轮转<br>True -- 开启<br>False -- 不开启<br>如果不指定，默认为False。</p>
        :type EnableRotation: bool
        :param _RotationFrequency: <p>轮转周期，以天为单位，默认为1天。</p>
        :type RotationFrequency: int
        :param _KmsHsmClusterId: <p>KMS的独享集群的ID。当KmsKeyId为空,并且用户的KMS存在有效的HsmClusterId时有效。</p><p>取值参考：DescribeClusters</p><p>可通过云加密机服务的 DescribeClusters 接口查询集群列表获取。</p>
        :type KmsHsmClusterId: str
        :param _AccountRemark: <p>账户备注</p>
        :type AccountRemark: str
        :param _AccountType: <p>数据库账号类型，目前仅在创建sqlserver凭据场景会使用到，仅支持L3</p><p>枚举值：</p><ul><li>L3： 普通权限账号</li></ul>
        :type AccountType: str
        :param _EncryptType: <p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥</li><li>1： 软件密钥</li></ul><p>默认值：0</p>
        :type EncryptType: int
        :param _OwnerUin: <p>创建的凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，在当前账号下创建凭据；为其他账号创建凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._UserNamePrefix = None
        self._ProductName = None
        self._InstanceID = None
        self._Domains = None
        self._PrivilegesList = None
        self._Description = None
        self._KmsKeyId = None
        self._Tags = None
        self._RotationBeginTime = None
        self._EnableRotation = None
        self._RotationFrequency = None
        self._KmsHsmClusterId = None
        self._AccountRemark = None
        self._AccountType = None
        self._EncryptType = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>凭据名称，同一region内不可重复，最长128字节，使用字母、数字或者 - _ 的组合，第一个字符必须为字母或者数字。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def UserNamePrefix(self):
        r"""<p>创建的云产品账号名称。</p><p>入参限制：以字母开头，只能包含字母、数字和下划线；长度不能超过对应云产品账号名的最大长度，并需为轮转账号名预留 _r 后缀所占的 2 个字符。</p>
        :rtype: str
        """
        return self._UserNamePrefix

    @UserNamePrefix.setter
    def UserNamePrefix(self, UserNamePrefix):
        self._UserNamePrefix = UserNamePrefix

    @property
    def ProductName(self):
        r"""<p>凭据所绑定的云产品名称，如Mysql，可以通过DescribeSupportedProducts接口获取所支持的云产品名称。</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def InstanceID(self):
        r"""<p>云产品实例ID。</p><p>取值参考：</p><ul><li>DescribeInstanceInfo</li><li><a href="https://cloud.tencent.com/document/api/240/35769">DescribeDBInstances</a></li><li><a href="https://cloud.tencent.com/document/api/239/20018">DescribeInstances</a></li><li>DescribeInstances</li></ul><p>实例ID为凭据所绑定云产品的实例ID，请通过对应云产品的实例查询接口获取；PostgreSQL、TDSQL-C 等产品可在对应产品的控制台实例列表中查看。</p>
        :rtype: str
        """
        return self._InstanceID

    @InstanceID.setter
    def InstanceID(self, InstanceID):
        self._InstanceID = InstanceID

    @property
    def Domains(self):
        r"""<p>账号的域名，IP形式，支持填入%。</p>
        :rtype: list of str
        """
        return self._Domains

    @Domains.setter
    def Domains(self, Domains):
        self._Domains = Domains

    @property
    def PrivilegesList(self):
        r"""<p>将凭据与云产品实例绑定时，需要授予的权限列表。</p>
        :rtype: list of ProductPrivilegeUnit
        """
        return self._PrivilegesList

    @PrivilegesList.setter
    def PrivilegesList(self, PrivilegesList):
        self._PrivilegesList = PrivilegesList

    @property
    def Description(self):
        r"""<p>描述信息，用于详细描述用途等，最大支持2048字节。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>指定对凭据进行加密的KMS CMK。<br>如果为空则表示使用Secrets Manager为您默认创建的CMK进行加密。<br>您也可以指定在同region 下自行创建的KMS CMK进行加密。</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def Tags(self):
        r"""<p>标签列表。</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def RotationBeginTime(self):
        r"""<p>用户自定义的开始轮转时间，格式：2006-01-02 15:04:05。<br>当EnableRotation为True时，此参数必填。</p>
        :rtype: str
        """
        return self._RotationBeginTime

    @RotationBeginTime.setter
    def RotationBeginTime(self, RotationBeginTime):
        self._RotationBeginTime = RotationBeginTime

    @property
    def EnableRotation(self):
        r"""<p>是否开启轮转<br>True -- 开启<br>False -- 不开启<br>如果不指定，默认为False。</p>
        :rtype: bool
        """
        return self._EnableRotation

    @EnableRotation.setter
    def EnableRotation(self, EnableRotation):
        self._EnableRotation = EnableRotation

    @property
    def RotationFrequency(self):
        r"""<p>轮转周期，以天为单位，默认为1天。</p>
        :rtype: int
        """
        return self._RotationFrequency

    @RotationFrequency.setter
    def RotationFrequency(self, RotationFrequency):
        self._RotationFrequency = RotationFrequency

    @property
    def KmsHsmClusterId(self):
        r"""<p>KMS的独享集群的ID。当KmsKeyId为空,并且用户的KMS存在有效的HsmClusterId时有效。</p><p>取值参考：DescribeClusters</p><p>可通过云加密机服务的 DescribeClusters 接口查询集群列表获取。</p>
        :rtype: str
        """
        return self._KmsHsmClusterId

    @KmsHsmClusterId.setter
    def KmsHsmClusterId(self, KmsHsmClusterId):
        self._KmsHsmClusterId = KmsHsmClusterId

    @property
    def AccountRemark(self):
        r"""<p>账户备注</p>
        :rtype: str
        """
        return self._AccountRemark

    @AccountRemark.setter
    def AccountRemark(self, AccountRemark):
        self._AccountRemark = AccountRemark

    @property
    def AccountType(self):
        r"""<p>数据库账号类型，目前仅在创建sqlserver凭据场景会使用到，仅支持L3</p><p>枚举值：</p><ul><li>L3： 普通权限账号</li></ul>
        :rtype: str
        """
        return self._AccountType

    @AccountType.setter
    def AccountType(self, AccountType):
        self._AccountType = AccountType

    @property
    def EncryptType(self):
        r"""<p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥</li><li>1： 软件密钥</li></ul><p>默认值：0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType

    @property
    def OwnerUin(self):
        r"""<p>创建的凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，在当前账号下创建凭据；为其他账号创建凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._UserNamePrefix = params.get("UserNamePrefix")
        self._ProductName = params.get("ProductName")
        self._InstanceID = params.get("InstanceID")
        self._Domains = params.get("Domains")
        if params.get("PrivilegesList") is not None:
            self._PrivilegesList = []
            for item in params.get("PrivilegesList"):
                obj = ProductPrivilegeUnit()
                obj._deserialize(item)
                self._PrivilegesList.append(obj)
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._RotationBeginTime = params.get("RotationBeginTime")
        self._EnableRotation = params.get("EnableRotation")
        self._RotationFrequency = params.get("RotationFrequency")
        self._KmsHsmClusterId = params.get("KmsHsmClusterId")
        self._AccountRemark = params.get("AccountRemark")
        self._AccountType = params.get("AccountType")
        self._EncryptType = params.get("EncryptType")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateProductSecretResponse(AbstractModel):
    r"""CreateProductSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>创建的凭据名称。</p>
        :type SecretName: str
        :param _TagCode: <p>标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误。</p>
        :type TagCode: int
        :param _TagMsg: <p>标签操作的返回信息。</p>
        :type TagMsg: str
        :param _FlowID: <p>创建云产品凭据异步任务ID号。</p>
        :type FlowID: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._TagCode = None
        self._TagMsg = None
        self._FlowID = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>创建的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def TagCode(self):
        r"""<p>标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误。</p>
        :rtype: int
        """
        return self._TagCode

    @TagCode.setter
    def TagCode(self, TagCode):
        self._TagCode = TagCode

    @property
    def TagMsg(self):
        r"""<p>标签操作的返回信息。</p>
        :rtype: str
        """
        return self._TagMsg

    @TagMsg.setter
    def TagMsg(self, TagMsg):
        self._TagMsg = TagMsg

    @property
    def FlowID(self):
        r"""<p>创建云产品凭据异步任务ID号。</p>
        :rtype: int
        """
        return self._FlowID

    @FlowID.setter
    def FlowID(self, FlowID):
        self._FlowID = FlowID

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
        self._SecretName = params.get("SecretName")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._FlowID = params.get("FlowID")
        self._RequestId = params.get("RequestId")


class CreateSSHKeyPairSecretRequest(AbstractModel):
    r"""CreateSSHKeyPairSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称，同一region内不可重复，最长128字节，使用字母、数字或者 - _ 的组合，第一个字符必须为字母或者数字。</p>
        :type SecretName: str
        :param _ProjectId: <p>密钥对创建后所属的项目ID。</p>
        :type ProjectId: int
        :param _Description: <p>描述信息，用于详细描述用途等，最大支持2048字节。</p>
        :type Description: str
        :param _KmsKeyId: <p>指定对凭据进行加密的KMS CMK。<br>如果为空则表示使用Secrets Manager为您默认创建的CMK进行加密。<br>您也可以指定在同region 下自行创建的KMS CMK进行加密。</p>
        :type KmsKeyId: str
        :param _Tags: <p>标签列表。</p>
        :type Tags: list of Tag
        :param _SSHKeyName: <p>用户自定义输入的SSH密钥对的名称，可由数字，字母和下划线组成，只能以数字和字母开头，长度不超过25个字符。</p>
        :type SSHKeyName: str
        :param _KmsHsmClusterId: <p>KMS的独享集群的ID。当KmsKeyId为空,并且用户的KMS存在有效的HsmClusterId时有效。</p><p>取值参考：DescribeClusters</p><p>可通过云加密机服务的 DescribeClusters 接口查询集群列表获取。</p>
        :type KmsHsmClusterId: str
        :param _EncryptType: <p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥</li><li>1： 软件密钥</li></ul><p>默认值：0</p>
        :type EncryptType: int
        :param _OwnerUin: <p>创建凭据的目标腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，在当前账号下创建；为其他账号创建时，需满足相应的账号关系、角色和权限要求。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._ProjectId = None
        self._Description = None
        self._KmsKeyId = None
        self._Tags = None
        self._SSHKeyName = None
        self._KmsHsmClusterId = None
        self._EncryptType = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>凭据名称，同一region内不可重复，最长128字节，使用字母、数字或者 - _ 的组合，第一个字符必须为字母或者数字。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def ProjectId(self):
        r"""<p>密钥对创建后所属的项目ID。</p>
        :rtype: int
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Description(self):
        r"""<p>描述信息，用于详细描述用途等，最大支持2048字节。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>指定对凭据进行加密的KMS CMK。<br>如果为空则表示使用Secrets Manager为您默认创建的CMK进行加密。<br>您也可以指定在同region 下自行创建的KMS CMK进行加密。</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def Tags(self):
        r"""<p>标签列表。</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def SSHKeyName(self):
        r"""<p>用户自定义输入的SSH密钥对的名称，可由数字，字母和下划线组成，只能以数字和字母开头，长度不超过25个字符。</p>
        :rtype: str
        """
        return self._SSHKeyName

    @SSHKeyName.setter
    def SSHKeyName(self, SSHKeyName):
        self._SSHKeyName = SSHKeyName

    @property
    def KmsHsmClusterId(self):
        r"""<p>KMS的独享集群的ID。当KmsKeyId为空,并且用户的KMS存在有效的HsmClusterId时有效。</p><p>取值参考：DescribeClusters</p><p>可通过云加密机服务的 DescribeClusters 接口查询集群列表获取。</p>
        :rtype: str
        """
        return self._KmsHsmClusterId

    @KmsHsmClusterId.setter
    def KmsHsmClusterId(self, KmsHsmClusterId):
        self._KmsHsmClusterId = KmsHsmClusterId

    @property
    def EncryptType(self):
        r"""<p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥</li><li>1： 软件密钥</li></ul><p>默认值：0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType

    @property
    def OwnerUin(self):
        r"""<p>创建凭据的目标腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，在当前账号下创建；为其他账号创建时，需满足相应的账号关系、角色和权限要求。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._ProjectId = params.get("ProjectId")
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._SSHKeyName = params.get("SSHKeyName")
        self._KmsHsmClusterId = params.get("KmsHsmClusterId")
        self._EncryptType = params.get("EncryptType")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateSSHKeyPairSecretResponse(AbstractModel):
    r"""CreateSSHKeyPairSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>创建的凭据名称。</p>
        :type SecretName: str
        :param _SSHKeyID: <p>创建的SSH密钥ID。</p>
        :type SSHKeyID: str
        :param _SSHKeyName: <p>创建的SSH密钥名称。</p>
        :type SSHKeyName: str
        :param _TagCode: <p>标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误</p>
        :type TagCode: int
        :param _TagMsg: <p>标签操作的返回信息。</p>
        :type TagMsg: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._SSHKeyID = None
        self._SSHKeyName = None
        self._TagCode = None
        self._TagMsg = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>创建的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def SSHKeyID(self):
        r"""<p>创建的SSH密钥ID。</p>
        :rtype: str
        """
        return self._SSHKeyID

    @SSHKeyID.setter
    def SSHKeyID(self, SSHKeyID):
        self._SSHKeyID = SSHKeyID

    @property
    def SSHKeyName(self):
        r"""<p>创建的SSH密钥名称。</p>
        :rtype: str
        """
        return self._SSHKeyName

    @SSHKeyName.setter
    def SSHKeyName(self, SSHKeyName):
        self._SSHKeyName = SSHKeyName

    @property
    def TagCode(self):
        r"""<p>标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误</p>
        :rtype: int
        """
        return self._TagCode

    @TagCode.setter
    def TagCode(self, TagCode):
        self._TagCode = TagCode

    @property
    def TagMsg(self):
        r"""<p>标签操作的返回信息。</p>
        :rtype: str
        """
        return self._TagMsg

    @TagMsg.setter
    def TagMsg(self, TagMsg):
        self._TagMsg = TagMsg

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
        self._SecretName = params.get("SecretName")
        self._SSHKeyID = params.get("SSHKeyID")
        self._SSHKeyName = params.get("SSHKeyName")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._RequestId = params.get("RequestId")


class CreateSecretRequest(AbstractModel):
    r"""CreateSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称，同一region内不可重复，最长128字节，使用字母、数字或者 - _ 的组合，第一个字符必须为字母或者数字。一旦创建不可修改。</p>
        :type SecretName: str
        :param _VersionId: <p>凭据版本，查询凭据信息时需要根据SecretName 和 VersionId进行查询，最长64 字节，使用字母、数字或者 - _ . 的组合并且以字母或数字开头。若为空，则使用默认的初始凭据版本号。可选，若为空或该凭据为云产品类凭据，则该版本号默认为 SSM_Current。</p>
        :type VersionId: str
        :param _Description: <p>描述信息，用于详细描述用途等，最大支持2048字节。</p>
        :type Description: str
        :param _KmsKeyId: <p>指定对凭据进行加密的KMS CMK。如果为空则表示使用Secrets Manager为您默认创建的CMK进行加密。您也可以指定在同region 下自行创建的KMS CMK进行加密。</p>
        :type KmsKeyId: str
        :param _SecretType: <p>凭据类型，默认为0自定义凭据。</p>
        :type SecretType: int
        :param _SecretBinary: <p>二进制凭据信息base64编码后的明文。SecretBinary 和 SecretString 必须且只能设置一个，最大支持32KB字节。</p>
        :type SecretBinary: str
        :param _SecretString: <p>文本类型凭据信息明文（不需要进行base64编码）。SecretBinary 和 SecretString 必须且只能设置一个，最大支持32KB字节。</p>
        :type SecretString: str
        :param _AdditionalConfig: <p>JSON 格式字符串，用于指定特定凭据类型的额外配置。</p>
        :type AdditionalConfig: str
        :param _Tags: <p>标签列表</p>
        :type Tags: list of Tag
        :param _KmsHsmClusterId: <p>KMS的独享集群的ID。当KmsKeyId为空,并且用户的KMS存在有效的HsmClusterId时有效。</p><p>取值参考：DescribeClusters</p><p>可通过云加密机服务的 DescribeClusters 接口查询集群列表获取。</p>
        :type KmsHsmClusterId: str
        :param _EncryptType: <p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥加密</li><li>1： 软密钥加密</li></ul>
        :type EncryptType: int
        :param _OwnerUin: <p>凭据所属的目标账号 UIN。</p><p>参数格式：不含空格、无前导零的正十进制主账号 UIN。</p><p>不传或为空时，在当前账号下创建；指定其他账号时，需要满足多账号管理授权及共享套餐等条件。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._VersionId = None
        self._Description = None
        self._KmsKeyId = None
        self._SecretType = None
        self._SecretBinary = None
        self._SecretString = None
        self._AdditionalConfig = None
        self._Tags = None
        self._KmsHsmClusterId = None
        self._EncryptType = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>凭据名称，同一region内不可重复，最长128字节，使用字母、数字或者 - _ 的组合，第一个字符必须为字母或者数字。一旦创建不可修改。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>凭据版本，查询凭据信息时需要根据SecretName 和 VersionId进行查询，最长64 字节，使用字母、数字或者 - _ . 的组合并且以字母或数字开头。若为空，则使用默认的初始凭据版本号。可选，若为空或该凭据为云产品类凭据，则该版本号默认为 SSM_Current。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Description(self):
        r"""<p>描述信息，用于详细描述用途等，最大支持2048字节。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>指定对凭据进行加密的KMS CMK。如果为空则表示使用Secrets Manager为您默认创建的CMK进行加密。您也可以指定在同region 下自行创建的KMS CMK进行加密。</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def SecretType(self):
        r"""<p>凭据类型，默认为0自定义凭据。</p>
        :rtype: int
        """
        return self._SecretType

    @SecretType.setter
    def SecretType(self, SecretType):
        self._SecretType = SecretType

    @property
    def SecretBinary(self):
        r"""<p>二进制凭据信息base64编码后的明文。SecretBinary 和 SecretString 必须且只能设置一个，最大支持32KB字节。</p>
        :rtype: str
        """
        return self._SecretBinary

    @SecretBinary.setter
    def SecretBinary(self, SecretBinary):
        self._SecretBinary = SecretBinary

    @property
    def SecretString(self):
        r"""<p>文本类型凭据信息明文（不需要进行base64编码）。SecretBinary 和 SecretString 必须且只能设置一个，最大支持32KB字节。</p>
        :rtype: str
        """
        return self._SecretString

    @SecretString.setter
    def SecretString(self, SecretString):
        self._SecretString = SecretString

    @property
    def AdditionalConfig(self):
        r"""<p>JSON 格式字符串，用于指定特定凭据类型的额外配置。</p>
        :rtype: str
        """
        return self._AdditionalConfig

    @AdditionalConfig.setter
    def AdditionalConfig(self, AdditionalConfig):
        self._AdditionalConfig = AdditionalConfig

    @property
    def Tags(self):
        r"""<p>标签列表</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def KmsHsmClusterId(self):
        r"""<p>KMS的独享集群的ID。当KmsKeyId为空,并且用户的KMS存在有效的HsmClusterId时有效。</p><p>取值参考：DescribeClusters</p><p>可通过云加密机服务的 DescribeClusters 接口查询集群列表获取。</p>
        :rtype: str
        """
        return self._KmsHsmClusterId

    @KmsHsmClusterId.setter
    def KmsHsmClusterId(self, KmsHsmClusterId):
        self._KmsHsmClusterId = KmsHsmClusterId

    @property
    def EncryptType(self):
        r"""<p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥加密</li><li>1： 软密钥加密</li></ul>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType

    @property
    def OwnerUin(self):
        r"""<p>凭据所属的目标账号 UIN。</p><p>参数格式：不含空格、无前导零的正十进制主账号 UIN。</p><p>不传或为空时，在当前账号下创建；指定其他账号时，需要满足多账号管理授权及共享套餐等条件。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        self._SecretType = params.get("SecretType")
        self._SecretBinary = params.get("SecretBinary")
        self._SecretString = params.get("SecretString")
        self._AdditionalConfig = params.get("AdditionalConfig")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._KmsHsmClusterId = params.get("KmsHsmClusterId")
        self._EncryptType = params.get("EncryptType")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateSecretResponse(AbstractModel):
    r"""CreateSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>新创建的凭据名称。</p>
        :type SecretName: str
        :param _VersionId: <p>新创建的凭据版本。</p>
        :type VersionId: str
        :param _TagCode: <p>标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误</p>
        :type TagCode: int
        :param _TagMsg: <p>标签操作的返回信息</p>
        :type TagMsg: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._TagCode = None
        self._TagMsg = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>新创建的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>新创建的凭据版本。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def TagCode(self):
        r"""<p>标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误</p>
        :rtype: int
        """
        return self._TagCode

    @TagCode.setter
    def TagCode(self, TagCode):
        self._TagCode = TagCode

    @property
    def TagMsg(self):
        r"""<p>标签操作的返回信息</p>
        :rtype: str
        """
        return self._TagMsg

    @TagMsg.setter
    def TagMsg(self, TagMsg):
        self._TagMsg = TagMsg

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._RequestId = params.get("RequestId")


class CreateServiceRequest(AbstractModel):
    r"""CreateService请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PayMode: <p>仅支持 PostPay，区分大小写</p><p>枚举值：</p><ul><li>PostPay： 后付费 按量计费模式</li></ul><p>仅支持 PostPay，区分大小写</p>
        :type PayMode: str
        :param _ClientToken: <p>客户端生成的创建请求标识。同一次逻辑创建发生重试时，须使用相同的值。</p><p>参数格式：1～64 个可见 ASCII 字符（! 至 ~）。</p><p>入参限制：必填；不能含空格、中文或控制字符。建议使用 ssm-&lt;UUID&gt;，不要包含密钥或个人信息。</p><p>默认值：留空，由调用方生成；不要设置固定默认值。</p><p>SSM 将其透传给计费侧，不存储或返回。订单状态不明时先核单，再决定是否用原值重试。</p>
        :type ClientToken: str
        """
        self._PayMode = None
        self._ClientToken = None

    @property
    def PayMode(self):
        r"""<p>仅支持 PostPay，区分大小写</p><p>枚举值：</p><ul><li>PostPay： 后付费 按量计费模式</li></ul><p>仅支持 PostPay，区分大小写</p>
        :rtype: str
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def ClientToken(self):
        r"""<p>客户端生成的创建请求标识。同一次逻辑创建发生重试时，须使用相同的值。</p><p>参数格式：1～64 个可见 ASCII 字符（! 至 ~）。</p><p>入参限制：必填；不能含空格、中文或控制字符。建议使用 ssm-&lt;UUID&gt;，不要包含密钥或个人信息。</p><p>默认值：留空，由调用方生成；不要设置固定默认值。</p><p>SSM 将其透传给计费侧，不存储或返回。订单状态不明时先核单，再决定是否用原值重试。</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken


    def _deserialize(self, params):
        self._PayMode = params.get("PayMode")
        self._ClientToken = params.get("ClientToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateServiceResponse(AbstractModel):
    r"""CreateService返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceId: <p>SSM 服务资源 ID，供调用方保存并标识该服务资源。</p><p>参数格式：一期后付费为 ssm_ 加 AppId，如 ssm_1250000000。</p><p>默认值：留空。</p><p>返回时资源可能仍在发货，不代表服务已可用。</p>
        :type ResourceId: str
        :param _OrderId: <p>计费交易订单号，用于核对本次开通订单</p><p>参数格式：留空；不承诺固定长度或纯数字格式。</p><p>默认值：留空。</p><p>来自计费返回的订单号；订单形成不代表发货完成。</p>
        :type OrderId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ResourceId = None
        self._OrderId = None
        self._RequestId = None

    @property
    def ResourceId(self):
        r"""<p>SSM 服务资源 ID，供调用方保存并标识该服务资源。</p><p>参数格式：一期后付费为 ssm_ 加 AppId，如 ssm_1250000000。</p><p>默认值：留空。</p><p>返回时资源可能仍在发货，不代表服务已可用。</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def OrderId(self):
        r"""<p>计费交易订单号，用于核对本次开通订单</p><p>参数格式：留空；不承诺固定长度或纯数字格式。</p><p>默认值：留空。</p><p>来自计费返回的订单号；订单形成不代表发货完成。</p>
        :rtype: str
        """
        return self._OrderId

    @OrderId.setter
    def OrderId(self, OrderId):
        self._OrderId = OrderId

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
        self._ResourceId = params.get("ResourceId")
        self._OrderId = params.get("OrderId")
        self._RequestId = params.get("RequestId")


class DeleteSecretRequest(AbstractModel):
    r"""DeleteSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定需要删除的凭据名称。</p>
        :type SecretName: str
        :param _RecoveryWindowInDays: <p>指定计划删除日期，单位（天），0（默认）表示立即删除， 1-30 表示预留的天数，超出该日期之后彻底删除。<br>当凭据类型为SSH密钥对凭据时，此字段只能取值只能为0。</p>
        :type RecoveryWindowInDays: int
        :param _CleanSSHKey: <p>当凭据类型为SSH密钥对凭据时，此字段有效，取值：<br>True -- 表示不仅仅清理此凭据中存储的SSH密钥信息，还会将SSH密钥对从CVM侧进行清理。注意，如果SSH密钥此时绑定了CVM实例，那么会清理失败。<br>False --  表示仅仅清理此凭据中存储的SSH密钥信息，不在CVM侧进行清理。</p>
        :type CleanSSHKey: bool
        :param _DeleteMode: <p>删除模式</p><p>枚举值：</p><ul><li>0： 仅删除凭据</li><li>1： 删除凭据和账号</li></ul><p>默认值为 0。值为 1 仅支持部分云产品凭据（SecretType 为 1 或 4）；PostgreSQL 和 MongoDB 不支持。对拟删除且非受保护的云账号，若被其他凭据引用会拒绝删除。</p>
        :type DeleteMode: int
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。指定其他账号时，删除该账号下的凭据。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._RecoveryWindowInDays = None
        self._CleanSSHKey = None
        self._DeleteMode = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定需要删除的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def RecoveryWindowInDays(self):
        r"""<p>指定计划删除日期，单位（天），0（默认）表示立即删除， 1-30 表示预留的天数，超出该日期之后彻底删除。<br>当凭据类型为SSH密钥对凭据时，此字段只能取值只能为0。</p>
        :rtype: int
        """
        return self._RecoveryWindowInDays

    @RecoveryWindowInDays.setter
    def RecoveryWindowInDays(self, RecoveryWindowInDays):
        self._RecoveryWindowInDays = RecoveryWindowInDays

    @property
    def CleanSSHKey(self):
        r"""<p>当凭据类型为SSH密钥对凭据时，此字段有效，取值：<br>True -- 表示不仅仅清理此凭据中存储的SSH密钥信息，还会将SSH密钥对从CVM侧进行清理。注意，如果SSH密钥此时绑定了CVM实例，那么会清理失败。<br>False --  表示仅仅清理此凭据中存储的SSH密钥信息，不在CVM侧进行清理。</p>
        :rtype: bool
        """
        return self._CleanSSHKey

    @CleanSSHKey.setter
    def CleanSSHKey(self, CleanSSHKey):
        self._CleanSSHKey = CleanSSHKey

    @property
    def DeleteMode(self):
        r"""<p>删除模式</p><p>枚举值：</p><ul><li>0： 仅删除凭据</li><li>1： 删除凭据和账号</li></ul><p>默认值为 0。值为 1 仅支持部分云产品凭据（SecretType 为 1 或 4）；PostgreSQL 和 MongoDB 不支持。对拟删除且非受保护的云账号，若被其他凭据引用会拒绝删除。</p>
        :rtype: int
        """
        return self._DeleteMode

    @DeleteMode.setter
    def DeleteMode(self, DeleteMode):
        self._DeleteMode = DeleteMode

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。指定其他账号时，删除该账号下的凭据。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._RecoveryWindowInDays = params.get("RecoveryWindowInDays")
        self._CleanSSHKey = params.get("CleanSSHKey")
        self._DeleteMode = params.get("DeleteMode")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteSecretResponse(AbstractModel):
    r"""DeleteSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定删除的凭据名称。</p>
        :type SecretName: str
        :param _DeleteTime: <p>删除时间的 Unix 时间戳。</p><p>单位：秒</p><p>计划删除时为计划删除时间；同步立即删除时为请求处理时间；异步删除时为任务接收时间，SSM 删除任务状态可通过 FlowID 查询。</p>
        :type DeleteTime: int
        :param _FlowID: <p>异步删除任务 ID</p><p>异步删除任务提交后返回，可用于调用 DescribeAsyncRequestInfo 查询 SSM 删除任务状态；同步删除和计划删除不返回此字段。云账号清理另行异步执行，SSM 任务成功不代表云账号已删除。</p>
        :type FlowID: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._DeleteTime = None
        self._FlowID = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>指定删除的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def DeleteTime(self):
        r"""<p>删除时间的 Unix 时间戳。</p><p>单位：秒</p><p>计划删除时为计划删除时间；同步立即删除时为请求处理时间；异步删除时为任务接收时间，SSM 删除任务状态可通过 FlowID 查询。</p>
        :rtype: int
        """
        return self._DeleteTime

    @DeleteTime.setter
    def DeleteTime(self, DeleteTime):
        self._DeleteTime = DeleteTime

    @property
    def FlowID(self):
        r"""<p>异步删除任务 ID</p><p>异步删除任务提交后返回，可用于调用 DescribeAsyncRequestInfo 查询 SSM 删除任务状态；同步删除和计划删除不返回此字段。云账号清理另行异步执行，SSM 任务成功不代表云账号已删除。</p>
        :rtype: int
        """
        return self._FlowID

    @FlowID.setter
    def FlowID(self, FlowID):
        self._FlowID = FlowID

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
        self._SecretName = params.get("SecretName")
        self._DeleteTime = params.get("DeleteTime")
        self._FlowID = params.get("FlowID")
        self._RequestId = params.get("RequestId")


class DeleteSecretVersionRequest(AbstractModel):
    r"""DeleteSecretVersion请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定凭据名称。</p>
        :type SecretName: str
        :param _VersionId: <p>指定该名称下需要删除的凭据的版本号。</p><p>仅支持删除自定义凭据版本。目标版本持有 Stage_Current 时返回 FailedOperation，须先通过 UpdateSecret 将标签迁移到其他已有版本。同一凭据的多个版本持有 Stage_Current 时也返回 FailedOperation，须先通过 UpdateSecret 修复重复绑定。存在并发写入或轮转等操作、未取得共享写锁时返回 OperationDenied。</p>
        :type VersionId: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；操作其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._VersionId = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>指定该名称下需要删除的凭据的版本号。</p><p>仅支持删除自定义凭据版本。目标版本持有 Stage_Current 时返回 FailedOperation，须先通过 UpdateSecret 将标签迁移到其他已有版本。同一凭据的多个版本持有 Stage_Current 时也返回 FailedOperation，须先通过 UpdateSecret 修复重复绑定。存在并发写入或轮转等操作、未取得共享写锁时返回 OperationDenied。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；操作其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteSecretVersionResponse(AbstractModel):
    r"""DeleteSecretVersion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称。</p>
        :type SecretName: str
        :param _VersionId: <p>凭据版本号。</p>
        :type VersionId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>凭据版本号。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._RequestId = params.get("RequestId")


class DescribeAsyncRequestInfoRequest(AbstractModel):
    r"""DescribeAsyncRequestInfo请求参数结构体

    """

    def __init__(self):
        r"""
        :param _FlowID: <p>异步任务ID号</p>
        :type FlowID: int
        :param _OwnerUin: <p>异步任务所属凭据的腾讯云主账号 UIN。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的任务；查询其他账号的任务时，需指定任务所属账号，并满足集团账号关系、管理角色及权限校验。</p>
        :type OwnerUin: str
        """
        self._FlowID = None
        self._OwnerUin = None

    @property
    def FlowID(self):
        r"""<p>异步任务ID号</p>
        :rtype: int
        """
        return self._FlowID

    @FlowID.setter
    def FlowID(self, FlowID):
        self._FlowID = FlowID

    @property
    def OwnerUin(self):
        r"""<p>异步任务所属凭据的腾讯云主账号 UIN。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的任务；查询其他账号的任务时，需指定任务所属账号，并满足集团账号关系、管理角色及权限校验。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._FlowID = params.get("FlowID")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAsyncRequestInfoResponse(AbstractModel):
    r"""DescribeAsyncRequestInfo返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskStatus: <p>0:处理中，1:处理成功，2:处理失败</p>
        :type TaskStatus: int
        :param _Description: <p>任务描述信息。</p>
        :type Description: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskStatus = None
        self._Description = None
        self._RequestId = None

    @property
    def TaskStatus(self):
        r"""<p>0:处理中，1:处理成功，2:处理失败</p>
        :rtype: int
        """
        return self._TaskStatus

    @TaskStatus.setter
    def TaskStatus(self, TaskStatus):
        self._TaskStatus = TaskStatus

    @property
    def Description(self):
        r"""<p>任务描述信息。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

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
        self._Description = params.get("Description")
        self._RequestId = params.get("RequestId")


class DescribeRotationDetailRequest(AbstractModel):
    r"""DescribeRotationDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定需要获取凭据轮转详细信息的凭据名称。</p>
        :type SecretName: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的凭据；查询其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定需要获取凭据轮转详细信息的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的凭据；查询其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRotationDetailResponse(AbstractModel):
    r"""DescribeRotationDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EnableRotation: <p>是否允许轮转，true表示开启轮转，false表示禁止轮转。</p>
        :type EnableRotation: bool
        :param _Frequency: <p>凭据配置的轮转周期。云产品凭据和访问密钥凭据以天为单位。</p>
        :type Frequency: int
        :param _LatestRotateTime: <p>最近一次轮转的时间，显式可见的时间字符串，格式 2006-01-02 15:04:05。</p>
        :type LatestRotateTime: str
        :param _NextRotateBeginTime: <p>下一次开始轮转的时间，显式可见的时间字符串，格式 2006-01-02 15:04:05。</p>
        :type NextRotateBeginTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EnableRotation = None
        self._Frequency = None
        self._LatestRotateTime = None
        self._NextRotateBeginTime = None
        self._RequestId = None

    @property
    def EnableRotation(self):
        r"""<p>是否允许轮转，true表示开启轮转，false表示禁止轮转。</p>
        :rtype: bool
        """
        return self._EnableRotation

    @EnableRotation.setter
    def EnableRotation(self, EnableRotation):
        self._EnableRotation = EnableRotation

    @property
    def Frequency(self):
        r"""<p>凭据配置的轮转周期。云产品凭据和访问密钥凭据以天为单位。</p>
        :rtype: int
        """
        return self._Frequency

    @Frequency.setter
    def Frequency(self, Frequency):
        self._Frequency = Frequency

    @property
    def LatestRotateTime(self):
        r"""<p>最近一次轮转的时间，显式可见的时间字符串，格式 2006-01-02 15:04:05。</p>
        :rtype: str
        """
        return self._LatestRotateTime

    @LatestRotateTime.setter
    def LatestRotateTime(self, LatestRotateTime):
        self._LatestRotateTime = LatestRotateTime

    @property
    def NextRotateBeginTime(self):
        r"""<p>下一次开始轮转的时间，显式可见的时间字符串，格式 2006-01-02 15:04:05。</p>
        :rtype: str
        """
        return self._NextRotateBeginTime

    @NextRotateBeginTime.setter
    def NextRotateBeginTime(self, NextRotateBeginTime):
        self._NextRotateBeginTime = NextRotateBeginTime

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
        self._EnableRotation = params.get("EnableRotation")
        self._Frequency = params.get("Frequency")
        self._LatestRotateTime = params.get("LatestRotateTime")
        self._NextRotateBeginTime = params.get("NextRotateBeginTime")
        self._RequestId = params.get("RequestId")


class DescribeRotationHistoryRequest(AbstractModel):
    r"""DescribeRotationHistory请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定需要获取凭据轮转历史的凭据名称。</p>
        :type SecretName: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定需要获取凭据轮转历史的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRotationHistoryResponse(AbstractModel):
    r"""DescribeRotationHistory返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VersionIDs: <p>版本号列表</p>
        :type VersionIDs: list of str
        :param _TotalCount: <p>版本号个数，可以给用户展示的版本号个数上限为10个。</p>
        :type TotalCount: int
        :param _AccountInfoList: <p>凭据对应账号相关信息</p><p>云产品凭据可返回当前、上一及历史轮转版本对应的账号信息。个别版本的账号信息获取失败时可能被跳过；无账号信息时该字段可能不返回。该列表与 VersionIDs 的数量不一定相同。</p>
        :type AccountInfoList: list of SecretAccountInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VersionIDs = None
        self._TotalCount = None
        self._AccountInfoList = None
        self._RequestId = None

    @property
    def VersionIDs(self):
        r"""<p>版本号列表</p>
        :rtype: list of str
        """
        return self._VersionIDs

    @VersionIDs.setter
    def VersionIDs(self, VersionIDs):
        self._VersionIDs = VersionIDs

    @property
    def TotalCount(self):
        r"""<p>版本号个数，可以给用户展示的版本号个数上限为10个。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def AccountInfoList(self):
        r"""<p>凭据对应账号相关信息</p><p>云产品凭据可返回当前、上一及历史轮转版本对应的账号信息。个别版本的账号信息获取失败时可能被跳过；无账号信息时该字段可能不返回。该列表与 VersionIDs 的数量不一定相同。</p>
        :rtype: list of SecretAccountInfo
        """
        return self._AccountInfoList

    @AccountInfoList.setter
    def AccountInfoList(self, AccountInfoList):
        self._AccountInfoList = AccountInfoList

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
        self._VersionIDs = params.get("VersionIDs")
        self._TotalCount = params.get("TotalCount")
        if params.get("AccountInfoList") is not None:
            self._AccountInfoList = []
            for item in params.get("AccountInfoList"):
                obj = SecretAccountInfo()
                obj._deserialize(item)
                self._AccountInfoList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeSecretRequest(AbstractModel):
    r"""DescribeSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定需要获取凭据详细信息的凭据名称。</p>
        :type SecretName: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的凭据；查询其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定需要获取凭据详细信息的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的凭据；查询其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSecretResponse(AbstractModel):
    r"""DescribeSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称。</p>
        :type SecretName: str
        :param _Description: <p>凭据描述信息。</p>
        :type Description: str
        :param _KmsKeyId: <p>用于加密的KMS CMK ID。</p>
        :type KmsKeyId: str
        :param _CreateUin: <p>创建者UIN。</p>
        :type CreateUin: int
        :param _Status: <p>凭据状态：Enabled、Disabled、PendingDelete, Creating, Failed。</p>
        :type Status: str
        :param _DeleteTime: <p>删除日期，unix 时间戳，非计划删除状态的凭据为0。</p>
        :type DeleteTime: int
        :param _CreateTime: <p>创建日期。</p>
        :type CreateTime: int
        :param _SecretType: <p>0 --  用户自定义凭据类型；1 -- 数据库凭据类型；2 -- SSH密钥对凭据类型；3 -- 云API密钥（AKSK）凭据类型（使用此功能需要联系云助手单独开启白名单）；4 -- Redis类型凭据。</p>
        :type SecretType: int
        :param _ProductName: <p>云产品名称。</p>
        :type ProductName: str
        :param _ResourceID: <p>云产品实例ID。</p>
        :type ResourceID: str
        :param _RotationStatus: <p>是否开启轮转：True -- 开启轮转；False -- 关闭轮转。</p>
        :type RotationStatus: bool
        :param _RotationFrequency: <p>轮转周期，默认以天为单位。</p>
        :type RotationFrequency: int
        :param _ResourceName: <p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对凭据的名称。</p>
        :type ResourceName: str
        :param _ProjectID: <p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对所属的项目ID。</p>
        :type ProjectID: int
        :param _AssociatedInstanceIDs: <p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对所关联的CVM实例ID。</p>
        :type AssociatedInstanceIDs: list of str
        :param _TargetUin: <p>当凭据类型为云API密钥对凭据时，此字段有效，用于表示此云API密钥对所属的用户UIN。</p>
        :type TargetUin: int
        :param _AdditionalConfig: <p>凭据额外配置</p>
        :type AdditionalConfig: str
        :param _EncryptType: <p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥加密</li><li>1： 软密钥加密</li></ul><p>默认值：0</p>
        :type EncryptType: int
        :param _EncryptSwitching: <p>凭据更新状态</p>
        :type EncryptSwitching: bool
        :param _CreateUinString: <p>创建者 uin 字符串</p>
        :type CreateUinString: str
        :param _TargetUinString: <p>所属用户UIN 字符串</p>
        :type TargetUinString: str
        :param _AccountInfoList: <p>对应云产品的账号信息</p>
        :type AccountInfoList: list of SecretAccountInfo
        :param _NextRotationTime: <p>下次轮转日期。</p><p>参数格式：YYYY-MM-DD</p><p>开启轮转且可计算下次轮转日期时返回。</p>
        :type NextRotationTime: str
        :param _Owner: <p>凭据所属账号信息。</p><p>账号名称无法获取时可能为空。</p>
        :type Owner: :class:`tencentcloud.ssm.v20190923.models.SecretAccount`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._Description = None
        self._KmsKeyId = None
        self._CreateUin = None
        self._Status = None
        self._DeleteTime = None
        self._CreateTime = None
        self._SecretType = None
        self._ProductName = None
        self._ResourceID = None
        self._RotationStatus = None
        self._RotationFrequency = None
        self._ResourceName = None
        self._ProjectID = None
        self._AssociatedInstanceIDs = None
        self._TargetUin = None
        self._AdditionalConfig = None
        self._EncryptType = None
        self._EncryptSwitching = None
        self._CreateUinString = None
        self._TargetUinString = None
        self._AccountInfoList = None
        self._NextRotationTime = None
        self._Owner = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def Description(self):
        r"""<p>凭据描述信息。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>用于加密的KMS CMK ID。</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def CreateUin(self):
        r"""<p>创建者UIN。</p>
        :rtype: int
        """
        return self._CreateUin

    @CreateUin.setter
    def CreateUin(self, CreateUin):
        self._CreateUin = CreateUin

    @property
    def Status(self):
        r"""<p>凭据状态：Enabled、Disabled、PendingDelete, Creating, Failed。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def DeleteTime(self):
        r"""<p>删除日期，unix 时间戳，非计划删除状态的凭据为0。</p>
        :rtype: int
        """
        return self._DeleteTime

    @DeleteTime.setter
    def DeleteTime(self, DeleteTime):
        self._DeleteTime = DeleteTime

    @property
    def CreateTime(self):
        r"""<p>创建日期。</p>
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def SecretType(self):
        r"""<p>0 --  用户自定义凭据类型；1 -- 数据库凭据类型；2 -- SSH密钥对凭据类型；3 -- 云API密钥（AKSK）凭据类型（使用此功能需要联系云助手单独开启白名单）；4 -- Redis类型凭据。</p>
        :rtype: int
        """
        return self._SecretType

    @SecretType.setter
    def SecretType(self, SecretType):
        self._SecretType = SecretType

    @property
    def ProductName(self):
        r"""<p>云产品名称。</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def ResourceID(self):
        r"""<p>云产品实例ID。</p>
        :rtype: str
        """
        return self._ResourceID

    @ResourceID.setter
    def ResourceID(self, ResourceID):
        self._ResourceID = ResourceID

    @property
    def RotationStatus(self):
        r"""<p>是否开启轮转：True -- 开启轮转；False -- 关闭轮转。</p>
        :rtype: bool
        """
        return self._RotationStatus

    @RotationStatus.setter
    def RotationStatus(self, RotationStatus):
        self._RotationStatus = RotationStatus

    @property
    def RotationFrequency(self):
        r"""<p>轮转周期，默认以天为单位。</p>
        :rtype: int
        """
        return self._RotationFrequency

    @RotationFrequency.setter
    def RotationFrequency(self, RotationFrequency):
        self._RotationFrequency = RotationFrequency

    @property
    def ResourceName(self):
        r"""<p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对凭据的名称。</p>
        :rtype: str
        """
        return self._ResourceName

    @ResourceName.setter
    def ResourceName(self, ResourceName):
        self._ResourceName = ResourceName

    @property
    def ProjectID(self):
        r"""<p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对所属的项目ID。</p>
        :rtype: int
        """
        return self._ProjectID

    @ProjectID.setter
    def ProjectID(self, ProjectID):
        self._ProjectID = ProjectID

    @property
    def AssociatedInstanceIDs(self):
        r"""<p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对所关联的CVM实例ID。</p>
        :rtype: list of str
        """
        return self._AssociatedInstanceIDs

    @AssociatedInstanceIDs.setter
    def AssociatedInstanceIDs(self, AssociatedInstanceIDs):
        self._AssociatedInstanceIDs = AssociatedInstanceIDs

    @property
    def TargetUin(self):
        r"""<p>当凭据类型为云API密钥对凭据时，此字段有效，用于表示此云API密钥对所属的用户UIN。</p>
        :rtype: int
        """
        return self._TargetUin

    @TargetUin.setter
    def TargetUin(self, TargetUin):
        self._TargetUin = TargetUin

    @property
    def AdditionalConfig(self):
        r"""<p>凭据额外配置</p>
        :rtype: str
        """
        return self._AdditionalConfig

    @AdditionalConfig.setter
    def AdditionalConfig(self, AdditionalConfig):
        self._AdditionalConfig = AdditionalConfig

    @property
    def EncryptType(self):
        r"""<p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥加密</li><li>1： 软密钥加密</li></ul><p>默认值：0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType

    @property
    def EncryptSwitching(self):
        r"""<p>凭据更新状态</p>
        :rtype: bool
        """
        return self._EncryptSwitching

    @EncryptSwitching.setter
    def EncryptSwitching(self, EncryptSwitching):
        self._EncryptSwitching = EncryptSwitching

    @property
    def CreateUinString(self):
        r"""<p>创建者 uin 字符串</p>
        :rtype: str
        """
        return self._CreateUinString

    @CreateUinString.setter
    def CreateUinString(self, CreateUinString):
        self._CreateUinString = CreateUinString

    @property
    def TargetUinString(self):
        r"""<p>所属用户UIN 字符串</p>
        :rtype: str
        """
        return self._TargetUinString

    @TargetUinString.setter
    def TargetUinString(self, TargetUinString):
        self._TargetUinString = TargetUinString

    @property
    def AccountInfoList(self):
        r"""<p>对应云产品的账号信息</p>
        :rtype: list of SecretAccountInfo
        """
        return self._AccountInfoList

    @AccountInfoList.setter
    def AccountInfoList(self, AccountInfoList):
        self._AccountInfoList = AccountInfoList

    @property
    def NextRotationTime(self):
        r"""<p>下次轮转日期。</p><p>参数格式：YYYY-MM-DD</p><p>开启轮转且可计算下次轮转日期时返回。</p>
        :rtype: str
        """
        return self._NextRotationTime

    @NextRotationTime.setter
    def NextRotationTime(self, NextRotationTime):
        self._NextRotationTime = NextRotationTime

    @property
    def Owner(self):
        r"""<p>凭据所属账号信息。</p><p>账号名称无法获取时可能为空。</p>
        :rtype: :class:`tencentcloud.ssm.v20190923.models.SecretAccount`
        """
        return self._Owner

    @Owner.setter
    def Owner(self, Owner):
        self._Owner = Owner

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
        self._SecretName = params.get("SecretName")
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        self._CreateUin = params.get("CreateUin")
        self._Status = params.get("Status")
        self._DeleteTime = params.get("DeleteTime")
        self._CreateTime = params.get("CreateTime")
        self._SecretType = params.get("SecretType")
        self._ProductName = params.get("ProductName")
        self._ResourceID = params.get("ResourceID")
        self._RotationStatus = params.get("RotationStatus")
        self._RotationFrequency = params.get("RotationFrequency")
        self._ResourceName = params.get("ResourceName")
        self._ProjectID = params.get("ProjectID")
        self._AssociatedInstanceIDs = params.get("AssociatedInstanceIDs")
        self._TargetUin = params.get("TargetUin")
        self._AdditionalConfig = params.get("AdditionalConfig")
        self._EncryptType = params.get("EncryptType")
        self._EncryptSwitching = params.get("EncryptSwitching")
        self._CreateUinString = params.get("CreateUinString")
        self._TargetUinString = params.get("TargetUinString")
        if params.get("AccountInfoList") is not None:
            self._AccountInfoList = []
            for item in params.get("AccountInfoList"):
                obj = SecretAccountInfo()
                obj._deserialize(item)
                self._AccountInfoList.append(obj)
        self._NextRotationTime = params.get("NextRotationTime")
        if params.get("Owner") is not None:
            self._Owner = SecretAccount()
            self._Owner._deserialize(params.get("Owner"))
        self._RequestId = params.get("RequestId")


class DescribeSupportedProductsRequest(AbstractModel):
    r"""DescribeSupportedProducts请求参数结构体

    """


class DescribeSupportedProductsResponse(AbstractModel):
    r"""DescribeSupportedProducts返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Products: 支持的所有云产品列表。
每种云产品与凭据类型的对应关系如下：
当SecretType为1时，支持的云产品列表包括：Mysql、Tdsql-mysql、Tdsql_C_Mysql；
当SecretType为2时，支持的产品列表为：Cvm；
当SecretType为3时，支持的产品列表为：Cam（此功能的使用需要联系云助手单独开始白名单）；
当SecretType为4时，支持的产品列表为：Redis。
        :type Products: list of str
        :param _TotalCount: 支持的产品个数
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Products = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Products(self):
        r"""支持的所有云产品列表。
每种云产品与凭据类型的对应关系如下：
当SecretType为1时，支持的云产品列表包括：Mysql、Tdsql-mysql、Tdsql_C_Mysql；
当SecretType为2时，支持的产品列表为：Cvm；
当SecretType为3时，支持的产品列表为：Cam（此功能的使用需要联系云助手单独开始白名单）；
当SecretType为4时，支持的产品列表为：Redis。
        :rtype: list of str
        """
        return self._Products

    @Products.setter
    def Products(self, Products):
        self._Products = Products

    @property
    def TotalCount(self):
        r"""支持的产品个数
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
        self._Products = params.get("Products")
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DisableSecretRequest(AbstractModel):
    r"""DisableSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定停用的凭据名称。</p>
        :type SecretName: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。指定其他账号时，停用该账号下的凭据。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定停用的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。指定其他账号时，停用该账号下的凭据。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DisableSecretResponse(AbstractModel):
    r"""DisableSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>停用的凭据名称。</p>
        :type SecretName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>停用的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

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
        self._SecretName = params.get("SecretName")
        self._RequestId = params.get("RequestId")


class EnableSecretRequest(AbstractModel):
    r"""EnableSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定启用凭据的名称。</p>
        :type SecretName: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。指定其他账号时，启用该账号下的凭据。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定启用凭据的名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。指定其他账号时，启用该账号下的凭据。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnableSecretResponse(AbstractModel):
    r"""EnableSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>启用的凭据名称。</p>
        :type SecretName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>启用的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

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
        self._SecretName = params.get("SecretName")
        self._RequestId = params.get("RequestId")


class GetRegionsRequest(AbstractModel):
    r"""GetRegions请求参数结构体

    """


class GetRegionsResponse(AbstractModel):
    r"""GetRegions返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Regions: region列表。
        :type Regions: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Regions = None
        self._RequestId = None

    @property
    def Regions(self):
        r"""region列表。
        :rtype: list of str
        """
        return self._Regions

    @Regions.setter
    def Regions(self, Regions):
        self._Regions = Regions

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
        self._Regions = params.get("Regions")
        self._RequestId = params.get("RequestId")


class GetSSHKeyPairValueRequest(AbstractModel):
    r"""GetSSHKeyPairValue请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称，此凭据只能为SSH密钥对凭据类型。</p><p>读取本人凭据时，SecretName 与 SSHKeyId 至少填写一项；读取其他账号分享的凭据时，必须填写 SecretName。两者同时填写时须对应同一凭据。</p>
        :type SecretName: str
        :param _SSHKeyId: <p>密钥对ID，是云服务器中密钥对的唯一标识。</p>
        :type SSHKeyId: str
        :param _SecretOwnerAppId: <p>凭据所属账号的 AppId。</p><p>默认值：0</p><p>读取其他账号分享的凭据时，填写分享方的 AppId，并同时传入 SecretName；需满足分享授权及相关账号关系要求。不传、传 0 或传入当前账号 AppId 时，读取当前账号的凭据。</p>
        :type SecretOwnerAppId: int
        """
        self._SecretName = None
        self._SSHKeyId = None
        self._SecretOwnerAppId = None

    @property
    def SecretName(self):
        r"""<p>凭据名称，此凭据只能为SSH密钥对凭据类型。</p><p>读取本人凭据时，SecretName 与 SSHKeyId 至少填写一项；读取其他账号分享的凭据时，必须填写 SecretName。两者同时填写时须对应同一凭据。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def SSHKeyId(self):
        r"""<p>密钥对ID，是云服务器中密钥对的唯一标识。</p>
        :rtype: str
        """
        return self._SSHKeyId

    @SSHKeyId.setter
    def SSHKeyId(self, SSHKeyId):
        self._SSHKeyId = SSHKeyId

    @property
    def SecretOwnerAppId(self):
        r"""<p>凭据所属账号的 AppId。</p><p>默认值：0</p><p>读取其他账号分享的凭据时，填写分享方的 AppId，并同时传入 SecretName；需满足分享授权及相关账号关系要求。不传、传 0 或传入当前账号 AppId 时，读取当前账号的凭据。</p>
        :rtype: int
        """
        return self._SecretOwnerAppId

    @SecretOwnerAppId.setter
    def SecretOwnerAppId(self, SecretOwnerAppId):
        self._SecretOwnerAppId = SecretOwnerAppId


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._SSHKeyId = params.get("SSHKeyId")
        self._SecretOwnerAppId = params.get("SecretOwnerAppId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetSSHKeyPairValueResponse(AbstractModel):
    r"""GetSSHKeyPairValue返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SSHKeyID: <p>SSH密钥对ID。</p>
        :type SSHKeyID: str
        :param _PublicKey: <p>公钥明文，使用base64编码。</p>
        :type PublicKey: str
        :param _PrivateKey: <p>私钥明文，使用base64编码</p>
        :type PrivateKey: str
        :param _ProjectID: <p>此密钥对所属的项目ID。</p>
        :type ProjectID: int
        :param _SSHKeyDescription: <p>SSH密钥对的描述信息。<br>用户可以在CVM侧控制台对密钥对的描述信息进行修改。</p>
        :type SSHKeyDescription: str
        :param _SSHKeyName: <p>SSH密钥对的名称。<br>用户可以在CVM侧控制台对密钥对的名称进行修改。</p>
        :type SSHKeyName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SSHKeyID = None
        self._PublicKey = None
        self._PrivateKey = None
        self._ProjectID = None
        self._SSHKeyDescription = None
        self._SSHKeyName = None
        self._RequestId = None

    @property
    def SSHKeyID(self):
        r"""<p>SSH密钥对ID。</p>
        :rtype: str
        """
        return self._SSHKeyID

    @SSHKeyID.setter
    def SSHKeyID(self, SSHKeyID):
        self._SSHKeyID = SSHKeyID

    @property
    def PublicKey(self):
        r"""<p>公钥明文，使用base64编码。</p>
        :rtype: str
        """
        return self._PublicKey

    @PublicKey.setter
    def PublicKey(self, PublicKey):
        self._PublicKey = PublicKey

    @property
    def PrivateKey(self):
        r"""<p>私钥明文，使用base64编码</p>
        :rtype: str
        """
        return self._PrivateKey

    @PrivateKey.setter
    def PrivateKey(self, PrivateKey):
        self._PrivateKey = PrivateKey

    @property
    def ProjectID(self):
        r"""<p>此密钥对所属的项目ID。</p>
        :rtype: int
        """
        return self._ProjectID

    @ProjectID.setter
    def ProjectID(self, ProjectID):
        self._ProjectID = ProjectID

    @property
    def SSHKeyDescription(self):
        r"""<p>SSH密钥对的描述信息。<br>用户可以在CVM侧控制台对密钥对的描述信息进行修改。</p>
        :rtype: str
        """
        return self._SSHKeyDescription

    @SSHKeyDescription.setter
    def SSHKeyDescription(self, SSHKeyDescription):
        self._SSHKeyDescription = SSHKeyDescription

    @property
    def SSHKeyName(self):
        r"""<p>SSH密钥对的名称。<br>用户可以在CVM侧控制台对密钥对的名称进行修改。</p>
        :rtype: str
        """
        return self._SSHKeyName

    @SSHKeyName.setter
    def SSHKeyName(self, SSHKeyName):
        self._SSHKeyName = SSHKeyName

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
        self._SSHKeyID = params.get("SSHKeyID")
        self._PublicKey = params.get("PublicKey")
        self._PrivateKey = params.get("PrivateKey")
        self._ProjectID = params.get("ProjectID")
        self._SSHKeyDescription = params.get("SSHKeyDescription")
        self._SSHKeyName = params.get("SSHKeyName")
        self._RequestId = params.get("RequestId")


class GetSecretValueRequest(AbstractModel):
    r"""GetSecretValue请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定凭据的名称。</p>
        :type SecretName: str
        :param _VersionId: <p>指定要读取的凭据版本号。仅传 VersionId 时按该版本号精确读取；云产品及 Redis/MongoDB 凭据可通过 SSM_Current 读取当前版本。</p><p>入参限制：同时指定 VersionStage 时，两者必须指向同一版本，否则返回 ResourceNotFound。</p><p>自定义、云产品及 Redis/MongoDB 凭据在 VersionId 和 VersionStage 均未指定时，默认读取 Stage_Current 标签指向的版本；未设置该标签返回 InvalidParameterValue，不回退到 SSM_Current。</p>
        :type VersionId: str
        :param _EncryptionPublicKey: <p>用于加密返回凭据值的 PEM 格式公钥，支持 RSA 2048 和 SM2。未指定时，凭据值按原有方式返回。</p>
        :type EncryptionPublicKey: str
        :param _EncryptionAlgorithm: <p>非对称加密算法，仅在指定 EncryptionPublicKey 时生效。支持 SM2、SM2_C1C3C2_ASN1、RSAES_PKCS1_V1_5、RSAES_OAEP_SHA_1、RSAES_OAEP_SHA_256，默认值为 SM2。</p>
        :type EncryptionAlgorithm: str
        :param _VersionStage: <p>用于选择凭据版本的标签。支持自定义、云产品及 Redis/MongoDB 凭据。</p><p>枚举值：</p><ul><li>Stage_Current： 读取用户设置的当前版本标签所绑定的版本。标签不会自动设置，也不会跟随账号迁移。</li></ul><p>仅支持 Stage_Current，大小写敏感。仅传标签时按绑定关系取值；与 VersionId 同时传入时必须指向同一版本。两者均不传时默认解析 Stage_Current，未设置该标签返回 InvalidParameterValue。</p>
        :type VersionStage: str
        """
        self._SecretName = None
        self._VersionId = None
        self._EncryptionPublicKey = None
        self._EncryptionAlgorithm = None
        self._VersionStage = None

    @property
    def SecretName(self):
        r"""<p>指定凭据的名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>指定要读取的凭据版本号。仅传 VersionId 时按该版本号精确读取；云产品及 Redis/MongoDB 凭据可通过 SSM_Current 读取当前版本。</p><p>入参限制：同时指定 VersionStage 时，两者必须指向同一版本，否则返回 ResourceNotFound。</p><p>自定义、云产品及 Redis/MongoDB 凭据在 VersionId 和 VersionStage 均未指定时，默认读取 Stage_Current 标签指向的版本；未设置该标签返回 InvalidParameterValue，不回退到 SSM_Current。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def EncryptionPublicKey(self):
        r"""<p>用于加密返回凭据值的 PEM 格式公钥，支持 RSA 2048 和 SM2。未指定时，凭据值按原有方式返回。</p>
        :rtype: str
        """
        return self._EncryptionPublicKey

    @EncryptionPublicKey.setter
    def EncryptionPublicKey(self, EncryptionPublicKey):
        self._EncryptionPublicKey = EncryptionPublicKey

    @property
    def EncryptionAlgorithm(self):
        r"""<p>非对称加密算法，仅在指定 EncryptionPublicKey 时生效。支持 SM2、SM2_C1C3C2_ASN1、RSAES_PKCS1_V1_5、RSAES_OAEP_SHA_1、RSAES_OAEP_SHA_256，默认值为 SM2。</p>
        :rtype: str
        """
        return self._EncryptionAlgorithm

    @EncryptionAlgorithm.setter
    def EncryptionAlgorithm(self, EncryptionAlgorithm):
        self._EncryptionAlgorithm = EncryptionAlgorithm

    @property
    def VersionStage(self):
        r"""<p>用于选择凭据版本的标签。支持自定义、云产品及 Redis/MongoDB 凭据。</p><p>枚举值：</p><ul><li>Stage_Current： 读取用户设置的当前版本标签所绑定的版本。标签不会自动设置，也不会跟随账号迁移。</li></ul><p>仅支持 Stage_Current，大小写敏感。仅传标签时按绑定关系取值；与 VersionId 同时传入时必须指向同一版本。两者均不传时默认解析 Stage_Current，未设置该标签返回 InvalidParameterValue。</p>
        :rtype: str
        """
        return self._VersionStage

    @VersionStage.setter
    def VersionStage(self, VersionStage):
        self._VersionStage = VersionStage


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._EncryptionPublicKey = params.get("EncryptionPublicKey")
        self._EncryptionAlgorithm = params.get("EncryptionAlgorithm")
        self._VersionStage = params.get("VersionStage")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetSecretValueResponse(AbstractModel):
    r"""GetSecretValue返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据的名称。</p>
        :type SecretName: str
        :param _VersionId: <p>该凭据对应的版本号。</p>
        :type VersionId: str
        :param _SecretBinary: <p>在创建凭据(CreateSecret)时，如果指定的是二进制数据，则该字段为返回结果，并且使用base64进行编码，应用方需要进行base64解码后获取原始数据。<br>SecretBinary和SecretString只有一个不为空。</p>
        :type SecretBinary: str
        :param _SecretString: <p>在创建凭据(CreateSecret)时，如果指定的是普通文本数据，则该字段为返回结果。<br>SecretBinary和SecretString只有一个不为空。</p>
        :type SecretString: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._SecretBinary = None
        self._SecretString = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>凭据的名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>该凭据对应的版本号。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def SecretBinary(self):
        r"""<p>在创建凭据(CreateSecret)时，如果指定的是二进制数据，则该字段为返回结果，并且使用base64进行编码，应用方需要进行base64解码后获取原始数据。<br>SecretBinary和SecretString只有一个不为空。</p>
        :rtype: str
        """
        return self._SecretBinary

    @SecretBinary.setter
    def SecretBinary(self, SecretBinary):
        self._SecretBinary = SecretBinary

    @property
    def SecretString(self):
        r"""<p>在创建凭据(CreateSecret)时，如果指定的是普通文本数据，则该字段为返回结果。<br>SecretBinary和SecretString只有一个不为空。</p>
        :rtype: str
        """
        return self._SecretString

    @SecretString.setter
    def SecretString(self, SecretString):
        self._SecretString = SecretString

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._SecretBinary = params.get("SecretBinary")
        self._SecretString = params.get("SecretString")
        self._RequestId = params.get("RequestId")


class GetServiceStatusRequest(AbstractModel):
    r"""GetServiceStatus请求参数结构体

    """


class GetServiceStatusResponse(AbstractModel):
    r"""GetServiceStatus返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ServiceEnabled: <p>true表示服务已开通，false 表示服务尚未开通。</p>
        :type ServiceEnabled: bool
        :param _InvalidType: <p>服务不可用类型： 0-未购买，1-正常， 2-欠费停服， 3-资源释放。</p>
        :type InvalidType: int
        :param _AccessKeyEscrowEnabled: <p>true表示用户已经可以使用密钥安全托管功能，<br>false表示用户暂时不能使用密钥安全托管功能。</p>
        :type AccessKeyEscrowEnabled: bool
        :param _ExpireTime: <p>过期时间</p>
        :type ExpireTime: str
        :param _QPSLimit: <p>计算性能限制</p>
        :type QPSLimit: int
        :param _SecretLimit: <p>凭据个数限制</p>
        :type SecretLimit: int
        :param _PayModel: <p>付费模式</p>
        :type PayModel: str
        :param _RenewFlag: <p>自动续费标识，0:手动续费 1:自动续费 2:到期不续</p>
        :type RenewFlag: int
        :param _ResourceId: <p>资源id</p>
        :type ResourceId: str
        :param _TotalCount: <p>已托管凭据个数</p>
        :type TotalCount: int
        :param _ResourceRegion: <p>预付费购买 SSM 资源的地域 ID</p>
        :type ResourceRegion: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ServiceEnabled = None
        self._InvalidType = None
        self._AccessKeyEscrowEnabled = None
        self._ExpireTime = None
        self._QPSLimit = None
        self._SecretLimit = None
        self._PayModel = None
        self._RenewFlag = None
        self._ResourceId = None
        self._TotalCount = None
        self._ResourceRegion = None
        self._RequestId = None

    @property
    def ServiceEnabled(self):
        r"""<p>true表示服务已开通，false 表示服务尚未开通。</p>
        :rtype: bool
        """
        return self._ServiceEnabled

    @ServiceEnabled.setter
    def ServiceEnabled(self, ServiceEnabled):
        self._ServiceEnabled = ServiceEnabled

    @property
    def InvalidType(self):
        r"""<p>服务不可用类型： 0-未购买，1-正常， 2-欠费停服， 3-资源释放。</p>
        :rtype: int
        """
        return self._InvalidType

    @InvalidType.setter
    def InvalidType(self, InvalidType):
        self._InvalidType = InvalidType

    @property
    def AccessKeyEscrowEnabled(self):
        r"""<p>true表示用户已经可以使用密钥安全托管功能，<br>false表示用户暂时不能使用密钥安全托管功能。</p>
        :rtype: bool
        """
        return self._AccessKeyEscrowEnabled

    @AccessKeyEscrowEnabled.setter
    def AccessKeyEscrowEnabled(self, AccessKeyEscrowEnabled):
        self._AccessKeyEscrowEnabled = AccessKeyEscrowEnabled

    @property
    def ExpireTime(self):
        r"""<p>过期时间</p>
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def QPSLimit(self):
        r"""<p>计算性能限制</p>
        :rtype: int
        """
        return self._QPSLimit

    @QPSLimit.setter
    def QPSLimit(self, QPSLimit):
        self._QPSLimit = QPSLimit

    @property
    def SecretLimit(self):
        r"""<p>凭据个数限制</p>
        :rtype: int
        """
        return self._SecretLimit

    @SecretLimit.setter
    def SecretLimit(self, SecretLimit):
        self._SecretLimit = SecretLimit

    @property
    def PayModel(self):
        r"""<p>付费模式</p>
        :rtype: str
        """
        return self._PayModel

    @PayModel.setter
    def PayModel(self, PayModel):
        self._PayModel = PayModel

    @property
    def RenewFlag(self):
        r"""<p>自动续费标识，0:手动续费 1:自动续费 2:到期不续</p>
        :rtype: int
        """
        return self._RenewFlag

    @RenewFlag.setter
    def RenewFlag(self, RenewFlag):
        self._RenewFlag = RenewFlag

    @property
    def ResourceId(self):
        r"""<p>资源id</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def TotalCount(self):
        r"""<p>已托管凭据个数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ResourceRegion(self):
        r"""<p>预付费购买 SSM 资源的地域 ID</p>
        :rtype: int
        """
        return self._ResourceRegion

    @ResourceRegion.setter
    def ResourceRegion(self, ResourceRegion):
        self._ResourceRegion = ResourceRegion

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
        self._ServiceEnabled = params.get("ServiceEnabled")
        self._InvalidType = params.get("InvalidType")
        self._AccessKeyEscrowEnabled = params.get("AccessKeyEscrowEnabled")
        self._ExpireTime = params.get("ExpireTime")
        self._QPSLimit = params.get("QPSLimit")
        self._SecretLimit = params.get("SecretLimit")
        self._PayModel = params.get("PayModel")
        self._RenewFlag = params.get("RenewFlag")
        self._ResourceId = params.get("ResourceId")
        self._TotalCount = params.get("TotalCount")
        self._ResourceRegion = params.get("ResourceRegion")
        self._RequestId = params.get("RequestId")


class ListSecretVersionIdsRequest(AbstractModel):
    r"""ListSecretVersionIds请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称</p>
        :type SecretName: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的凭据；查询其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>凭据名称</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，查询当前账号的凭据；查询其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListSecretVersionIdsResponse(AbstractModel):
    r"""ListSecretVersionIds返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称。</p>
        :type SecretName: str
        :param _Versions: <p>凭据版本信息列表，包含版本号、创建时间及支持类型的版本标签。</p><p>自定义、云产品及 Redis/MongoDB 凭据的每个版本返回 VersionStages，用于查看 Stage_Current 的绑定。仅返回 Stage_Current。</p>
        :type Versions: list of VersionInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._Versions = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def Versions(self):
        r"""<p>凭据版本信息列表，包含版本号、创建时间及支持类型的版本标签。</p><p>自定义、云产品及 Redis/MongoDB 凭据的每个版本返回 VersionStages，用于查看 Stage_Current 的绑定。仅返回 Stage_Current。</p>
        :rtype: list of VersionInfo
        """
        return self._Versions

    @Versions.setter
    def Versions(self, Versions):
        self._Versions = Versions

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
        self._SecretName = params.get("SecretName")
        if params.get("Versions") is not None:
            self._Versions = []
            for item in params.get("Versions"):
                obj = VersionInfo()
                obj._deserialize(item)
                self._Versions.append(obj)
        self._RequestId = params.get("RequestId")


class ListSecretsRequest(AbstractModel):
    r"""ListSecrets请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>查询列表的起始位置，以0开始，不设置默认为0。</p>
        :type Offset: int
        :param _Limit: <p>单次查询返回的最大数量。不传或传 0 时使用默认值 10。</p><p>当 OwnerUinList 包含其他账号时，最大值为 100，超过 100 返回 InvalidParameterValue。</p>
        :type Limit: int
        :param _OrderType: <p>根据创建时间的排序方式，0或者不设置则使用降序排序， 1 表示升序排序。</p>
        :type OrderType: int
        :param _State: <p>根据凭据状态进行过滤。<br>默认为0表示查询全部。<br>1 --  表示查询Enabled 凭据列表。<br>2 --  表示查询Disabled 凭据列表。<br>3 --  表示查询PendingDelete 凭据列表。<br>4 --  表示PendingCreate。<br>5 --  表示CreateFailed。<br>其中状态PendingCreate和CreateFailed只有在SecretType为云产品凭据时生效</p>
        :type State: int
        :param _SearchSecretName: <p>根据凭据名称进行过滤，为空表示不过滤。</p>
        :type SearchSecretName: str
        :param _TagFilters: <p>标签过滤条件。</p>
        :type TagFilters: list of TagFilter
        :param _SecretType: <p>0  -- 表示用户自定义凭据，默认为0。<br>1  -- 表示用户云产品凭据。<br>2 -- 表示SSH密钥对凭据。<br>3 -- 表示云API密钥对凭据。</p>
        :type SecretType: int
        :param _ProductName: <p>此参数仅在SecretType参数值为1时生效，<br>当SecretType值为1时：<br>如果ProductName值为空，则表示查询所有类型的云产品凭据；<br>如果ProductName值为某个指定的云产品值如Mysql时，则表示查询Mysql数据库凭据；<br>如果ProductName值为多个云产品值，如：Mysql,Tdsql-mysql,Tdsql_C_Mysql（多个值以英文逗号,分隔开）则表示查询三种云产品类型的凭据；<br>支持的云产品列表请通过接口：DescribeSupportedProducts进行查询。</p>
        :type ProductName: str
        :param _EncryptType: <p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥加密</li><li>1： 软密钥加密</li></ul><p>默认值：0</p>
        :type EncryptType: int
        :param _InstanceID: <p>云产品实例 ID</p>
        :type InstanceID: str
        :param _OwnerUinList: <p>指定需要查询的凭据所属账号主账号 UIN 列表。不传或传空列表时，仅查询当前账号的凭据。传入其他账号时，仅查询列表中指定账号的凭据；如需同时查询当前账号，须在列表中显式包含当前账号 UIN。</p><p>入参限制：每项为有效的数字 UIN 字符串，列表最多 100 项，重复项也计入数量限制。查询其他账号须具备相应的多账号管理权限。</p>
        :type OwnerUinList: list of str
        """
        self._Offset = None
        self._Limit = None
        self._OrderType = None
        self._State = None
        self._SearchSecretName = None
        self._TagFilters = None
        self._SecretType = None
        self._ProductName = None
        self._EncryptType = None
        self._InstanceID = None
        self._OwnerUinList = None

    @property
    def Offset(self):
        r"""<p>查询列表的起始位置，以0开始，不设置默认为0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>单次查询返回的最大数量。不传或传 0 时使用默认值 10。</p><p>当 OwnerUinList 包含其他账号时，最大值为 100，超过 100 返回 InvalidParameterValue。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderType(self):
        r"""<p>根据创建时间的排序方式，0或者不设置则使用降序排序， 1 表示升序排序。</p>
        :rtype: int
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def State(self):
        r"""<p>根据凭据状态进行过滤。<br>默认为0表示查询全部。<br>1 --  表示查询Enabled 凭据列表。<br>2 --  表示查询Disabled 凭据列表。<br>3 --  表示查询PendingDelete 凭据列表。<br>4 --  表示PendingCreate。<br>5 --  表示CreateFailed。<br>其中状态PendingCreate和CreateFailed只有在SecretType为云产品凭据时生效</p>
        :rtype: int
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def SearchSecretName(self):
        r"""<p>根据凭据名称进行过滤，为空表示不过滤。</p>
        :rtype: str
        """
        return self._SearchSecretName

    @SearchSecretName.setter
    def SearchSecretName(self, SearchSecretName):
        self._SearchSecretName = SearchSecretName

    @property
    def TagFilters(self):
        r"""<p>标签过滤条件。</p>
        :rtype: list of TagFilter
        """
        return self._TagFilters

    @TagFilters.setter
    def TagFilters(self, TagFilters):
        self._TagFilters = TagFilters

    @property
    def SecretType(self):
        r"""<p>0  -- 表示用户自定义凭据，默认为0。<br>1  -- 表示用户云产品凭据。<br>2 -- 表示SSH密钥对凭据。<br>3 -- 表示云API密钥对凭据。</p>
        :rtype: int
        """
        return self._SecretType

    @SecretType.setter
    def SecretType(self, SecretType):
        self._SecretType = SecretType

    @property
    def ProductName(self):
        r"""<p>此参数仅在SecretType参数值为1时生效，<br>当SecretType值为1时：<br>如果ProductName值为空，则表示查询所有类型的云产品凭据；<br>如果ProductName值为某个指定的云产品值如Mysql时，则表示查询Mysql数据库凭据；<br>如果ProductName值为多个云产品值，如：Mysql,Tdsql-mysql,Tdsql_C_Mysql（多个值以英文逗号,分隔开）则表示查询三种云产品类型的凭据；<br>支持的云产品列表请通过接口：DescribeSupportedProducts进行查询。</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def EncryptType(self):
        r"""<p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥加密</li><li>1： 软密钥加密</li></ul><p>默认值：0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType

    @property
    def InstanceID(self):
        r"""<p>云产品实例 ID</p>
        :rtype: str
        """
        return self._InstanceID

    @InstanceID.setter
    def InstanceID(self, InstanceID):
        self._InstanceID = InstanceID

    @property
    def OwnerUinList(self):
        r"""<p>指定需要查询的凭据所属账号主账号 UIN 列表。不传或传空列表时，仅查询当前账号的凭据。传入其他账号时，仅查询列表中指定账号的凭据；如需同时查询当前账号，须在列表中显式包含当前账号 UIN。</p><p>入参限制：每项为有效的数字 UIN 字符串，列表最多 100 项，重复项也计入数量限制。查询其他账号须具备相应的多账号管理权限。</p>
        :rtype: list of str
        """
        return self._OwnerUinList

    @OwnerUinList.setter
    def OwnerUinList(self, OwnerUinList):
        self._OwnerUinList = OwnerUinList


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderType = params.get("OrderType")
        self._State = params.get("State")
        self._SearchSecretName = params.get("SearchSecretName")
        if params.get("TagFilters") is not None:
            self._TagFilters = []
            for item in params.get("TagFilters"):
                obj = TagFilter()
                obj._deserialize(item)
                self._TagFilters.append(obj)
        self._SecretType = params.get("SecretType")
        self._ProductName = params.get("ProductName")
        self._EncryptType = params.get("EncryptType")
        self._InstanceID = params.get("InstanceID")
        self._OwnerUinList = params.get("OwnerUinList")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListSecretsResponse(AbstractModel):
    r"""ListSecrets返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>根据State和SearchSecretName 筛选的凭据总数。</p>
        :type TotalCount: int
        :param _SecretMetadatas: <p>返回凭据信息列表。</p>
        :type SecretMetadatas: list of SecretMetadata
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._SecretMetadatas = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>根据State和SearchSecretName 筛选的凭据总数。</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def SecretMetadatas(self):
        r"""<p>返回凭据信息列表。</p>
        :rtype: list of SecretMetadata
        """
        return self._SecretMetadatas

    @SecretMetadatas.setter
    def SecretMetadatas(self, SecretMetadatas):
        self._SecretMetadatas = SecretMetadatas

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
        if params.get("SecretMetadatas") is not None:
            self._SecretMetadatas = []
            for item in params.get("SecretMetadatas"):
                obj = SecretMetadata()
                obj._deserialize(item)
                self._SecretMetadatas.append(obj)
        self._RequestId = params.get("RequestId")


class ProductPrivilegeUnit(AbstractModel):
    r"""凭据关联产品时被赋予的权限

    """

    def __init__(self):
        r"""
        :param _PrivilegeName: <p>权限名称。</p><p>权限名称，当前可选：<br>GlobalPrivileges<br>DatabasePrivileges<br>TablePrivileges<br>ColumnPrivileges</p><p>当权限为DatabasePrivileges时，必须通过参数Database指定数据库名；</p><p>当权限为TablePrivileges时，必须通过参数Database和TableName指定数据库名以及数据库中的表名；</p><p>当权限为ColumnPrivileges时，必须通过参数Database、TableName和ColumnName指定数据库、数据库中的表名以及表中的列名。</p>
        :type PrivilegeName: str
        :param _Privileges: 权限列表。
对于Mysql产品来说，可选权限值为：

1. GlobalPrivileges 中权限的可选值为："SELECT","INSERT","UPDATE","DELETE","CREATE", "PROCESS", "DROP","REFERENCES","INDEX","ALTER","SHOW DATABASES","CREATE TEMPORARY TABLES","LOCK TABLES","EXECUTE","CREATE VIEW","SHOW VIEW","CREATE ROUTINE","ALTER ROUTINE","EVENT","TRIGGER"。
注意，不传该参数表示清除该权限。

2. DatabasePrivileges 权限的可选值为："SELECT","INSERT","UPDATE","DELETE","CREATE", "DROP","REFERENCES","INDEX","ALTER","CREATE TEMPORARY TABLES","LOCK TABLES","EXECUTE","CREATE VIEW","SHOW VIEW","CREATE ROUTINE","ALTER ROUTINE","EVENT","TRIGGER"。
注意，不传该参数表示清除该权限。

3. TablePrivileges 权限的可选值为：权限的可选值为："SELECT","INSERT","UPDATE","DELETE","CREATE", "DROP","REFERENCES","INDEX","ALTER","CREATE VIEW","SHOW VIEW", "TRIGGER"。
注意，不传该参数表示清除该权限。

4. ColumnPrivileges 权限的可选值为："SELECT","INSERT","UPDATE","REFERENCES"。
注意，不传该参数表示清除该权限。
        :type Privileges: list of str
        :param _Database: 仅当PrivilegeName为DatabasePrivileges时这个值才有效。
        :type Database: str
        :param _TableName: 仅当PrivilegeName为TablePrivileges时这个值才有效，并且此时需要填充Database显式指明所在的数据库实例。
        :type TableName: str
        :param _ColumnName: 仅当PrivilegeName为ColumnPrivileges时这个值才生效，并且此时必须填充：
Database - 显式指明所在的数据库实例。
TableName - 显式指明所在表
        :type ColumnName: str
        :param _SchemaName: 仅当PrivilegeName为SchemaPrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :type SchemaName: str
        :param _SequenceName: 仅当PrivilegeName为SequencePrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :type SequenceName: str
        :param _ProcedureName: 仅当PrivilegeName为ProcedurePrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :type ProcedureName: str
        :param _TypeName: 仅当PrivilegeName为TypePrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :type TypeName: str
        :param _FunctionName: 仅当PrivilegeName为FunctionPrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :type FunctionName: str
        :param _ViewName: 仅当PrivilegeName为ViewPrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :type ViewName: str
        :param _MatviewName: 仅当PrivilegeName为MatviewPrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :type MatviewName: str
        """
        self._PrivilegeName = None
        self._Privileges = None
        self._Database = None
        self._TableName = None
        self._ColumnName = None
        self._SchemaName = None
        self._SequenceName = None
        self._ProcedureName = None
        self._TypeName = None
        self._FunctionName = None
        self._ViewName = None
        self._MatviewName = None

    @property
    def PrivilegeName(self):
        r"""<p>权限名称。</p><p>权限名称，当前可选：<br>GlobalPrivileges<br>DatabasePrivileges<br>TablePrivileges<br>ColumnPrivileges</p><p>当权限为DatabasePrivileges时，必须通过参数Database指定数据库名；</p><p>当权限为TablePrivileges时，必须通过参数Database和TableName指定数据库名以及数据库中的表名；</p><p>当权限为ColumnPrivileges时，必须通过参数Database、TableName和ColumnName指定数据库、数据库中的表名以及表中的列名。</p>
        :rtype: str
        """
        return self._PrivilegeName

    @PrivilegeName.setter
    def PrivilegeName(self, PrivilegeName):
        self._PrivilegeName = PrivilegeName

    @property
    def Privileges(self):
        r"""权限列表。
对于Mysql产品来说，可选权限值为：

1. GlobalPrivileges 中权限的可选值为："SELECT","INSERT","UPDATE","DELETE","CREATE", "PROCESS", "DROP","REFERENCES","INDEX","ALTER","SHOW DATABASES","CREATE TEMPORARY TABLES","LOCK TABLES","EXECUTE","CREATE VIEW","SHOW VIEW","CREATE ROUTINE","ALTER ROUTINE","EVENT","TRIGGER"。
注意，不传该参数表示清除该权限。

2. DatabasePrivileges 权限的可选值为："SELECT","INSERT","UPDATE","DELETE","CREATE", "DROP","REFERENCES","INDEX","ALTER","CREATE TEMPORARY TABLES","LOCK TABLES","EXECUTE","CREATE VIEW","SHOW VIEW","CREATE ROUTINE","ALTER ROUTINE","EVENT","TRIGGER"。
注意，不传该参数表示清除该权限。

3. TablePrivileges 权限的可选值为：权限的可选值为："SELECT","INSERT","UPDATE","DELETE","CREATE", "DROP","REFERENCES","INDEX","ALTER","CREATE VIEW","SHOW VIEW", "TRIGGER"。
注意，不传该参数表示清除该权限。

4. ColumnPrivileges 权限的可选值为："SELECT","INSERT","UPDATE","REFERENCES"。
注意，不传该参数表示清除该权限。
        :rtype: list of str
        """
        return self._Privileges

    @Privileges.setter
    def Privileges(self, Privileges):
        self._Privileges = Privileges

    @property
    def Database(self):
        r"""仅当PrivilegeName为DatabasePrivileges时这个值才有效。
        :rtype: str
        """
        return self._Database

    @Database.setter
    def Database(self, Database):
        self._Database = Database

    @property
    def TableName(self):
        r"""仅当PrivilegeName为TablePrivileges时这个值才有效，并且此时需要填充Database显式指明所在的数据库实例。
        :rtype: str
        """
        return self._TableName

    @TableName.setter
    def TableName(self, TableName):
        self._TableName = TableName

    @property
    def ColumnName(self):
        r"""仅当PrivilegeName为ColumnPrivileges时这个值才生效，并且此时必须填充：
Database - 显式指明所在的数据库实例。
TableName - 显式指明所在表
        :rtype: str
        """
        return self._ColumnName

    @ColumnName.setter
    def ColumnName(self, ColumnName):
        self._ColumnName = ColumnName

    @property
    def SchemaName(self):
        r"""仅当PrivilegeName为SchemaPrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :rtype: str
        """
        return self._SchemaName

    @SchemaName.setter
    def SchemaName(self, SchemaName):
        self._SchemaName = SchemaName

    @property
    def SequenceName(self):
        r"""仅当PrivilegeName为SequencePrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :rtype: str
        """
        return self._SequenceName

    @SequenceName.setter
    def SequenceName(self, SequenceName):
        self._SequenceName = SequenceName

    @property
    def ProcedureName(self):
        r"""仅当PrivilegeName为ProcedurePrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :rtype: str
        """
        return self._ProcedureName

    @ProcedureName.setter
    def ProcedureName(self, ProcedureName):
        self._ProcedureName = ProcedureName

    @property
    def TypeName(self):
        r"""仅当PrivilegeName为TypePrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :rtype: str
        """
        return self._TypeName

    @TypeName.setter
    def TypeName(self, TypeName):
        self._TypeName = TypeName

    @property
    def FunctionName(self):
        r"""仅当PrivilegeName为FunctionPrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :rtype: str
        """
        return self._FunctionName

    @FunctionName.setter
    def FunctionName(self, FunctionName):
        self._FunctionName = FunctionName

    @property
    def ViewName(self):
        r"""仅当PrivilegeName为ViewPrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :rtype: str
        """
        return self._ViewName

    @ViewName.setter
    def ViewName(self, ViewName):
        self._ViewName = ViewName

    @property
    def MatviewName(self):
        r"""仅当PrivilegeName为MatviewPrivileges时这个值才生效，并且此时必须填充：
目前仅postgresSQL需要
        :rtype: str
        """
        return self._MatviewName

    @MatviewName.setter
    def MatviewName(self, MatviewName):
        self._MatviewName = MatviewName


    def _deserialize(self, params):
        self._PrivilegeName = params.get("PrivilegeName")
        self._Privileges = params.get("Privileges")
        self._Database = params.get("Database")
        self._TableName = params.get("TableName")
        self._ColumnName = params.get("ColumnName")
        self._SchemaName = params.get("SchemaName")
        self._SequenceName = params.get("SequenceName")
        self._ProcedureName = params.get("ProcedureName")
        self._TypeName = params.get("TypeName")
        self._FunctionName = params.get("FunctionName")
        self._ViewName = params.get("ViewName")
        self._MatviewName = params.get("MatviewName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PutSecretValueRequest(AbstractModel):
    r"""PutSecretValue请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定需要增加版本的凭据名称。</p>
        :type SecretName: str
        :param _VersionId: <p>指定新增凭据版本的版本号。可选，未指定时由系统生成 UUID v4，并通过响应 VersionId 返回。</p><p>参数格式：最长64字节，使用字母、数字或 - _ . 的组合，并以字母或数字开头。</p><p>省略 VersionId 的每次调用都会生成新版本。需要识别同一版本或处理重试时，由调用方生成并复用 VersionId；已有版本号返回 ResourceInUse.VersionIdExists。</p>
        :type VersionId: str
        :param _SecretBinary: <p>二进制凭据信息，使用base64编码。<br>SecretBinary 和 SecretString 必须且只能设置一个。</p>
        :type SecretBinary: str
        :param _SecretString: <p>文本类型凭据信息明文（不需要进行base64编码），SecretBinary 和 SecretString 必须且只能设置一个。</p>
        :type SecretString: str
        :param _VersionStage: <p>为新增版本设置版本标签，仅支持 Stage_Current，大小写敏感。本接口仅支持自定义凭据。</p><p>入参限制：SecretString 和 SecretBinary 必须且只能指定一个非空值。</p>
        :type VersionStage: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。指定其他账号时，向该账号下的凭据新增版本。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._VersionId = None
        self._SecretBinary = None
        self._SecretString = None
        self._VersionStage = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定需要增加版本的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>指定新增凭据版本的版本号。可选，未指定时由系统生成 UUID v4，并通过响应 VersionId 返回。</p><p>参数格式：最长64字节，使用字母、数字或 - _ . 的组合，并以字母或数字开头。</p><p>省略 VersionId 的每次调用都会生成新版本。需要识别同一版本或处理重试时，由调用方生成并复用 VersionId；已有版本号返回 ResourceInUse.VersionIdExists。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def SecretBinary(self):
        r"""<p>二进制凭据信息，使用base64编码。<br>SecretBinary 和 SecretString 必须且只能设置一个。</p>
        :rtype: str
        """
        return self._SecretBinary

    @SecretBinary.setter
    def SecretBinary(self, SecretBinary):
        self._SecretBinary = SecretBinary

    @property
    def SecretString(self):
        r"""<p>文本类型凭据信息明文（不需要进行base64编码），SecretBinary 和 SecretString 必须且只能设置一个。</p>
        :rtype: str
        """
        return self._SecretString

    @SecretString.setter
    def SecretString(self, SecretString):
        self._SecretString = SecretString

    @property
    def VersionStage(self):
        r"""<p>为新增版本设置版本标签，仅支持 Stage_Current，大小写敏感。本接口仅支持自定义凭据。</p><p>入参限制：SecretString 和 SecretBinary 必须且只能指定一个非空值。</p>
        :rtype: str
        """
        return self._VersionStage

    @VersionStage.setter
    def VersionStage(self, VersionStage):
        self._VersionStage = VersionStage

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。指定其他账号时，向该账号下的凭据新增版本。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._SecretBinary = params.get("SecretBinary")
        self._SecretString = params.get("SecretString")
        self._VersionStage = params.get("VersionStage")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PutSecretValueResponse(AbstractModel):
    r"""PutSecretValue返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称。</p>
        :type SecretName: str
        :param _VersionId: <p>新增加的版本号。</p>
        :type VersionId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>新增加的版本号。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._RequestId = params.get("RequestId")


class RestoreSecretRequest(AbstractModel):
    r"""RestoreSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定需要恢复的凭据名称。</p>
        :type SecretName: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。指定其他账号时，恢复该账号下计划删除中的凭据。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定需要恢复的凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。指定其他账号时，恢复该账号下计划删除中的凭据。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RestoreSecretResponse(AbstractModel):
    r"""RestoreSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称。</p>
        :type SecretName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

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
        self._SecretName = params.get("SecretName")
        self._RequestId = params.get("RequestId")


class RotateProductSecretRequest(AbstractModel):
    r"""RotateProductSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>需要轮转的凭据名。</p>
        :type SecretName: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；操作其他账号的凭据时，需满足相应的账号关系、角色和权限要求。不支持跨账号轮转访问密钥凭据。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>需要轮转的凭据名。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；操作其他账号的凭据时，需满足相应的账号关系、角色和权限要求。不支持跨账号轮转访问密钥凭据。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RotateProductSecretResponse(AbstractModel):
    r"""RotateProductSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _FlowID: <p>当凭据类型为云产品凭据时（即SecretType为1，如MySQL、Tdsql等托管凭据）此字段有效，返回轮转异步任务ID号。</p>
        :type FlowID: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._FlowID = None
        self._RequestId = None

    @property
    def FlowID(self):
        r"""<p>当凭据类型为云产品凭据时（即SecretType为1，如MySQL、Tdsql等托管凭据）此字段有效，返回轮转异步任务ID号。</p>
        :rtype: int
        """
        return self._FlowID

    @FlowID.setter
    def FlowID(self, FlowID):
        self._FlowID = FlowID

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
        self._FlowID = params.get("FlowID")
        self._RequestId = params.get("RequestId")


class SecretAccount(AbstractModel):
    r"""凭据账户信息

    """

    def __init__(self):
        r"""
        :param _AccountUin: <p>凭据拥有者账号的主账号 UIN。</p>
        :type AccountUin: str
        :param _AccountName: <p>凭据拥有者账号的名称。</p><p>拥有者为请求者本人（单账号场景）时，没有名称数据来源，返回空字符串。</p>
        :type AccountName: str
        :param _AccountAppID: <p>凭据拥有者账号的 AppID。</p>
        :type AccountAppID: str
        """
        self._AccountUin = None
        self._AccountName = None
        self._AccountAppID = None

    @property
    def AccountUin(self):
        r"""<p>凭据拥有者账号的主账号 UIN。</p>
        :rtype: str
        """
        return self._AccountUin

    @AccountUin.setter
    def AccountUin(self, AccountUin):
        self._AccountUin = AccountUin

    @property
    def AccountName(self):
        r"""<p>凭据拥有者账号的名称。</p><p>拥有者为请求者本人（单账号场景）时，没有名称数据来源，返回空字符串。</p>
        :rtype: str
        """
        return self._AccountName

    @AccountName.setter
    def AccountName(self, AccountName):
        self._AccountName = AccountName

    @property
    def AccountAppID(self):
        r"""<p>凭据拥有者账号的 AppID。</p>
        :rtype: str
        """
        return self._AccountAppID

    @AccountAppID.setter
    def AccountAppID(self, AccountAppID):
        self._AccountAppID = AccountAppID


    def _deserialize(self, params):
        self._AccountUin = params.get("AccountUin")
        self._AccountName = params.get("AccountName")
        self._AccountAppID = params.get("AccountAppID")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SecretAccountInfo(AbstractModel):
    r"""凭据对应的账户信息(用户名、主机、版本号、轮转时间)

    """

    def __init__(self):
        r"""
        :param _AccountName: <p>账户名称</p>
        :type AccountName: str
        :param _Host: <p>账户登录主机</p>
        :type Host: list of str
        :param _Version: <p>账号状态（生效中/待轮转）</p>
        :type Version: str
        :param _RotatedTime: <p>账号轮转时间</p>
        :type RotatedTime: str
        """
        self._AccountName = None
        self._Host = None
        self._Version = None
        self._RotatedTime = None

    @property
    def AccountName(self):
        r"""<p>账户名称</p>
        :rtype: str
        """
        return self._AccountName

    @AccountName.setter
    def AccountName(self, AccountName):
        self._AccountName = AccountName

    @property
    def Host(self):
        r"""<p>账户登录主机</p>
        :rtype: list of str
        """
        return self._Host

    @Host.setter
    def Host(self, Host):
        self._Host = Host

    @property
    def Version(self):
        r"""<p>账号状态（生效中/待轮转）</p>
        :rtype: str
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def RotatedTime(self):
        r"""<p>账号轮转时间</p>
        :rtype: str
        """
        return self._RotatedTime

    @RotatedTime.setter
    def RotatedTime(self, RotatedTime):
        self._RotatedTime = RotatedTime


    def _deserialize(self, params):
        self._AccountName = params.get("AccountName")
        self._Host = params.get("Host")
        self._Version = params.get("Version")
        self._RotatedTime = params.get("RotatedTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SecretMetadata(AbstractModel):
    r"""凭据的基础信息

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称</p>
        :type SecretName: str
        :param _Description: <p>凭据的描述信息</p>
        :type Description: str
        :param _KmsKeyId: <p>用于加密凭据的KMS KeyId</p>
        :type KmsKeyId: str
        :param _CreateUin: <p>创建者UIN</p>
        :type CreateUin: int
        :param _Status: <p>凭据状态，取值如下：</p><p>枚举值：</p><ul><li>Enabled： 凭据已启用</li><li>Disabled： 凭据已禁用</li><li>PendingDelete： 计划删除中</li><li>PendingCreate： 云产品凭据创建中</li><li>CreateFailed： 云产品凭据创建失败</li><li>Deleting： 云产品凭据异步删除中</li><li>DeleteFailed： 云产品凭据异步删除失败</li></ul>
        :type Status: str
        :param _DeleteTime: <p>凭据删除日期，对于status为PendingDelete 的有效，unix时间戳</p>
        :type DeleteTime: int
        :param _CreateTime: <p>凭据创建时间，unix时间戳</p>
        :type CreateTime: int
        :param _KmsKeyType: <p>用于加密凭据的KMS CMK类型，DEFAULT 表示SecretsManager 创建的默认密钥， CUSTOMER 表示用户指定的密钥</p>
        :type KmsKeyType: str
        :param _RotationStatus: <p>1:--开启轮转；0--禁止轮转</p>
        :type RotationStatus: int
        :param _NextRotationTime: <p>下一次轮转开始时间，unix 时间戳</p>
        :type NextRotationTime: int
        :param _SecretType: <p>0 -- 用户自定义凭据；<br>1 -- 云产品凭据；<br>2 -- SSH密钥对凭据；<br>3 -- 云API密钥对凭据；<br>4 -- Redis类型凭据；</p>
        :type SecretType: int
        :param _ProductName: <p>云产品名称，仅在SecretType为1，即凭据类型为云产品凭据时生效</p>
        :type ProductName: str
        :param _ResourceName: <p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对凭据的名称。</p>
        :type ResourceName: str
        :param _ProjectID: <p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对所属的项目ID。</p>
        :type ProjectID: int
        :param _AssociatedInstanceIDs: <p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对所关联的CVM实例ID。</p>
        :type AssociatedInstanceIDs: list of str
        :param _TargetUin: <p>当凭据类型为云API密钥对凭据时，此字段有效，用于表示云API密钥对所属的用户UIN。</p>
        :type TargetUin: int
        :param _RotationFrequency: <p>轮转的频率，以天作为单位，在轮转开启状态下生效。</p>
        :type RotationFrequency: int
        :param _ResourceID: <p>云产品凭据对应的云产品实例 ID 号。</p>
        :type ResourceID: str
        :param _RotationBeginTime: <p>用户指定的轮转开始时间。</p>
        :type RotationBeginTime: str
        :param _EncryptType: <p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥加密</li><li>1： 软密钥加密</li></ul><p>默认值：0</p>
        :type EncryptType: int
        :param _EncryptSwitching: <p>凭据密钥加密切换中</p>
        :type EncryptSwitching: bool
        :param _CreateUinString: <p>创建者 UIN 字符串</p>
        :type CreateUinString: str
        :param _TargetUinString: <p>所属者 UIN 字符串</p><p>用以兼容uint64,防止精度丢失</p>
        :type TargetUinString: str
        :param _Owner: <p>凭据归属账号信息</p>
        :type Owner: :class:`tencentcloud.ssm.v20190923.models.SecretAccount`
        """
        self._SecretName = None
        self._Description = None
        self._KmsKeyId = None
        self._CreateUin = None
        self._Status = None
        self._DeleteTime = None
        self._CreateTime = None
        self._KmsKeyType = None
        self._RotationStatus = None
        self._NextRotationTime = None
        self._SecretType = None
        self._ProductName = None
        self._ResourceName = None
        self._ProjectID = None
        self._AssociatedInstanceIDs = None
        self._TargetUin = None
        self._RotationFrequency = None
        self._ResourceID = None
        self._RotationBeginTime = None
        self._EncryptType = None
        self._EncryptSwitching = None
        self._CreateUinString = None
        self._TargetUinString = None
        self._Owner = None

    @property
    def SecretName(self):
        r"""<p>凭据名称</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def Description(self):
        r"""<p>凭据的描述信息</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KmsKeyId(self):
        r"""<p>用于加密凭据的KMS KeyId</p>
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def CreateUin(self):
        r"""<p>创建者UIN</p>
        :rtype: int
        """
        return self._CreateUin

    @CreateUin.setter
    def CreateUin(self, CreateUin):
        self._CreateUin = CreateUin

    @property
    def Status(self):
        r"""<p>凭据状态，取值如下：</p><p>枚举值：</p><ul><li>Enabled： 凭据已启用</li><li>Disabled： 凭据已禁用</li><li>PendingDelete： 计划删除中</li><li>PendingCreate： 云产品凭据创建中</li><li>CreateFailed： 云产品凭据创建失败</li><li>Deleting： 云产品凭据异步删除中</li><li>DeleteFailed： 云产品凭据异步删除失败</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def DeleteTime(self):
        r"""<p>凭据删除日期，对于status为PendingDelete 的有效，unix时间戳</p>
        :rtype: int
        """
        return self._DeleteTime

    @DeleteTime.setter
    def DeleteTime(self, DeleteTime):
        self._DeleteTime = DeleteTime

    @property
    def CreateTime(self):
        r"""<p>凭据创建时间，unix时间戳</p>
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def KmsKeyType(self):
        r"""<p>用于加密凭据的KMS CMK类型，DEFAULT 表示SecretsManager 创建的默认密钥， CUSTOMER 表示用户指定的密钥</p>
        :rtype: str
        """
        return self._KmsKeyType

    @KmsKeyType.setter
    def KmsKeyType(self, KmsKeyType):
        self._KmsKeyType = KmsKeyType

    @property
    def RotationStatus(self):
        r"""<p>1:--开启轮转；0--禁止轮转</p>
        :rtype: int
        """
        return self._RotationStatus

    @RotationStatus.setter
    def RotationStatus(self, RotationStatus):
        self._RotationStatus = RotationStatus

    @property
    def NextRotationTime(self):
        r"""<p>下一次轮转开始时间，unix 时间戳</p>
        :rtype: int
        """
        return self._NextRotationTime

    @NextRotationTime.setter
    def NextRotationTime(self, NextRotationTime):
        self._NextRotationTime = NextRotationTime

    @property
    def SecretType(self):
        r"""<p>0 -- 用户自定义凭据；<br>1 -- 云产品凭据；<br>2 -- SSH密钥对凭据；<br>3 -- 云API密钥对凭据；<br>4 -- Redis类型凭据；</p>
        :rtype: int
        """
        return self._SecretType

    @SecretType.setter
    def SecretType(self, SecretType):
        self._SecretType = SecretType

    @property
    def ProductName(self):
        r"""<p>云产品名称，仅在SecretType为1，即凭据类型为云产品凭据时生效</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def ResourceName(self):
        r"""<p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对凭据的名称。</p>
        :rtype: str
        """
        return self._ResourceName

    @ResourceName.setter
    def ResourceName(self, ResourceName):
        self._ResourceName = ResourceName

    @property
    def ProjectID(self):
        r"""<p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对所属的项目ID。</p>
        :rtype: int
        """
        return self._ProjectID

    @ProjectID.setter
    def ProjectID(self, ProjectID):
        self._ProjectID = ProjectID

    @property
    def AssociatedInstanceIDs(self):
        r"""<p>当凭据类型为SSH密钥对凭据时，此字段有效，用于表示SSH密钥对所关联的CVM实例ID。</p>
        :rtype: list of str
        """
        return self._AssociatedInstanceIDs

    @AssociatedInstanceIDs.setter
    def AssociatedInstanceIDs(self, AssociatedInstanceIDs):
        self._AssociatedInstanceIDs = AssociatedInstanceIDs

    @property
    def TargetUin(self):
        r"""<p>当凭据类型为云API密钥对凭据时，此字段有效，用于表示云API密钥对所属的用户UIN。</p>
        :rtype: int
        """
        return self._TargetUin

    @TargetUin.setter
    def TargetUin(self, TargetUin):
        self._TargetUin = TargetUin

    @property
    def RotationFrequency(self):
        r"""<p>轮转的频率，以天作为单位，在轮转开启状态下生效。</p>
        :rtype: int
        """
        return self._RotationFrequency

    @RotationFrequency.setter
    def RotationFrequency(self, RotationFrequency):
        self._RotationFrequency = RotationFrequency

    @property
    def ResourceID(self):
        r"""<p>云产品凭据对应的云产品实例 ID 号。</p>
        :rtype: str
        """
        return self._ResourceID

    @ResourceID.setter
    def ResourceID(self, ResourceID):
        self._ResourceID = ResourceID

    @property
    def RotationBeginTime(self):
        r"""<p>用户指定的轮转开始时间。</p>
        :rtype: str
        """
        return self._RotationBeginTime

    @RotationBeginTime.setter
    def RotationBeginTime(self, RotationBeginTime):
        self._RotationBeginTime = RotationBeginTime

    @property
    def EncryptType(self):
        r"""<p>凭据加密类型</p><p>枚举值：</p><ul><li>0： KMS 密钥加密</li><li>1： 软密钥加密</li></ul><p>默认值：0</p>
        :rtype: int
        """
        return self._EncryptType

    @EncryptType.setter
    def EncryptType(self, EncryptType):
        self._EncryptType = EncryptType

    @property
    def EncryptSwitching(self):
        r"""<p>凭据密钥加密切换中</p>
        :rtype: bool
        """
        return self._EncryptSwitching

    @EncryptSwitching.setter
    def EncryptSwitching(self, EncryptSwitching):
        self._EncryptSwitching = EncryptSwitching

    @property
    def CreateUinString(self):
        r"""<p>创建者 UIN 字符串</p>
        :rtype: str
        """
        return self._CreateUinString

    @CreateUinString.setter
    def CreateUinString(self, CreateUinString):
        self._CreateUinString = CreateUinString

    @property
    def TargetUinString(self):
        r"""<p>所属者 UIN 字符串</p><p>用以兼容uint64,防止精度丢失</p>
        :rtype: str
        """
        return self._TargetUinString

    @TargetUinString.setter
    def TargetUinString(self, TargetUinString):
        self._TargetUinString = TargetUinString

    @property
    def Owner(self):
        r"""<p>凭据归属账号信息</p>
        :rtype: :class:`tencentcloud.ssm.v20190923.models.SecretAccount`
        """
        return self._Owner

    @Owner.setter
    def Owner(self, Owner):
        self._Owner = Owner


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._Description = params.get("Description")
        self._KmsKeyId = params.get("KmsKeyId")
        self._CreateUin = params.get("CreateUin")
        self._Status = params.get("Status")
        self._DeleteTime = params.get("DeleteTime")
        self._CreateTime = params.get("CreateTime")
        self._KmsKeyType = params.get("KmsKeyType")
        self._RotationStatus = params.get("RotationStatus")
        self._NextRotationTime = params.get("NextRotationTime")
        self._SecretType = params.get("SecretType")
        self._ProductName = params.get("ProductName")
        self._ResourceName = params.get("ResourceName")
        self._ProjectID = params.get("ProjectID")
        self._AssociatedInstanceIDs = params.get("AssociatedInstanceIDs")
        self._TargetUin = params.get("TargetUin")
        self._RotationFrequency = params.get("RotationFrequency")
        self._ResourceID = params.get("ResourceID")
        self._RotationBeginTime = params.get("RotationBeginTime")
        self._EncryptType = params.get("EncryptType")
        self._EncryptSwitching = params.get("EncryptSwitching")
        self._CreateUinString = params.get("CreateUinString")
        self._TargetUinString = params.get("TargetUinString")
        if params.get("Owner") is not None:
            self._Owner = SecretAccount()
            self._Owner._deserialize(params.get("Owner"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Tag(AbstractModel):
    r"""标签键和标签值

    """

    def __init__(self):
        r"""
        :param _TagKey: 标签键
        :type TagKey: str
        :param _TagValue: 标签值
        :type TagValue: str
        """
        self._TagKey = None
        self._TagValue = None

    @property
    def TagKey(self):
        r"""标签键
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagValue(self):
        r"""标签值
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
        


class TagFilter(AbstractModel):
    r"""标签过滤器

    """

    def __init__(self):
        r"""
        :param _TagKey: 标签键
        :type TagKey: str
        :param _TagValue: <p>标签值。</p><p>标签值</p>
        :type TagValue: list of str
        """
        self._TagKey = None
        self._TagValue = None

    @property
    def TagKey(self):
        r"""标签键
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagValue(self):
        r"""<p>标签值。</p><p>标签值</p>
        :rtype: list of str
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
        


class UpdateDescriptionRequest(AbstractModel):
    r"""UpdateDescription请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定需要更新描述信息的凭据名。</p>
        :type SecretName: str
        :param _Description: <p>新的描述信息，最大长度2048个字节。</p>
        :type Description: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。指定其他账号时，更新该账号下凭据的描述信息。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._Description = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定需要更新描述信息的凭据名。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def Description(self):
        r"""<p>新的描述信息，最大长度2048个字节。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。指定其他账号时，更新该账号下凭据的描述信息。</p><p>参数格式：规范的十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；指定其他账号时，需满足集团账号关系、管理角色及权限校验。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._Description = params.get("Description")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDescriptionResponse(AbstractModel):
    r"""UpdateDescription返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称。</p>
        :type SecretName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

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
        self._SecretName = params.get("SecretName")
        self._RequestId = params.get("RequestId")


class UpdateRotationStatusRequest(AbstractModel):
    r"""UpdateRotationStatus请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>云产品凭据名称。</p>
        :type SecretName: str
        :param _EnableRotation: <p>是否开启轮转。</p><p>枚举值：</p><ul><li>true： 开启轮转</li><li>false： 禁止轮转</li></ul>
        :type EnableRotation: bool
        :param _Frequency: <p>轮转周期，以天为单位。开启轮转时需传入符合该凭据类型要求的周期。</p>
        :type Frequency: int
        :param _RotationBeginTime: <p>用户设置的期望开始轮转时间。开启轮转时，不填则使用当前时间。</p><p>参数格式：YYYY-MM-DD hh:mm:ss</p><p>入参限制：传入时须晚于当前时间。</p>
        :type RotationBeginTime: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；操作其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._EnableRotation = None
        self._Frequency = None
        self._RotationBeginTime = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>云产品凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def EnableRotation(self):
        r"""<p>是否开启轮转。</p><p>枚举值：</p><ul><li>true： 开启轮转</li><li>false： 禁止轮转</li></ul>
        :rtype: bool
        """
        return self._EnableRotation

    @EnableRotation.setter
    def EnableRotation(self, EnableRotation):
        self._EnableRotation = EnableRotation

    @property
    def Frequency(self):
        r"""<p>轮转周期，以天为单位。开启轮转时需传入符合该凭据类型要求的周期。</p>
        :rtype: int
        """
        return self._Frequency

    @Frequency.setter
    def Frequency(self, Frequency):
        self._Frequency = Frequency

    @property
    def RotationBeginTime(self):
        r"""<p>用户设置的期望开始轮转时间。开启轮转时，不填则使用当前时间。</p><p>参数格式：YYYY-MM-DD hh:mm:ss</p><p>入参限制：传入时须晚于当前时间。</p>
        :rtype: str
        """
        return self._RotationBeginTime

    @RotationBeginTime.setter
    def RotationBeginTime(self, RotationBeginTime):
        self._RotationBeginTime = RotationBeginTime

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；操作其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._EnableRotation = params.get("EnableRotation")
        self._Frequency = params.get("Frequency")
        self._RotationBeginTime = params.get("RotationBeginTime")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRotationStatusResponse(AbstractModel):
    r"""UpdateRotationStatus返回参数结构体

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


class UpdateSecretRequest(AbstractModel):
    r"""UpdateSecret请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>指定需要更新凭据内容的名称。</p>
        :type SecretName: str
        :param _VersionId: <p>指定需要更新内容或设置版本标签的已有版本号，必填。</p><p>指定 VersionStage 时，将该标签迁移到此版本。目标版本不存在返回 ResourceNotFound；凭据处于 PendingCreate 或 CreateFailed 状态时返回 FailedOperation。</p>
        :type VersionId: str
        :param _SecretBinary: <p>新的二进制凭据内容，须使用 Base64 编码，仅自定义凭据支持通过本接口更新内容。</p><p>入参限制：未指定 VersionStage 时，SecretString 和 SecretBinary 必须且只能一个非空；指定 VersionStage 时可均不传以仅迁移标签，但不能同时非空。云产品及 Redis/MongoDB 凭据须省略两项内容。</p>
        :type SecretBinary: str
        :param _SecretString: <p>新的文本凭据内容，无需 Base64 编码，仅自定义凭据支持通过本接口更新内容。</p><p>入参限制：未指定 VersionStage 时，SecretString 和 SecretBinary 必须且只能一个非空；指定 VersionStage 时可均不传以仅迁移标签，但不能同时非空。云产品及 Redis/MongoDB 凭据须省略两项内容。</p>
        :type SecretString: str
        :param _VersionStage: <p>将 Stage_Current 标签设置或迁移到 VersionId 指定的已有版本，大小写敏感。</p><p>入参限制：支持自定义、云产品及 Redis/MongoDB 凭据；VersionId 必填。</p><p>自定义凭据可仅设置标签，也可同时更新内容；SecretString 和 SecretBinary 不能同时非空。云产品及 Redis/MongoDB 仅支持标签操作，两项内容均须省略。标签绑定版本号，原轮转流程保持不变；绑定历史版本不保证账密仍有效。</p>
        :type VersionStage: str
        :param _OwnerUin: <p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；操作其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :type OwnerUin: str
        """
        self._SecretName = None
        self._VersionId = None
        self._SecretBinary = None
        self._SecretString = None
        self._VersionStage = None
        self._OwnerUin = None

    @property
    def SecretName(self):
        r"""<p>指定需要更新凭据内容的名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>指定需要更新内容或设置版本标签的已有版本号，必填。</p><p>指定 VersionStage 时，将该标签迁移到此版本。目标版本不存在返回 ResourceNotFound；凭据处于 PendingCreate 或 CreateFailed 状态时返回 FailedOperation。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def SecretBinary(self):
        r"""<p>新的二进制凭据内容，须使用 Base64 编码，仅自定义凭据支持通过本接口更新内容。</p><p>入参限制：未指定 VersionStage 时，SecretString 和 SecretBinary 必须且只能一个非空；指定 VersionStage 时可均不传以仅迁移标签，但不能同时非空。云产品及 Redis/MongoDB 凭据须省略两项内容。</p>
        :rtype: str
        """
        return self._SecretBinary

    @SecretBinary.setter
    def SecretBinary(self, SecretBinary):
        self._SecretBinary = SecretBinary

    @property
    def SecretString(self):
        r"""<p>新的文本凭据内容，无需 Base64 编码，仅自定义凭据支持通过本接口更新内容。</p><p>入参限制：未指定 VersionStage 时，SecretString 和 SecretBinary 必须且只能一个非空；指定 VersionStage 时可均不传以仅迁移标签，但不能同时非空。云产品及 Redis/MongoDB 凭据须省略两项内容。</p>
        :rtype: str
        """
        return self._SecretString

    @SecretString.setter
    def SecretString(self, SecretString):
        self._SecretString = SecretString

    @property
    def VersionStage(self):
        r"""<p>将 Stage_Current 标签设置或迁移到 VersionId 指定的已有版本，大小写敏感。</p><p>入参限制：支持自定义、云产品及 Redis/MongoDB 凭据；VersionId 必填。</p><p>自定义凭据可仅设置标签，也可同时更新内容；SecretString 和 SecretBinary 不能同时非空。云产品及 Redis/MongoDB 仅支持标签操作，两项内容均须省略。标签绑定版本号，原轮转流程保持不变；绑定历史版本不保证账密仍有效。</p>
        :rtype: str
        """
        return self._VersionStage

    @VersionStage.setter
    def VersionStage(self, VersionStage):
        self._VersionStage = VersionStage

    @property
    def OwnerUin(self):
        r"""<p>凭据所属腾讯云主账号 UIN。</p><p>参数格式：十进制主账号 UIN 字符串。</p><p>不传或传入当前账号 UIN 时，操作当前账号的凭据；操作其他账号的凭据时，需满足相应的账号关系、角色和权限要求。</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._SecretBinary = params.get("SecretBinary")
        self._SecretString = params.get("SecretString")
        self._VersionStage = params.get("VersionStage")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateSecretResponse(AbstractModel):
    r"""UpdateSecret返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SecretName: <p>凭据名称。</p>
        :type SecretName: str
        :param _VersionId: <p>凭据版本号。</p>
        :type VersionId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SecretName = None
        self._VersionId = None
        self._RequestId = None

    @property
    def SecretName(self):
        r"""<p>凭据名称。</p>
        :rtype: str
        """
        return self._SecretName

    @SecretName.setter
    def SecretName(self, SecretName):
        self._SecretName = SecretName

    @property
    def VersionId(self):
        r"""<p>凭据版本号。</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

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
        self._SecretName = params.get("SecretName")
        self._VersionId = params.get("VersionId")
        self._RequestId = params.get("RequestId")


class VersionInfo(AbstractModel):
    r"""凭据版本号列表信息

    """

    def __init__(self):
        r"""
        :param _VersionId: <p>版本号</p>
        :type VersionId: str
        :param _CreateTime: <p>创建时间，unix时间戳。</p>
        :type CreateTime: int
        :param _VersionStages: <p>该版本持有的公开版本标签列表，用于查看标签指向。</p><p>自定义、云产品及 Redis/MongoDB 凭据在版本列表中返回此字段，仅包含 Stage_Current；无标签时返回空数组 []。</p>
        :type VersionStages: list of str
        """
        self._VersionId = None
        self._CreateTime = None
        self._VersionStages = None

    @property
    def VersionId(self):
        r"""<p>版本号</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def CreateTime(self):
        r"""<p>创建时间，unix时间戳。</p>
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def VersionStages(self):
        r"""<p>该版本持有的公开版本标签列表，用于查看标签指向。</p><p>自定义、云产品及 Redis/MongoDB 凭据在版本列表中返回此字段，仅包含 Stage_Current；无标签时返回空数组 []。</p>
        :rtype: list of str
        """
        return self._VersionStages

    @VersionStages.setter
    def VersionStages(self, VersionStages):
        self._VersionStages = VersionStages


    def _deserialize(self, params):
        self._VersionId = params.get("VersionId")
        self._CreateTime = params.get("CreateTime")
        self._VersionStages = params.get("VersionStages")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        