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


class AlgorithmInfo(AbstractModel):
    r"""算法的名称 和 标识

    """

    def __init__(self):
        r"""
        :param _KeyUsage: 算法的标识
        :type KeyUsage: str
        :param _Algorithm: 算法的名称
        :type Algorithm: str
        """
        self._KeyUsage = None
        self._Algorithm = None

    @property
    def KeyUsage(self):
        r"""算法的标识
        :rtype: str
        """
        return self._KeyUsage

    @KeyUsage.setter
    def KeyUsage(self, KeyUsage):
        self._KeyUsage = KeyUsage

    @property
    def Algorithm(self):
        r"""算法的名称
        :rtype: str
        """
        return self._Algorithm

    @Algorithm.setter
    def Algorithm(self, Algorithm):
        self._Algorithm = Algorithm


    def _deserialize(self, params):
        self._KeyUsage = params.get("KeyUsage")
        self._Algorithm = params.get("Algorithm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ArchiveKeyRequest(AbstractModel):
    r"""ArchiveKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK唯一标识符
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""CMK唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ArchiveKeyResponse(AbstractModel):
    r"""ArchiveKey返回参数结构体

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


class AsymmetricRsaDecryptRequest(AbstractModel):
    r"""AsymmetricRsaDecrypt请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的唯一标识</p>
        :type KeyId: str
        :param _Ciphertext: <p>使用PublicKey加密的密文，Base64编码</p>
        :type Ciphertext: str
        :param _Algorithm: <p>在使用公钥加密时对应的算法：当前支持RSAES_OAEP_SHA_1、RSAES_OAEP_SHA_256</p>
        :type Algorithm: str
        """
        self._KeyId = None
        self._Ciphertext = None
        self._Algorithm = None

    @property
    def KeyId(self):
        r"""<p>CMK的唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Ciphertext(self):
        r"""<p>使用PublicKey加密的密文，Base64编码</p>
        :rtype: str
        """
        return self._Ciphertext

    @Ciphertext.setter
    def Ciphertext(self, Ciphertext):
        self._Ciphertext = Ciphertext

    @property
    def Algorithm(self):
        r"""<p>在使用公钥加密时对应的算法：当前支持RSAES_OAEP_SHA_1、RSAES_OAEP_SHA_256</p>
        :rtype: str
        """
        return self._Algorithm

    @Algorithm.setter
    def Algorithm(self, Algorithm):
        self._Algorithm = Algorithm


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._Ciphertext = params.get("Ciphertext")
        self._Algorithm = params.get("Algorithm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AsymmetricRsaDecryptResponse(AbstractModel):
    r"""AsymmetricRsaDecrypt返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的唯一标识</p>
        :type KeyId: str
        :param _Plaintext: <p>解密后的明文，base64编码</p>
        :type Plaintext: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._Plaintext = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""<p>CMK的唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Plaintext(self):
        r"""<p>解密后的明文，base64编码</p>
        :rtype: str
        """
        return self._Plaintext

    @Plaintext.setter
    def Plaintext(self, Plaintext):
        self._Plaintext = Plaintext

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
        self._KeyId = params.get("KeyId")
        self._Plaintext = params.get("Plaintext")
        self._RequestId = params.get("RequestId")


class AsymmetricSm2DecryptRequest(AbstractModel):
    r"""AsymmetricSm2Decrypt请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK的唯一标识
        :type KeyId: str
        :param _Ciphertext: 使用PublicKey加密的密文，Base64编码，原始密文格式需要为C1C3C2_ASN1。原始密文长度不能超过256字节。
        :type Ciphertext: str
        """
        self._KeyId = None
        self._Ciphertext = None

    @property
    def KeyId(self):
        r"""CMK的唯一标识
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Ciphertext(self):
        r"""使用PublicKey加密的密文，Base64编码，原始密文格式需要为C1C3C2_ASN1。原始密文长度不能超过256字节。
        :rtype: str
        """
        return self._Ciphertext

    @Ciphertext.setter
    def Ciphertext(self, Ciphertext):
        self._Ciphertext = Ciphertext


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._Ciphertext = params.get("Ciphertext")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AsymmetricSm2DecryptResponse(AbstractModel):
    r"""AsymmetricSm2Decrypt返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK的唯一标识
        :type KeyId: str
        :param _Plaintext: 解密后的明文，base64编码
        :type Plaintext: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._Plaintext = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""CMK的唯一标识
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Plaintext(self):
        r"""解密后的明文，base64编码
        :rtype: str
        """
        return self._Plaintext

    @Plaintext.setter
    def Plaintext(self, Plaintext):
        self._Plaintext = Plaintext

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
        self._KeyId = params.get("KeyId")
        self._Plaintext = params.get("Plaintext")
        self._RequestId = params.get("RequestId")


class BindCloudResourceRequest(AbstractModel):
    r"""BindCloudResource请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: cmk的ID
        :type KeyId: str
        :param _ProductId: 云产品的唯一性标识符
        :type ProductId: str
        :param _ResourceId: 资源/实例ID，由调用方根据自己的云产品特征来定义，以字符串形式做存储。
        :type ResourceId: str
        """
        self._KeyId = None
        self._ProductId = None
        self._ResourceId = None

    @property
    def KeyId(self):
        r"""cmk的ID
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def ProductId(self):
        r"""云产品的唯一性标识符
        :rtype: str
        """
        return self._ProductId

    @ProductId.setter
    def ProductId(self, ProductId):
        self._ProductId = ProductId

    @property
    def ResourceId(self):
        r"""资源/实例ID，由调用方根据自己的云产品特征来定义，以字符串形式做存储。
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._ProductId = params.get("ProductId")
        self._ResourceId = params.get("ResourceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindCloudResourceResponse(AbstractModel):
    r"""BindCloudResource返回参数结构体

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


class CancelDataKeyDeletionRequest(AbstractModel):
    r"""CancelDataKeyDeletion请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: 数据密钥的唯一标志符
        :type DataKeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyId = None
        self._MemberAccount = None

    @property
    def DataKeyId(self):
        r"""数据密钥的唯一标志符
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CancelDataKeyDeletionResponse(AbstractModel):
    r"""CancelDataKeyDeletion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: 唯一标志被计划删除的数据密钥
        :type DataKeyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DataKeyId = None
        self._RequestId = None

    @property
    def DataKeyId(self):
        r"""唯一标志被计划删除的数据密钥
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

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
        self._DataKeyId = params.get("DataKeyId")
        self._RequestId = params.get("RequestId")


class CancelKeyArchiveRequest(AbstractModel):
    r"""CancelKeyArchive请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK唯一标识符
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""CMK唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CancelKeyArchiveResponse(AbstractModel):
    r"""CancelKeyArchive返回参数结构体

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


class CancelKeyDeletionRequest(AbstractModel):
    r"""CancelKeyDeletion请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 需要被取消删除的CMK的唯一标志
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""需要被取消删除的CMK的唯一标志
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CancelKeyDeletionResponse(AbstractModel):
    r"""CancelKeyDeletion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 唯一标志被取消删除的CMK。
        :type KeyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""唯一标志被取消删除的CMK。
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
        self._KeyId = params.get("KeyId")
        self._RequestId = params.get("RequestId")


class CreateKeyRequest(AbstractModel):
    r"""CreateKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Alias: <p>作为密钥更容易辨识，更容易被人看懂的别名， 不可为空，1-60个字母数字 - _ 的组合，首字符必须为字母或者数字。以 kms- 作为前缀的用于云产品使用，Alias 不可重复。</p>
        :type Alias: str
        :param _Description: <p>CMK 的描述，最大1024字节</p>
        :type Description: str
        :param _KeyUsage: <p>指定key的用途，默认为  &quot;ENCRYPT_DECRYPT&quot; 表示创建对称加解密密钥，其它支持用途 “ASYMMETRIC_DECRYPT_RSA_2048” 表示创建用于加解密的RSA2048非对称密钥，“ASYMMETRIC_DECRYPT_RSA_3072”表示创建用于加解密的RSA3072非对称密钥，“ASYMMETRIC_DECRYPT_RSA_4096”表示创建用于加解密的RSA4096非对称密钥，“ASYMMETRIC_DECRYPT_SM2” 表示创建用于加解密的SM2非对称密钥，“ASYMMETRIC_SIGN_VERIFY_SM2” 表示创建用于签名验签的SM2非对称密钥，“ASYMMETRIC_SIGN_VERIFY_ECC” 表示创建用于签名验签的ECC非对称密钥，“ASYMMETRIC_SIGN_VERIFY_RSA_2048” 表示创建用于签名验签的RSA_2048非对称密钥，“ASYMMETRIC_SIGN_VERIFY_RSA_3072” 表示创建用于签名验签的RSA_3072非对称密钥，“ASYMMETRIC_SIGN_VERIFY_RSA_4096” 表示创建用于签名验签的RSA_4096非对称密钥，“ASYMMETRIC_SIGN_VERIFY_ECDSA384”表示创建用于签名验签的 ECDSA384 非对称密钥，<br>“ASYMMETRIC_SIGN_VERIFY_EC_SECP256K1”表示创建用于签名验签的 ECC_SECG_P256K1 非对称密钥，<br>“ASYMMETRIC_SIGN_VERIFY_EC_P521”表示创建用于签名验签的 ECC_NIST_P521 非对称密钥，<br>“ASYMMETRIC_SIGN_VERIFY_ED25519”表示创建用于签名验签的 ED25519 非对称密钥，<br>&quot;ASYMMETRIC_SIGN_VERIFY_ML_DSA_44&quot;表示创建用户签名验签的ML_DSA_44非对称密钥，<br>&quot;ASYMMETRIC_SIGN_VERIFY_ML_DSA_65&quot;表示创建用户签名验签的ML_DSA_65非对称密钥，<br>&quot;ASYMMETRIC_SIGN_VERIFY_ML_DSA_87&quot;表示创建用户签名验签的ML_DSA_87非对称密钥。完整的密钥用途与算法支持列表可通过 ListAlgorithms 接口获取。</p>
        :type KeyUsage: str
        :param _Type: <p>指定key类型，默认为1，1表示默认类型，由KMS创建CMK密钥，2 表示EXTERNAL 类型，该类型需要用户导入密钥材料，参考 GetParametersForImport 和 ImportKeyMaterial 接口</p>
        :type Type: int
        :param _Tags: <p>标签列表</p>
        :type Tags: list of Tag
        :param _HsmClusterId: <p>KMS 高级版对应的 HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）。可通过查询 HSM 集群列表接口获取或在控制台查看</p>
        :type HsmClusterId: str
        """
        self._Alias = None
        self._Description = None
        self._KeyUsage = None
        self._Type = None
        self._Tags = None
        self._HsmClusterId = None

    @property
    def Alias(self):
        r"""<p>作为密钥更容易辨识，更容易被人看懂的别名， 不可为空，1-60个字母数字 - _ 的组合，首字符必须为字母或者数字。以 kms- 作为前缀的用于云产品使用，Alias 不可重复。</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def Description(self):
        r"""<p>CMK 的描述，最大1024字节</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KeyUsage(self):
        r"""<p>指定key的用途，默认为  &quot;ENCRYPT_DECRYPT&quot; 表示创建对称加解密密钥，其它支持用途 “ASYMMETRIC_DECRYPT_RSA_2048” 表示创建用于加解密的RSA2048非对称密钥，“ASYMMETRIC_DECRYPT_RSA_3072”表示创建用于加解密的RSA3072非对称密钥，“ASYMMETRIC_DECRYPT_RSA_4096”表示创建用于加解密的RSA4096非对称密钥，“ASYMMETRIC_DECRYPT_SM2” 表示创建用于加解密的SM2非对称密钥，“ASYMMETRIC_SIGN_VERIFY_SM2” 表示创建用于签名验签的SM2非对称密钥，“ASYMMETRIC_SIGN_VERIFY_ECC” 表示创建用于签名验签的ECC非对称密钥，“ASYMMETRIC_SIGN_VERIFY_RSA_2048” 表示创建用于签名验签的RSA_2048非对称密钥，“ASYMMETRIC_SIGN_VERIFY_RSA_3072” 表示创建用于签名验签的RSA_3072非对称密钥，“ASYMMETRIC_SIGN_VERIFY_RSA_4096” 表示创建用于签名验签的RSA_4096非对称密钥，“ASYMMETRIC_SIGN_VERIFY_ECDSA384”表示创建用于签名验签的 ECDSA384 非对称密钥，<br>“ASYMMETRIC_SIGN_VERIFY_EC_SECP256K1”表示创建用于签名验签的 ECC_SECG_P256K1 非对称密钥，<br>“ASYMMETRIC_SIGN_VERIFY_EC_P521”表示创建用于签名验签的 ECC_NIST_P521 非对称密钥，<br>“ASYMMETRIC_SIGN_VERIFY_ED25519”表示创建用于签名验签的 ED25519 非对称密钥，<br>&quot;ASYMMETRIC_SIGN_VERIFY_ML_DSA_44&quot;表示创建用户签名验签的ML_DSA_44非对称密钥，<br>&quot;ASYMMETRIC_SIGN_VERIFY_ML_DSA_65&quot;表示创建用户签名验签的ML_DSA_65非对称密钥，<br>&quot;ASYMMETRIC_SIGN_VERIFY_ML_DSA_87&quot;表示创建用户签名验签的ML_DSA_87非对称密钥。完整的密钥用途与算法支持列表可通过 ListAlgorithms 接口获取。</p>
        :rtype: str
        """
        return self._KeyUsage

    @KeyUsage.setter
    def KeyUsage(self, KeyUsage):
        self._KeyUsage = KeyUsage

    @property
    def Type(self):
        r"""<p>指定key类型，默认为1，1表示默认类型，由KMS创建CMK密钥，2 表示EXTERNAL 类型，该类型需要用户导入密钥材料，参考 GetParametersForImport 和 ImportKeyMaterial 接口</p>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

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
    def HsmClusterId(self):
        r"""<p>KMS 高级版对应的 HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）。可通过查询 HSM 集群列表接口获取或在控制台查看</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId


    def _deserialize(self, params):
        self._Alias = params.get("Alias")
        self._Description = params.get("Description")
        self._KeyUsage = params.get("KeyUsage")
        self._Type = params.get("Type")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._HsmClusterId = params.get("HsmClusterId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateKeyResponse(AbstractModel):
    r"""CreateKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的全局唯一标识符</p>
        :type KeyId: str
        :param _Alias: <p>作为密钥更容易辨识，更容易被人看懂的别名</p>
        :type Alias: str
        :param _CreateTime: <p>密钥创建时间，unix时间戳</p>
        :type CreateTime: int
        :param _Description: <p>CMK的描述</p>
        :type Description: str
        :param _KeyState: <p>CMK的状态</p>
        :type KeyState: str
        :param _KeyUsage: <p>CMK的用途</p>
        :type KeyUsage: str
        :param _TagCode: <p>标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误</p>
        :type TagCode: int
        :param _TagMsg: <p>标签操作的返回信息</p>
        :type TagMsg: str
        :param _HsmClusterId: <p>HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）</p>
        :type HsmClusterId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._Alias = None
        self._CreateTime = None
        self._Description = None
        self._KeyState = None
        self._KeyUsage = None
        self._TagCode = None
        self._TagMsg = None
        self._HsmClusterId = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""<p>CMK的全局唯一标识符</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Alias(self):
        r"""<p>作为密钥更容易辨识，更容易被人看懂的别名</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def CreateTime(self):
        r"""<p>密钥创建时间，unix时间戳</p>
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Description(self):
        r"""<p>CMK的描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KeyState(self):
        r"""<p>CMK的状态</p>
        :rtype: str
        """
        return self._KeyState

    @KeyState.setter
    def KeyState(self, KeyState):
        self._KeyState = KeyState

    @property
    def KeyUsage(self):
        r"""<p>CMK的用途</p>
        :rtype: str
        """
        return self._KeyUsage

    @KeyUsage.setter
    def KeyUsage(self, KeyUsage):
        self._KeyUsage = KeyUsage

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
    def HsmClusterId(self):
        r"""<p>HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId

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
        self._KeyId = params.get("KeyId")
        self._Alias = params.get("Alias")
        self._CreateTime = params.get("CreateTime")
        self._Description = params.get("Description")
        self._KeyState = params.get("KeyState")
        self._KeyUsage = params.get("KeyUsage")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._HsmClusterId = params.get("HsmClusterId")
        self._RequestId = params.get("RequestId")


class CreateKmsInstanceRequest(AbstractModel):
    r"""CreateKmsInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceChargeType: <p>实例付费类型(PREPAID)</p>
        :type InstanceChargeType: str
        :param _ProductVersion: <p>版本类型</p><p>枚举值：</p><ul><li>professional： 专业版</li></ul>
        :type ProductVersion: str
        :param _InstanceChargePrepaid: <p>预付费实例信息</p>
        :type InstanceChargePrepaid: :class:`tencentcloud.kms.v20190118.models.InstanceChargePrepaid`
        :param _ClientToken: <p>可重入客户端ID</p>
        :type ClientToken: str
        :param _Tags: <p>实例标签</p>
        :type Tags: list of Tag
        """
        self._InstanceChargeType = None
        self._ProductVersion = None
        self._InstanceChargePrepaid = None
        self._ClientToken = None
        self._Tags = None

    @property
    def InstanceChargeType(self):
        r"""<p>实例付费类型(PREPAID)</p>
        :rtype: str
        """
        return self._InstanceChargeType

    @InstanceChargeType.setter
    def InstanceChargeType(self, InstanceChargeType):
        self._InstanceChargeType = InstanceChargeType

    @property
    def ProductVersion(self):
        r"""<p>版本类型</p><p>枚举值：</p><ul><li>professional： 专业版</li></ul>
        :rtype: str
        """
        return self._ProductVersion

    @ProductVersion.setter
    def ProductVersion(self, ProductVersion):
        self._ProductVersion = ProductVersion

    @property
    def InstanceChargePrepaid(self):
        r"""<p>预付费实例信息</p>
        :rtype: :class:`tencentcloud.kms.v20190118.models.InstanceChargePrepaid`
        """
        return self._InstanceChargePrepaid

    @InstanceChargePrepaid.setter
    def InstanceChargePrepaid(self, InstanceChargePrepaid):
        self._InstanceChargePrepaid = InstanceChargePrepaid

    @property
    def ClientToken(self):
        r"""<p>可重入客户端ID</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken

    @property
    def Tags(self):
        r"""<p>实例标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._InstanceChargeType = params.get("InstanceChargeType")
        self._ProductVersion = params.get("ProductVersion")
        if params.get("InstanceChargePrepaid") is not None:
            self._InstanceChargePrepaid = InstanceChargePrepaid()
            self._InstanceChargePrepaid._deserialize(params.get("InstanceChargePrepaid"))
        self._ClientToken = params.get("ClientToken")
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
        


class CreateKmsInstanceResponse(AbstractModel):
    r"""CreateKmsInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _DealName: <p>计费订单号</p>
        :type DealName: str
        :param _BillId: <p>计费冻结流水号</p>
        :type BillId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._DealName = None
        self._BillId = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def DealName(self):
        r"""<p>计费订单号</p>
        :rtype: str
        """
        return self._DealName

    @DealName.setter
    def DealName(self, DealName):
        self._DealName = DealName

    @property
    def BillId(self):
        r"""<p>计费冻结流水号</p>
        :rtype: str
        """
        return self._BillId

    @BillId.setter
    def BillId(self, BillId):
        self._BillId = BillId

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
        self._InstanceId = params.get("InstanceId")
        self._DealName = params.get("DealName")
        self._BillId = params.get("BillId")
        self._RequestId = params.get("RequestId")


class CreateWhiteBoxKeyRequest(AbstractModel):
    r"""CreateWhiteBoxKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Alias: 作为密钥更容易辨识，更容易被人看懂的别名， 不可为空，1-60个字母数字 - _ 的组合，首字符必须为字母或者数字。Alias不可重复。
        :type Alias: str
        :param _Algorithm: 创建密钥所有的算法类型，支持的取值：AES_256,SM4
        :type Algorithm: str
        :param _Description: 密钥的描述，最大1024字节
        :type Description: str
        :param _Tags: 标签列表
        :type Tags: list of Tag
        """
        self._Alias = None
        self._Algorithm = None
        self._Description = None
        self._Tags = None

    @property
    def Alias(self):
        r"""作为密钥更容易辨识，更容易被人看懂的别名， 不可为空，1-60个字母数字 - _ 的组合，首字符必须为字母或者数字。Alias不可重复。
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def Algorithm(self):
        r"""创建密钥所有的算法类型，支持的取值：AES_256,SM4
        :rtype: str
        """
        return self._Algorithm

    @Algorithm.setter
    def Algorithm(self, Algorithm):
        self._Algorithm = Algorithm

    @property
    def Description(self):
        r"""密钥的描述，最大1024字节
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Tags(self):
        r"""标签列表
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._Alias = params.get("Alias")
        self._Algorithm = params.get("Algorithm")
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
        


class CreateWhiteBoxKeyResponse(AbstractModel):
    r"""CreateWhiteBoxKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EncryptKey: 用于加密的密钥，base64编码
        :type EncryptKey: str
        :param _DecryptKey: 用于解密的密钥，base64编码
        :type DecryptKey: str
        :param _KeyId: 白盒密钥的全局唯一标识符
        :type KeyId: str
        :param _TagCode: 标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误
        :type TagCode: int
        :param _TagMsg: 标签操作的返回信息
        :type TagMsg: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EncryptKey = None
        self._DecryptKey = None
        self._KeyId = None
        self._TagCode = None
        self._TagMsg = None
        self._RequestId = None

    @property
    def EncryptKey(self):
        r"""用于加密的密钥，base64编码
        :rtype: str
        """
        return self._EncryptKey

    @EncryptKey.setter
    def EncryptKey(self, EncryptKey):
        self._EncryptKey = EncryptKey

    @property
    def DecryptKey(self):
        r"""用于解密的密钥，base64编码
        :rtype: str
        """
        return self._DecryptKey

    @DecryptKey.setter
    def DecryptKey(self, DecryptKey):
        self._DecryptKey = DecryptKey

    @property
    def KeyId(self):
        r"""白盒密钥的全局唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def TagCode(self):
        r"""标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误
        :rtype: int
        """
        return self._TagCode

    @TagCode.setter
    def TagCode(self, TagCode):
        self._TagCode = TagCode

    @property
    def TagMsg(self):
        r"""标签操作的返回信息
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
        self._EncryptKey = params.get("EncryptKey")
        self._DecryptKey = params.get("DecryptKey")
        self._KeyId = params.get("KeyId")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._RequestId = params.get("RequestId")


class DataKey(AbstractModel):
    r"""数据密钥属性

    """

    def __init__(self):
        r"""
        :param _DataKeyId: DataKey的全局唯一标识。
        :type DataKeyId: str
        """
        self._DataKeyId = None

    @property
    def DataKeyId(self):
        r"""DataKey的全局唯一标识。
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DataKeyMetadata(AbstractModel):
    r"""数据密钥属性信息

    """

    def __init__(self):
        r"""
        :param _DataKeyId: <p>DataKey的全局唯一标识</p>
        :type DataKeyId: str
        :param _KeyId: <p>CMK的全局唯一标识</p>
        :type KeyId: str
        :param _KeyName: <p>CMK的名称</p>
        :type KeyName: str
        :param _DataKeyName: <p>作为密钥更容易辨识，更容易被人看懂的数据密钥名称</p>
        :type DataKeyName: str
        :param _NumberOfBytes: <p>数据密钥的长度,单位字节</p>
        :type NumberOfBytes: int
        :param _CreateTime: <p>密钥创建时间</p>
        :type CreateTime: int
        :param _Description: <p>DataKey的描述</p>
        :type Description: str
        :param _KeyState: <p>DataKey的状态， 取值为：Enabled | Disabled | PendingDelete</p>
        :type KeyState: str
        :param _CreatorUin: <p>创建者</p>
        :type CreatorUin: int
        :param _Owner: <p>数据密钥的创建者，用户创建的为 user，授权各云产品自动创建的为对应的产品名</p>
        :type Owner: str
        :param _DeletionDate: <p>计划删除的时间</p>
        :type DeletionDate: int
        :param _Origin: <p>DataKey 密钥材料类型，由KMS创建的为： TENCENT_KMS， 由用户导入的类型为：EXTERNAL</p>
        :type Origin: str
        :param _HsmClusterId: <p>HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）</p>
        :type HsmClusterId: str
        :param _ResourceId: <p>资源ID，格式：creatorUin/$creatorUin/$dataKeyId</p>
        :type ResourceId: str
        :param _IsSyncReplica: <p>密钥是否是主副本。0:主本，1:同步副本。</p>
        :type IsSyncReplica: int
        :param _SourceRegion: <p>同步的原始地域</p>
        :type SourceRegion: str
        :param _SyncStatus: <p>密钥同步的状态，0:未同步，1:同步成功，2:同步失败，3:同步中。</p>
        :type SyncStatus: int
        :param _SyncMessages: <p>同步的结果描述</p>
        :type SyncMessages: str
        :param _SyncStartTime: <p>同步的开始时间</p>
        :type SyncStartTime: int
        :param _SyncEndTime: <p>同步的结束时间</p>
        :type SyncEndTime: int
        :param _SourceHsmClusterId: <p>同步的原始集群，如果为空，是公有云公共集群</p>
        :type SourceHsmClusterId: str
        :param _AccountAppId: <p>成员账号appId</p>
        :type AccountAppId: int
        :param _AccountUin: <p>成员账号uin</p>
        :type AccountUin: int
        :param _AccountName: <p>成员账号名称</p>
        :type AccountName: str
        :param _CreatorUinString: <p>创建者UIN</p>
        :type CreatorUinString: str
        """
        self._DataKeyId = None
        self._KeyId = None
        self._KeyName = None
        self._DataKeyName = None
        self._NumberOfBytes = None
        self._CreateTime = None
        self._Description = None
        self._KeyState = None
        self._CreatorUin = None
        self._Owner = None
        self._DeletionDate = None
        self._Origin = None
        self._HsmClusterId = None
        self._ResourceId = None
        self._IsSyncReplica = None
        self._SourceRegion = None
        self._SyncStatus = None
        self._SyncMessages = None
        self._SyncStartTime = None
        self._SyncEndTime = None
        self._SourceHsmClusterId = None
        self._AccountAppId = None
        self._AccountUin = None
        self._AccountName = None
        self._CreatorUinString = None

    @property
    def DataKeyId(self):
        r"""<p>DataKey的全局唯一标识</p>
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def KeyId(self):
        r"""<p>CMK的全局唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def KeyName(self):
        r"""<p>CMK的名称</p>
        :rtype: str
        """
        return self._KeyName

    @KeyName.setter
    def KeyName(self, KeyName):
        self._KeyName = KeyName

    @property
    def DataKeyName(self):
        r"""<p>作为密钥更容易辨识，更容易被人看懂的数据密钥名称</p>
        :rtype: str
        """
        return self._DataKeyName

    @DataKeyName.setter
    def DataKeyName(self, DataKeyName):
        self._DataKeyName = DataKeyName

    @property
    def NumberOfBytes(self):
        r"""<p>数据密钥的长度,单位字节</p>
        :rtype: int
        """
        return self._NumberOfBytes

    @NumberOfBytes.setter
    def NumberOfBytes(self, NumberOfBytes):
        self._NumberOfBytes = NumberOfBytes

    @property
    def CreateTime(self):
        r"""<p>密钥创建时间</p>
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Description(self):
        r"""<p>DataKey的描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KeyState(self):
        r"""<p>DataKey的状态， 取值为：Enabled | Disabled | PendingDelete</p>
        :rtype: str
        """
        return self._KeyState

    @KeyState.setter
    def KeyState(self, KeyState):
        self._KeyState = KeyState

    @property
    def CreatorUin(self):
        r"""<p>创建者</p>
        :rtype: int
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def Owner(self):
        r"""<p>数据密钥的创建者，用户创建的为 user，授权各云产品自动创建的为对应的产品名</p>
        :rtype: str
        """
        return self._Owner

    @Owner.setter
    def Owner(self, Owner):
        self._Owner = Owner

    @property
    def DeletionDate(self):
        r"""<p>计划删除的时间</p>
        :rtype: int
        """
        return self._DeletionDate

    @DeletionDate.setter
    def DeletionDate(self, DeletionDate):
        self._DeletionDate = DeletionDate

    @property
    def Origin(self):
        r"""<p>DataKey 密钥材料类型，由KMS创建的为： TENCENT_KMS， 由用户导入的类型为：EXTERNAL</p>
        :rtype: str
        """
        return self._Origin

    @Origin.setter
    def Origin(self, Origin):
        self._Origin = Origin

    @property
    def HsmClusterId(self):
        r"""<p>HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId

    @property
    def ResourceId(self):
        r"""<p>资源ID，格式：creatorUin/$creatorUin/$dataKeyId</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def IsSyncReplica(self):
        r"""<p>密钥是否是主副本。0:主本，1:同步副本。</p>
        :rtype: int
        """
        return self._IsSyncReplica

    @IsSyncReplica.setter
    def IsSyncReplica(self, IsSyncReplica):
        self._IsSyncReplica = IsSyncReplica

    @property
    def SourceRegion(self):
        r"""<p>同步的原始地域</p>
        :rtype: str
        """
        return self._SourceRegion

    @SourceRegion.setter
    def SourceRegion(self, SourceRegion):
        self._SourceRegion = SourceRegion

    @property
    def SyncStatus(self):
        r"""<p>密钥同步的状态，0:未同步，1:同步成功，2:同步失败，3:同步中。</p>
        :rtype: int
        """
        return self._SyncStatus

    @SyncStatus.setter
    def SyncStatus(self, SyncStatus):
        self._SyncStatus = SyncStatus

    @property
    def SyncMessages(self):
        r"""<p>同步的结果描述</p>
        :rtype: str
        """
        return self._SyncMessages

    @SyncMessages.setter
    def SyncMessages(self, SyncMessages):
        self._SyncMessages = SyncMessages

    @property
    def SyncStartTime(self):
        r"""<p>同步的开始时间</p>
        :rtype: int
        """
        return self._SyncStartTime

    @SyncStartTime.setter
    def SyncStartTime(self, SyncStartTime):
        self._SyncStartTime = SyncStartTime

    @property
    def SyncEndTime(self):
        r"""<p>同步的结束时间</p>
        :rtype: int
        """
        return self._SyncEndTime

    @SyncEndTime.setter
    def SyncEndTime(self, SyncEndTime):
        self._SyncEndTime = SyncEndTime

    @property
    def SourceHsmClusterId(self):
        r"""<p>同步的原始集群，如果为空，是公有云公共集群</p>
        :rtype: str
        """
        return self._SourceHsmClusterId

    @SourceHsmClusterId.setter
    def SourceHsmClusterId(self, SourceHsmClusterId):
        self._SourceHsmClusterId = SourceHsmClusterId

    @property
    def AccountAppId(self):
        r"""<p>成员账号appId</p>
        :rtype: int
        """
        return self._AccountAppId

    @AccountAppId.setter
    def AccountAppId(self, AccountAppId):
        self._AccountAppId = AccountAppId

    @property
    def AccountUin(self):
        r"""<p>成员账号uin</p>
        :rtype: int
        """
        return self._AccountUin

    @AccountUin.setter
    def AccountUin(self, AccountUin):
        self._AccountUin = AccountUin

    @property
    def AccountName(self):
        r"""<p>成员账号名称</p>
        :rtype: str
        """
        return self._AccountName

    @AccountName.setter
    def AccountName(self, AccountName):
        self._AccountName = AccountName

    @property
    def CreatorUinString(self):
        r"""<p>创建者UIN</p>
        :rtype: str
        """
        return self._CreatorUinString

    @CreatorUinString.setter
    def CreatorUinString(self, CreatorUinString):
        self._CreatorUinString = CreatorUinString


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        self._KeyId = params.get("KeyId")
        self._KeyName = params.get("KeyName")
        self._DataKeyName = params.get("DataKeyName")
        self._NumberOfBytes = params.get("NumberOfBytes")
        self._CreateTime = params.get("CreateTime")
        self._Description = params.get("Description")
        self._KeyState = params.get("KeyState")
        self._CreatorUin = params.get("CreatorUin")
        self._Owner = params.get("Owner")
        self._DeletionDate = params.get("DeletionDate")
        self._Origin = params.get("Origin")
        self._HsmClusterId = params.get("HsmClusterId")
        self._ResourceId = params.get("ResourceId")
        self._IsSyncReplica = params.get("IsSyncReplica")
        self._SourceRegion = params.get("SourceRegion")
        self._SyncStatus = params.get("SyncStatus")
        self._SyncMessages = params.get("SyncMessages")
        self._SyncStartTime = params.get("SyncStartTime")
        self._SyncEndTime = params.get("SyncEndTime")
        self._SourceHsmClusterId = params.get("SourceHsmClusterId")
        self._AccountAppId = params.get("AccountAppId")
        self._AccountUin = params.get("AccountUin")
        self._AccountName = params.get("AccountName")
        self._CreatorUinString = params.get("CreatorUinString")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DecryptRequest(AbstractModel):
    r"""Decrypt请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CiphertextBlob: <p>待解密的密文数据</p>
        :type CiphertextBlob: str
        :param _EncryptionContext: <p>key/value对的json字符串，如果Encrypt指定了该参数，则在调用Decrypt API时需要提供同样的参数，最大支持1024字符</p>
        :type EncryptionContext: str
        :param _EncryptionPublicKey: <p>PEM 格式公钥字符串，如果是ML-KEM算法的公钥则为原始 ML-KEM 公钥字节的 RFC 4648 标准 Base64，支持 RSA2048，RSA3072，RSA4096 ，ML_KEM_768，ML_KEM_1024 和 SM2 公钥，用于对返回数据中的 Plaintext 值进行加密。若为空，则不对 Plaintext 值加密。</p>
        :type EncryptionPublicKey: str
        :param _EncryptionAlgorithm: <p>非对称加密算法，配合 EncryptionPublicKey 对返回数据进行加密。目前支持：SM2（以 C1C3C2 格式返回密文），SM2_C1C3C2_ASN1 （以 C1C3C2 ASN1 格式返回密文），RSAES_OAEP_SHA_1，RSAES_OAEP_SHA_256，ML_KEM_768，ML_KEM_1024。若为空，则默认为 SM2。</p>
        :type EncryptionAlgorithm: str
        :param _KemKdf: <p>该字段只对ML-KEM算法场景有效，ML-KEM 共享秘密的密钥派生算法，只对 ML-KEM 算法场景有效，仅在 EncryptionAlgorithm 为 ML_KEM_768 或 ML_KEM_1024 时有效。当前仅支持 HKDF-SHA256，未指定时默认使用该算法。</p><p>客户端先使用与 KemAlgorithm 匹配的 ML-KEM 私钥解封装响应中的 KemCiphertext，得到 32 字节共享秘密：<br>shared_secret = ML-KEM-Decapsulate(<br>    private_key,<br>    Base64Decode(KemCiphertext)<br>)</p><p>再按以下固定参数派生 KEK：<br>KEK = HKDF-SHA256(<br>    IKM    = shared_secret,<br>    salt   = 未提供,<br>    info   = ASCII(&quot;tencent-kms-dek-delivery-ml-kem&quot;),<br>    length = 32 或 16<br>)</p><p>DekWrapAlgorithm=AES_256_GCM 时，KEK 长度为 32 字节。<br>DekWrapAlgorithm=SM4_GCM 时，KEK 长度为 16 字节。<br>salt目前不需要提供，Python 中 salt=None，Go 中传 nil。<br>info区分大小写，固定为&quot;tencent-kms-dek-delivery-ml-kem&quot;。<br>共享秘密和 KEK 不得持久化、传输或记录到日志中。</p>
        :type KemKdf: str
        :param _DekWrapAlgorithm: <p>该字段只对ML-KEM算法场景有效，ML-KEM 场景下保护返回数据密钥 DEK 的算法，可选 AES_256_GCM 或 SM4_GCM；未指定时默认使用 AES_256_GCM。</p><p>客户端执行 GCM 认证解密前，必须按以下字节协议计算 AAD。|| 表示字节拼接，u32be(n) 表示 4 字节无符号大端整数：</p><p>AAD = u32be(len(F1)) || F1<br>   || u32be(len(F2)) || F2<br>   || u32be(len(F3)) || F3<br>   || u32be(len(F4)) || F4</p><p>F1 = UTF8(请求中的 KeyId)<br>F2 = ASCII(响应中的 KemAlgorithm)<br>F3 = ASCII(响应中的 DekWrapAlgorithm)<br>F4 = UTF8(请求中 EncryptionContext 解码后的原始字符串值)<br>len(Fn) 是字段编码后的字节长度，不是字符数量。未传 EncryptionContext 时，F4 为零长度字节串，但仍须写入 u32be(0)。EncryptionContext 不得重新格式化或重新序列化，否则会导致 AAD 不一致和 GCM 认证失败。</p>
        :type DekWrapAlgorithm: str
        """
        self._CiphertextBlob = None
        self._EncryptionContext = None
        self._EncryptionPublicKey = None
        self._EncryptionAlgorithm = None
        self._KemKdf = None
        self._DekWrapAlgorithm = None

    @property
    def CiphertextBlob(self):
        r"""<p>待解密的密文数据</p>
        :rtype: str
        """
        return self._CiphertextBlob

    @CiphertextBlob.setter
    def CiphertextBlob(self, CiphertextBlob):
        self._CiphertextBlob = CiphertextBlob

    @property
    def EncryptionContext(self):
        r"""<p>key/value对的json字符串，如果Encrypt指定了该参数，则在调用Decrypt API时需要提供同样的参数，最大支持1024字符</p>
        :rtype: str
        """
        return self._EncryptionContext

    @EncryptionContext.setter
    def EncryptionContext(self, EncryptionContext):
        self._EncryptionContext = EncryptionContext

    @property
    def EncryptionPublicKey(self):
        r"""<p>PEM 格式公钥字符串，如果是ML-KEM算法的公钥则为原始 ML-KEM 公钥字节的 RFC 4648 标准 Base64，支持 RSA2048，RSA3072，RSA4096 ，ML_KEM_768，ML_KEM_1024 和 SM2 公钥，用于对返回数据中的 Plaintext 值进行加密。若为空，则不对 Plaintext 值加密。</p>
        :rtype: str
        """
        return self._EncryptionPublicKey

    @EncryptionPublicKey.setter
    def EncryptionPublicKey(self, EncryptionPublicKey):
        self._EncryptionPublicKey = EncryptionPublicKey

    @property
    def EncryptionAlgorithm(self):
        r"""<p>非对称加密算法，配合 EncryptionPublicKey 对返回数据进行加密。目前支持：SM2（以 C1C3C2 格式返回密文），SM2_C1C3C2_ASN1 （以 C1C3C2 ASN1 格式返回密文），RSAES_OAEP_SHA_1，RSAES_OAEP_SHA_256，ML_KEM_768，ML_KEM_1024。若为空，则默认为 SM2。</p>
        :rtype: str
        """
        return self._EncryptionAlgorithm

    @EncryptionAlgorithm.setter
    def EncryptionAlgorithm(self, EncryptionAlgorithm):
        self._EncryptionAlgorithm = EncryptionAlgorithm

    @property
    def KemKdf(self):
        r"""<p>该字段只对ML-KEM算法场景有效，ML-KEM 共享秘密的密钥派生算法，只对 ML-KEM 算法场景有效，仅在 EncryptionAlgorithm 为 ML_KEM_768 或 ML_KEM_1024 时有效。当前仅支持 HKDF-SHA256，未指定时默认使用该算法。</p><p>客户端先使用与 KemAlgorithm 匹配的 ML-KEM 私钥解封装响应中的 KemCiphertext，得到 32 字节共享秘密：<br>shared_secret = ML-KEM-Decapsulate(<br>    private_key,<br>    Base64Decode(KemCiphertext)<br>)</p><p>再按以下固定参数派生 KEK：<br>KEK = HKDF-SHA256(<br>    IKM    = shared_secret,<br>    salt   = 未提供,<br>    info   = ASCII(&quot;tencent-kms-dek-delivery-ml-kem&quot;),<br>    length = 32 或 16<br>)</p><p>DekWrapAlgorithm=AES_256_GCM 时，KEK 长度为 32 字节。<br>DekWrapAlgorithm=SM4_GCM 时，KEK 长度为 16 字节。<br>salt目前不需要提供，Python 中 salt=None，Go 中传 nil。<br>info区分大小写，固定为&quot;tencent-kms-dek-delivery-ml-kem&quot;。<br>共享秘密和 KEK 不得持久化、传输或记录到日志中。</p>
        :rtype: str
        """
        return self._KemKdf

    @KemKdf.setter
    def KemKdf(self, KemKdf):
        self._KemKdf = KemKdf

    @property
    def DekWrapAlgorithm(self):
        r"""<p>该字段只对ML-KEM算法场景有效，ML-KEM 场景下保护返回数据密钥 DEK 的算法，可选 AES_256_GCM 或 SM4_GCM；未指定时默认使用 AES_256_GCM。</p><p>客户端执行 GCM 认证解密前，必须按以下字节协议计算 AAD。|| 表示字节拼接，u32be(n) 表示 4 字节无符号大端整数：</p><p>AAD = u32be(len(F1)) || F1<br>   || u32be(len(F2)) || F2<br>   || u32be(len(F3)) || F3<br>   || u32be(len(F4)) || F4</p><p>F1 = UTF8(请求中的 KeyId)<br>F2 = ASCII(响应中的 KemAlgorithm)<br>F3 = ASCII(响应中的 DekWrapAlgorithm)<br>F4 = UTF8(请求中 EncryptionContext 解码后的原始字符串值)<br>len(Fn) 是字段编码后的字节长度，不是字符数量。未传 EncryptionContext 时，F4 为零长度字节串，但仍须写入 u32be(0)。EncryptionContext 不得重新格式化或重新序列化，否则会导致 AAD 不一致和 GCM 认证失败。</p>
        :rtype: str
        """
        return self._DekWrapAlgorithm

    @DekWrapAlgorithm.setter
    def DekWrapAlgorithm(self, DekWrapAlgorithm):
        self._DekWrapAlgorithm = DekWrapAlgorithm


    def _deserialize(self, params):
        self._CiphertextBlob = params.get("CiphertextBlob")
        self._EncryptionContext = params.get("EncryptionContext")
        self._EncryptionPublicKey = params.get("EncryptionPublicKey")
        self._EncryptionAlgorithm = params.get("EncryptionAlgorithm")
        self._KemKdf = params.get("KemKdf")
        self._DekWrapAlgorithm = params.get("DekWrapAlgorithm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DecryptResponse(AbstractModel):
    r"""Decrypt返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的全局唯一标识</p>
        :type KeyId: str
        :param _Plaintext: <p>若调用时未提供 EncryptionPublicKey，该字段值为生成的数据密钥 DataKey 的 Base64 编码的明文，需进行 Base64 解码以获取 DataKey 明文；若调用时提供了RSA或者SM2的 EncryptionPublicKey，则该字段值为使用 EncryptionPublicKey 公钥进行非对称加密后的 Base64 编码的密文。需在 Base64 解码后，使用用户上传的公钥对应的私钥进行进一步解密，以获取 DataKey 明文；如果EncryptionPublicKey 是 ML-KEM 算法公钥，客户端须先执行标准 Base64 解码，并按以下格式拆分：<br>wrapped   = Base64Decode(Plaintext)<br>wrapped   = nonce[12] || ciphertext || tag[16]<br>nonce       = wrapped[0:12]<br>ciphertext = wrapped[12:-16]<br>tag            = wrapped[-16:]</p><p>最后使用 KemKdf 派生的 KEK（派生方法详见KemKdf字段描述）和计算的 AAD （派生方法详见DekWrapAlgorithm字段描述中AAD计算方法）执行认证解密：<br>DEK = GCM-Decrypt(<br>    algorithm  = AES-256 或 SM4,<br>    key        = KEK,<br>    nonce      = nonce,<br>    ciphertext = ciphertext,<br>    tag        = tag,<br>    aad        = AAD<br>)<br>AES-GCM 和 SM4-GCM 均不使用填充。认证失败时必须终止处理，不得忽略 AAD 重试或使用未认证的输出。</p>
        :type Plaintext: str
        :param _KemCiphertext: <p>ML-KEM 封装密文的 Base64 编码，用于接收方解封装共享密钥。</p>
        :type KemCiphertext: str
        :param _KemAlgorithm: <p>实际使用的 ML-KEM 算法（ML_KEM_768 或 ML_KEM_1024）。</p>
        :type KemAlgorithm: str
        :param _DekWrapAlgorithm: <p>ML-KEM 交付时实际用于加密返回数据的算法（AES_256_GCM 或 SM4_GCM）。</p>
        :type DekWrapAlgorithm: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._Plaintext = None
        self._KemCiphertext = None
        self._KemAlgorithm = None
        self._DekWrapAlgorithm = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""<p>CMK的全局唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Plaintext(self):
        r"""<p>若调用时未提供 EncryptionPublicKey，该字段值为生成的数据密钥 DataKey 的 Base64 编码的明文，需进行 Base64 解码以获取 DataKey 明文；若调用时提供了RSA或者SM2的 EncryptionPublicKey，则该字段值为使用 EncryptionPublicKey 公钥进行非对称加密后的 Base64 编码的密文。需在 Base64 解码后，使用用户上传的公钥对应的私钥进行进一步解密，以获取 DataKey 明文；如果EncryptionPublicKey 是 ML-KEM 算法公钥，客户端须先执行标准 Base64 解码，并按以下格式拆分：<br>wrapped   = Base64Decode(Plaintext)<br>wrapped   = nonce[12] || ciphertext || tag[16]<br>nonce       = wrapped[0:12]<br>ciphertext = wrapped[12:-16]<br>tag            = wrapped[-16:]</p><p>最后使用 KemKdf 派生的 KEK（派生方法详见KemKdf字段描述）和计算的 AAD （派生方法详见DekWrapAlgorithm字段描述中AAD计算方法）执行认证解密：<br>DEK = GCM-Decrypt(<br>    algorithm  = AES-256 或 SM4,<br>    key        = KEK,<br>    nonce      = nonce,<br>    ciphertext = ciphertext,<br>    tag        = tag,<br>    aad        = AAD<br>)<br>AES-GCM 和 SM4-GCM 均不使用填充。认证失败时必须终止处理，不得忽略 AAD 重试或使用未认证的输出。</p>
        :rtype: str
        """
        return self._Plaintext

    @Plaintext.setter
    def Plaintext(self, Plaintext):
        self._Plaintext = Plaintext

    @property
    def KemCiphertext(self):
        r"""<p>ML-KEM 封装密文的 Base64 编码，用于接收方解封装共享密钥。</p>
        :rtype: str
        """
        return self._KemCiphertext

    @KemCiphertext.setter
    def KemCiphertext(self, KemCiphertext):
        self._KemCiphertext = KemCiphertext

    @property
    def KemAlgorithm(self):
        r"""<p>实际使用的 ML-KEM 算法（ML_KEM_768 或 ML_KEM_1024）。</p>
        :rtype: str
        """
        return self._KemAlgorithm

    @KemAlgorithm.setter
    def KemAlgorithm(self, KemAlgorithm):
        self._KemAlgorithm = KemAlgorithm

    @property
    def DekWrapAlgorithm(self):
        r"""<p>ML-KEM 交付时实际用于加密返回数据的算法（AES_256_GCM 或 SM4_GCM）。</p>
        :rtype: str
        """
        return self._DekWrapAlgorithm

    @DekWrapAlgorithm.setter
    def DekWrapAlgorithm(self, DekWrapAlgorithm):
        self._DekWrapAlgorithm = DekWrapAlgorithm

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
        self._KeyId = params.get("KeyId")
        self._Plaintext = params.get("Plaintext")
        self._KemCiphertext = params.get("KemCiphertext")
        self._KemAlgorithm = params.get("KemAlgorithm")
        self._DekWrapAlgorithm = params.get("DekWrapAlgorithm")
        self._RequestId = params.get("RequestId")


class DeleteImportedKeyMaterialRequest(AbstractModel):
    r"""DeleteImportedKeyMaterial请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>指定需要删除密钥材料的EXTERNAL CMK。可通过查询主密钥列表接口获取或在控制台 CMK 列表查看。</p>
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""<p>指定需要删除密钥材料的EXTERNAL CMK。可通过查询主密钥列表接口获取或在控制台 CMK 列表查看。</p>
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
        


class DeleteImportedKeyMaterialResponse(AbstractModel):
    r"""DeleteImportedKeyMaterial返回参数结构体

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


class DeleteWhiteBoxKeyRequest(AbstractModel):
    r"""DeleteWhiteBoxKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 白盒密钥的全局唯一标识符
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""白盒密钥的全局唯一标识符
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
        


class DeleteWhiteBoxKeyResponse(AbstractModel):
    r"""DeleteWhiteBoxKey返回参数结构体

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


class DescribeDataKeyRequest(AbstractModel):
    r"""DescribeDataKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: 数据密钥全局唯一标识符
        :type DataKeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyId = None
        self._MemberAccount = None

    @property
    def DataKeyId(self):
        r"""数据密钥全局唯一标识符
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDataKeyResponse(AbstractModel):
    r"""DescribeDataKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyMetadata: 数据密钥属性信息
        :type DataKeyMetadata: :class:`tencentcloud.kms.v20190118.models.DataKeyMetadata`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DataKeyMetadata = None
        self._RequestId = None

    @property
    def DataKeyMetadata(self):
        r"""数据密钥属性信息
        :rtype: :class:`tencentcloud.kms.v20190118.models.DataKeyMetadata`
        """
        return self._DataKeyMetadata

    @DataKeyMetadata.setter
    def DataKeyMetadata(self, DataKeyMetadata):
        self._DataKeyMetadata = DataKeyMetadata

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
        if params.get("DataKeyMetadata") is not None:
            self._DataKeyMetadata = DataKeyMetadata()
            self._DataKeyMetadata._deserialize(params.get("DataKeyMetadata"))
        self._RequestId = params.get("RequestId")


class DescribeDataKeysRequest(AbstractModel):
    r"""DescribeDataKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyIds: <p>查询DataKey的ID列表，批量查询一次最多支持100个DataKeyId。可通过数据密钥列表接口获取或在控制台查看。</p>
        :type DataKeyIds: list of str
        :param _MemberAccount: <p>可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。</p>
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyIds = None
        self._MemberAccount = None

    @property
    def DataKeyIds(self):
        r"""<p>查询DataKey的ID列表，批量查询一次最多支持100个DataKeyId。可通过数据密钥列表接口获取或在控制台查看。</p>
        :rtype: list of str
        """
        return self._DataKeyIds

    @DataKeyIds.setter
    def DataKeyIds(self, DataKeyIds):
        self._DataKeyIds = DataKeyIds

    @property
    def MemberAccount(self):
        r"""<p>可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。</p>
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyIds = params.get("DataKeyIds")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDataKeysResponse(AbstractModel):
    r"""DescribeDataKeys返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyMetadatas: <p>返回数据密钥属性信息列表</p>
        :type DataKeyMetadatas: list of DataKeyMetadata
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DataKeyMetadatas = None
        self._RequestId = None

    @property
    def DataKeyMetadatas(self):
        r"""<p>返回数据密钥属性信息列表</p>
        :rtype: list of DataKeyMetadata
        """
        return self._DataKeyMetadatas

    @DataKeyMetadatas.setter
    def DataKeyMetadatas(self, DataKeyMetadatas):
        self._DataKeyMetadatas = DataKeyMetadatas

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
        if params.get("DataKeyMetadatas") is not None:
            self._DataKeyMetadatas = []
            for item in params.get("DataKeyMetadatas"):
                obj = DataKeyMetadata()
                obj._deserialize(item)
                self._DataKeyMetadatas.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeKeyRequest(AbstractModel):
    r"""DescribeKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK全局唯一标识符
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""CMK全局唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKeyResponse(AbstractModel):
    r"""DescribeKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyMetadata: 密钥属性信息。
        :type KeyMetadata: :class:`tencentcloud.kms.v20190118.models.KeyMetadata`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyMetadata = None
        self._RequestId = None

    @property
    def KeyMetadata(self):
        r"""密钥属性信息。
        :rtype: :class:`tencentcloud.kms.v20190118.models.KeyMetadata`
        """
        return self._KeyMetadata

    @KeyMetadata.setter
    def KeyMetadata(self, KeyMetadata):
        self._KeyMetadata = KeyMetadata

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
        if params.get("KeyMetadata") is not None:
            self._KeyMetadata = KeyMetadata()
            self._KeyMetadata._deserialize(params.get("KeyMetadata"))
        self._RequestId = params.get("RequestId")


class DescribeKeysRequest(AbstractModel):
    r"""DescribeKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyIds: <p>查询CMK的ID列表，批量查询一次最多支持100个KeyId。可通过查询主密钥列表接口获取或在控制台 CMK 列表查看。</p>
        :type KeyIds: list of str
        :param _MemberAccount: <p>可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。</p>
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyIds = None
        self._MemberAccount = None

    @property
    def KeyIds(self):
        r"""<p>查询CMK的ID列表，批量查询一次最多支持100个KeyId。可通过查询主密钥列表接口获取或在控制台 CMK 列表查看。</p>
        :rtype: list of str
        """
        return self._KeyIds

    @KeyIds.setter
    def KeyIds(self, KeyIds):
        self._KeyIds = KeyIds

    @property
    def MemberAccount(self):
        r"""<p>可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。</p>
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyIds = params.get("KeyIds")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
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
        :param _KeyMetadatas: <p>返回的属性信息列表</p>
        :type KeyMetadatas: list of KeyMetadata
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyMetadatas = None
        self._RequestId = None

    @property
    def KeyMetadatas(self):
        r"""<p>返回的属性信息列表</p>
        :rtype: list of KeyMetadata
        """
        return self._KeyMetadatas

    @KeyMetadatas.setter
    def KeyMetadatas(self, KeyMetadatas):
        self._KeyMetadatas = KeyMetadatas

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
        if params.get("KeyMetadatas") is not None:
            self._KeyMetadatas = []
            for item in params.get("KeyMetadatas"):
                obj = KeyMetadata()
                obj._deserialize(item)
                self._KeyMetadatas.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeWhiteBoxDecryptKeyRequest(AbstractModel):
    r"""DescribeWhiteBoxDecryptKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>白盒密钥的全局唯一标识符</p>
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""<p>白盒密钥的全局唯一标识符</p>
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
        


class DescribeWhiteBoxDecryptKeyResponse(AbstractModel):
    r"""DescribeWhiteBoxDecryptKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DecryptKey: <p>白盒解密密钥，base64编码</p>
        :type DecryptKey: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DecryptKey = None
        self._RequestId = None

    @property
    def DecryptKey(self):
        r"""<p>白盒解密密钥，base64编码</p>
        :rtype: str
        """
        return self._DecryptKey

    @DecryptKey.setter
    def DecryptKey(self, DecryptKey):
        self._DecryptKey = DecryptKey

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
        self._DecryptKey = params.get("DecryptKey")
        self._RequestId = params.get("RequestId")


class DescribeWhiteBoxDeviceFingerprintsRequest(AbstractModel):
    r"""DescribeWhiteBoxDeviceFingerprints请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 白盒密钥ID
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""白盒密钥ID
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
        


class DescribeWhiteBoxDeviceFingerprintsResponse(AbstractModel):
    r"""DescribeWhiteBoxDeviceFingerprints返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceFingerprints: 设备指纹列表
        :type DeviceFingerprints: list of DeviceFingerprint
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DeviceFingerprints = None
        self._RequestId = None

    @property
    def DeviceFingerprints(self):
        r"""设备指纹列表
        :rtype: list of DeviceFingerprint
        """
        return self._DeviceFingerprints

    @DeviceFingerprints.setter
    def DeviceFingerprints(self, DeviceFingerprints):
        self._DeviceFingerprints = DeviceFingerprints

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
        if params.get("DeviceFingerprints") is not None:
            self._DeviceFingerprints = []
            for item in params.get("DeviceFingerprints"):
                obj = DeviceFingerprint()
                obj._deserialize(item)
                self._DeviceFingerprints.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeWhiteBoxKeyDetailsRequest(AbstractModel):
    r"""DescribeWhiteBoxKeyDetails请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyStatus: 过滤条件：密钥的状态，0：disabled，1：enabled
        :type KeyStatus: int
        :param _Offset: 含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0
        :type Offset: int
        :param _Limit: 含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为0, 表示不分页
        :type Limit: int
        :param _TagFilters: 标签过滤条件
        :type TagFilters: list of TagFilter
        """
        self._KeyStatus = None
        self._Offset = None
        self._Limit = None
        self._TagFilters = None

    @property
    def KeyStatus(self):
        r"""过滤条件：密钥的状态，0：disabled，1：enabled
        :rtype: int
        """
        return self._KeyStatus

    @KeyStatus.setter
    def KeyStatus(self, KeyStatus):
        self._KeyStatus = KeyStatus

    @property
    def Offset(self):
        r"""含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为0, 表示不分页
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def TagFilters(self):
        r"""标签过滤条件
        :rtype: list of TagFilter
        """
        return self._TagFilters

    @TagFilters.setter
    def TagFilters(self, TagFilters):
        self._TagFilters = TagFilters


    def _deserialize(self, params):
        self._KeyStatus = params.get("KeyStatus")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("TagFilters") is not None:
            self._TagFilters = []
            for item in params.get("TagFilters"):
                obj = TagFilter()
                obj._deserialize(item)
                self._TagFilters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeWhiteBoxKeyDetailsResponse(AbstractModel):
    r"""DescribeWhiteBoxKeyDetails返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyInfos: 白盒密钥信息列表。
        :type KeyInfos: list of WhiteboxKeyInfo
        :param _TotalCount: 白盒密钥总数。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyInfos = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def KeyInfos(self):
        r"""白盒密钥信息列表。
        :rtype: list of WhiteboxKeyInfo
        """
        return self._KeyInfos

    @KeyInfos.setter
    def KeyInfos(self, KeyInfos):
        self._KeyInfos = KeyInfos

    @property
    def TotalCount(self):
        r"""白盒密钥总数。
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
        if params.get("KeyInfos") is not None:
            self._KeyInfos = []
            for item in params.get("KeyInfos"):
                obj = WhiteboxKeyInfo()
                obj._deserialize(item)
                self._KeyInfos.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeWhiteBoxKeyRequest(AbstractModel):
    r"""DescribeWhiteBoxKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 白盒密钥的全局唯一标识符
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""白盒密钥的全局唯一标识符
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
        


class DescribeWhiteBoxKeyResponse(AbstractModel):
    r"""DescribeWhiteBoxKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyInfo: 白盒密钥信息
        :type KeyInfo: :class:`tencentcloud.kms.v20190118.models.WhiteboxKeyInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyInfo = None
        self._RequestId = None

    @property
    def KeyInfo(self):
        r"""白盒密钥信息
        :rtype: :class:`tencentcloud.kms.v20190118.models.WhiteboxKeyInfo`
        """
        return self._KeyInfo

    @KeyInfo.setter
    def KeyInfo(self, KeyInfo):
        self._KeyInfo = KeyInfo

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
        if params.get("KeyInfo") is not None:
            self._KeyInfo = WhiteboxKeyInfo()
            self._KeyInfo._deserialize(params.get("KeyInfo"))
        self._RequestId = params.get("RequestId")


class DescribeWhiteBoxServiceStatusRequest(AbstractModel):
    r"""DescribeWhiteBoxServiceStatus请求参数结构体

    """


class DescribeWhiteBoxServiceStatusResponse(AbstractModel):
    r"""DescribeWhiteBoxServiceStatus返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ServiceEnabled: 用户的白盒密钥服务是否可用
        :type ServiceEnabled: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ServiceEnabled = None
        self._RequestId = None

    @property
    def ServiceEnabled(self):
        r"""用户的白盒密钥服务是否可用
        :rtype: bool
        """
        return self._ServiceEnabled

    @ServiceEnabled.setter
    def ServiceEnabled(self, ServiceEnabled):
        self._ServiceEnabled = ServiceEnabled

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
        self._RequestId = params.get("RequestId")


class DestinationSyncConfig(AbstractModel):
    r"""同步任务的目标地域列表，包括地域和集群信息。如果集群为空，表示公有云共享集群，如果集群不为空，表示独享集群。

    """

    def __init__(self):
        r"""
        :param _DestinationRegion: 同步任务的目标地域
        :type DestinationRegion: str
        :param _HsmClusterId: HsmClusterId为空表示公有云共享版，如果不为空表示地域下独享版集群。
        :type HsmClusterId: str
        """
        self._DestinationRegion = None
        self._HsmClusterId = None

    @property
    def DestinationRegion(self):
        r"""同步任务的目标地域
        :rtype: str
        """
        return self._DestinationRegion

    @DestinationRegion.setter
    def DestinationRegion(self, DestinationRegion):
        self._DestinationRegion = DestinationRegion

    @property
    def HsmClusterId(self):
        r"""HsmClusterId为空表示公有云共享版，如果不为空表示地域下独享版集群。
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId


    def _deserialize(self, params):
        self._DestinationRegion = params.get("DestinationRegion")
        self._HsmClusterId = params.get("HsmClusterId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeviceFingerprint(AbstractModel):
    r"""设备指纹

    """

    def __init__(self):
        r"""
        :param _Identity: <p>指纹信息，由设备指纹采集工具采集获得，格式满足正则表达式：^[0-9a-f]{8}[-][0-9a-f]{14}[-][0-9a-f]{14}[-][0-9a-f]{14}[-][0-9a-f]{16}$</p>
        :type Identity: str
        :param _Description: <p>描述信息，如：IP，设备名称等，最大1024字节</p>
        :type Description: str
        """
        self._Identity = None
        self._Description = None

    @property
    def Identity(self):
        r"""<p>指纹信息，由设备指纹采集工具采集获得，格式满足正则表达式：^[0-9a-f]{8}[-][0-9a-f]{14}[-][0-9a-f]{14}[-][0-9a-f]{14}[-][0-9a-f]{16}$</p>
        :rtype: str
        """
        return self._Identity

    @Identity.setter
    def Identity(self, Identity):
        self._Identity = Identity

    @property
    def Description(self):
        r"""<p>描述信息，如：IP，设备名称等，最大1024字节</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._Identity = params.get("Identity")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DisableDataKeyRequest(AbstractModel):
    r"""DisableDataKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: 数据密钥唯一标识符
        :type DataKeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyId = None
        self._MemberAccount = None

    @property
    def DataKeyId(self):
        r"""数据密钥唯一标识符
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DisableDataKeyResponse(AbstractModel):
    r"""DisableDataKey返回参数结构体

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


class DisableDataKeysRequest(AbstractModel):
    r"""DisableDataKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyIds: 需要批量禁用的DataKey Id 列表，数据密钥数量最大支持100
        :type DataKeyIds: list of str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyIds = None
        self._MemberAccount = None

    @property
    def DataKeyIds(self):
        r"""需要批量禁用的DataKey Id 列表，数据密钥数量最大支持100
        :rtype: list of str
        """
        return self._DataKeyIds

    @DataKeyIds.setter
    def DataKeyIds(self, DataKeyIds):
        self._DataKeyIds = DataKeyIds

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyIds = params.get("DataKeyIds")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DisableDataKeysResponse(AbstractModel):
    r"""DisableDataKeys返回参数结构体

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


class DisableKeyRequest(AbstractModel):
    r"""DisableKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK唯一标识符
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""CMK唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DisableKeyResponse(AbstractModel):
    r"""DisableKey返回参数结构体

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


class DisableKeyRotationRequest(AbstractModel):
    r"""DisableKeyRotation请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK唯一标识符
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""CMK唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DisableKeyRotationResponse(AbstractModel):
    r"""DisableKeyRotation返回参数结构体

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


class DisableKeysRequest(AbstractModel):
    r"""DisableKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyIds: 需要批量禁用的CMK Id 列表，CMK数量最大支持100
        :type KeyIds: list of str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyIds = None
        self._MemberAccount = None

    @property
    def KeyIds(self):
        r"""需要批量禁用的CMK Id 列表，CMK数量最大支持100
        :rtype: list of str
        """
        return self._KeyIds

    @KeyIds.setter
    def KeyIds(self, KeyIds):
        self._KeyIds = KeyIds

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyIds = params.get("KeyIds")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DisableKeysResponse(AbstractModel):
    r"""DisableKeys返回参数结构体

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


class DisableWhiteBoxKeyRequest(AbstractModel):
    r"""DisableWhiteBoxKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 白盒密钥的全局唯一标识符
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""白盒密钥的全局唯一标识符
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
        


class DisableWhiteBoxKeyResponse(AbstractModel):
    r"""DisableWhiteBoxKey返回参数结构体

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


class DisableWhiteBoxKeysRequest(AbstractModel):
    r"""DisableWhiteBoxKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyIds: 白盒密钥的全局唯一标识符列表。注意：要确保所有提供的KeyId是格式有效的，没有重复，个数不超过50个，并且都是有效存在的。
        :type KeyIds: list of str
        """
        self._KeyIds = None

    @property
    def KeyIds(self):
        r"""白盒密钥的全局唯一标识符列表。注意：要确保所有提供的KeyId是格式有效的，没有重复，个数不超过50个，并且都是有效存在的。
        :rtype: list of str
        """
        return self._KeyIds

    @KeyIds.setter
    def KeyIds(self, KeyIds):
        self._KeyIds = KeyIds


    def _deserialize(self, params):
        self._KeyIds = params.get("KeyIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DisableWhiteBoxKeysResponse(AbstractModel):
    r"""DisableWhiteBoxKeys返回参数结构体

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


class EnableDataKeyRequest(AbstractModel):
    r"""EnableDataKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: 数据密钥唯一标识符
        :type DataKeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyId = None
        self._MemberAccount = None

    @property
    def DataKeyId(self):
        r"""数据密钥唯一标识符
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnableDataKeyResponse(AbstractModel):
    r"""EnableDataKey返回参数结构体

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


class EnableDataKeysRequest(AbstractModel):
    r"""EnableDataKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyIds: 需要批量启用的DataKey Id 列表， 数据密钥数量最大支持100
        :type DataKeyIds: list of str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyIds = None
        self._MemberAccount = None

    @property
    def DataKeyIds(self):
        r"""需要批量启用的DataKey Id 列表， 数据密钥数量最大支持100
        :rtype: list of str
        """
        return self._DataKeyIds

    @DataKeyIds.setter
    def DataKeyIds(self, DataKeyIds):
        self._DataKeyIds = DataKeyIds

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyIds = params.get("DataKeyIds")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnableDataKeysResponse(AbstractModel):
    r"""EnableDataKeys返回参数结构体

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


class EnableKeyRequest(AbstractModel):
    r"""EnableKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK唯一标识符
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""CMK唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnableKeyResponse(AbstractModel):
    r"""EnableKey返回参数结构体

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


class EnableKeyRotationRequest(AbstractModel):
    r"""EnableKeyRotation请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK唯一标识符
        :type KeyId: str
        :param _RotateDays: 密钥轮转周期，单位天，允许范围 7 ~ 365，默认值 365。
        :type RotateDays: int
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._RotateDays = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""CMK唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def RotateDays(self):
        r"""密钥轮转周期，单位天，允许范围 7 ~ 365，默认值 365。
        :rtype: int
        """
        return self._RotateDays

    @RotateDays.setter
    def RotateDays(self, RotateDays):
        self._RotateDays = RotateDays

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._RotateDays = params.get("RotateDays")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnableKeyRotationResponse(AbstractModel):
    r"""EnableKeyRotation返回参数结构体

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


class EnableKeysRequest(AbstractModel):
    r"""EnableKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyIds: 需要批量启用的CMK Id 列表， CMK数量最大支持100
        :type KeyIds: list of str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyIds = None
        self._MemberAccount = None

    @property
    def KeyIds(self):
        r"""需要批量启用的CMK Id 列表， CMK数量最大支持100
        :rtype: list of str
        """
        return self._KeyIds

    @KeyIds.setter
    def KeyIds(self, KeyIds):
        self._KeyIds = KeyIds

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyIds = params.get("KeyIds")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnableKeysResponse(AbstractModel):
    r"""EnableKeys返回参数结构体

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


class EnableWhiteBoxKeyRequest(AbstractModel):
    r"""EnableWhiteBoxKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 白盒密钥的全局唯一标识符
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""白盒密钥的全局唯一标识符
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
        


class EnableWhiteBoxKeyResponse(AbstractModel):
    r"""EnableWhiteBoxKey返回参数结构体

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


class EnableWhiteBoxKeysRequest(AbstractModel):
    r"""EnableWhiteBoxKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyIds: <p>白盒密钥的全局唯一标识符列表。注意：要确保所有提供的KeyId是格式有效的，没有重复，个数不超过50个，并且都是有效存在的。</p>
        :type KeyIds: list of str
        """
        self._KeyIds = None

    @property
    def KeyIds(self):
        r"""<p>白盒密钥的全局唯一标识符列表。注意：要确保所有提供的KeyId是格式有效的，没有重复，个数不超过50个，并且都是有效存在的。</p>
        :rtype: list of str
        """
        return self._KeyIds

    @KeyIds.setter
    def KeyIds(self, KeyIds):
        self._KeyIds = KeyIds


    def _deserialize(self, params):
        self._KeyIds = params.get("KeyIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnableWhiteBoxKeysResponse(AbstractModel):
    r"""EnableWhiteBoxKeys返回参数结构体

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


class EncryptByWhiteBoxRequest(AbstractModel):
    r"""EncryptByWhiteBox请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 白盒密钥的全局唯一标识符
        :type KeyId: str
        :param _PlainText: 待加密的文本， base64编码，文本的原始长度最大不超过4KB
        :type PlainText: str
        :param _InitializationVector: 初始化向量，大小为 16 Bytes，加密算法会使用到, base64编码；如果不传，则由后端服务随机生成。用户需要自行保存该值，作为解密的参数。
        :type InitializationVector: str
        """
        self._KeyId = None
        self._PlainText = None
        self._InitializationVector = None

    @property
    def KeyId(self):
        r"""白盒密钥的全局唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def PlainText(self):
        r"""待加密的文本， base64编码，文本的原始长度最大不超过4KB
        :rtype: str
        """
        return self._PlainText

    @PlainText.setter
    def PlainText(self, PlainText):
        self._PlainText = PlainText

    @property
    def InitializationVector(self):
        r"""初始化向量，大小为 16 Bytes，加密算法会使用到, base64编码；如果不传，则由后端服务随机生成。用户需要自行保存该值，作为解密的参数。
        :rtype: str
        """
        return self._InitializationVector

    @InitializationVector.setter
    def InitializationVector(self, InitializationVector):
        self._InitializationVector = InitializationVector


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._PlainText = params.get("PlainText")
        self._InitializationVector = params.get("InitializationVector")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EncryptByWhiteBoxResponse(AbstractModel):
    r"""EncryptByWhiteBox返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InitializationVector: 初始化向量，加密算法会使用到, base64编码。如果由调用方在入参中传入，则原样返回。如果调用方没有传入，则后端服务随机生成，并返回
        :type InitializationVector: str
        :param _CipherText: 加密后的密文，base64编码
        :type CipherText: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InitializationVector = None
        self._CipherText = None
        self._RequestId = None

    @property
    def InitializationVector(self):
        r"""初始化向量，加密算法会使用到, base64编码。如果由调用方在入参中传入，则原样返回。如果调用方没有传入，则后端服务随机生成，并返回
        :rtype: str
        """
        return self._InitializationVector

    @InitializationVector.setter
    def InitializationVector(self, InitializationVector):
        self._InitializationVector = InitializationVector

    @property
    def CipherText(self):
        r"""加密后的密文，base64编码
        :rtype: str
        """
        return self._CipherText

    @CipherText.setter
    def CipherText(self, CipherText):
        self._CipherText = CipherText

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
        self._InitializationVector = params.get("InitializationVector")
        self._CipherText = params.get("CipherText")
        self._RequestId = params.get("RequestId")


class EncryptRequest(AbstractModel):
    r"""Encrypt请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 调用CreateKey生成的CMK全局唯一标识符
        :type KeyId: str
        :param _Plaintext: 被加密的明文数据，该字段必须使用base64编码，原文最大长度支持4K
        :type Plaintext: str
        :param _EncryptionContext: key/value对的json字符串，如果指定了该参数，则在调用Decrypt API时需要提供同样的参数，最大支持1024个字符
        :type EncryptionContext: str
        """
        self._KeyId = None
        self._Plaintext = None
        self._EncryptionContext = None

    @property
    def KeyId(self):
        r"""调用CreateKey生成的CMK全局唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Plaintext(self):
        r"""被加密的明文数据，该字段必须使用base64编码，原文最大长度支持4K
        :rtype: str
        """
        return self._Plaintext

    @Plaintext.setter
    def Plaintext(self, Plaintext):
        self._Plaintext = Plaintext

    @property
    def EncryptionContext(self):
        r"""key/value对的json字符串，如果指定了该参数，则在调用Decrypt API时需要提供同样的参数，最大支持1024个字符
        :rtype: str
        """
        return self._EncryptionContext

    @EncryptionContext.setter
    def EncryptionContext(self, EncryptionContext):
        self._EncryptionContext = EncryptionContext


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._Plaintext = params.get("Plaintext")
        self._EncryptionContext = params.get("EncryptionContext")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EncryptResponse(AbstractModel):
    r"""Encrypt返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CiphertextBlob: 加密后的密文，base64编码。注意：本字段中打包了密文和密钥的相关信息，不是对明文的直接加密结果，只有将该字段作为Decrypt接口的输入参数，才可以解密出原文。
        :type CiphertextBlob: str
        :param _KeyId: 加密使用的CMK的全局唯一标识
        :type KeyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CiphertextBlob = None
        self._KeyId = None
        self._RequestId = None

    @property
    def CiphertextBlob(self):
        r"""加密后的密文，base64编码。注意：本字段中打包了密文和密钥的相关信息，不是对明文的直接加密结果，只有将该字段作为Decrypt接口的输入参数，才可以解密出原文。
        :rtype: str
        """
        return self._CiphertextBlob

    @CiphertextBlob.setter
    def CiphertextBlob(self, CiphertextBlob):
        self._CiphertextBlob = CiphertextBlob

    @property
    def KeyId(self):
        r"""加密使用的CMK的全局唯一标识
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
        self._CiphertextBlob = params.get("CiphertextBlob")
        self._KeyId = params.get("KeyId")
        self._RequestId = params.get("RequestId")


class ExclusiveHSM(AbstractModel):
    r"""独享版集群

    """

    def __init__(self):
        r"""
        :param _HsmClusterId: <p>独享集群Id</p>
        :type HsmClusterId: str
        :param _HsmClusterName: <p>独享集群名称</p>
        :type HsmClusterName: str
        :param _CmkUserCount: <p>根密钥的使用量</p><p>单位：个</p>
        :type CmkUserCount: int
        :param _CmkLimit: <p>根密钥的额度</p><p>单位：个</p>
        :type CmkLimit: int
        """
        self._HsmClusterId = None
        self._HsmClusterName = None
        self._CmkUserCount = None
        self._CmkLimit = None

    @property
    def HsmClusterId(self):
        r"""<p>独享集群Id</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId

    @property
    def HsmClusterName(self):
        r"""<p>独享集群名称</p>
        :rtype: str
        """
        return self._HsmClusterName

    @HsmClusterName.setter
    def HsmClusterName(self, HsmClusterName):
        self._HsmClusterName = HsmClusterName

    @property
    def CmkUserCount(self):
        r"""<p>根密钥的使用量</p><p>单位：个</p>
        :rtype: int
        """
        return self._CmkUserCount

    @CmkUserCount.setter
    def CmkUserCount(self, CmkUserCount):
        self._CmkUserCount = CmkUserCount

    @property
    def CmkLimit(self):
        r"""<p>根密钥的额度</p><p>单位：个</p>
        :rtype: int
        """
        return self._CmkLimit

    @CmkLimit.setter
    def CmkLimit(self, CmkLimit):
        self._CmkLimit = CmkLimit


    def _deserialize(self, params):
        self._HsmClusterId = params.get("HsmClusterId")
        self._HsmClusterName = params.get("HsmClusterName")
        self._CmkUserCount = params.get("CmkUserCount")
        self._CmkLimit = params.get("CmkLimit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GenerateDataKeyRequest(AbstractModel):
    r"""GenerateDataKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK全局唯一标识符</p>
        :type KeyId: str
        :param _KeySpec: <p>指定生成Datakey的加密算法以及Datakey大小，AES_128或者AES_256。KeySpec 和 NumberOfBytes 必须指定一个</p>
        :type KeySpec: str
        :param _NumberOfBytes: <p>生成的DataKey的长度，同时指定NumberOfBytes和KeySpec时，以NumberOfBytes为准。最小值为1， 最大值为1024。KeySpec 和 NumberOfBytes 必须指定一个</p>
        :type NumberOfBytes: int
        :param _EncryptionContext: <p>key/value对的json字符串，如果使用该字段，则返回的DataKey在解密时需要填入相同的字符串</p>
        :type EncryptionContext: str
        :param _EncryptionPublicKey: <p>PEM 格式公钥字符串，ML-KEM 的公钥为 RFC 4648 标准 Base64格式，支持 RSA2048，RSA3072，RSA4096，ML_KEM_768，ML_KEM_1024 和 SM2 公钥，用于对返回数据中的 Plaintext 值进行加密。若为空，则不对 Plaintext 值加密。</p>
        :type EncryptionPublicKey: str
        :param _EncryptionAlgorithm: <p>非对称加密算法，配合 EncryptionPublicKey 对返回数据进行加密。目前支持：SM2（以 C1C3C2 格式返回密文），SM2_C1C3C2_ASN1 （以 C1C3C2 ASN1 格式返回密文），RSAES_OAEP_SHA_1，RSAES_OAEP_SHA_256，ML_KEM_768，ML_KEM_1024。若为空，则默认为 SM2。</p>
        :type EncryptionAlgorithm: str
        :param _IsHostedByKms: <p>表示生成的数据密钥是否被KMS托管。1:表示被KMS托管保存,0:表示KMS不托管。</p>
        :type IsHostedByKms: int
        :param _DataKeyName: <p>数据密钥的名称，当IsHostedByKms为1时,必须填写。当IsHostedByKms为0时,可以不填，KMS不托管。</p>
        :type DataKeyName: str
        :param _Description: <p>数据密钥 的描述，最大100字节</p>
        :type Description: str
        :param _HsmClusterId: <p>KMS 独享版对应的 HSM 集群 ID。如果指定HsmClusterId，表明根密钥在此集群里，会校验KeyId是否和HsmClusterId对应。</p>
        :type HsmClusterId: str
        :param _Tags: <p>标签列表,当参数IsHostedByKms=1，数据密钥托管到kms时有效.</p>
        :type Tags: list of Tag
        :param _KemKdf: <p>该字段只对ML-KEM算法场景有效，ML-KEM 共享秘密的密钥派生算法，仅在 EncryptionAlgorithm 为 ML_KEM_768 或 ML_KEM_1024 时有效。当前仅支持 HKDF-SHA256，未指定时默认使用该算法。</p><p>客户端先使用与 KemAlgorithm 匹配的 ML-KEM 私钥解封装响应中的 KemCiphertext，得到 32 字节共享秘密：<br>shared_secret = ML-KEM-Decapsulate(<br>    private_key,<br>    Base64Decode(KemCiphertext)<br>)</p><p>再按以下固定参数派生 KEK：<br>KEK = HKDF-SHA256(<br>    IKM    = shared_secret,<br>    salt   = 未提供,<br>    info   = ASCII(&quot;tencent-kms-dek-delivery-ml-kem&quot;),<br>    length = 32 或 16<br>)</p><p>DekWrapAlgorithm=AES_256_GCM 时，KEK 长度为 32 字节。<br>DekWrapAlgorithm=SM4_GCM 时，KEK 长度为 16 字节。<br>salt目前不需要提供，Python 中 salt=None，Go 中传 nil。<br>info区分大小写，固定为&quot;tencent-kms-dek-delivery-ml-kem&quot;。<br>共享秘密和 KEK 不得持久化、传输或记录到日志中。</p>
        :type KemKdf: str
        :param _DekWrapAlgorithm: <p>该字段只对ML-KEM算法场景有效，ML-KEM 场景下保护返回数据密钥 DEK 的算法，可选 AES_256_GCM 或 SM4_GCM；未指定时默认使用 AES_256_GCM。</p><p>客户端执行 GCM 认证解密前，必须按以下字节协议计算 AAD。|| 表示字节拼接，u32be(n) 表示 4 字节无符号大端整数：</p><p>AAD = u32be(len(F1)) || F1<br>   || u32be(len(F2)) || F2<br>   || u32be(len(F3)) || F3<br>   || u32be(len(F4)) || F4</p><p>F1 = UTF8(请求中的 KeyId)<br>F2 = ASCII(响应中的 KemAlgorithm)<br>F3 = ASCII(响应中的 DekWrapAlgorithm)<br>F4 = UTF8(请求中 EncryptionContext 解码后的原始字符串值)<br>len(Fn) 是字段编码后的字节长度，不是字符数量。未传 EncryptionContext 时，F4 为零长度字节串，但仍须写入 u32be(0)。EncryptionContext 不得重新格式化或重新序列化，否则会导致 AAD 不一致和 GCM 认证失败。</p>
        :type DekWrapAlgorithm: str
        """
        self._KeyId = None
        self._KeySpec = None
        self._NumberOfBytes = None
        self._EncryptionContext = None
        self._EncryptionPublicKey = None
        self._EncryptionAlgorithm = None
        self._IsHostedByKms = None
        self._DataKeyName = None
        self._Description = None
        self._HsmClusterId = None
        self._Tags = None
        self._KemKdf = None
        self._DekWrapAlgorithm = None

    @property
    def KeyId(self):
        r"""<p>CMK全局唯一标识符</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def KeySpec(self):
        r"""<p>指定生成Datakey的加密算法以及Datakey大小，AES_128或者AES_256。KeySpec 和 NumberOfBytes 必须指定一个</p>
        :rtype: str
        """
        return self._KeySpec

    @KeySpec.setter
    def KeySpec(self, KeySpec):
        self._KeySpec = KeySpec

    @property
    def NumberOfBytes(self):
        r"""<p>生成的DataKey的长度，同时指定NumberOfBytes和KeySpec时，以NumberOfBytes为准。最小值为1， 最大值为1024。KeySpec 和 NumberOfBytes 必须指定一个</p>
        :rtype: int
        """
        return self._NumberOfBytes

    @NumberOfBytes.setter
    def NumberOfBytes(self, NumberOfBytes):
        self._NumberOfBytes = NumberOfBytes

    @property
    def EncryptionContext(self):
        r"""<p>key/value对的json字符串，如果使用该字段，则返回的DataKey在解密时需要填入相同的字符串</p>
        :rtype: str
        """
        return self._EncryptionContext

    @EncryptionContext.setter
    def EncryptionContext(self, EncryptionContext):
        self._EncryptionContext = EncryptionContext

    @property
    def EncryptionPublicKey(self):
        r"""<p>PEM 格式公钥字符串，ML-KEM 的公钥为 RFC 4648 标准 Base64格式，支持 RSA2048，RSA3072，RSA4096，ML_KEM_768，ML_KEM_1024 和 SM2 公钥，用于对返回数据中的 Plaintext 值进行加密。若为空，则不对 Plaintext 值加密。</p>
        :rtype: str
        """
        return self._EncryptionPublicKey

    @EncryptionPublicKey.setter
    def EncryptionPublicKey(self, EncryptionPublicKey):
        self._EncryptionPublicKey = EncryptionPublicKey

    @property
    def EncryptionAlgorithm(self):
        r"""<p>非对称加密算法，配合 EncryptionPublicKey 对返回数据进行加密。目前支持：SM2（以 C1C3C2 格式返回密文），SM2_C1C3C2_ASN1 （以 C1C3C2 ASN1 格式返回密文），RSAES_OAEP_SHA_1，RSAES_OAEP_SHA_256，ML_KEM_768，ML_KEM_1024。若为空，则默认为 SM2。</p>
        :rtype: str
        """
        return self._EncryptionAlgorithm

    @EncryptionAlgorithm.setter
    def EncryptionAlgorithm(self, EncryptionAlgorithm):
        self._EncryptionAlgorithm = EncryptionAlgorithm

    @property
    def IsHostedByKms(self):
        r"""<p>表示生成的数据密钥是否被KMS托管。1:表示被KMS托管保存,0:表示KMS不托管。</p>
        :rtype: int
        """
        return self._IsHostedByKms

    @IsHostedByKms.setter
    def IsHostedByKms(self, IsHostedByKms):
        self._IsHostedByKms = IsHostedByKms

    @property
    def DataKeyName(self):
        r"""<p>数据密钥的名称，当IsHostedByKms为1时,必须填写。当IsHostedByKms为0时,可以不填，KMS不托管。</p>
        :rtype: str
        """
        return self._DataKeyName

    @DataKeyName.setter
    def DataKeyName(self, DataKeyName):
        self._DataKeyName = DataKeyName

    @property
    def Description(self):
        r"""<p>数据密钥 的描述，最大100字节</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def HsmClusterId(self):
        r"""<p>KMS 独享版对应的 HSM 集群 ID。如果指定HsmClusterId，表明根密钥在此集群里，会校验KeyId是否和HsmClusterId对应。</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId

    @property
    def Tags(self):
        r"""<p>标签列表,当参数IsHostedByKms=1，数据密钥托管到kms时有效.</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def KemKdf(self):
        r"""<p>该字段只对ML-KEM算法场景有效，ML-KEM 共享秘密的密钥派生算法，仅在 EncryptionAlgorithm 为 ML_KEM_768 或 ML_KEM_1024 时有效。当前仅支持 HKDF-SHA256，未指定时默认使用该算法。</p><p>客户端先使用与 KemAlgorithm 匹配的 ML-KEM 私钥解封装响应中的 KemCiphertext，得到 32 字节共享秘密：<br>shared_secret = ML-KEM-Decapsulate(<br>    private_key,<br>    Base64Decode(KemCiphertext)<br>)</p><p>再按以下固定参数派生 KEK：<br>KEK = HKDF-SHA256(<br>    IKM    = shared_secret,<br>    salt   = 未提供,<br>    info   = ASCII(&quot;tencent-kms-dek-delivery-ml-kem&quot;),<br>    length = 32 或 16<br>)</p><p>DekWrapAlgorithm=AES_256_GCM 时，KEK 长度为 32 字节。<br>DekWrapAlgorithm=SM4_GCM 时，KEK 长度为 16 字节。<br>salt目前不需要提供，Python 中 salt=None，Go 中传 nil。<br>info区分大小写，固定为&quot;tencent-kms-dek-delivery-ml-kem&quot;。<br>共享秘密和 KEK 不得持久化、传输或记录到日志中。</p>
        :rtype: str
        """
        return self._KemKdf

    @KemKdf.setter
    def KemKdf(self, KemKdf):
        self._KemKdf = KemKdf

    @property
    def DekWrapAlgorithm(self):
        r"""<p>该字段只对ML-KEM算法场景有效，ML-KEM 场景下保护返回数据密钥 DEK 的算法，可选 AES_256_GCM 或 SM4_GCM；未指定时默认使用 AES_256_GCM。</p><p>客户端执行 GCM 认证解密前，必须按以下字节协议计算 AAD。|| 表示字节拼接，u32be(n) 表示 4 字节无符号大端整数：</p><p>AAD = u32be(len(F1)) || F1<br>   || u32be(len(F2)) || F2<br>   || u32be(len(F3)) || F3<br>   || u32be(len(F4)) || F4</p><p>F1 = UTF8(请求中的 KeyId)<br>F2 = ASCII(响应中的 KemAlgorithm)<br>F3 = ASCII(响应中的 DekWrapAlgorithm)<br>F4 = UTF8(请求中 EncryptionContext 解码后的原始字符串值)<br>len(Fn) 是字段编码后的字节长度，不是字符数量。未传 EncryptionContext 时，F4 为零长度字节串，但仍须写入 u32be(0)。EncryptionContext 不得重新格式化或重新序列化，否则会导致 AAD 不一致和 GCM 认证失败。</p>
        :rtype: str
        """
        return self._DekWrapAlgorithm

    @DekWrapAlgorithm.setter
    def DekWrapAlgorithm(self, DekWrapAlgorithm):
        self._DekWrapAlgorithm = DekWrapAlgorithm


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._KeySpec = params.get("KeySpec")
        self._NumberOfBytes = params.get("NumberOfBytes")
        self._EncryptionContext = params.get("EncryptionContext")
        self._EncryptionPublicKey = params.get("EncryptionPublicKey")
        self._EncryptionAlgorithm = params.get("EncryptionAlgorithm")
        self._IsHostedByKms = params.get("IsHostedByKms")
        self._DataKeyName = params.get("DataKeyName")
        self._Description = params.get("Description")
        self._HsmClusterId = params.get("HsmClusterId")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._KemKdf = params.get("KemKdf")
        self._DekWrapAlgorithm = params.get("DekWrapAlgorithm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GenerateDataKeyResponse(AbstractModel):
    r"""GenerateDataKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的全局唯一标识</p>
        :type KeyId: str
        :param _Plaintext: <p>若调用时未提供 EncryptionPublicKey，该字段值为生成的数据密钥 DataKey 的 Base64 编码的明文，需进行 Base64 解码以获取 DataKey 明文；若调用时提供了RSA或者SM2的 EncryptionPublicKey，则该字段值为使用 EncryptionPublicKey 公钥进行非对称加密后的 Base64 编码的密文。需在 Base64 解码后，使用用户上传的公钥对应的私钥进行进一步解密，以获取 DataKey 明文；如果EncryptionPublicKey 是 ML-KEM 算法公钥，客户端须先执行标准 Base64 解码，并按以下格式拆分：<br>wrapped   = Base64Decode(Plaintext)<br>wrapped   = nonce[12] || ciphertext || tag[16]<br>nonce       = wrapped[0:12]<br>ciphertext = wrapped[12:-16]<br>tag            = wrapped[-16:]</p><p>最后使用 KemKdf 派生的 KEK（派生方法详见KemKdf字段描述）和计算的 AAD （派生方法详见DekWrapAlgorithm字段描述中AAD计算方法）执行认证解密：<br>DEK = GCM-Decrypt(<br>    algorithm  = AES-256 或 SM4,<br>    key        = KEK,<br>    nonce      = nonce,<br>    ciphertext = ciphertext,<br>    tag        = tag,<br>    aad        = AAD<br>)<br>AES-GCM 和 SM4-GCM 均不使用填充。认证失败时必须终止处理，不得忽略 AAD 重试或使用未认证的输出。</p>
        :type Plaintext: str
        :param _CiphertextBlob: <p>数据密钥DataKey加密后的密文，用户需要自行保存该密文，KMS不托管用户的数据密钥。可以通过Decrypt接口从CiphertextBlob中获取数据密钥DataKey明文</p>
        :type CiphertextBlob: str
        :param _DataKeyId: <p>DataKey的全局唯一标识,当KMS托管数据密钥时返回。</p>
        :type DataKeyId: str
        :param _TagCode: <p>标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误</p>
        :type TagCode: int
        :param _TagMsg: <p>标签操作的返回信息</p>
        :type TagMsg: str
        :param _KemCiphertext: <p>ML-KEM 封装密文的 Base64 编码，用于接收方解封装共享密钥。</p>
        :type KemCiphertext: str
        :param _KemAlgorithm: <p>实际使用的 ML-KEM 算法（ML_KEM_768 或 ML_KEM_1024）。</p>
        :type KemAlgorithm: str
        :param _DekWrapAlgorithm: <p>实际用于加密数据密钥的算法（AES_256_GCM 或 SM4_GCM）。</p>
        :type DekWrapAlgorithm: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._Plaintext = None
        self._CiphertextBlob = None
        self._DataKeyId = None
        self._TagCode = None
        self._TagMsg = None
        self._KemCiphertext = None
        self._KemAlgorithm = None
        self._DekWrapAlgorithm = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""<p>CMK的全局唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Plaintext(self):
        r"""<p>若调用时未提供 EncryptionPublicKey，该字段值为生成的数据密钥 DataKey 的 Base64 编码的明文，需进行 Base64 解码以获取 DataKey 明文；若调用时提供了RSA或者SM2的 EncryptionPublicKey，则该字段值为使用 EncryptionPublicKey 公钥进行非对称加密后的 Base64 编码的密文。需在 Base64 解码后，使用用户上传的公钥对应的私钥进行进一步解密，以获取 DataKey 明文；如果EncryptionPublicKey 是 ML-KEM 算法公钥，客户端须先执行标准 Base64 解码，并按以下格式拆分：<br>wrapped   = Base64Decode(Plaintext)<br>wrapped   = nonce[12] || ciphertext || tag[16]<br>nonce       = wrapped[0:12]<br>ciphertext = wrapped[12:-16]<br>tag            = wrapped[-16:]</p><p>最后使用 KemKdf 派生的 KEK（派生方法详见KemKdf字段描述）和计算的 AAD （派生方法详见DekWrapAlgorithm字段描述中AAD计算方法）执行认证解密：<br>DEK = GCM-Decrypt(<br>    algorithm  = AES-256 或 SM4,<br>    key        = KEK,<br>    nonce      = nonce,<br>    ciphertext = ciphertext,<br>    tag        = tag,<br>    aad        = AAD<br>)<br>AES-GCM 和 SM4-GCM 均不使用填充。认证失败时必须终止处理，不得忽略 AAD 重试或使用未认证的输出。</p>
        :rtype: str
        """
        return self._Plaintext

    @Plaintext.setter
    def Plaintext(self, Plaintext):
        self._Plaintext = Plaintext

    @property
    def CiphertextBlob(self):
        r"""<p>数据密钥DataKey加密后的密文，用户需要自行保存该密文，KMS不托管用户的数据密钥。可以通过Decrypt接口从CiphertextBlob中获取数据密钥DataKey明文</p>
        :rtype: str
        """
        return self._CiphertextBlob

    @CiphertextBlob.setter
    def CiphertextBlob(self, CiphertextBlob):
        self._CiphertextBlob = CiphertextBlob

    @property
    def DataKeyId(self):
        r"""<p>DataKey的全局唯一标识,当KMS托管数据密钥时返回。</p>
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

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
    def KemCiphertext(self):
        r"""<p>ML-KEM 封装密文的 Base64 编码，用于接收方解封装共享密钥。</p>
        :rtype: str
        """
        return self._KemCiphertext

    @KemCiphertext.setter
    def KemCiphertext(self, KemCiphertext):
        self._KemCiphertext = KemCiphertext

    @property
    def KemAlgorithm(self):
        r"""<p>实际使用的 ML-KEM 算法（ML_KEM_768 或 ML_KEM_1024）。</p>
        :rtype: str
        """
        return self._KemAlgorithm

    @KemAlgorithm.setter
    def KemAlgorithm(self, KemAlgorithm):
        self._KemAlgorithm = KemAlgorithm

    @property
    def DekWrapAlgorithm(self):
        r"""<p>实际用于加密数据密钥的算法（AES_256_GCM 或 SM4_GCM）。</p>
        :rtype: str
        """
        return self._DekWrapAlgorithm

    @DekWrapAlgorithm.setter
    def DekWrapAlgorithm(self, DekWrapAlgorithm):
        self._DekWrapAlgorithm = DekWrapAlgorithm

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
        self._KeyId = params.get("KeyId")
        self._Plaintext = params.get("Plaintext")
        self._CiphertextBlob = params.get("CiphertextBlob")
        self._DataKeyId = params.get("DataKeyId")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._KemCiphertext = params.get("KemCiphertext")
        self._KemAlgorithm = params.get("KemAlgorithm")
        self._DekWrapAlgorithm = params.get("DekWrapAlgorithm")
        self._RequestId = params.get("RequestId")


class GenerateRandomRequest(AbstractModel):
    r"""GenerateRandom请求参数结构体

    """

    def __init__(self):
        r"""
        :param _NumberOfBytes: 生成的随机数的长度。最小值为1， 最大值为1024。
        :type NumberOfBytes: int
        """
        self._NumberOfBytes = None

    @property
    def NumberOfBytes(self):
        r"""生成的随机数的长度。最小值为1， 最大值为1024。
        :rtype: int
        """
        return self._NumberOfBytes

    @NumberOfBytes.setter
    def NumberOfBytes(self, NumberOfBytes):
        self._NumberOfBytes = NumberOfBytes


    def _deserialize(self, params):
        self._NumberOfBytes = params.get("NumberOfBytes")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GenerateRandomResponse(AbstractModel):
    r"""GenerateRandom返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Plaintext: 生成的随机数的明文，该明文使用base64编码，用户需要使用base64解码得到明文。
        :type Plaintext: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Plaintext = None
        self._RequestId = None

    @property
    def Plaintext(self):
        r"""生成的随机数的明文，该明文使用base64编码，用户需要使用base64解码得到明文。
        :rtype: str
        """
        return self._Plaintext

    @Plaintext.setter
    def Plaintext(self, Plaintext):
        self._Plaintext = Plaintext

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
        self._Plaintext = params.get("Plaintext")
        self._RequestId = params.get("RequestId")


class GetDataKeyCiphertextBlobRequest(AbstractModel):
    r"""GetDataKeyCiphertextBlob请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: 数据密钥的唯一标志符
        :type DataKeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyId = None
        self._MemberAccount = None

    @property
    def DataKeyId(self):
        r"""数据密钥的唯一标志符
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetDataKeyCiphertextBlobResponse(AbstractModel):
    r"""GetDataKeyCiphertextBlob返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CiphertextBlob: 数据密钥的密文
        :type CiphertextBlob: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CiphertextBlob = None
        self._RequestId = None

    @property
    def CiphertextBlob(self):
        r"""数据密钥的密文
        :rtype: str
        """
        return self._CiphertextBlob

    @CiphertextBlob.setter
    def CiphertextBlob(self, CiphertextBlob):
        self._CiphertextBlob = CiphertextBlob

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
        self._CiphertextBlob = params.get("CiphertextBlob")
        self._RequestId = params.get("RequestId")


class GetDataKeyPlaintextRequest(AbstractModel):
    r"""GetDataKeyPlaintext请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: <p>数据密钥的唯一标志符</p>
        :type DataKeyId: str
        :param _EncryptionPublicKey: <p>PEM 格式公钥字符串，如果是ML-KEM算法的公钥则为原始 ML-KEM 公钥字节的 RFC 4648 标准 Base64，支持 RSA2048，RSA3072，RSA4096 ，ML_KEM_768，ML_KEM_1024 和 SM2 公钥，用于对返回数据中的 Plaintext 值进行加密。若为空，则不对 Plaintext 值加密。</p>
        :type EncryptionPublicKey: str
        :param _EncryptionAlgorithm: <p>非对称加密算法，配合 EncryptionPublicKey 对返回数据进行加密。目前支持：SM2（以 C1C3C2 格式返回密文），SM2_C1C3C2_ASN1 （以 C1C3C2 ASN1 格式返回密文），RSAES_OAEP_SHA_1，RSAES_OAEP_SHA_256，ML_KEM_768，ML_KEM_1024。若为空，则默认为 SM2。</p>
        :type EncryptionAlgorithm: str
        :param _KemKdf: <p>该字段只对ML-KEM算法场景有效，ML-KEM 共享秘密的密钥派生算法，仅在 EncryptionAlgorithm 为 ML_KEM_768 或 ML_KEM_1024 时有效。当前仅支持 HKDF-SHA256，未指定时默认使用该算法。</p><p>客户端先使用与 KemAlgorithm 匹配的 ML-KEM 私钥解封装响应中的 KemCiphertext，得到 32 字节共享秘密：<br>shared_secret = ML-KEM-Decapsulate(<br>    private_key,<br>    Base64Decode(KemCiphertext)<br>)</p><p>再按以下固定参数派生 KEK：<br>KEK = HKDF-SHA256(<br>    IKM    = shared_secret,<br>    salt   = 未提供,<br>    info   = ASCII(&quot;tencent-kms-dek-delivery-ml-kem&quot;),<br>    length = 32 或 16<br>)</p><p>DekWrapAlgorithm=AES_256_GCM 时，KEK 长度为 32 字节。<br>DekWrapAlgorithm=SM4_GCM 时，KEK 长度为 16 字节。<br>salt目前不需要提供，Python 中 salt=None，Go 中传 nil。<br>info区分大小写，固定为&quot;tencent-kms-dek-delivery-ml-kem&quot;。<br>共享秘密和 KEK 不得持久化、传输或记录到日志中。</p>
        :type KemKdf: str
        :param _DekWrapAlgorithm: <p>该字段只对ML-KEM算法场景有效，ML-KEM 场景下保护返回数据密钥 DEK 的算法，可选 AES_256_GCM 或 SM4_GCM；未指定时默认使用 AES_256_GCM。</p><p>客户端执行 GCM 认证解密前，必须按以下字节协议计算 AAD。|| 表示字节拼接，u32be(n) 表示 4 字节无符号大端整数：</p><p>AAD = u32be(len(F1)) || F1<br>   || u32be(len(F2)) || F2<br>   || u32be(len(F3)) || F3<br>   || u32be(len(F4)) || F4</p><p>F1 = UTF8(请求中的 KeyId)<br>F2 = ASCII(响应中的 KemAlgorithm)<br>F3 = ASCII(响应中的 DekWrapAlgorithm)<br>F4 = UTF8(请求中 EncryptionContext 解码后的原始字符串值)<br>len(Fn) 是字段编码后的字节长度，不是字符数量。未传 EncryptionContext 时，F4 为零长度字节串，但仍须写入 u32be(0)。EncryptionContext 不得重新格式化或重新序列化，否则会导致 AAD 不一致和 GCM 认证失败。</p>
        :type DekWrapAlgorithm: str
        """
        self._DataKeyId = None
        self._EncryptionPublicKey = None
        self._EncryptionAlgorithm = None
        self._KemKdf = None
        self._DekWrapAlgorithm = None

    @property
    def DataKeyId(self):
        r"""<p>数据密钥的唯一标志符</p>
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def EncryptionPublicKey(self):
        r"""<p>PEM 格式公钥字符串，如果是ML-KEM算法的公钥则为原始 ML-KEM 公钥字节的 RFC 4648 标准 Base64，支持 RSA2048，RSA3072，RSA4096 ，ML_KEM_768，ML_KEM_1024 和 SM2 公钥，用于对返回数据中的 Plaintext 值进行加密。若为空，则不对 Plaintext 值加密。</p>
        :rtype: str
        """
        return self._EncryptionPublicKey

    @EncryptionPublicKey.setter
    def EncryptionPublicKey(self, EncryptionPublicKey):
        self._EncryptionPublicKey = EncryptionPublicKey

    @property
    def EncryptionAlgorithm(self):
        r"""<p>非对称加密算法，配合 EncryptionPublicKey 对返回数据进行加密。目前支持：SM2（以 C1C3C2 格式返回密文），SM2_C1C3C2_ASN1 （以 C1C3C2 ASN1 格式返回密文），RSAES_OAEP_SHA_1，RSAES_OAEP_SHA_256，ML_KEM_768，ML_KEM_1024。若为空，则默认为 SM2。</p>
        :rtype: str
        """
        return self._EncryptionAlgorithm

    @EncryptionAlgorithm.setter
    def EncryptionAlgorithm(self, EncryptionAlgorithm):
        self._EncryptionAlgorithm = EncryptionAlgorithm

    @property
    def KemKdf(self):
        r"""<p>该字段只对ML-KEM算法场景有效，ML-KEM 共享秘密的密钥派生算法，仅在 EncryptionAlgorithm 为 ML_KEM_768 或 ML_KEM_1024 时有效。当前仅支持 HKDF-SHA256，未指定时默认使用该算法。</p><p>客户端先使用与 KemAlgorithm 匹配的 ML-KEM 私钥解封装响应中的 KemCiphertext，得到 32 字节共享秘密：<br>shared_secret = ML-KEM-Decapsulate(<br>    private_key,<br>    Base64Decode(KemCiphertext)<br>)</p><p>再按以下固定参数派生 KEK：<br>KEK = HKDF-SHA256(<br>    IKM    = shared_secret,<br>    salt   = 未提供,<br>    info   = ASCII(&quot;tencent-kms-dek-delivery-ml-kem&quot;),<br>    length = 32 或 16<br>)</p><p>DekWrapAlgorithm=AES_256_GCM 时，KEK 长度为 32 字节。<br>DekWrapAlgorithm=SM4_GCM 时，KEK 长度为 16 字节。<br>salt目前不需要提供，Python 中 salt=None，Go 中传 nil。<br>info区分大小写，固定为&quot;tencent-kms-dek-delivery-ml-kem&quot;。<br>共享秘密和 KEK 不得持久化、传输或记录到日志中。</p>
        :rtype: str
        """
        return self._KemKdf

    @KemKdf.setter
    def KemKdf(self, KemKdf):
        self._KemKdf = KemKdf

    @property
    def DekWrapAlgorithm(self):
        r"""<p>该字段只对ML-KEM算法场景有效，ML-KEM 场景下保护返回数据密钥 DEK 的算法，可选 AES_256_GCM 或 SM4_GCM；未指定时默认使用 AES_256_GCM。</p><p>客户端执行 GCM 认证解密前，必须按以下字节协议计算 AAD。|| 表示字节拼接，u32be(n) 表示 4 字节无符号大端整数：</p><p>AAD = u32be(len(F1)) || F1<br>   || u32be(len(F2)) || F2<br>   || u32be(len(F3)) || F3<br>   || u32be(len(F4)) || F4</p><p>F1 = UTF8(请求中的 KeyId)<br>F2 = ASCII(响应中的 KemAlgorithm)<br>F3 = ASCII(响应中的 DekWrapAlgorithm)<br>F4 = UTF8(请求中 EncryptionContext 解码后的原始字符串值)<br>len(Fn) 是字段编码后的字节长度，不是字符数量。未传 EncryptionContext 时，F4 为零长度字节串，但仍须写入 u32be(0)。EncryptionContext 不得重新格式化或重新序列化，否则会导致 AAD 不一致和 GCM 认证失败。</p>
        :rtype: str
        """
        return self._DekWrapAlgorithm

    @DekWrapAlgorithm.setter
    def DekWrapAlgorithm(self, DekWrapAlgorithm):
        self._DekWrapAlgorithm = DekWrapAlgorithm


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        self._EncryptionPublicKey = params.get("EncryptionPublicKey")
        self._EncryptionAlgorithm = params.get("EncryptionAlgorithm")
        self._KemKdf = params.get("KemKdf")
        self._DekWrapAlgorithm = params.get("DekWrapAlgorithm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetDataKeyPlaintextResponse(AbstractModel):
    r"""GetDataKeyPlaintext返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Plaintext: <p>若调用时未提供 EncryptionPublicKey，该字段值为生成的数据密钥 DataKey 的 Base64 编码的明文，需进行 Base64 解码以获取 DataKey 明文；若调用时提供了RSA或者SM2的 EncryptionPublicKey，则该字段值为使用 EncryptionPublicKey 公钥进行非对称加密后的 Base64 编码的密文。需在 Base64 解码后，使用用户上传的公钥对应的私钥进行进一步解密，以获取 DataKey 明文；如果EncryptionPublicKey 是 ML-KEM 算法公钥，客户端须先执行标准 Base64 解码，并按以下格式拆分：<br>wrapped   = Base64Decode(Plaintext)<br>wrapped   = nonce[12] || ciphertext || tag[16]<br>nonce       = wrapped[0:12]<br>ciphertext = wrapped[12:-16]<br>tag            = wrapped[-16:]</p><p>最后使用 KemKdf 派生的 KEK（派生方法详见KemKdf字段描述）和计算的 AAD （派生方法详见DekWrapAlgorithm字段描述中AAD计算方法）执行认证解密：<br>DEK = GCM-Decrypt(<br>    algorithm  = AES-256 或 SM4,<br>    key        = KEK,<br>    nonce      = nonce,<br>    ciphertext = ciphertext,<br>    tag        = tag,<br>    aad        = AAD<br>)<br>AES-GCM 和 SM4-GCM 均不使用填充。认证失败时必须终止处理，不得忽略 AAD 重试或使用未认证的输出。</p>
        :type Plaintext: str
        :param _KemCiphertext: <p>ML-KEM 封装密文的 Base64 编码，用于接收方解封装共享密钥。</p>
        :type KemCiphertext: str
        :param _KemAlgorithm: <p>实际使用的 ML-KEM 算法（ML_KEM_768 或 ML_KEM_1024）。</p>
        :type KemAlgorithm: str
        :param _DekWrapAlgorithm: <p>实际使用的 ML-KEM 算法（ML_KEM_768 或 ML_KEM_1024）。</p>
        :type DekWrapAlgorithm: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Plaintext = None
        self._KemCiphertext = None
        self._KemAlgorithm = None
        self._DekWrapAlgorithm = None
        self._RequestId = None

    @property
    def Plaintext(self):
        r"""<p>若调用时未提供 EncryptionPublicKey，该字段值为生成的数据密钥 DataKey 的 Base64 编码的明文，需进行 Base64 解码以获取 DataKey 明文；若调用时提供了RSA或者SM2的 EncryptionPublicKey，则该字段值为使用 EncryptionPublicKey 公钥进行非对称加密后的 Base64 编码的密文。需在 Base64 解码后，使用用户上传的公钥对应的私钥进行进一步解密，以获取 DataKey 明文；如果EncryptionPublicKey 是 ML-KEM 算法公钥，客户端须先执行标准 Base64 解码，并按以下格式拆分：<br>wrapped   = Base64Decode(Plaintext)<br>wrapped   = nonce[12] || ciphertext || tag[16]<br>nonce       = wrapped[0:12]<br>ciphertext = wrapped[12:-16]<br>tag            = wrapped[-16:]</p><p>最后使用 KemKdf 派生的 KEK（派生方法详见KemKdf字段描述）和计算的 AAD （派生方法详见DekWrapAlgorithm字段描述中AAD计算方法）执行认证解密：<br>DEK = GCM-Decrypt(<br>    algorithm  = AES-256 或 SM4,<br>    key        = KEK,<br>    nonce      = nonce,<br>    ciphertext = ciphertext,<br>    tag        = tag,<br>    aad        = AAD<br>)<br>AES-GCM 和 SM4-GCM 均不使用填充。认证失败时必须终止处理，不得忽略 AAD 重试或使用未认证的输出。</p>
        :rtype: str
        """
        return self._Plaintext

    @Plaintext.setter
    def Plaintext(self, Plaintext):
        self._Plaintext = Plaintext

    @property
    def KemCiphertext(self):
        r"""<p>ML-KEM 封装密文的 Base64 编码，用于接收方解封装共享密钥。</p>
        :rtype: str
        """
        return self._KemCiphertext

    @KemCiphertext.setter
    def KemCiphertext(self, KemCiphertext):
        self._KemCiphertext = KemCiphertext

    @property
    def KemAlgorithm(self):
        r"""<p>实际使用的 ML-KEM 算法（ML_KEM_768 或 ML_KEM_1024）。</p>
        :rtype: str
        """
        return self._KemAlgorithm

    @KemAlgorithm.setter
    def KemAlgorithm(self, KemAlgorithm):
        self._KemAlgorithm = KemAlgorithm

    @property
    def DekWrapAlgorithm(self):
        r"""<p>实际使用的 ML-KEM 算法（ML_KEM_768 或 ML_KEM_1024）。</p>
        :rtype: str
        """
        return self._DekWrapAlgorithm

    @DekWrapAlgorithm.setter
    def DekWrapAlgorithm(self, DekWrapAlgorithm):
        self._DekWrapAlgorithm = DekWrapAlgorithm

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
        self._Plaintext = params.get("Plaintext")
        self._KemCiphertext = params.get("KemCiphertext")
        self._KemAlgorithm = params.get("KemAlgorithm")
        self._DekWrapAlgorithm = params.get("DekWrapAlgorithm")
        self._RequestId = params.get("RequestId")


class GetKeyRotationStatusRequest(AbstractModel):
    r"""GetKeyRotationStatus请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK唯一标识符
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""CMK唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetKeyRotationStatusResponse(AbstractModel):
    r"""GetKeyRotationStatus返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyRotationEnabled: 密钥轮换是否开启
        :type KeyRotationEnabled: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyRotationEnabled = None
        self._RequestId = None

    @property
    def KeyRotationEnabled(self):
        r"""密钥轮换是否开启
        :rtype: bool
        """
        return self._KeyRotationEnabled

    @KeyRotationEnabled.setter
    def KeyRotationEnabled(self, KeyRotationEnabled):
        self._KeyRotationEnabled = KeyRotationEnabled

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
        self._KeyRotationEnabled = params.get("KeyRotationEnabled")
        self._RequestId = params.get("RequestId")


class GetParametersForImportRequest(AbstractModel):
    r"""GetParametersForImport请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的唯一标识，获取密钥参数的CMK必须是EXTERNAL类型，即在CreateKey时指定Type=2 类型的CMK。</p>
        :type KeyId: str
        :param _WrappingAlgorithm: <p>指定加密密钥材料的算法，目前支持RSAES_OAEP_SHA_1、RSAES_OAEP_SHA_256</p>
        :type WrappingAlgorithm: str
        :param _WrappingKeySpec: <p>指定加密密钥材料的类型，目前只支持RSA_2048</p>
        :type WrappingKeySpec: str
        """
        self._KeyId = None
        self._WrappingAlgorithm = None
        self._WrappingKeySpec = None

    @property
    def KeyId(self):
        r"""<p>CMK的唯一标识，获取密钥参数的CMK必须是EXTERNAL类型，即在CreateKey时指定Type=2 类型的CMK。</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def WrappingAlgorithm(self):
        r"""<p>指定加密密钥材料的算法，目前支持RSAES_OAEP_SHA_1、RSAES_OAEP_SHA_256</p>
        :rtype: str
        """
        return self._WrappingAlgorithm

    @WrappingAlgorithm.setter
    def WrappingAlgorithm(self, WrappingAlgorithm):
        self._WrappingAlgorithm = WrappingAlgorithm

    @property
    def WrappingKeySpec(self):
        r"""<p>指定加密密钥材料的类型，目前只支持RSA_2048</p>
        :rtype: str
        """
        return self._WrappingKeySpec

    @WrappingKeySpec.setter
    def WrappingKeySpec(self, WrappingKeySpec):
        self._WrappingKeySpec = WrappingKeySpec


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._WrappingAlgorithm = params.get("WrappingAlgorithm")
        self._WrappingKeySpec = params.get("WrappingKeySpec")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetParametersForImportResponse(AbstractModel):
    r"""GetParametersForImport返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的唯一标识，用于指定目标导入密钥材料的CMK。</p>
        :type KeyId: str
        :param _ImportToken: <p>导入密钥材料需要的token，用于作为 ImportKeyMaterial 的参数。</p>
        :type ImportToken: str
        :param _PublicKey: <p>用于加密密钥材料的RSA公钥，base64编码。使用PublicKey base64解码后的公钥将导入密钥进行加密后作为 ImportKeyMaterial 的参数。</p>
        :type PublicKey: str
        :param _ParametersValidTo: <p>该导出token和公钥的有效期，超过该时间后无法导入，需要重新调用GetParametersForImport获取。</p>
        :type ParametersValidTo: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._ImportToken = None
        self._PublicKey = None
        self._ParametersValidTo = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""<p>CMK的唯一标识，用于指定目标导入密钥材料的CMK。</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def ImportToken(self):
        r"""<p>导入密钥材料需要的token，用于作为 ImportKeyMaterial 的参数。</p>
        :rtype: str
        """
        return self._ImportToken

    @ImportToken.setter
    def ImportToken(self, ImportToken):
        self._ImportToken = ImportToken

    @property
    def PublicKey(self):
        r"""<p>用于加密密钥材料的RSA公钥，base64编码。使用PublicKey base64解码后的公钥将导入密钥进行加密后作为 ImportKeyMaterial 的参数。</p>
        :rtype: str
        """
        return self._PublicKey

    @PublicKey.setter
    def PublicKey(self, PublicKey):
        self._PublicKey = PublicKey

    @property
    def ParametersValidTo(self):
        r"""<p>该导出token和公钥的有效期，超过该时间后无法导入，需要重新调用GetParametersForImport获取。</p>
        :rtype: int
        """
        return self._ParametersValidTo

    @ParametersValidTo.setter
    def ParametersValidTo(self, ParametersValidTo):
        self._ParametersValidTo = ParametersValidTo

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
        self._KeyId = params.get("KeyId")
        self._ImportToken = params.get("ImportToken")
        self._PublicKey = params.get("PublicKey")
        self._ParametersValidTo = params.get("ParametersValidTo")
        self._RequestId = params.get("RequestId")


class GetPublicKeyRequest(AbstractModel):
    r"""GetPublicKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的唯一标识。</p>
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""<p>CMK的唯一标识。</p>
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
        


class GetPublicKeyResponse(AbstractModel):
    r"""GetPublicKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的唯一标识。</p>
        :type KeyId: str
        :param _PublicKey: <p>经过base64编码的公钥内容。</p>
        :type PublicKey: str
        :param _PublicKeyPem: <p>PEM格式的公钥内容。</p>
        :type PublicKeyPem: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._PublicKey = None
        self._PublicKeyPem = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""<p>CMK的唯一标识。</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def PublicKey(self):
        r"""<p>经过base64编码的公钥内容。</p>
        :rtype: str
        """
        return self._PublicKey

    @PublicKey.setter
    def PublicKey(self, PublicKey):
        self._PublicKey = PublicKey

    @property
    def PublicKeyPem(self):
        r"""<p>PEM格式的公钥内容。</p>
        :rtype: str
        """
        return self._PublicKeyPem

    @PublicKeyPem.setter
    def PublicKeyPem(self, PublicKeyPem):
        self._PublicKeyPem = PublicKeyPem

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
        self._KeyId = params.get("KeyId")
        self._PublicKey = params.get("PublicKey")
        self._PublicKeyPem = params.get("PublicKeyPem")
        self._RequestId = params.get("RequestId")


class GetRegionsRequest(AbstractModel):
    r"""GetRegions请求参数结构体

    """


class GetRegionsResponse(AbstractModel):
    r"""GetRegions返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Regions: 可用region列表
        :type Regions: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Regions = None
        self._RequestId = None

    @property
    def Regions(self):
        r"""可用region列表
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


class GetServiceStatusRequest(AbstractModel):
    r"""GetServiceStatus请求参数结构体

    """


class GetServiceStatusResponse(AbstractModel):
    r"""GetServiceStatus返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ServiceEnabled: <p>KMS服务是否开通， true 表示已开通</p>
        :type ServiceEnabled: bool
        :param _InvalidType: <p>服务不可用类型： 0-未购买，1-正常， 2-欠费停服， 3-资源释放</p>
        :type InvalidType: int
        :param _UserLevel: <p>0-普通版，1-旗舰版</p>
        :type UserLevel: int
        :param _ProExpireTime: <p>旗舰版到期时间（Epoch Unix Timestamp）。</p>
        :type ProExpireTime: int
        :param _ProRenewFlag: <p>旗舰版是否自动续费：0-不自动续费，1-自动续费</p>
        :type ProRenewFlag: int
        :param _ProResourceId: <p>旗舰版购买记录的唯一性标识。如果未开通旗舰版，则返回值为空</p>
        :type ProResourceId: str
        :param _ExclusiveVSMEnabled: <p>是否开通 KMS 托管版</p>
        :type ExclusiveVSMEnabled: bool
        :param _ExclusiveHSMEnabled: <p>是否开通 KMS 独享版</p>
        :type ExclusiveHSMEnabled: bool
        :param _SubscriptionInfo: <p>KMS 订阅信息。</p>
        :type SubscriptionInfo: str
        :param _CmkUserCount: <p>返回KMS用户密钥使用数量</p>
        :type CmkUserCount: int
        :param _CmkLimit: <p>返回KMS用户密钥规格数量</p>
        :type CmkLimit: int
        :param _ExclusiveHSMList: <p>返回独享集群组</p>
        :type ExclusiveHSMList: list of ExclusiveHSM
        :param _IsAllowedDataKeyHosted: <p>是否支持数据密钥托管。1:支持，0:不支持。</p>
        :type IsAllowedDataKeyHosted: bool
        :param _DataKeyLimit: <p>IsAllowedDataKeyHosted为1时有效，数据密钥的购买额度</p>
        :type DataKeyLimit: int
        :param _FreeDataKeyLimit: <p>IsAllowedDataKeyHosted为1时有效，数据密钥免费额度。</p>
        :type FreeDataKeyLimit: int
        :param _DataKeyUsedCount: <p>IsAllowedDataKeyHosted为1时有效，已使用的数据密钥数量。</p>
        :type DataKeyUsedCount: int
        :param _SyncTaskList: <p>同步任务的目标地域信息</p>
        :type SyncTaskList: list of DestinationSyncConfig
        :param _IsAllowedSync: <p>是否支持同步任务。true:支持，false:不支持。</p>
        :type IsAllowedSync: bool
        :param _QpsLimit: <p>地域下的QPS</p>
        :type QpsLimit: int
        :param _QpsTotalLimit: <p>总的QPS值</p>
        :type QpsTotalLimit: int
        :param _RegionsQps: <p>地域下的QPS</p>
        :type RegionsQps: list of RegionQps
        :param _ResourceZone: <p>资源的地域信息</p>
        :type ResourceZone: int
        :param _ResourceRegion: <p>资源的地域可用区信息</p>
        :type ResourceRegion: int
        :param _MultiAccountLimit: <p>多账号开通额度</p><p>单位：个数</p>
        :type MultiAccountLimit: int
        :param _MultiAccountUsedCount: <p>多账号启用个数</p><p>单位：个数</p>
        :type MultiAccountUsedCount: int
        :param _CmkExtPackCount: <p>根密钥的扩展包数量</p><p>单位：个</p>
        :type CmkExtPackCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ServiceEnabled = None
        self._InvalidType = None
        self._UserLevel = None
        self._ProExpireTime = None
        self._ProRenewFlag = None
        self._ProResourceId = None
        self._ExclusiveVSMEnabled = None
        self._ExclusiveHSMEnabled = None
        self._SubscriptionInfo = None
        self._CmkUserCount = None
        self._CmkLimit = None
        self._ExclusiveHSMList = None
        self._IsAllowedDataKeyHosted = None
        self._DataKeyLimit = None
        self._FreeDataKeyLimit = None
        self._DataKeyUsedCount = None
        self._SyncTaskList = None
        self._IsAllowedSync = None
        self._QpsLimit = None
        self._QpsTotalLimit = None
        self._RegionsQps = None
        self._ResourceZone = None
        self._ResourceRegion = None
        self._MultiAccountLimit = None
        self._MultiAccountUsedCount = None
        self._CmkExtPackCount = None
        self._RequestId = None

    @property
    def ServiceEnabled(self):
        r"""<p>KMS服务是否开通， true 表示已开通</p>
        :rtype: bool
        """
        return self._ServiceEnabled

    @ServiceEnabled.setter
    def ServiceEnabled(self, ServiceEnabled):
        self._ServiceEnabled = ServiceEnabled

    @property
    def InvalidType(self):
        r"""<p>服务不可用类型： 0-未购买，1-正常， 2-欠费停服， 3-资源释放</p>
        :rtype: int
        """
        return self._InvalidType

    @InvalidType.setter
    def InvalidType(self, InvalidType):
        self._InvalidType = InvalidType

    @property
    def UserLevel(self):
        r"""<p>0-普通版，1-旗舰版</p>
        :rtype: int
        """
        return self._UserLevel

    @UserLevel.setter
    def UserLevel(self, UserLevel):
        self._UserLevel = UserLevel

    @property
    def ProExpireTime(self):
        r"""<p>旗舰版到期时间（Epoch Unix Timestamp）。</p>
        :rtype: int
        """
        return self._ProExpireTime

    @ProExpireTime.setter
    def ProExpireTime(self, ProExpireTime):
        self._ProExpireTime = ProExpireTime

    @property
    def ProRenewFlag(self):
        r"""<p>旗舰版是否自动续费：0-不自动续费，1-自动续费</p>
        :rtype: int
        """
        return self._ProRenewFlag

    @ProRenewFlag.setter
    def ProRenewFlag(self, ProRenewFlag):
        self._ProRenewFlag = ProRenewFlag

    @property
    def ProResourceId(self):
        r"""<p>旗舰版购买记录的唯一性标识。如果未开通旗舰版，则返回值为空</p>
        :rtype: str
        """
        return self._ProResourceId

    @ProResourceId.setter
    def ProResourceId(self, ProResourceId):
        self._ProResourceId = ProResourceId

    @property
    def ExclusiveVSMEnabled(self):
        r"""<p>是否开通 KMS 托管版</p>
        :rtype: bool
        """
        return self._ExclusiveVSMEnabled

    @ExclusiveVSMEnabled.setter
    def ExclusiveVSMEnabled(self, ExclusiveVSMEnabled):
        self._ExclusiveVSMEnabled = ExclusiveVSMEnabled

    @property
    def ExclusiveHSMEnabled(self):
        r"""<p>是否开通 KMS 独享版</p>
        :rtype: bool
        """
        return self._ExclusiveHSMEnabled

    @ExclusiveHSMEnabled.setter
    def ExclusiveHSMEnabled(self, ExclusiveHSMEnabled):
        self._ExclusiveHSMEnabled = ExclusiveHSMEnabled

    @property
    def SubscriptionInfo(self):
        r"""<p>KMS 订阅信息。</p>
        :rtype: str
        """
        return self._SubscriptionInfo

    @SubscriptionInfo.setter
    def SubscriptionInfo(self, SubscriptionInfo):
        self._SubscriptionInfo = SubscriptionInfo

    @property
    def CmkUserCount(self):
        r"""<p>返回KMS用户密钥使用数量</p>
        :rtype: int
        """
        return self._CmkUserCount

    @CmkUserCount.setter
    def CmkUserCount(self, CmkUserCount):
        self._CmkUserCount = CmkUserCount

    @property
    def CmkLimit(self):
        r"""<p>返回KMS用户密钥规格数量</p>
        :rtype: int
        """
        return self._CmkLimit

    @CmkLimit.setter
    def CmkLimit(self, CmkLimit):
        self._CmkLimit = CmkLimit

    @property
    def ExclusiveHSMList(self):
        r"""<p>返回独享集群组</p>
        :rtype: list of ExclusiveHSM
        """
        return self._ExclusiveHSMList

    @ExclusiveHSMList.setter
    def ExclusiveHSMList(self, ExclusiveHSMList):
        self._ExclusiveHSMList = ExclusiveHSMList

    @property
    def IsAllowedDataKeyHosted(self):
        r"""<p>是否支持数据密钥托管。1:支持，0:不支持。</p>
        :rtype: bool
        """
        return self._IsAllowedDataKeyHosted

    @IsAllowedDataKeyHosted.setter
    def IsAllowedDataKeyHosted(self, IsAllowedDataKeyHosted):
        self._IsAllowedDataKeyHosted = IsAllowedDataKeyHosted

    @property
    def DataKeyLimit(self):
        r"""<p>IsAllowedDataKeyHosted为1时有效，数据密钥的购买额度</p>
        :rtype: int
        """
        return self._DataKeyLimit

    @DataKeyLimit.setter
    def DataKeyLimit(self, DataKeyLimit):
        self._DataKeyLimit = DataKeyLimit

    @property
    def FreeDataKeyLimit(self):
        r"""<p>IsAllowedDataKeyHosted为1时有效，数据密钥免费额度。</p>
        :rtype: int
        """
        return self._FreeDataKeyLimit

    @FreeDataKeyLimit.setter
    def FreeDataKeyLimit(self, FreeDataKeyLimit):
        self._FreeDataKeyLimit = FreeDataKeyLimit

    @property
    def DataKeyUsedCount(self):
        r"""<p>IsAllowedDataKeyHosted为1时有效，已使用的数据密钥数量。</p>
        :rtype: int
        """
        return self._DataKeyUsedCount

    @DataKeyUsedCount.setter
    def DataKeyUsedCount(self, DataKeyUsedCount):
        self._DataKeyUsedCount = DataKeyUsedCount

    @property
    def SyncTaskList(self):
        r"""<p>同步任务的目标地域信息</p>
        :rtype: list of DestinationSyncConfig
        """
        return self._SyncTaskList

    @SyncTaskList.setter
    def SyncTaskList(self, SyncTaskList):
        self._SyncTaskList = SyncTaskList

    @property
    def IsAllowedSync(self):
        r"""<p>是否支持同步任务。true:支持，false:不支持。</p>
        :rtype: bool
        """
        return self._IsAllowedSync

    @IsAllowedSync.setter
    def IsAllowedSync(self, IsAllowedSync):
        self._IsAllowedSync = IsAllowedSync

    @property
    def QpsLimit(self):
        r"""<p>地域下的QPS</p>
        :rtype: int
        """
        return self._QpsLimit

    @QpsLimit.setter
    def QpsLimit(self, QpsLimit):
        self._QpsLimit = QpsLimit

    @property
    def QpsTotalLimit(self):
        r"""<p>总的QPS值</p>
        :rtype: int
        """
        return self._QpsTotalLimit

    @QpsTotalLimit.setter
    def QpsTotalLimit(self, QpsTotalLimit):
        self._QpsTotalLimit = QpsTotalLimit

    @property
    def RegionsQps(self):
        r"""<p>地域下的QPS</p>
        :rtype: list of RegionQps
        """
        return self._RegionsQps

    @RegionsQps.setter
    def RegionsQps(self, RegionsQps):
        self._RegionsQps = RegionsQps

    @property
    def ResourceZone(self):
        r"""<p>资源的地域信息</p>
        :rtype: int
        """
        return self._ResourceZone

    @ResourceZone.setter
    def ResourceZone(self, ResourceZone):
        self._ResourceZone = ResourceZone

    @property
    def ResourceRegion(self):
        r"""<p>资源的地域可用区信息</p>
        :rtype: int
        """
        return self._ResourceRegion

    @ResourceRegion.setter
    def ResourceRegion(self, ResourceRegion):
        self._ResourceRegion = ResourceRegion

    @property
    def MultiAccountLimit(self):
        r"""<p>多账号开通额度</p><p>单位：个数</p>
        :rtype: int
        """
        return self._MultiAccountLimit

    @MultiAccountLimit.setter
    def MultiAccountLimit(self, MultiAccountLimit):
        self._MultiAccountLimit = MultiAccountLimit

    @property
    def MultiAccountUsedCount(self):
        r"""<p>多账号启用个数</p><p>单位：个数</p>
        :rtype: int
        """
        return self._MultiAccountUsedCount

    @MultiAccountUsedCount.setter
    def MultiAccountUsedCount(self, MultiAccountUsedCount):
        self._MultiAccountUsedCount = MultiAccountUsedCount

    @property
    def CmkExtPackCount(self):
        r"""<p>根密钥的扩展包数量</p><p>单位：个</p>
        :rtype: int
        """
        return self._CmkExtPackCount

    @CmkExtPackCount.setter
    def CmkExtPackCount(self, CmkExtPackCount):
        self._CmkExtPackCount = CmkExtPackCount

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
        self._UserLevel = params.get("UserLevel")
        self._ProExpireTime = params.get("ProExpireTime")
        self._ProRenewFlag = params.get("ProRenewFlag")
        self._ProResourceId = params.get("ProResourceId")
        self._ExclusiveVSMEnabled = params.get("ExclusiveVSMEnabled")
        self._ExclusiveHSMEnabled = params.get("ExclusiveHSMEnabled")
        self._SubscriptionInfo = params.get("SubscriptionInfo")
        self._CmkUserCount = params.get("CmkUserCount")
        self._CmkLimit = params.get("CmkLimit")
        if params.get("ExclusiveHSMList") is not None:
            self._ExclusiveHSMList = []
            for item in params.get("ExclusiveHSMList"):
                obj = ExclusiveHSM()
                obj._deserialize(item)
                self._ExclusiveHSMList.append(obj)
        self._IsAllowedDataKeyHosted = params.get("IsAllowedDataKeyHosted")
        self._DataKeyLimit = params.get("DataKeyLimit")
        self._FreeDataKeyLimit = params.get("FreeDataKeyLimit")
        self._DataKeyUsedCount = params.get("DataKeyUsedCount")
        if params.get("SyncTaskList") is not None:
            self._SyncTaskList = []
            for item in params.get("SyncTaskList"):
                obj = DestinationSyncConfig()
                obj._deserialize(item)
                self._SyncTaskList.append(obj)
        self._IsAllowedSync = params.get("IsAllowedSync")
        self._QpsLimit = params.get("QpsLimit")
        self._QpsTotalLimit = params.get("QpsTotalLimit")
        if params.get("RegionsQps") is not None:
            self._RegionsQps = []
            for item in params.get("RegionsQps"):
                obj = RegionQps()
                obj._deserialize(item)
                self._RegionsQps.append(obj)
        self._ResourceZone = params.get("ResourceZone")
        self._ResourceRegion = params.get("ResourceRegion")
        self._MultiAccountLimit = params.get("MultiAccountLimit")
        self._MultiAccountUsedCount = params.get("MultiAccountUsedCount")
        self._CmkExtPackCount = params.get("CmkExtPackCount")
        self._RequestId = params.get("RequestId")


class ImportDataKeyRequest(AbstractModel):
    r"""ImportDataKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyName: <p>数据密钥的名称</p>
        :type DataKeyName: str
        :param _ImportKeyMaterial: <p>如果导入的是明文数据密钥，则是base64 转换后的明文数据密钥，  如果导入的是密文数据密钥，则是由KMS GenerateDataKey接口生成的密文数据密钥。</p>
        :type ImportKeyMaterial: str
        :param _ImportType: <p>1:密文导入(由KMS接口生成的密文数据密钥)，2:明文导入。</p>
        :type ImportType: int
        :param _Description: <p>数据密钥 的描述，最大100字节</p>
        :type Description: str
        :param _KeyId: <p>当导入密文数据密钥时，无需传入根密钥,如果传入会校验此KeyId是否和密文中一致。<br>当导入明文数据密钥，KeyId 不能为空，会根据指定的根密钥加密数据密钥。</p>
        :type KeyId: str
        :param _HsmClusterId: <p>KMS 独享版对应的 HSM 集群 ID。如果指定HsmClusterId，表明根密钥在此集群里，会校验KeyId是否和HsmClusterId对应。HsmClusterId可通过查询 HSM 集群列表接口获取或在控制台查看</p>
        :type HsmClusterId: str
        :param _Tags: <p>标签列表</p>
        :type Tags: list of Tag
        """
        self._DataKeyName = None
        self._ImportKeyMaterial = None
        self._ImportType = None
        self._Description = None
        self._KeyId = None
        self._HsmClusterId = None
        self._Tags = None

    @property
    def DataKeyName(self):
        r"""<p>数据密钥的名称</p>
        :rtype: str
        """
        return self._DataKeyName

    @DataKeyName.setter
    def DataKeyName(self, DataKeyName):
        self._DataKeyName = DataKeyName

    @property
    def ImportKeyMaterial(self):
        r"""<p>如果导入的是明文数据密钥，则是base64 转换后的明文数据密钥，  如果导入的是密文数据密钥，则是由KMS GenerateDataKey接口生成的密文数据密钥。</p>
        :rtype: str
        """
        return self._ImportKeyMaterial

    @ImportKeyMaterial.setter
    def ImportKeyMaterial(self, ImportKeyMaterial):
        self._ImportKeyMaterial = ImportKeyMaterial

    @property
    def ImportType(self):
        r"""<p>1:密文导入(由KMS接口生成的密文数据密钥)，2:明文导入。</p>
        :rtype: int
        """
        return self._ImportType

    @ImportType.setter
    def ImportType(self, ImportType):
        self._ImportType = ImportType

    @property
    def Description(self):
        r"""<p>数据密钥 的描述，最大100字节</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KeyId(self):
        r"""<p>当导入密文数据密钥时，无需传入根密钥,如果传入会校验此KeyId是否和密文中一致。<br>当导入明文数据密钥，KeyId 不能为空，会根据指定的根密钥加密数据密钥。</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def HsmClusterId(self):
        r"""<p>KMS 独享版对应的 HSM 集群 ID。如果指定HsmClusterId，表明根密钥在此集群里，会校验KeyId是否和HsmClusterId对应。HsmClusterId可通过查询 HSM 集群列表接口获取或在控制台查看</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId

    @property
    def Tags(self):
        r"""<p>标签列表</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._DataKeyName = params.get("DataKeyName")
        self._ImportKeyMaterial = params.get("ImportKeyMaterial")
        self._ImportType = params.get("ImportType")
        self._Description = params.get("Description")
        self._KeyId = params.get("KeyId")
        self._HsmClusterId = params.get("HsmClusterId")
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
        


class ImportDataKeyResponse(AbstractModel):
    r"""ImportDataKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的全局唯一标识</p>
        :type KeyId: str
        :param _DataKeyId: <p>DataKey的全局唯一标识</p>
        :type DataKeyId: str
        :param _TagCode: <p>标签操作的返回码. 0: 成功；1: 内部错误；2: 业务处理错误</p>
        :type TagCode: int
        :param _TagMsg: <p>标签操作的返回信息</p>
        :type TagMsg: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._DataKeyId = None
        self._TagCode = None
        self._TagMsg = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""<p>CMK的全局唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def DataKeyId(self):
        r"""<p>DataKey的全局唯一标识</p>
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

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
        self._KeyId = params.get("KeyId")
        self._DataKeyId = params.get("DataKeyId")
        self._TagCode = params.get("TagCode")
        self._TagMsg = params.get("TagMsg")
        self._RequestId = params.get("RequestId")


class ImportKeyMaterialRequest(AbstractModel):
    r"""ImportKeyMaterial请求参数结构体

    """

    def __init__(self):
        r"""
        :param _EncryptedKeyMaterial: <p>使用GetParametersForImport 返回的PublicKey加密后的密钥材料base64编码。对于国密版本region的KMS，导入的密钥材料长度要求为 128 bit，FIPS 140-2版本region的KMS， 导入的密钥材料长度要求为 256 bit。</p>
        :type EncryptedKeyMaterial: str
        :param _ImportToken: <p>通过调用GetParametersForImport获得的导入令牌。</p>
        :type ImportToken: str
        :param _KeyId: <p>指定导入密钥材料的CMK，需要和GetParametersForImport 指定的CMK相同。</p>
        :type KeyId: str
        :param _ValidTo: <p>密钥材料过期时间 unix 时间戳，不指定或者 0 表示密钥材料不会过期，若指定过期时间，需要大于当前时间点，最大支持 2147443200。</p>
        :type ValidTo: int
        """
        self._EncryptedKeyMaterial = None
        self._ImportToken = None
        self._KeyId = None
        self._ValidTo = None

    @property
    def EncryptedKeyMaterial(self):
        r"""<p>使用GetParametersForImport 返回的PublicKey加密后的密钥材料base64编码。对于国密版本region的KMS，导入的密钥材料长度要求为 128 bit，FIPS 140-2版本region的KMS， 导入的密钥材料长度要求为 256 bit。</p>
        :rtype: str
        """
        return self._EncryptedKeyMaterial

    @EncryptedKeyMaterial.setter
    def EncryptedKeyMaterial(self, EncryptedKeyMaterial):
        self._EncryptedKeyMaterial = EncryptedKeyMaterial

    @property
    def ImportToken(self):
        r"""<p>通过调用GetParametersForImport获得的导入令牌。</p>
        :rtype: str
        """
        return self._ImportToken

    @ImportToken.setter
    def ImportToken(self, ImportToken):
        self._ImportToken = ImportToken

    @property
    def KeyId(self):
        r"""<p>指定导入密钥材料的CMK，需要和GetParametersForImport 指定的CMK相同。</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def ValidTo(self):
        r"""<p>密钥材料过期时间 unix 时间戳，不指定或者 0 表示密钥材料不会过期，若指定过期时间，需要大于当前时间点，最大支持 2147443200。</p>
        :rtype: int
        """
        return self._ValidTo

    @ValidTo.setter
    def ValidTo(self, ValidTo):
        self._ValidTo = ValidTo


    def _deserialize(self, params):
        self._EncryptedKeyMaterial = params.get("EncryptedKeyMaterial")
        self._ImportToken = params.get("ImportToken")
        self._KeyId = params.get("KeyId")
        self._ValidTo = params.get("ValidTo")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ImportKeyMaterialResponse(AbstractModel):
    r"""ImportKeyMaterial返回参数结构体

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


class InstanceChargePrepaid(AbstractModel):
    r"""预付费计费信息

    """

    def __init__(self):
        r"""
        :param _Period: <p>按月购买时长（1～100）月</p>
        :type Period: int
        :param _RenewFlag: <p>续费标记（0:用户未设置，1:自动续费 2:不自动续费）</p>
        :type RenewFlag: int
        """
        self._Period = None
        self._RenewFlag = None

    @property
    def Period(self):
        r"""<p>按月购买时长（1～100）月</p>
        :rtype: int
        """
        return self._Period

    @Period.setter
    def Period(self, Period):
        self._Period = Period

    @property
    def RenewFlag(self):
        r"""<p>续费标记（0:用户未设置，1:自动续费 2:不自动续费）</p>
        :rtype: int
        """
        return self._RenewFlag

    @RenewFlag.setter
    def RenewFlag(self, RenewFlag):
        self._RenewFlag = RenewFlag


    def _deserialize(self, params):
        self._Period = params.get("Period")
        self._RenewFlag = params.get("RenewFlag")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Key(AbstractModel):
    r"""返回CMK列表信息

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK的全局唯一标识。
        :type KeyId: str
        """
        self._KeyId = None

    @property
    def KeyId(self):
        r"""CMK的全局唯一标识。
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
        


class KeyMetadata(AbstractModel):
    r"""CMK属性信息

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的全局唯一标识</p>
        :type KeyId: str
        :param _Alias: <p>作为密钥更容易辨识，更容易被人看懂的别名</p>
        :type Alias: str
        :param _CreateTime: <p>密钥创建时间</p>
        :type CreateTime: int
        :param _Description: <p>CMK的描述</p>
        :type Description: str
        :param _KeyState: <p>CMK的状态， 取值为：Enabled | Disabled | PendingDelete | PendingImport | Archived</p>
        :type KeyState: str
        :param _KeyUsage: <p>CMK用途，取值为: ENCRYPT_DECRYPT | ASYMMETRIC_DECRYPT_RSA_2048 | ASYMMETRIC_DECRYPT_SM2 | ASYMMETRIC_SIGN_VERIFY_SM2 | ASYMMETRIC_SIGN_VERIFY_RSA_2048 | ASYMMETRIC_SIGN_VERIFY_ECC</p>
        :type KeyUsage: str
        :param _Type: <p>CMK类型，2 表示符合FIPS 140-2标准，4表示符合国密标准</p><p>枚举值：</p><ul><li>2： 表示符合FIPS 140-2标准</li><li>4： 表示符合国密标准</li></ul>
        :type Type: int
        :param _CreatorUin: <p>创建者</p>
        :type CreatorUin: int
        :param _KeyRotationEnabled: <p>是否开启了密钥轮换功能</p>
        :type KeyRotationEnabled: bool
        :param _Owner: <p>CMK的创建者，用户创建的为 user，授权各云产品自动创建的为对应的产品名</p>
        :type Owner: str
        :param _NextRotateTime: <p>在密钥轮换开启状态下，下次轮换的时间</p>
        :type NextRotateTime: int
        :param _DeletionDate: <p>计划删除的时间</p>
        :type DeletionDate: int
        :param _Origin: <p>CMK 密钥材料类型，由KMS创建的为： TENCENT_KMS， 由用户导入的类型为：EXTERNAL</p>
        :type Origin: str
        :param _ValidTo: <p>在Origin为  EXTERNAL 时有效，表示密钥材料的有效日期， 0 表示不过期</p>
        :type ValidTo: int
        :param _ResourceId: <p>资源ID，格式：creatorUin/$creatorUin/$keyId</p>
        :type ResourceId: str
        :param _HsmClusterId: <p>HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）</p>
        :type HsmClusterId: str
        :param _RotateDays: <p>密钥轮转周期（天）</p>
        :type RotateDays: int
        :param _LastRotateTime: <p>上次轮转时间（Unix timestamp）</p>
        :type LastRotateTime: int
        :param _IsSyncReplica: <p>密钥是否是主副本。0:主本，1:同步副本。</p>
        :type IsSyncReplica: int
        :param _SourceRegion: <p>同步的原始地域</p>
        :type SourceRegion: str
        :param _SyncStatus: <p>密钥同步的状态，0:未同步,1:同步成功,2:同步失败,3:同步中。</p>
        :type SyncStatus: int
        :param _SyncMessages: <p>同步的结果描述</p>
        :type SyncMessages: str
        :param _SyncStartTime: <p>同步的开始时间</p>
        :type SyncStartTime: int
        :param _SyncEndTime: <p>同步的结束时间</p>
        :type SyncEndTime: int
        :param _SourceHsmClusterId: <p>同步的原始集群，如果为空，是公有云公共集群</p>
        :type SourceHsmClusterId: str
        :param _AccountAppId: <p>成员账号appId</p>
        :type AccountAppId: int
        :param _AccountUin: <p>成员账号uin</p>
        :type AccountUin: int
        :param _AccountName: <p>成员账号名称</p>
        :type AccountName: str
        :param _CreatorUinString: <p>创建者UIN</p>
        :type CreatorUinString: str
        """
        self._KeyId = None
        self._Alias = None
        self._CreateTime = None
        self._Description = None
        self._KeyState = None
        self._KeyUsage = None
        self._Type = None
        self._CreatorUin = None
        self._KeyRotationEnabled = None
        self._Owner = None
        self._NextRotateTime = None
        self._DeletionDate = None
        self._Origin = None
        self._ValidTo = None
        self._ResourceId = None
        self._HsmClusterId = None
        self._RotateDays = None
        self._LastRotateTime = None
        self._IsSyncReplica = None
        self._SourceRegion = None
        self._SyncStatus = None
        self._SyncMessages = None
        self._SyncStartTime = None
        self._SyncEndTime = None
        self._SourceHsmClusterId = None
        self._AccountAppId = None
        self._AccountUin = None
        self._AccountName = None
        self._CreatorUinString = None

    @property
    def KeyId(self):
        r"""<p>CMK的全局唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Alias(self):
        r"""<p>作为密钥更容易辨识，更容易被人看懂的别名</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def CreateTime(self):
        r"""<p>密钥创建时间</p>
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Description(self):
        r"""<p>CMK的描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KeyState(self):
        r"""<p>CMK的状态， 取值为：Enabled | Disabled | PendingDelete | PendingImport | Archived</p>
        :rtype: str
        """
        return self._KeyState

    @KeyState.setter
    def KeyState(self, KeyState):
        self._KeyState = KeyState

    @property
    def KeyUsage(self):
        r"""<p>CMK用途，取值为: ENCRYPT_DECRYPT | ASYMMETRIC_DECRYPT_RSA_2048 | ASYMMETRIC_DECRYPT_SM2 | ASYMMETRIC_SIGN_VERIFY_SM2 | ASYMMETRIC_SIGN_VERIFY_RSA_2048 | ASYMMETRIC_SIGN_VERIFY_ECC</p>
        :rtype: str
        """
        return self._KeyUsage

    @KeyUsage.setter
    def KeyUsage(self, KeyUsage):
        self._KeyUsage = KeyUsage

    @property
    def Type(self):
        r"""<p>CMK类型，2 表示符合FIPS 140-2标准，4表示符合国密标准</p><p>枚举值：</p><ul><li>2： 表示符合FIPS 140-2标准</li><li>4： 表示符合国密标准</li></ul>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def CreatorUin(self):
        r"""<p>创建者</p>
        :rtype: int
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def KeyRotationEnabled(self):
        r"""<p>是否开启了密钥轮换功能</p>
        :rtype: bool
        """
        return self._KeyRotationEnabled

    @KeyRotationEnabled.setter
    def KeyRotationEnabled(self, KeyRotationEnabled):
        self._KeyRotationEnabled = KeyRotationEnabled

    @property
    def Owner(self):
        r"""<p>CMK的创建者，用户创建的为 user，授权各云产品自动创建的为对应的产品名</p>
        :rtype: str
        """
        return self._Owner

    @Owner.setter
    def Owner(self, Owner):
        self._Owner = Owner

    @property
    def NextRotateTime(self):
        r"""<p>在密钥轮换开启状态下，下次轮换的时间</p>
        :rtype: int
        """
        return self._NextRotateTime

    @NextRotateTime.setter
    def NextRotateTime(self, NextRotateTime):
        self._NextRotateTime = NextRotateTime

    @property
    def DeletionDate(self):
        r"""<p>计划删除的时间</p>
        :rtype: int
        """
        return self._DeletionDate

    @DeletionDate.setter
    def DeletionDate(self, DeletionDate):
        self._DeletionDate = DeletionDate

    @property
    def Origin(self):
        r"""<p>CMK 密钥材料类型，由KMS创建的为： TENCENT_KMS， 由用户导入的类型为：EXTERNAL</p>
        :rtype: str
        """
        return self._Origin

    @Origin.setter
    def Origin(self, Origin):
        self._Origin = Origin

    @property
    def ValidTo(self):
        r"""<p>在Origin为  EXTERNAL 时有效，表示密钥材料的有效日期， 0 表示不过期</p>
        :rtype: int
        """
        return self._ValidTo

    @ValidTo.setter
    def ValidTo(self, ValidTo):
        self._ValidTo = ValidTo

    @property
    def ResourceId(self):
        r"""<p>资源ID，格式：creatorUin/$creatorUin/$keyId</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def HsmClusterId(self):
        r"""<p>HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId

    @property
    def RotateDays(self):
        r"""<p>密钥轮转周期（天）</p>
        :rtype: int
        """
        return self._RotateDays

    @RotateDays.setter
    def RotateDays(self, RotateDays):
        self._RotateDays = RotateDays

    @property
    def LastRotateTime(self):
        r"""<p>上次轮转时间（Unix timestamp）</p>
        :rtype: int
        """
        return self._LastRotateTime

    @LastRotateTime.setter
    def LastRotateTime(self, LastRotateTime):
        self._LastRotateTime = LastRotateTime

    @property
    def IsSyncReplica(self):
        r"""<p>密钥是否是主副本。0:主本，1:同步副本。</p>
        :rtype: int
        """
        return self._IsSyncReplica

    @IsSyncReplica.setter
    def IsSyncReplica(self, IsSyncReplica):
        self._IsSyncReplica = IsSyncReplica

    @property
    def SourceRegion(self):
        r"""<p>同步的原始地域</p>
        :rtype: str
        """
        return self._SourceRegion

    @SourceRegion.setter
    def SourceRegion(self, SourceRegion):
        self._SourceRegion = SourceRegion

    @property
    def SyncStatus(self):
        r"""<p>密钥同步的状态，0:未同步,1:同步成功,2:同步失败,3:同步中。</p>
        :rtype: int
        """
        return self._SyncStatus

    @SyncStatus.setter
    def SyncStatus(self, SyncStatus):
        self._SyncStatus = SyncStatus

    @property
    def SyncMessages(self):
        r"""<p>同步的结果描述</p>
        :rtype: str
        """
        return self._SyncMessages

    @SyncMessages.setter
    def SyncMessages(self, SyncMessages):
        self._SyncMessages = SyncMessages

    @property
    def SyncStartTime(self):
        r"""<p>同步的开始时间</p>
        :rtype: int
        """
        return self._SyncStartTime

    @SyncStartTime.setter
    def SyncStartTime(self, SyncStartTime):
        self._SyncStartTime = SyncStartTime

    @property
    def SyncEndTime(self):
        r"""<p>同步的结束时间</p>
        :rtype: int
        """
        return self._SyncEndTime

    @SyncEndTime.setter
    def SyncEndTime(self, SyncEndTime):
        self._SyncEndTime = SyncEndTime

    @property
    def SourceHsmClusterId(self):
        r"""<p>同步的原始集群，如果为空，是公有云公共集群</p>
        :rtype: str
        """
        return self._SourceHsmClusterId

    @SourceHsmClusterId.setter
    def SourceHsmClusterId(self, SourceHsmClusterId):
        self._SourceHsmClusterId = SourceHsmClusterId

    @property
    def AccountAppId(self):
        r"""<p>成员账号appId</p>
        :rtype: int
        """
        return self._AccountAppId

    @AccountAppId.setter
    def AccountAppId(self, AccountAppId):
        self._AccountAppId = AccountAppId

    @property
    def AccountUin(self):
        r"""<p>成员账号uin</p>
        :rtype: int
        """
        return self._AccountUin

    @AccountUin.setter
    def AccountUin(self, AccountUin):
        self._AccountUin = AccountUin

    @property
    def AccountName(self):
        r"""<p>成员账号名称</p>
        :rtype: str
        """
        return self._AccountName

    @AccountName.setter
    def AccountName(self, AccountName):
        self._AccountName = AccountName

    @property
    def CreatorUinString(self):
        r"""<p>创建者UIN</p>
        :rtype: str
        """
        return self._CreatorUinString

    @CreatorUinString.setter
    def CreatorUinString(self, CreatorUinString):
        self._CreatorUinString = CreatorUinString


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._Alias = params.get("Alias")
        self._CreateTime = params.get("CreateTime")
        self._Description = params.get("Description")
        self._KeyState = params.get("KeyState")
        self._KeyUsage = params.get("KeyUsage")
        self._Type = params.get("Type")
        self._CreatorUin = params.get("CreatorUin")
        self._KeyRotationEnabled = params.get("KeyRotationEnabled")
        self._Owner = params.get("Owner")
        self._NextRotateTime = params.get("NextRotateTime")
        self._DeletionDate = params.get("DeletionDate")
        self._Origin = params.get("Origin")
        self._ValidTo = params.get("ValidTo")
        self._ResourceId = params.get("ResourceId")
        self._HsmClusterId = params.get("HsmClusterId")
        self._RotateDays = params.get("RotateDays")
        self._LastRotateTime = params.get("LastRotateTime")
        self._IsSyncReplica = params.get("IsSyncReplica")
        self._SourceRegion = params.get("SourceRegion")
        self._SyncStatus = params.get("SyncStatus")
        self._SyncMessages = params.get("SyncMessages")
        self._SyncStartTime = params.get("SyncStartTime")
        self._SyncEndTime = params.get("SyncEndTime")
        self._SourceHsmClusterId = params.get("SourceHsmClusterId")
        self._AccountAppId = params.get("AccountAppId")
        self._AccountUin = params.get("AccountUin")
        self._AccountName = params.get("AccountName")
        self._CreatorUinString = params.get("CreatorUinString")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListAlgorithmsRequest(AbstractModel):
    r"""ListAlgorithms请求参数结构体

    """


class ListAlgorithmsResponse(AbstractModel):
    r"""ListAlgorithms返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SymmetricAlgorithms: 本地区支持的对称加密算法
        :type SymmetricAlgorithms: list of AlgorithmInfo
        :param _AsymmetricAlgorithms: 本地区支持的非对称加密算法
        :type AsymmetricAlgorithms: list of AlgorithmInfo
        :param _AsymmetricSignVerifyAlgorithms: 本地区支持的非对称签名验签算法
        :type AsymmetricSignVerifyAlgorithms: list of AlgorithmInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SymmetricAlgorithms = None
        self._AsymmetricAlgorithms = None
        self._AsymmetricSignVerifyAlgorithms = None
        self._RequestId = None

    @property
    def SymmetricAlgorithms(self):
        r"""本地区支持的对称加密算法
        :rtype: list of AlgorithmInfo
        """
        return self._SymmetricAlgorithms

    @SymmetricAlgorithms.setter
    def SymmetricAlgorithms(self, SymmetricAlgorithms):
        self._SymmetricAlgorithms = SymmetricAlgorithms

    @property
    def AsymmetricAlgorithms(self):
        r"""本地区支持的非对称加密算法
        :rtype: list of AlgorithmInfo
        """
        return self._AsymmetricAlgorithms

    @AsymmetricAlgorithms.setter
    def AsymmetricAlgorithms(self, AsymmetricAlgorithms):
        self._AsymmetricAlgorithms = AsymmetricAlgorithms

    @property
    def AsymmetricSignVerifyAlgorithms(self):
        r"""本地区支持的非对称签名验签算法
        :rtype: list of AlgorithmInfo
        """
        return self._AsymmetricSignVerifyAlgorithms

    @AsymmetricSignVerifyAlgorithms.setter
    def AsymmetricSignVerifyAlgorithms(self, AsymmetricSignVerifyAlgorithms):
        self._AsymmetricSignVerifyAlgorithms = AsymmetricSignVerifyAlgorithms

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
        if params.get("SymmetricAlgorithms") is not None:
            self._SymmetricAlgorithms = []
            for item in params.get("SymmetricAlgorithms"):
                obj = AlgorithmInfo()
                obj._deserialize(item)
                self._SymmetricAlgorithms.append(obj)
        if params.get("AsymmetricAlgorithms") is not None:
            self._AsymmetricAlgorithms = []
            for item in params.get("AsymmetricAlgorithms"):
                obj = AlgorithmInfo()
                obj._deserialize(item)
                self._AsymmetricAlgorithms.append(obj)
        if params.get("AsymmetricSignVerifyAlgorithms") is not None:
            self._AsymmetricSignVerifyAlgorithms = []
            for item in params.get("AsymmetricSignVerifyAlgorithms"):
                obj = AlgorithmInfo()
                obj._deserialize(item)
                self._AsymmetricSignVerifyAlgorithms.append(obj)
        self._RequestId = params.get("RequestId")


class ListDataKeyDetailRequest(AbstractModel):
    r"""ListDataKeyDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0</p>
        :type Offset: int
        :param _Limit: <p>含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为10，最大值为200</p>
        :type Limit: int
        :param _Role: <p>根据创建者角色筛选，默认 0 表示用户自己创建的数据密钥， 1 表示授权其它云产品自动创建的数据密钥</p>
        :type Role: int
        :param _OrderType: <p>根据DataKey创建时间排序， 0 表示按照降序排序，1表示按照升序排序</p>
        :type OrderType: int
        :param _KeyState: <p>根据DataKey状态筛选， 0表示全部DataKey， 1 表示仅查询Enabled DataKey， 2 表示仅查询Disabled DataKey，3 表示查询PendingDelete 状态的DataKey(处于计划删除状态的Key)。</p>
        :type KeyState: int
        :param _SearchKeyAlias: <p>根据DataKeyId或者DataKeyName进行模糊匹配查询</p>
        :type SearchKeyAlias: str
        :param _Origin: <p>根据DateKey类型筛选， &quot;TENCENT_KMS&quot; 表示筛选密钥材料由KMS创建的数据密钥， &quot;EXTERNAL&quot; 表示筛选密钥材料需要用户导入的 EXTERNAL类型数据密钥，&quot;ALL&quot; 或者不设置表示两种类型都查询，大小写敏感。</p>
        :type Origin: str
        :param _HsmClusterId: <p>KMS 高级版对应的 HSM 集群 ID。当指定集群ID时查询集群的密钥列表；当指定default时,查询公有云共享版的密钥列表；当为空，默认查询所有的密钥列表包括集群和非集群。可通过查询 HSM 集群列表接口获取或在控制台集群页查看。</p>
        :type HsmClusterId: str
        :param _KeyId: <p>根密钥全局唯一标识符</p>
        :type KeyId: str
        :param _DataKeyLen: <p>数据密钥的长度</p>
        :type DataKeyLen: int
        :param _TagFilters: <p>标签过滤条件</p>
        :type TagFilters: list of TagFilter
        :param _MemberAccounts: <p>成员账号信息数组</p>
        :type MemberAccounts: list of MemberAccount
        """
        self._Offset = None
        self._Limit = None
        self._Role = None
        self._OrderType = None
        self._KeyState = None
        self._SearchKeyAlias = None
        self._Origin = None
        self._HsmClusterId = None
        self._KeyId = None
        self._DataKeyLen = None
        self._TagFilters = None
        self._MemberAccounts = None

    @property
    def Offset(self):
        r"""<p>含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为10，最大值为200</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Role(self):
        r"""<p>根据创建者角色筛选，默认 0 表示用户自己创建的数据密钥， 1 表示授权其它云产品自动创建的数据密钥</p>
        :rtype: int
        """
        return self._Role

    @Role.setter
    def Role(self, Role):
        self._Role = Role

    @property
    def OrderType(self):
        r"""<p>根据DataKey创建时间排序， 0 表示按照降序排序，1表示按照升序排序</p>
        :rtype: int
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def KeyState(self):
        r"""<p>根据DataKey状态筛选， 0表示全部DataKey， 1 表示仅查询Enabled DataKey， 2 表示仅查询Disabled DataKey，3 表示查询PendingDelete 状态的DataKey(处于计划删除状态的Key)。</p>
        :rtype: int
        """
        return self._KeyState

    @KeyState.setter
    def KeyState(self, KeyState):
        self._KeyState = KeyState

    @property
    def SearchKeyAlias(self):
        r"""<p>根据DataKeyId或者DataKeyName进行模糊匹配查询</p>
        :rtype: str
        """
        return self._SearchKeyAlias

    @SearchKeyAlias.setter
    def SearchKeyAlias(self, SearchKeyAlias):
        self._SearchKeyAlias = SearchKeyAlias

    @property
    def Origin(self):
        r"""<p>根据DateKey类型筛选， &quot;TENCENT_KMS&quot; 表示筛选密钥材料由KMS创建的数据密钥， &quot;EXTERNAL&quot; 表示筛选密钥材料需要用户导入的 EXTERNAL类型数据密钥，&quot;ALL&quot; 或者不设置表示两种类型都查询，大小写敏感。</p>
        :rtype: str
        """
        return self._Origin

    @Origin.setter
    def Origin(self, Origin):
        self._Origin = Origin

    @property
    def HsmClusterId(self):
        r"""<p>KMS 高级版对应的 HSM 集群 ID。当指定集群ID时查询集群的密钥列表；当指定default时,查询公有云共享版的密钥列表；当为空，默认查询所有的密钥列表包括集群和非集群。可通过查询 HSM 集群列表接口获取或在控制台集群页查看。</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId

    @property
    def KeyId(self):
        r"""<p>根密钥全局唯一标识符</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def DataKeyLen(self):
        r"""<p>数据密钥的长度</p>
        :rtype: int
        """
        return self._DataKeyLen

    @DataKeyLen.setter
    def DataKeyLen(self, DataKeyLen):
        self._DataKeyLen = DataKeyLen

    @property
    def TagFilters(self):
        r"""<p>标签过滤条件</p>
        :rtype: list of TagFilter
        """
        return self._TagFilters

    @TagFilters.setter
    def TagFilters(self, TagFilters):
        self._TagFilters = TagFilters

    @property
    def MemberAccounts(self):
        r"""<p>成员账号信息数组</p>
        :rtype: list of MemberAccount
        """
        return self._MemberAccounts

    @MemberAccounts.setter
    def MemberAccounts(self, MemberAccounts):
        self._MemberAccounts = MemberAccounts


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._Role = params.get("Role")
        self._OrderType = params.get("OrderType")
        self._KeyState = params.get("KeyState")
        self._SearchKeyAlias = params.get("SearchKeyAlias")
        self._Origin = params.get("Origin")
        self._HsmClusterId = params.get("HsmClusterId")
        self._KeyId = params.get("KeyId")
        self._DataKeyLen = params.get("DataKeyLen")
        if params.get("TagFilters") is not None:
            self._TagFilters = []
            for item in params.get("TagFilters"):
                obj = TagFilter()
                obj._deserialize(item)
                self._TagFilters.append(obj)
        if params.get("MemberAccounts") is not None:
            self._MemberAccounts = []
            for item in params.get("MemberAccounts"):
                obj = MemberAccount()
                obj._deserialize(item)
                self._MemberAccounts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListDataKeyDetailResponse(AbstractModel):
    r"""ListDataKeyDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyMetadatas: <p>返回的属性信息列表。</p>
        :type DataKeyMetadatas: list of DataKeyMetadata
        :param _TotalCount: <p>DataKey的总数量</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DataKeyMetadatas = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def DataKeyMetadatas(self):
        r"""<p>返回的属性信息列表。</p>
        :rtype: list of DataKeyMetadata
        """
        return self._DataKeyMetadatas

    @DataKeyMetadatas.setter
    def DataKeyMetadatas(self, DataKeyMetadatas):
        self._DataKeyMetadatas = DataKeyMetadatas

    @property
    def TotalCount(self):
        r"""<p>DataKey的总数量</p>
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
        if params.get("DataKeyMetadatas") is not None:
            self._DataKeyMetadatas = []
            for item in params.get("DataKeyMetadatas"):
                obj = DataKeyMetadata()
                obj._deserialize(item)
                self._DataKeyMetadatas.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class ListDataKeysRequest(AbstractModel):
    r"""ListDataKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0</p>
        :type Offset: int
        :param _Limit: <p>含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为10，最大值为200</p>
        :type Limit: int
        :param _Role: <p>根据创建者角色筛选，默认 0 表示用户自己创建的数据密钥， 1 表示授权其它云产品自动创建的数据密钥</p>
        :type Role: int
        :param _HsmClusterId: <p>KMS 高级版对应的 HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）。可通过查询 HSM 集群列表接口获取或在控制台集群页查看。</p>
        :type HsmClusterId: str
        """
        self._Offset = None
        self._Limit = None
        self._Role = None
        self._HsmClusterId = None

    @property
    def Offset(self):
        r"""<p>含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为10，最大值为200</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Role(self):
        r"""<p>根据创建者角色筛选，默认 0 表示用户自己创建的数据密钥， 1 表示授权其它云产品自动创建的数据密钥</p>
        :rtype: int
        """
        return self._Role

    @Role.setter
    def Role(self, Role):
        self._Role = Role

    @property
    def HsmClusterId(self):
        r"""<p>KMS 高级版对应的 HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）。可通过查询 HSM 集群列表接口获取或在控制台集群页查看。</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._Role = params.get("Role")
        self._HsmClusterId = params.get("HsmClusterId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListDataKeysResponse(AbstractModel):
    r"""ListDataKeys返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeys: <p>数据密钥Id列表数组</p>
        :type DataKeys: list of DataKey
        :param _TotalCount: <p>数据密钥的总数量</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DataKeys = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def DataKeys(self):
        r"""<p>数据密钥Id列表数组</p>
        :rtype: list of DataKey
        """
        return self._DataKeys

    @DataKeys.setter
    def DataKeys(self, DataKeys):
        self._DataKeys = DataKeys

    @property
    def TotalCount(self):
        r"""<p>数据密钥的总数量</p>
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
        if params.get("DataKeys") is not None:
            self._DataKeys = []
            for item in params.get("DataKeys"):
                obj = DataKey()
                obj._deserialize(item)
                self._DataKeys.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class ListKeyDetailRequest(AbstractModel):
    r"""ListKeyDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0</p>
        :type Offset: int
        :param _Limit: <p>含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为10，最大值为200</p>
        :type Limit: int
        :param _Role: <p>根据创建者角色筛选，默认 0 表示用户自己创建的cmk， 1 表示授权其它云产品自动创建的cmk</p>
        :type Role: int
        :param _OrderType: <p>根据CMK创建时间排序， 0 表示按照降序排序，1表示按照升序排序</p>
        :type OrderType: int
        :param _KeyState: <p>根据CMK状态筛选， 0表示全部CMK， 1 表示仅查询Enabled CMK， 2 表示仅查询Disabled CMK，3 表示查询PendingDelete 状态的CMK(处于计划删除状态的Key)，4 表示查询 PendingImport 状态的CMK，5 表示查询 Archived 状态的 CMK</p>
        :type KeyState: int
        :param _SearchKeyAlias: <p>根据KeyId或者Alias进行模糊匹配查询</p>
        :type SearchKeyAlias: str
        :param _Origin: <p>根据CMK类型筛选， &quot;TENCENT_KMS&quot; 表示筛选密钥材料由KMS创建的CMK， &quot;EXTERNAL&quot; 表示筛选密钥材料需要用户导入的 EXTERNAL类型CMK，&quot;ALL&quot; 或者不设置表示两种类型都查询，大小写敏感。</p>
        :type Origin: str
        :param _KeyUsage: <p>根据CMK的KeyUsage筛选，ALL表示筛选全部，可使用的参数为：ALL 或 ENCRYPT_DECRYPT 或 ASYMMETRIC_DECRYPT_RSA_2048 或 ASYMMETRIC_DECRYPT_SM2 或 ASYMMETRIC_SIGN_VERIFY_SM2 或 ASYMMETRIC_SIGN_VERIFY_RSA_2048 或 ASYMMETRIC_SIGN_VERIFY_ECC，为空则默认筛选ENCRYPT_DECRYPT类型</p>
        :type KeyUsage: str
        :param _TagFilters: <p>标签过滤条件</p>
        :type TagFilters: list of TagFilter
        :param _HsmClusterId: <p>KMS 高级版对应的 HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）。当指定集群ID时查询集群的密钥列表；当指定default时,查询公有云共享版的密钥列表；当为空，默认查询所有的密钥列表包括集群和非集群。可通过查询 HSM 集群列表接口获取或在控制台集群页查看。</p>
        :type HsmClusterId: str
        :param _MemberAccounts: <p>可信服务成员账号信息数组</p>
        :type MemberAccounts: list of MemberAccount
        """
        self._Offset = None
        self._Limit = None
        self._Role = None
        self._OrderType = None
        self._KeyState = None
        self._SearchKeyAlias = None
        self._Origin = None
        self._KeyUsage = None
        self._TagFilters = None
        self._HsmClusterId = None
        self._MemberAccounts = None

    @property
    def Offset(self):
        r"""<p>含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为10，最大值为200</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Role(self):
        r"""<p>根据创建者角色筛选，默认 0 表示用户自己创建的cmk， 1 表示授权其它云产品自动创建的cmk</p>
        :rtype: int
        """
        return self._Role

    @Role.setter
    def Role(self, Role):
        self._Role = Role

    @property
    def OrderType(self):
        r"""<p>根据CMK创建时间排序， 0 表示按照降序排序，1表示按照升序排序</p>
        :rtype: int
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def KeyState(self):
        r"""<p>根据CMK状态筛选， 0表示全部CMK， 1 表示仅查询Enabled CMK， 2 表示仅查询Disabled CMK，3 表示查询PendingDelete 状态的CMK(处于计划删除状态的Key)，4 表示查询 PendingImport 状态的CMK，5 表示查询 Archived 状态的 CMK</p>
        :rtype: int
        """
        return self._KeyState

    @KeyState.setter
    def KeyState(self, KeyState):
        self._KeyState = KeyState

    @property
    def SearchKeyAlias(self):
        r"""<p>根据KeyId或者Alias进行模糊匹配查询</p>
        :rtype: str
        """
        return self._SearchKeyAlias

    @SearchKeyAlias.setter
    def SearchKeyAlias(self, SearchKeyAlias):
        self._SearchKeyAlias = SearchKeyAlias

    @property
    def Origin(self):
        r"""<p>根据CMK类型筛选， &quot;TENCENT_KMS&quot; 表示筛选密钥材料由KMS创建的CMK， &quot;EXTERNAL&quot; 表示筛选密钥材料需要用户导入的 EXTERNAL类型CMK，&quot;ALL&quot; 或者不设置表示两种类型都查询，大小写敏感。</p>
        :rtype: str
        """
        return self._Origin

    @Origin.setter
    def Origin(self, Origin):
        self._Origin = Origin

    @property
    def KeyUsage(self):
        r"""<p>根据CMK的KeyUsage筛选，ALL表示筛选全部，可使用的参数为：ALL 或 ENCRYPT_DECRYPT 或 ASYMMETRIC_DECRYPT_RSA_2048 或 ASYMMETRIC_DECRYPT_SM2 或 ASYMMETRIC_SIGN_VERIFY_SM2 或 ASYMMETRIC_SIGN_VERIFY_RSA_2048 或 ASYMMETRIC_SIGN_VERIFY_ECC，为空则默认筛选ENCRYPT_DECRYPT类型</p>
        :rtype: str
        """
        return self._KeyUsage

    @KeyUsage.setter
    def KeyUsage(self, KeyUsage):
        self._KeyUsage = KeyUsage

    @property
    def TagFilters(self):
        r"""<p>标签过滤条件</p>
        :rtype: list of TagFilter
        """
        return self._TagFilters

    @TagFilters.setter
    def TagFilters(self, TagFilters):
        self._TagFilters = TagFilters

    @property
    def HsmClusterId(self):
        r"""<p>KMS 高级版对应的 HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）。当指定集群ID时查询集群的密钥列表；当指定default时,查询公有云共享版的密钥列表；当为空，默认查询所有的密钥列表包括集群和非集群。可通过查询 HSM 集群列表接口获取或在控制台集群页查看。</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId

    @property
    def MemberAccounts(self):
        r"""<p>可信服务成员账号信息数组</p>
        :rtype: list of MemberAccount
        """
        return self._MemberAccounts

    @MemberAccounts.setter
    def MemberAccounts(self, MemberAccounts):
        self._MemberAccounts = MemberAccounts


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._Role = params.get("Role")
        self._OrderType = params.get("OrderType")
        self._KeyState = params.get("KeyState")
        self._SearchKeyAlias = params.get("SearchKeyAlias")
        self._Origin = params.get("Origin")
        self._KeyUsage = params.get("KeyUsage")
        if params.get("TagFilters") is not None:
            self._TagFilters = []
            for item in params.get("TagFilters"):
                obj = TagFilter()
                obj._deserialize(item)
                self._TagFilters.append(obj)
        self._HsmClusterId = params.get("HsmClusterId")
        if params.get("MemberAccounts") is not None:
            self._MemberAccounts = []
            for item in params.get("MemberAccounts"):
                obj = MemberAccount()
                obj._deserialize(item)
                self._MemberAccounts.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListKeyDetailResponse(AbstractModel):
    r"""ListKeyDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>CMK的总数量</p>
        :type TotalCount: int
        :param _KeyMetadatas: <p>返回的属性信息列表。</p>
        :type KeyMetadatas: list of KeyMetadata
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._KeyMetadatas = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>CMK的总数量</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def KeyMetadatas(self):
        r"""<p>返回的属性信息列表。</p>
        :rtype: list of KeyMetadata
        """
        return self._KeyMetadatas

    @KeyMetadatas.setter
    def KeyMetadatas(self, KeyMetadatas):
        self._KeyMetadatas = KeyMetadatas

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
        if params.get("KeyMetadatas") is not None:
            self._KeyMetadatas = []
            for item in params.get("KeyMetadatas"):
                obj = KeyMetadata()
                obj._deserialize(item)
                self._KeyMetadatas.append(obj)
        self._RequestId = params.get("RequestId")


class ListKeysRequest(AbstractModel):
    r"""ListKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0</p>
        :type Offset: int
        :param _Limit: <p>含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为10，最大值为200</p>
        :type Limit: int
        :param _Role: <p>根据创建者角色筛选，默认 0 表示用户自己创建的cmk， 1 表示授权其它云产品自动创建的cmk</p>
        :type Role: int
        :param _HsmClusterId: <p>KMS 高级版对应的 HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）。可通过查询 HSM 集群列表接口获取或在控制台集群页查看。</p>
        :type HsmClusterId: str
        """
        self._Offset = None
        self._Limit = None
        self._Role = None
        self._HsmClusterId = None

    @property
    def Offset(self):
        r"""<p>含义跟 SQL 查询的 Offset 一致，表示本次获取从按一定顺序排列数组的第 Offset 个元素开始，缺省为0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>含义跟 SQL 查询的 Limit 一致，表示本次最多获取 Limit 个元素。缺省值为10，最大值为200</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Role(self):
        r"""<p>根据创建者角色筛选，默认 0 表示用户自己创建的cmk， 1 表示授权其它云产品自动创建的cmk</p>
        :rtype: int
        """
        return self._Role

    @Role.setter
    def Role(self, Role):
        self._Role = Role

    @property
    def HsmClusterId(self):
        r"""<p>KMS 高级版对应的 HSM 集群 ID（仅对 KMS 独占版/托管版服务实例有效）。可通过查询 HSM 集群列表接口获取或在控制台集群页查看。</p>
        :rtype: str
        """
        return self._HsmClusterId

    @HsmClusterId.setter
    def HsmClusterId(self, HsmClusterId):
        self._HsmClusterId = HsmClusterId


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._Role = params.get("Role")
        self._HsmClusterId = params.get("HsmClusterId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListKeysResponse(AbstractModel):
    r"""ListKeys返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Keys: <p>CMK列表数组</p>
        :type Keys: list of Key
        :param _TotalCount: <p>CMK的总数量</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Keys = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Keys(self):
        r"""<p>CMK列表数组</p>
        :rtype: list of Key
        """
        return self._Keys

    @Keys.setter
    def Keys(self, Keys):
        self._Keys = Keys

    @property
    def TotalCount(self):
        r"""<p>CMK的总数量</p>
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
                obj = Key()
                obj._deserialize(item)
                self._Keys.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class MemberAccount(AbstractModel):
    r"""共享成员账号信息

    """

    def __init__(self):
        r"""
        :param _MemberAppId: 成员账号appid

        :type MemberAppId: int
        :param _MemberUin: 成员账号uin
        :type MemberUin: int
        """
        self._MemberAppId = None
        self._MemberUin = None

    @property
    def MemberAppId(self):
        r"""成员账号appid

        :rtype: int
        """
        return self._MemberAppId

    @MemberAppId.setter
    def MemberAppId(self, MemberAppId):
        self._MemberAppId = MemberAppId

    @property
    def MemberUin(self):
        r"""成员账号uin
        :rtype: int
        """
        return self._MemberUin

    @MemberUin.setter
    def MemberUin(self, MemberUin):
        self._MemberUin = MemberUin


    def _deserialize(self, params):
        self._MemberAppId = params.get("MemberAppId")
        self._MemberUin = params.get("MemberUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OverwriteWhiteBoxDeviceFingerprintsRequest(AbstractModel):
    r"""OverwriteWhiteBoxDeviceFingerprints请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 白盒密钥ID
        :type KeyId: str
        :param _DeviceFingerprints: 设备指纹列表，如果列表为空，则表示删除该密钥对应的所有指纹信息。列表最大长度不超过200。
        :type DeviceFingerprints: list of DeviceFingerprint
        """
        self._KeyId = None
        self._DeviceFingerprints = None

    @property
    def KeyId(self):
        r"""白盒密钥ID
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def DeviceFingerprints(self):
        r"""设备指纹列表，如果列表为空，则表示删除该密钥对应的所有指纹信息。列表最大长度不超过200。
        :rtype: list of DeviceFingerprint
        """
        return self._DeviceFingerprints

    @DeviceFingerprints.setter
    def DeviceFingerprints(self, DeviceFingerprints):
        self._DeviceFingerprints = DeviceFingerprints


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("DeviceFingerprints") is not None:
            self._DeviceFingerprints = []
            for item in params.get("DeviceFingerprints"):
                obj = DeviceFingerprint()
                obj._deserialize(item)
                self._DeviceFingerprints.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OverwriteWhiteBoxDeviceFingerprintsResponse(AbstractModel):
    r"""OverwriteWhiteBoxDeviceFingerprints返回参数结构体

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


class PostQuantumCryptoDecryptRequest(AbstractModel):
    r"""PostQuantumCryptoDecrypt请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CiphertextBlob: <p>待解密的密文数据</p>
        :type CiphertextBlob: str
        :param _EncryptionPublicKey: <p>PEM 格式公钥字符串，支持 RSA2048 和 SM2 公钥，用于对返回数据中的 Plaintext 值进行加密。若为空，则不对 Plaintext 值加密。</p>
        :type EncryptionPublicKey: str
        :param _EncryptionAlgorithm: <p>非对称加密算法，配合 EncryptionPublicKey 对返回数据进行加密。目前支持：SM2（以 C1C3C2 格式返回密文），SM2_C1C3C2_ASN1 （以 C1C3C2 ASN1 格式返回密文），RSAES_OAEP_SHA_1，RSAES_OAEP_SHA_256。若为空，则默认为 SM2。</p>
        :type EncryptionAlgorithm: str
        """
        self._CiphertextBlob = None
        self._EncryptionPublicKey = None
        self._EncryptionAlgorithm = None

    @property
    def CiphertextBlob(self):
        r"""<p>待解密的密文数据</p>
        :rtype: str
        """
        return self._CiphertextBlob

    @CiphertextBlob.setter
    def CiphertextBlob(self, CiphertextBlob):
        self._CiphertextBlob = CiphertextBlob

    @property
    def EncryptionPublicKey(self):
        r"""<p>PEM 格式公钥字符串，支持 RSA2048 和 SM2 公钥，用于对返回数据中的 Plaintext 值进行加密。若为空，则不对 Plaintext 值加密。</p>
        :rtype: str
        """
        return self._EncryptionPublicKey

    @EncryptionPublicKey.setter
    def EncryptionPublicKey(self, EncryptionPublicKey):
        self._EncryptionPublicKey = EncryptionPublicKey

    @property
    def EncryptionAlgorithm(self):
        r"""<p>非对称加密算法，配合 EncryptionPublicKey 对返回数据进行加密。目前支持：SM2（以 C1C3C2 格式返回密文），SM2_C1C3C2_ASN1 （以 C1C3C2 ASN1 格式返回密文），RSAES_OAEP_SHA_1，RSAES_OAEP_SHA_256。若为空，则默认为 SM2。</p>
        :rtype: str
        """
        return self._EncryptionAlgorithm

    @EncryptionAlgorithm.setter
    def EncryptionAlgorithm(self, EncryptionAlgorithm):
        self._EncryptionAlgorithm = EncryptionAlgorithm


    def _deserialize(self, params):
        self._CiphertextBlob = params.get("CiphertextBlob")
        self._EncryptionPublicKey = params.get("EncryptionPublicKey")
        self._EncryptionAlgorithm = params.get("EncryptionAlgorithm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PostQuantumCryptoDecryptResponse(AbstractModel):
    r"""PostQuantumCryptoDecrypt返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的全局唯一标识</p>
        :type KeyId: str
        :param _PlainText: <p>若调用时未提供 EncryptionPublicKey，该字段值为 Base64 编码的明文，需进行 Base64 解码以获取明文。<br>若调用时提供了 EncryptionPublicKey，则该字段值为使用 EncryptionPublicKey 公钥进行非对称加密后的 Base64 编码的密文。需在 Base64 解码后，使用用户上传的公钥对应的私钥进行进一步解密，以获取明文。</p>
        :type PlainText: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KeyId = None
        self._PlainText = None
        self._RequestId = None

    @property
    def KeyId(self):
        r"""<p>CMK的全局唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def PlainText(self):
        r"""<p>若调用时未提供 EncryptionPublicKey，该字段值为 Base64 编码的明文，需进行 Base64 解码以获取明文。<br>若调用时提供了 EncryptionPublicKey，则该字段值为使用 EncryptionPublicKey 公钥进行非对称加密后的 Base64 编码的密文。需在 Base64 解码后，使用用户上传的公钥对应的私钥进行进一步解密，以获取明文。</p>
        :rtype: str
        """
        return self._PlainText

    @PlainText.setter
    def PlainText(self, PlainText):
        self._PlainText = PlainText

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
        self._KeyId = params.get("KeyId")
        self._PlainText = params.get("PlainText")
        self._RequestId = params.get("RequestId")


class PostQuantumCryptoEncryptRequest(AbstractModel):
    r"""PostQuantumCryptoEncrypt请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 调用CreateKey生成的CMK全局唯一标识符
        :type KeyId: str
        :param _PlainText: 被加密的明文数据，该字段必须使用base64编码，原文最大长度支持4K
        :type PlainText: str
        """
        self._KeyId = None
        self._PlainText = None

    @property
    def KeyId(self):
        r"""调用CreateKey生成的CMK全局唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def PlainText(self):
        r"""被加密的明文数据，该字段必须使用base64编码，原文最大长度支持4K
        :rtype: str
        """
        return self._PlainText

    @PlainText.setter
    def PlainText(self, PlainText):
        self._PlainText = PlainText


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._PlainText = params.get("PlainText")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PostQuantumCryptoEncryptResponse(AbstractModel):
    r"""PostQuantumCryptoEncrypt返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CiphertextBlob: 加密后的密文，base64编码。注意：本字段中打包了密文和密钥的相关信息，不是对明文的直接加密结果，只有将该字段作为PostQuantumCryptoDecrypt接口的输入参数，才可以解密出原文。
        :type CiphertextBlob: str
        :param _KeyId: 加密使用的CMK的全局唯一标识
        :type KeyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CiphertextBlob = None
        self._KeyId = None
        self._RequestId = None

    @property
    def CiphertextBlob(self):
        r"""加密后的密文，base64编码。注意：本字段中打包了密文和密钥的相关信息，不是对明文的直接加密结果，只有将该字段作为PostQuantumCryptoDecrypt接口的输入参数，才可以解密出原文。
        :rtype: str
        """
        return self._CiphertextBlob

    @CiphertextBlob.setter
    def CiphertextBlob(self, CiphertextBlob):
        self._CiphertextBlob = CiphertextBlob

    @property
    def KeyId(self):
        r"""加密使用的CMK的全局唯一标识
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
        self._CiphertextBlob = params.get("CiphertextBlob")
        self._KeyId = params.get("KeyId")
        self._RequestId = params.get("RequestId")


class PostQuantumCryptoSignRequest(AbstractModel):
    r"""PostQuantumCryptoSign请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Message: Base64 编码的消息原文。消息原文的长度（Base64编码前的长度）不超过4096字节。
        :type Message: str
        :param _KeyId: 密钥的唯一标识
        :type KeyId: str
        """
        self._Message = None
        self._KeyId = None

    @property
    def Message(self):
        r"""Base64 编码的消息原文。消息原文的长度（Base64编码前的长度）不超过4096字节。
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def KeyId(self):
        r"""密钥的唯一标识
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId


    def _deserialize(self, params):
        self._Message = params.get("Message")
        self._KeyId = params.get("KeyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PostQuantumCryptoSignResponse(AbstractModel):
    r"""PostQuantumCryptoSign返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Signature: 签名值，Base64编码。可使用 PostQuantumCryptoVerify接口对签名值进行验证。
        :type Signature: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Signature = None
        self._RequestId = None

    @property
    def Signature(self):
        r"""签名值，Base64编码。可使用 PostQuantumCryptoVerify接口对签名值进行验证。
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
        self._Signature = params.get("Signature")
        self._RequestId = params.get("RequestId")


class PostQuantumCryptoVerifyRequest(AbstractModel):
    r"""PostQuantumCryptoVerify请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: 密钥的唯一标识
        :type KeyId: str
        :param _SignatureValue: 签名值，通过调用KMS PostQuantumCryptoSign签名接口生成
        :type SignatureValue: str
        :param _Message: Base64 编码的消息原文，消息原文的长度（Base64编码前的长度）不超过4096字节。
        :type Message: str
        """
        self._KeyId = None
        self._SignatureValue = None
        self._Message = None

    @property
    def KeyId(self):
        r"""密钥的唯一标识
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def SignatureValue(self):
        r"""签名值，通过调用KMS PostQuantumCryptoSign签名接口生成
        :rtype: str
        """
        return self._SignatureValue

    @SignatureValue.setter
    def SignatureValue(self, SignatureValue):
        self._SignatureValue = SignatureValue

    @property
    def Message(self):
        r"""Base64 编码的消息原文，消息原文的长度（Base64编码前的长度）不超过4096字节。
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._SignatureValue = params.get("SignatureValue")
        self._Message = params.get("Message")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PostQuantumCryptoVerifyResponse(AbstractModel):
    r"""PostQuantumCryptoVerify返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SignatureValid: 签名是否有效。true：签名有效，false：签名无效。
        :type SignatureValid: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SignatureValid = None
        self._RequestId = None

    @property
    def SignatureValid(self):
        r"""签名是否有效。true：签名有效，false：签名无效。
        :rtype: bool
        """
        return self._SignatureValid

    @SignatureValid.setter
    def SignatureValid(self, SignatureValid):
        self._SignatureValid = SignatureValid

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
        self._SignatureValid = params.get("SignatureValid")
        self._RequestId = params.get("RequestId")


class ReEncryptRequest(AbstractModel):
    r"""ReEncrypt请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CiphertextBlob: 需要重新加密的密文
        :type CiphertextBlob: str
        :param _DestinationKeyId: 重新加密使用的CMK，如果为空，则使用密文原有的CMK重新加密（若密钥没有轮换则密文不会刷新）
        :type DestinationKeyId: str
        :param _SourceEncryptionContext: CiphertextBlob 密文加密时使用的key/value对的json字符串。如果加密时未使用，则为空
        :type SourceEncryptionContext: str
        :param _DestinationEncryptionContext: 重新加密使用的key/value对的json字符串，如果使用该字段，则返回的新密文在解密时需要填入相同的字符串
        :type DestinationEncryptionContext: str
        """
        self._CiphertextBlob = None
        self._DestinationKeyId = None
        self._SourceEncryptionContext = None
        self._DestinationEncryptionContext = None

    @property
    def CiphertextBlob(self):
        r"""需要重新加密的密文
        :rtype: str
        """
        return self._CiphertextBlob

    @CiphertextBlob.setter
    def CiphertextBlob(self, CiphertextBlob):
        self._CiphertextBlob = CiphertextBlob

    @property
    def DestinationKeyId(self):
        r"""重新加密使用的CMK，如果为空，则使用密文原有的CMK重新加密（若密钥没有轮换则密文不会刷新）
        :rtype: str
        """
        return self._DestinationKeyId

    @DestinationKeyId.setter
    def DestinationKeyId(self, DestinationKeyId):
        self._DestinationKeyId = DestinationKeyId

    @property
    def SourceEncryptionContext(self):
        r"""CiphertextBlob 密文加密时使用的key/value对的json字符串。如果加密时未使用，则为空
        :rtype: str
        """
        return self._SourceEncryptionContext

    @SourceEncryptionContext.setter
    def SourceEncryptionContext(self, SourceEncryptionContext):
        self._SourceEncryptionContext = SourceEncryptionContext

    @property
    def DestinationEncryptionContext(self):
        r"""重新加密使用的key/value对的json字符串，如果使用该字段，则返回的新密文在解密时需要填入相同的字符串
        :rtype: str
        """
        return self._DestinationEncryptionContext

    @DestinationEncryptionContext.setter
    def DestinationEncryptionContext(self, DestinationEncryptionContext):
        self._DestinationEncryptionContext = DestinationEncryptionContext


    def _deserialize(self, params):
        self._CiphertextBlob = params.get("CiphertextBlob")
        self._DestinationKeyId = params.get("DestinationKeyId")
        self._SourceEncryptionContext = params.get("SourceEncryptionContext")
        self._DestinationEncryptionContext = params.get("DestinationEncryptionContext")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ReEncryptResponse(AbstractModel):
    r"""ReEncrypt返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CiphertextBlob: 重新加密后的密文
        :type CiphertextBlob: str
        :param _KeyId: 重新加密使用的CMK
        :type KeyId: str
        :param _SourceKeyId: 重新加密前密文使用的CMK
        :type SourceKeyId: str
        :param _ReEncrypted: true表示密文已经重新加密。同一个CMK进行重加密，在密钥没有发生轮换的情况下不会进行实际重新加密操作，返回原密文
        :type ReEncrypted: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CiphertextBlob = None
        self._KeyId = None
        self._SourceKeyId = None
        self._ReEncrypted = None
        self._RequestId = None

    @property
    def CiphertextBlob(self):
        r"""重新加密后的密文
        :rtype: str
        """
        return self._CiphertextBlob

    @CiphertextBlob.setter
    def CiphertextBlob(self, CiphertextBlob):
        self._CiphertextBlob = CiphertextBlob

    @property
    def KeyId(self):
        r"""重新加密使用的CMK
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def SourceKeyId(self):
        r"""重新加密前密文使用的CMK
        :rtype: str
        """
        return self._SourceKeyId

    @SourceKeyId.setter
    def SourceKeyId(self, SourceKeyId):
        self._SourceKeyId = SourceKeyId

    @property
    def ReEncrypted(self):
        r"""true表示密文已经重新加密。同一个CMK进行重加密，在密钥没有发生轮换的情况下不会进行实际重新加密操作，返回原密文
        :rtype: bool
        """
        return self._ReEncrypted

    @ReEncrypted.setter
    def ReEncrypted(self, ReEncrypted):
        self._ReEncrypted = ReEncrypted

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
        self._CiphertextBlob = params.get("CiphertextBlob")
        self._KeyId = params.get("KeyId")
        self._SourceKeyId = params.get("SourceKeyId")
        self._ReEncrypted = params.get("ReEncrypted")
        self._RequestId = params.get("RequestId")


class RegionQps(AbstractModel):
    r"""地域的QPS扩展包

    """

    def __init__(self):
        r"""
        :param _Region: <p>地域</p>
        :type Region: str
        :param _Qps: <p>qps的大小</p>
        :type Qps: int
        """
        self._Region = None
        self._Qps = None

    @property
    def Region(self):
        r"""<p>地域</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Qps(self):
        r"""<p>qps的大小</p>
        :rtype: int
        """
        return self._Qps

    @Qps.setter
    def Qps(self, Qps):
        self._Qps = Qps


    def _deserialize(self, params):
        self._Region = params.get("Region")
        self._Qps = params.get("Qps")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RotateKeyRequest(AbstractModel):
    r"""RotateKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>CMK的全局唯一标识符</p>
        :type KeyId: str
        :param _MemberAccount: <p>成员账号信息，用于多账号场景</p>
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""<p>CMK的全局唯一标识符</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""<p>成员账号信息，用于多账号场景</p>
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RotateKeyResponse(AbstractModel):
    r"""RotateKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>轮转任务ID，用于标识本次轮转任务。可以通过调用DescribeKey，返回上次轮转时间和下次轮转时间，判断是否轮转成功。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>轮转任务ID，用于标识本次轮转任务。可以通过调用DescribeKey，返回上次轮转时间和下次轮转时间，判断是否轮转成功。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._TaskId = params.get("TaskId")
        self._RequestId = params.get("RequestId")


class ScheduleDataKeyDeletionRequest(AbstractModel):
    r"""ScheduleDataKeyDeletion请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: 数据密钥的唯一标志符
        :type DataKeyId: str
        :param _PendingWindowInDays: 计划删除时间区间[7,30]
        :type PendingWindowInDays: int
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyId = None
        self._PendingWindowInDays = None
        self._MemberAccount = None

    @property
    def DataKeyId(self):
        r"""数据密钥的唯一标志符
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def PendingWindowInDays(self):
        r"""计划删除时间区间[7,30]
        :rtype: int
        """
        return self._PendingWindowInDays

    @PendingWindowInDays.setter
    def PendingWindowInDays(self, PendingWindowInDays):
        self._PendingWindowInDays = PendingWindowInDays

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        self._PendingWindowInDays = params.get("PendingWindowInDays")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ScheduleDataKeyDeletionResponse(AbstractModel):
    r"""ScheduleDataKeyDeletion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DeletionDate: 计划删除执行时间
        :type DeletionDate: int
        :param _DataKeyId: 唯一标志被计划删除的数据密钥
        :type DataKeyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DeletionDate = None
        self._DataKeyId = None
        self._RequestId = None

    @property
    def DeletionDate(self):
        r"""计划删除执行时间
        :rtype: int
        """
        return self._DeletionDate

    @DeletionDate.setter
    def DeletionDate(self, DeletionDate):
        self._DeletionDate = DeletionDate

    @property
    def DataKeyId(self):
        r"""唯一标志被计划删除的数据密钥
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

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
        self._DeletionDate = params.get("DeletionDate")
        self._DataKeyId = params.get("DataKeyId")
        self._RequestId = params.get("RequestId")


class ScheduleKeyDeletionRequest(AbstractModel):
    r"""ScheduleKeyDeletion请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: CMK的唯一标志
        :type KeyId: str
        :param _PendingWindowInDays: 计划删除时间区间[7,30]
        :type PendingWindowInDays: int
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._KeyId = None
        self._PendingWindowInDays = None
        self._MemberAccount = None

    @property
    def KeyId(self):
        r"""CMK的唯一标志
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def PendingWindowInDays(self):
        r"""计划删除时间区间[7,30]
        :rtype: int
        """
        return self._PendingWindowInDays

    @PendingWindowInDays.setter
    def PendingWindowInDays(self, PendingWindowInDays):
        self._PendingWindowInDays = PendingWindowInDays

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._PendingWindowInDays = params.get("PendingWindowInDays")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ScheduleKeyDeletionResponse(AbstractModel):
    r"""ScheduleKeyDeletion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DeletionDate: 计划删除执行时间
        :type DeletionDate: int
        :param _KeyId: 唯一标志被计划删除的CMK
        :type KeyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DeletionDate = None
        self._KeyId = None
        self._RequestId = None

    @property
    def DeletionDate(self):
        r"""计划删除执行时间
        :rtype: int
        """
        return self._DeletionDate

    @DeletionDate.setter
    def DeletionDate(self, DeletionDate):
        self._DeletionDate = DeletionDate

    @property
    def KeyId(self):
        r"""唯一标志被计划删除的CMK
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
        self._DeletionDate = params.get("DeletionDate")
        self._KeyId = params.get("KeyId")
        self._RequestId = params.get("RequestId")


class SignByAsymmetricKeyRequest(AbstractModel):
    r"""SignByAsymmetricKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Algorithm: <p>签名算法，支持的算法：SM2DSA，ECC_P256_R1，ECDSA384_SHA384，RSA_PSS_SHA_256，RSA_PKCS1_SHA_256，RSA_PSS_SHA_384，RSA_PKCS1_SHA_384，RSA_PSS_SHA_512，RSA_PKCS1_SHA_512 ，ECC_SECG_P256K1，ECC_NIST_P521，ED25519，ML_DSA_SHAKE_256（用于ML-DSA的签名验签算法）等。更多支持的算法可通过 ListAlgorithms 接口进行查询。</p>
        :type Algorithm: str
        :param _Message: <p>消息原文或消息摘要。如果提供的是消息原文，则消息原文的长度（Base64编码前的长度）不超过4096字节。如果提供的是消息摘要，消息摘要长度（Base64编码前的长度）必须等于32字节。如果消息类型是 EXTERNAL_MU 则为64字节（Base64编码前的长度）的外部μ 签名。</p>
        :type Message: str
        :param _KeyId: <p>密钥的唯一标识</p>
        :type KeyId: str
        :param _MessageType: <p>消息类型：RAW，DIGEST，EXTERNAL_MU；其中EXTERNAL_MU为64字节的外部μ 签名，仅对ML_DSA_SHAKE_256算法有效，ML_DSA_SHAKE_256算法支持的消息类型为RAW和EXTERNAL_MU；EXTERNAL_MU计算方式如下：<br>M′ = 0x00 || 0x00 || M<br>μ = SHAKE256(SHAKE256(pk_raw, 64) || 0x00 || 0x00 || M, 64)</p><p>两个零字节分别代表域分隔符和空 context 的长度；M 为消息字节；pk_raw：FIPS 204 的 pkEncode(ρ, t1) 输出，即完整的 32 字节 ρ 与全部 t1 多项式的规范打包编码拼接。它是从 SPKI 中提取的完整原始公钥字节 || 为字节拼接，SHAKE256(X, 64) 表示输出 64 字节。如果不传，默认为RAW，表示消息原文。</p>
        :type MessageType: str
        """
        self._Algorithm = None
        self._Message = None
        self._KeyId = None
        self._MessageType = None

    @property
    def Algorithm(self):
        r"""<p>签名算法，支持的算法：SM2DSA，ECC_P256_R1，ECDSA384_SHA384，RSA_PSS_SHA_256，RSA_PKCS1_SHA_256，RSA_PSS_SHA_384，RSA_PKCS1_SHA_384，RSA_PSS_SHA_512，RSA_PKCS1_SHA_512 ，ECC_SECG_P256K1，ECC_NIST_P521，ED25519，ML_DSA_SHAKE_256（用于ML-DSA的签名验签算法）等。更多支持的算法可通过 ListAlgorithms 接口进行查询。</p>
        :rtype: str
        """
        return self._Algorithm

    @Algorithm.setter
    def Algorithm(self, Algorithm):
        self._Algorithm = Algorithm

    @property
    def Message(self):
        r"""<p>消息原文或消息摘要。如果提供的是消息原文，则消息原文的长度（Base64编码前的长度）不超过4096字节。如果提供的是消息摘要，消息摘要长度（Base64编码前的长度）必须等于32字节。如果消息类型是 EXTERNAL_MU 则为64字节（Base64编码前的长度）的外部μ 签名。</p>
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def KeyId(self):
        r"""<p>密钥的唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MessageType(self):
        r"""<p>消息类型：RAW，DIGEST，EXTERNAL_MU；其中EXTERNAL_MU为64字节的外部μ 签名，仅对ML_DSA_SHAKE_256算法有效，ML_DSA_SHAKE_256算法支持的消息类型为RAW和EXTERNAL_MU；EXTERNAL_MU计算方式如下：<br>M′ = 0x00 || 0x00 || M<br>μ = SHAKE256(SHAKE256(pk_raw, 64) || 0x00 || 0x00 || M, 64)</p><p>两个零字节分别代表域分隔符和空 context 的长度；M 为消息字节；pk_raw：FIPS 204 的 pkEncode(ρ, t1) 输出，即完整的 32 字节 ρ 与全部 t1 多项式的规范打包编码拼接。它是从 SPKI 中提取的完整原始公钥字节 || 为字节拼接，SHAKE256(X, 64) 表示输出 64 字节。如果不传，默认为RAW，表示消息原文。</p>
        :rtype: str
        """
        return self._MessageType

    @MessageType.setter
    def MessageType(self, MessageType):
        self._MessageType = MessageType


    def _deserialize(self, params):
        self._Algorithm = params.get("Algorithm")
        self._Message = params.get("Message")
        self._KeyId = params.get("KeyId")
        self._MessageType = params.get("MessageType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SignByAsymmetricKeyResponse(AbstractModel):
    r"""SignByAsymmetricKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Signature: <p>签名，Base64编码</p>
        :type Signature: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Signature = None
        self._RequestId = None

    @property
    def Signature(self):
        r"""<p>签名，Base64编码</p>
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
        self._Signature = params.get("Signature")
        self._RequestId = params.get("RequestId")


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
        :param _TagKey: <p>标签键</p>
        :type TagKey: str
        :param _TagValue: <p>标签值</p>
        :type TagValue: list of str
        """
        self._TagKey = None
        self._TagValue = None

    @property
    def TagKey(self):
        r"""<p>标签键</p>
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagValue(self):
        r"""<p>标签值</p>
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
        


class UnbindCloudResourceRequest(AbstractModel):
    r"""UnbindCloudResource请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: cmk的ID
        :type KeyId: str
        :param _ProductId: 云产品的唯一性标识符
        :type ProductId: str
        :param _ResourceId: 资源/实例ID，由调用方根据自己的云产品特征来定义，以字符串形式做存储。
        :type ResourceId: str
        """
        self._KeyId = None
        self._ProductId = None
        self._ResourceId = None

    @property
    def KeyId(self):
        r"""cmk的ID
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def ProductId(self):
        r"""云产品的唯一性标识符
        :rtype: str
        """
        return self._ProductId

    @ProductId.setter
    def ProductId(self, ProductId):
        self._ProductId = ProductId

    @property
    def ResourceId(self):
        r"""资源/实例ID，由调用方根据自己的云产品特征来定义，以字符串形式做存储。
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._ProductId = params.get("ProductId")
        self._ResourceId = params.get("ResourceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnbindCloudResourceResponse(AbstractModel):
    r"""UnbindCloudResource返回参数结构体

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


class UpdateAliasRequest(AbstractModel):
    r"""UpdateAlias请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Alias: 新的别名，1-60个字符或数字的组合
        :type Alias: str
        :param _KeyId: CMK的全局唯一标识符
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._Alias = None
        self._KeyId = None
        self._MemberAccount = None

    @property
    def Alias(self):
        r"""新的别名，1-60个字符或数字的组合
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def KeyId(self):
        r"""CMK的全局唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._Alias = params.get("Alias")
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateAliasResponse(AbstractModel):
    r"""UpdateAlias返回参数结构体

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


class UpdateDataKeyDescriptionRequest(AbstractModel):
    r"""UpdateDataKeyDescription请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: 数据密钥的唯一标志符
        :type DataKeyId: str
        :param _Description: 数据密钥 的描述，最大100字节
        :type Description: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyId = None
        self._Description = None
        self._MemberAccount = None

    @property
    def DataKeyId(self):
        r"""数据密钥的唯一标志符
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def Description(self):
        r"""数据密钥 的描述，最大100字节
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        self._Description = params.get("Description")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDataKeyDescriptionResponse(AbstractModel):
    r"""UpdateDataKeyDescription返回参数结构体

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


class UpdateDataKeyNameRequest(AbstractModel):
    r"""UpdateDataKeyName请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DataKeyId: 数据密钥的唯一标志符
        :type DataKeyId: str
        :param _DataKeyName: 数据密钥的名称
        :type DataKeyName: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._DataKeyId = None
        self._DataKeyName = None
        self._MemberAccount = None

    @property
    def DataKeyId(self):
        r"""数据密钥的唯一标志符
        :rtype: str
        """
        return self._DataKeyId

    @DataKeyId.setter
    def DataKeyId(self, DataKeyId):
        self._DataKeyId = DataKeyId

    @property
    def DataKeyName(self):
        r"""数据密钥的名称
        :rtype: str
        """
        return self._DataKeyName

    @DataKeyName.setter
    def DataKeyName(self, DataKeyName):
        self._DataKeyName = DataKeyName

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._DataKeyId = params.get("DataKeyId")
        self._DataKeyName = params.get("DataKeyName")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDataKeyNameResponse(AbstractModel):
    r"""UpdateDataKeyName返回参数结构体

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


class UpdateKeyDescriptionRequest(AbstractModel):
    r"""UpdateKeyDescription请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Description: 新的描述信息，最大支持1024字节
        :type Description: str
        :param _KeyId: 需要修改描述信息的CMK ID
        :type KeyId: str
        :param _MemberAccount: 可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :type MemberAccount: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        self._Description = None
        self._KeyId = None
        self._MemberAccount = None

    @property
    def Description(self):
        r"""新的描述信息，最大支持1024字节
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def KeyId(self):
        r"""需要修改描述信息的CMK ID
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def MemberAccount(self):
        r"""可信服务成员账号信息,当前账号时管理员或者委派管理员时有效。
        :rtype: :class:`tencentcloud.kms.v20190118.models.MemberAccount`
        """
        return self._MemberAccount

    @MemberAccount.setter
    def MemberAccount(self, MemberAccount):
        self._MemberAccount = MemberAccount


    def _deserialize(self, params):
        self._Description = params.get("Description")
        self._KeyId = params.get("KeyId")
        if params.get("MemberAccount") is not None:
            self._MemberAccount = MemberAccount()
            self._MemberAccount._deserialize(params.get("MemberAccount"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateKeyDescriptionResponse(AbstractModel):
    r"""UpdateKeyDescription返回参数结构体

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


class VerifyByAsymmetricKeyRequest(AbstractModel):
    r"""VerifyByAsymmetricKey请求参数结构体

    """

    def __init__(self):
        r"""
        :param _KeyId: <p>密钥的唯一标识</p>
        :type KeyId: str
        :param _SignatureValue: <p>签名值，通过调用KMS签名接口生成</p>
        :type SignatureValue: str
        :param _Message: <p>消息原文或消息摘要。如果提供的是消息原文，则消息原文的长度（Base64编码前的长度）不超过4096字节。如果提供的是消息摘要，消息摘要长度（Base64编码前的长度）必须等于32字节。如果消息类型是 EXTERNAL_MU 则为64字节（Base64编码前的长度）的外部μ 签名。</p>
        :type Message: str
        :param _Algorithm: <p>签名算法，支持的算法：SM2DSA，ECC_P256_R1，ECDSA384_SHA384，RSA_PSS_SHA_256，RSA_PKCS1_SHA_256，RSA_PSS_SHA_384，RSA_PKCS1_SHA_384，RSA_PSS_SHA_512，RSA_PKCS1_SHA_512 ,ECC_SECG_P256K1，ECC_NIST_P521，ED25519，ML_DSA_SHAKE_256（ML-DSA 签名算法）等。更多支持的算法可通过 ListAlgorithms 接口进行查询</p>
        :type Algorithm: str
        :param _MessageType: <p>消息类型：RAW，DIGEST，EXTERNAL_MU；其中EXTERNAL_MU为64字节的外部μ 签名，仅对ML_DSA_SHAKE_256算法有效，ML_DSA_SHAKE_256算法支持的消息类型为RAW和EXTERNAL_MU；EXTERNAL_MU计算方式如下：<br>M′ = 0x00 || 0x00 || M<br>μ = SHAKE256(SHAKE256(pk_raw, 64) || 0x00 || 0x00 || M, 64)</p><p>两个零字节分别代表域分隔符和空 context 的长度；M 为消息字节；pk_raw：FIPS 204 的 pkEncode(ρ, t1) 输出，即完整的 32 字节 ρ 与全部 t1 多项式的规范打包编码拼接。它是从 SPKI 中提取的完整原始公钥字节 || 为字节拼接，SHAKE256(X, 64) 表示输出 64 字节。如果不传，默认为RAW，表示消息原文。</p>
        :type MessageType: str
        """
        self._KeyId = None
        self._SignatureValue = None
        self._Message = None
        self._Algorithm = None
        self._MessageType = None

    @property
    def KeyId(self):
        r"""<p>密钥的唯一标识</p>
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def SignatureValue(self):
        r"""<p>签名值，通过调用KMS签名接口生成</p>
        :rtype: str
        """
        return self._SignatureValue

    @SignatureValue.setter
    def SignatureValue(self, SignatureValue):
        self._SignatureValue = SignatureValue

    @property
    def Message(self):
        r"""<p>消息原文或消息摘要。如果提供的是消息原文，则消息原文的长度（Base64编码前的长度）不超过4096字节。如果提供的是消息摘要，消息摘要长度（Base64编码前的长度）必须等于32字节。如果消息类型是 EXTERNAL_MU 则为64字节（Base64编码前的长度）的外部μ 签名。</p>
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def Algorithm(self):
        r"""<p>签名算法，支持的算法：SM2DSA，ECC_P256_R1，ECDSA384_SHA384，RSA_PSS_SHA_256，RSA_PKCS1_SHA_256，RSA_PSS_SHA_384，RSA_PKCS1_SHA_384，RSA_PSS_SHA_512，RSA_PKCS1_SHA_512 ,ECC_SECG_P256K1，ECC_NIST_P521，ED25519，ML_DSA_SHAKE_256（ML-DSA 签名算法）等。更多支持的算法可通过 ListAlgorithms 接口进行查询</p>
        :rtype: str
        """
        return self._Algorithm

    @Algorithm.setter
    def Algorithm(self, Algorithm):
        self._Algorithm = Algorithm

    @property
    def MessageType(self):
        r"""<p>消息类型：RAW，DIGEST，EXTERNAL_MU；其中EXTERNAL_MU为64字节的外部μ 签名，仅对ML_DSA_SHAKE_256算法有效，ML_DSA_SHAKE_256算法支持的消息类型为RAW和EXTERNAL_MU；EXTERNAL_MU计算方式如下：<br>M′ = 0x00 || 0x00 || M<br>μ = SHAKE256(SHAKE256(pk_raw, 64) || 0x00 || 0x00 || M, 64)</p><p>两个零字节分别代表域分隔符和空 context 的长度；M 为消息字节；pk_raw：FIPS 204 的 pkEncode(ρ, t1) 输出，即完整的 32 字节 ρ 与全部 t1 多项式的规范打包编码拼接。它是从 SPKI 中提取的完整原始公钥字节 || 为字节拼接，SHAKE256(X, 64) 表示输出 64 字节。如果不传，默认为RAW，表示消息原文。</p>
        :rtype: str
        """
        return self._MessageType

    @MessageType.setter
    def MessageType(self, MessageType):
        self._MessageType = MessageType


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._SignatureValue = params.get("SignatureValue")
        self._Message = params.get("Message")
        self._Algorithm = params.get("Algorithm")
        self._MessageType = params.get("MessageType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VerifyByAsymmetricKeyResponse(AbstractModel):
    r"""VerifyByAsymmetricKey返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SignatureValid: <p>签名是否有效。true：签名有效，false：签名无效。</p>
        :type SignatureValid: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SignatureValid = None
        self._RequestId = None

    @property
    def SignatureValid(self):
        r"""<p>签名是否有效。true：签名有效，false：签名无效。</p>
        :rtype: bool
        """
        return self._SignatureValid

    @SignatureValid.setter
    def SignatureValid(self, SignatureValid):
        self._SignatureValid = SignatureValid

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
        self._SignatureValid = params.get("SignatureValid")
        self._RequestId = params.get("RequestId")


class WhiteboxKeyInfo(AbstractModel):
    r"""白盒密钥信息

    """

    def __init__(self):
        r"""
        :param _KeyId: 白盒密钥的全局唯一标识符
        :type KeyId: str
        :param _Alias: 作为密钥更容易辨识，更容易被人看懂的别名， 不可为空，1-60个字母数字 - _ 的组合，首字符必须为字母或者数字. 不可重复
        :type Alias: str
        :param _CreatorUin: 创建者
        :type CreatorUin: int
        :param _Description: 密钥的描述信息
        :type Description: str
        :param _CreateTime: 密钥创建时间，Unix时间戳
        :type CreateTime: int
        :param _Status: 白盒密钥的状态， 取值为：Enabled | Disabled
        :type Status: str
        :param _OwnerUin: 创建者
        :type OwnerUin: int
        :param _Algorithm: 密钥所用的算法类型
        :type Algorithm: str
        :param _EncryptKey: 白盒加密密钥，base64编码
        :type EncryptKey: str
        :param _DecryptKey: 白盒解密密钥，base64编码
        :type DecryptKey: str
        :param _ResourceId: 资源ID，格式：creatorUin/$creatorUin/$keyId
        :type ResourceId: str
        :param _DeviceFingerprintBind: 是否有设备指纹与当前密钥绑定
        :type DeviceFingerprintBind: bool
        """
        self._KeyId = None
        self._Alias = None
        self._CreatorUin = None
        self._Description = None
        self._CreateTime = None
        self._Status = None
        self._OwnerUin = None
        self._Algorithm = None
        self._EncryptKey = None
        self._DecryptKey = None
        self._ResourceId = None
        self._DeviceFingerprintBind = None

    @property
    def KeyId(self):
        r"""白盒密钥的全局唯一标识符
        :rtype: str
        """
        return self._KeyId

    @KeyId.setter
    def KeyId(self, KeyId):
        self._KeyId = KeyId

    @property
    def Alias(self):
        r"""作为密钥更容易辨识，更容易被人看懂的别名， 不可为空，1-60个字母数字 - _ 的组合，首字符必须为字母或者数字. 不可重复
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def CreatorUin(self):
        r"""创建者
        :rtype: int
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def Description(self):
        r"""密钥的描述信息
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def CreateTime(self):
        r"""密钥创建时间，Unix时间戳
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Status(self):
        r"""白盒密钥的状态， 取值为：Enabled | Disabled
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def OwnerUin(self):
        r"""创建者
        :rtype: int
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def Algorithm(self):
        r"""密钥所用的算法类型
        :rtype: str
        """
        return self._Algorithm

    @Algorithm.setter
    def Algorithm(self, Algorithm):
        self._Algorithm = Algorithm

    @property
    def EncryptKey(self):
        r"""白盒加密密钥，base64编码
        :rtype: str
        """
        return self._EncryptKey

    @EncryptKey.setter
    def EncryptKey(self, EncryptKey):
        self._EncryptKey = EncryptKey

    @property
    def DecryptKey(self):
        r"""白盒解密密钥，base64编码
        :rtype: str
        """
        return self._DecryptKey

    @DecryptKey.setter
    def DecryptKey(self, DecryptKey):
        self._DecryptKey = DecryptKey

    @property
    def ResourceId(self):
        r"""资源ID，格式：creatorUin/$creatorUin/$keyId
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def DeviceFingerprintBind(self):
        r"""是否有设备指纹与当前密钥绑定
        :rtype: bool
        """
        return self._DeviceFingerprintBind

    @DeviceFingerprintBind.setter
    def DeviceFingerprintBind(self, DeviceFingerprintBind):
        self._DeviceFingerprintBind = DeviceFingerprintBind


    def _deserialize(self, params):
        self._KeyId = params.get("KeyId")
        self._Alias = params.get("Alias")
        self._CreatorUin = params.get("CreatorUin")
        self._Description = params.get("Description")
        self._CreateTime = params.get("CreateTime")
        self._Status = params.get("Status")
        self._OwnerUin = params.get("OwnerUin")
        self._Algorithm = params.get("Algorithm")
        self._EncryptKey = params.get("EncryptKey")
        self._DecryptKey = params.get("DecryptKey")
        self._ResourceId = params.get("ResourceId")
        self._DeviceFingerprintBind = params.get("DeviceFingerprintBind")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        