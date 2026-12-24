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


class AutoScaleDiskInfo(AbstractModel):
    r"""cvm 自动扩盘参数

    """

    def __init__(self):
        r"""
        :param _NodeType: 节点类型 hotData,warmData
注意：此字段可能返回 null，表示取不到有效值。
        :type NodeType: str
        :param _ScaleType: 0:百分比扩容;1:绝对值扩容
注意：此字段可能返回 null，表示取不到有效值。
        :type ScaleType: int
        :param _Threshold: 触发阈值,单位%,例如80%
注意：此字段可能返回 null，表示取不到有效值。
        :type Threshold: int
        :param _Duration: 触发持续时间,单位分钟,例如60
注意：此字段可能返回 null，表示取不到有效值。
        :type Duration: int
        :param _PercentSize: 每次扩容比例,单位%,例如20%
注意：此字段可能返回 null，表示取不到有效值。
        :type PercentSize: int
        :param _FixSize: 绝对值扩容,单位GB,例如100GB
注意：此字段可能返回 null，表示取不到有效值。
        :type FixSize: int
        :param _MaxSize: 扩容上限,单位GB,例如500GB
注意：此字段可能返回 null，表示取不到有效值。
        :type MaxSize: int
        """
        self._NodeType = None
        self._ScaleType = None
        self._Threshold = None
        self._Duration = None
        self._PercentSize = None
        self._FixSize = None
        self._MaxSize = None

    @property
    def NodeType(self):
        r"""节点类型 hotData,warmData
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def ScaleType(self):
        r"""0:百分比扩容;1:绝对值扩容
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ScaleType

    @ScaleType.setter
    def ScaleType(self, ScaleType):
        self._ScaleType = ScaleType

    @property
    def Threshold(self):
        r"""触发阈值,单位%,例如80%
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Threshold

    @Threshold.setter
    def Threshold(self, Threshold):
        self._Threshold = Threshold

    @property
    def Duration(self):
        r"""触发持续时间,单位分钟,例如60
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration

    @property
    def PercentSize(self):
        r"""每次扩容比例,单位%,例如20%
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._PercentSize

    @PercentSize.setter
    def PercentSize(self, PercentSize):
        self._PercentSize = PercentSize

    @property
    def FixSize(self):
        r"""绝对值扩容,单位GB,例如100GB
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FixSize

    @FixSize.setter
    def FixSize(self, FixSize):
        self._FixSize = FixSize

    @property
    def MaxSize(self):
        r"""扩容上限,单位GB,例如500GB
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MaxSize

    @MaxSize.setter
    def MaxSize(self, MaxSize):
        self._MaxSize = MaxSize


    def _deserialize(self, params):
        self._NodeType = params.get("NodeType")
        self._ScaleType = params.get("ScaleType")
        self._Threshold = params.get("Threshold")
        self._Duration = params.get("Duration")
        self._PercentSize = params.get("PercentSize")
        self._FixSize = params.get("FixSize")
        self._MaxSize = params.get("MaxSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BackingIndexMetaField(AbstractModel):
    r"""后备索引元数据字段

    """

    def __init__(self):
        r"""
        :param _IndexName: <p>后备索引名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexName: str
        :param _IndexStatus: <p>后备索引状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexStatus: str
        :param _IndexStorage: <p>后备索引存储大小</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexStorage: int
        :param _IndexPhrase: <p>后备索引当前生命周期</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexPhrase: str
        :param _IndexCreateTime: <p>后备索引创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexCreateTime: str
        :param _IndexUuid: <p>索引Uuid</p>
        :type IndexUuid: str
        """
        self._IndexName = None
        self._IndexStatus = None
        self._IndexStorage = None
        self._IndexPhrase = None
        self._IndexCreateTime = None
        self._IndexUuid = None

    @property
    def IndexName(self):
        r"""<p>后备索引名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def IndexStatus(self):
        r"""<p>后备索引状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexStatus

    @IndexStatus.setter
    def IndexStatus(self, IndexStatus):
        self._IndexStatus = IndexStatus

    @property
    def IndexStorage(self):
        r"""<p>后备索引存储大小</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IndexStorage

    @IndexStorage.setter
    def IndexStorage(self, IndexStorage):
        self._IndexStorage = IndexStorage

    @property
    def IndexPhrase(self):
        r"""<p>后备索引当前生命周期</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexPhrase

    @IndexPhrase.setter
    def IndexPhrase(self, IndexPhrase):
        self._IndexPhrase = IndexPhrase

    @property
    def IndexCreateTime(self):
        r"""<p>后备索引创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexCreateTime

    @IndexCreateTime.setter
    def IndexCreateTime(self, IndexCreateTime):
        self._IndexCreateTime = IndexCreateTime

    @property
    def IndexUuid(self):
        r"""<p>索引Uuid</p>
        :rtype: str
        """
        return self._IndexUuid

    @IndexUuid.setter
    def IndexUuid(self, IndexUuid):
        self._IndexUuid = IndexUuid


    def _deserialize(self, params):
        self._IndexName = params.get("IndexName")
        self._IndexStatus = params.get("IndexStatus")
        self._IndexStorage = params.get("IndexStorage")
        self._IndexPhrase = params.get("IndexPhrase")
        self._IndexCreateTime = params.get("IndexCreateTime")
        self._IndexUuid = params.get("IndexUuid")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchIndexResult(AbstractModel):
    r"""批量索引操作的逐项结果，用于 DeleteIndex（批量删除）和 ModifyIndexStatus（批量关闭/打开索引）的返回值。

    """

    def __init__(self):
        r"""
        :param _IndexName: <p>索引名</p>
        :type IndexName: str
        :param _Success: <p>该项是否成功</p>
        :type Success: bool
        :param _ErrCode: <p>失败时的错误码，成功时不返回</p>
        :type ErrCode: int
        :param _ErrMsg: <p>失败时的错误信息，成功时不返回</p>
        :type ErrMsg: str
        """
        self._IndexName = None
        self._Success = None
        self._ErrCode = None
        self._ErrMsg = None

    @property
    def IndexName(self):
        r"""<p>索引名</p>
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def Success(self):
        r"""<p>该项是否成功</p>
        :rtype: bool
        """
        return self._Success

    @Success.setter
    def Success(self, Success):
        self._Success = Success

    @property
    def ErrCode(self):
        r"""<p>失败时的错误码，成功时不返回</p>
        :rtype: int
        """
        return self._ErrCode

    @ErrCode.setter
    def ErrCode(self, ErrCode):
        self._ErrCode = ErrCode

    @property
    def ErrMsg(self):
        r"""<p>失败时的错误信息，成功时不返回</p>
        :rtype: str
        """
        return self._ErrMsg

    @ErrMsg.setter
    def ErrMsg(self, ErrMsg):
        self._ErrMsg = ErrMsg


    def _deserialize(self, params):
        self._IndexName = params.get("IndexName")
        self._Success = params.get("Success")
        self._ErrCode = params.get("ErrCode")
        self._ErrMsg = params.get("ErrMsg")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CheckMigrateIndexMetaDataRequest(AbstractModel):
    r"""CheckMigrateIndexMetaData请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ServerlessId: 索引 id
        :type ServerlessId: str
        :param _Snapshot: 快照名
        :type Snapshot: str
        :param _CosBucket: Cos桶名
        :type CosBucket: str
        :param _BasePath: BasePath路径
        :type BasePath: str
        :param _ClusterInstanceId: 云上集群名
        :type ClusterInstanceId: str
        :param _CommonIndexArr: 普通索引名列表
        :type CommonIndexArr: list of str
        :param _DataStreamArr: 自治索引名列表
        :type DataStreamArr: list of str
        """
        self._ServerlessId = None
        self._Snapshot = None
        self._CosBucket = None
        self._BasePath = None
        self._ClusterInstanceId = None
        self._CommonIndexArr = None
        self._DataStreamArr = None

    @property
    def ServerlessId(self):
        r"""索引 id
        :rtype: str
        """
        return self._ServerlessId

    @ServerlessId.setter
    def ServerlessId(self, ServerlessId):
        self._ServerlessId = ServerlessId

    @property
    def Snapshot(self):
        r"""快照名
        :rtype: str
        """
        return self._Snapshot

    @Snapshot.setter
    def Snapshot(self, Snapshot):
        self._Snapshot = Snapshot

    @property
    def CosBucket(self):
        r"""Cos桶名
        :rtype: str
        """
        return self._CosBucket

    @CosBucket.setter
    def CosBucket(self, CosBucket):
        self._CosBucket = CosBucket

    @property
    def BasePath(self):
        r"""BasePath路径
        :rtype: str
        """
        return self._BasePath

    @BasePath.setter
    def BasePath(self, BasePath):
        self._BasePath = BasePath

    @property
    def ClusterInstanceId(self):
        r"""云上集群名
        :rtype: str
        """
        return self._ClusterInstanceId

    @ClusterInstanceId.setter
    def ClusterInstanceId(self, ClusterInstanceId):
        self._ClusterInstanceId = ClusterInstanceId

    @property
    def CommonIndexArr(self):
        r"""普通索引名列表
        :rtype: list of str
        """
        return self._CommonIndexArr

    @CommonIndexArr.setter
    def CommonIndexArr(self, CommonIndexArr):
        self._CommonIndexArr = CommonIndexArr

    @property
    def DataStreamArr(self):
        r"""自治索引名列表
        :rtype: list of str
        """
        return self._DataStreamArr

    @DataStreamArr.setter
    def DataStreamArr(self, DataStreamArr):
        self._DataStreamArr = DataStreamArr


    def _deserialize(self, params):
        self._ServerlessId = params.get("ServerlessId")
        self._Snapshot = params.get("Snapshot")
        self._CosBucket = params.get("CosBucket")
        self._BasePath = params.get("BasePath")
        self._ClusterInstanceId = params.get("ClusterInstanceId")
        self._CommonIndexArr = params.get("CommonIndexArr")
        self._DataStreamArr = params.get("DataStreamArr")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CheckMigrateIndexMetaDataResponse(AbstractModel):
    r"""CheckMigrateIndexMetaData返回参数结构体

    """

    def __init__(self):
        r"""
        :param _MappingTimeFieldCheckFailedIndexArr: 不存在于目标索引时间字段相同的字段
        :type MappingTimeFieldCheckFailedIndexArr: list of str
        :param _MappingTimeTypeCheckFailedIndexArr: @timestamp不为date类型，与目标索引时间字段冲突
        :type MappingTimeTypeCheckFailedIndexArr: list of str
        :param _SettingCheckFailedIndexArr: 索引的创建时间不在 serverless的存储周期内
        :type SettingCheckFailedIndexArr: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._MappingTimeFieldCheckFailedIndexArr = None
        self._MappingTimeTypeCheckFailedIndexArr = None
        self._SettingCheckFailedIndexArr = None
        self._RequestId = None

    @property
    def MappingTimeFieldCheckFailedIndexArr(self):
        r"""不存在于目标索引时间字段相同的字段
        :rtype: list of str
        """
        return self._MappingTimeFieldCheckFailedIndexArr

    @MappingTimeFieldCheckFailedIndexArr.setter
    def MappingTimeFieldCheckFailedIndexArr(self, MappingTimeFieldCheckFailedIndexArr):
        self._MappingTimeFieldCheckFailedIndexArr = MappingTimeFieldCheckFailedIndexArr

    @property
    def MappingTimeTypeCheckFailedIndexArr(self):
        r"""@timestamp不为date类型，与目标索引时间字段冲突
        :rtype: list of str
        """
        return self._MappingTimeTypeCheckFailedIndexArr

    @MappingTimeTypeCheckFailedIndexArr.setter
    def MappingTimeTypeCheckFailedIndexArr(self, MappingTimeTypeCheckFailedIndexArr):
        self._MappingTimeTypeCheckFailedIndexArr = MappingTimeTypeCheckFailedIndexArr

    @property
    def SettingCheckFailedIndexArr(self):
        r"""索引的创建时间不在 serverless的存储周期内
        :rtype: list of str
        """
        return self._SettingCheckFailedIndexArr

    @SettingCheckFailedIndexArr.setter
    def SettingCheckFailedIndexArr(self, SettingCheckFailedIndexArr):
        self._SettingCheckFailedIndexArr = SettingCheckFailedIndexArr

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
        self._MappingTimeFieldCheckFailedIndexArr = params.get("MappingTimeFieldCheckFailedIndexArr")
        self._MappingTimeTypeCheckFailedIndexArr = params.get("MappingTimeTypeCheckFailedIndexArr")
        self._SettingCheckFailedIndexArr = params.get("SettingCheckFailedIndexArr")
        self._RequestId = params.get("RequestId")


class CheckUpdateInstanceRequest(AbstractModel):
    r"""CheckUpdateInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _NodeNum: 已废弃，请使用NodeInfoList
变配后的节点个数（2-50个）
        :type NodeNum: int
        :param _NodeType: 已废弃，请使用NodeInfoList
变配后的节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :type NodeType: str
        :param _DiskSize: 已废弃，请使用NodeInfoList
变配后的磁盘大小（单位GB）
        :type DiskSize: int
        :param _MasterNodeNum: 已废弃，请使用NodeInfoList
变配后的专用主节点个数（仅支持3个和5个）
        :type MasterNodeNum: int
        :param _MasterNodeType: 已废弃，请使用NodeInfoList
变配后的专用主节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :type MasterNodeType: str
        :param _NodeInfoList: 节点信息列表，可以只传递要更新的节点及其对应的规格信息。支持的操作包括<li>修改一种节点的个数</li><li>修改一种节点的节点规格及磁盘大小</li><li>增加一种节点类型（需要同时指定该节点的类型，个数，规格，磁盘等信息）</li>上述操作一次只能进行一种，且磁盘类型不支持修改
        :type NodeInfoList: list of NodeInfo
        :param _ForceRestart: 更新配置时是否强制重启<li>true强制重启</li><li>false不强制重启</li>默认值为false
        :type ForceRestart: bool
        :param _ScaleType: 0: 蓝绿变更方式扩容，集群不重启 （默认） 1: 磁盘解挂载扩容，集群滚动重启
        :type ScaleType: int
        :param _MultiZoneInfo: 多可用区部署
        :type MultiZoneInfo: list of ZoneDetail
        :param _WebNodeTypeInfo: 可视化节点配置
        :type WebNodeTypeInfo: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        :param _CosBackup: COS自动备份信息
        :type CosBackup: :class:`tencentcloud.es.v20180416.models.CosBackup`
        :param _ReadWriteMode: 读写分离模式：-1-不开启，1-本地读写分离，2-远端读写分离
        :type ReadWriteMode: int
        """
        self._InstanceId = None
        self._NodeNum = None
        self._NodeType = None
        self._DiskSize = None
        self._MasterNodeNum = None
        self._MasterNodeType = None
        self._NodeInfoList = None
        self._ForceRestart = None
        self._ScaleType = None
        self._MultiZoneInfo = None
        self._WebNodeTypeInfo = None
        self._CosBackup = None
        self._ReadWriteMode = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def NodeNum(self):
        r"""已废弃，请使用NodeInfoList
变配后的节点个数（2-50个）
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def NodeType(self):
        r"""已废弃，请使用NodeInfoList
变配后的节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def DiskSize(self):
        r"""已废弃，请使用NodeInfoList
变配后的磁盘大小（单位GB）
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def MasterNodeNum(self):
        r"""已废弃，请使用NodeInfoList
变配后的专用主节点个数（仅支持3个和5个）
        :rtype: int
        """
        return self._MasterNodeNum

    @MasterNodeNum.setter
    def MasterNodeNum(self, MasterNodeNum):
        self._MasterNodeNum = MasterNodeNum

    @property
    def MasterNodeType(self):
        r"""已废弃，请使用NodeInfoList
变配后的专用主节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :rtype: str
        """
        return self._MasterNodeType

    @MasterNodeType.setter
    def MasterNodeType(self, MasterNodeType):
        self._MasterNodeType = MasterNodeType

    @property
    def NodeInfoList(self):
        r"""节点信息列表，可以只传递要更新的节点及其对应的规格信息。支持的操作包括<li>修改一种节点的个数</li><li>修改一种节点的节点规格及磁盘大小</li><li>增加一种节点类型（需要同时指定该节点的类型，个数，规格，磁盘等信息）</li>上述操作一次只能进行一种，且磁盘类型不支持修改
        :rtype: list of NodeInfo
        """
        return self._NodeInfoList

    @NodeInfoList.setter
    def NodeInfoList(self, NodeInfoList):
        self._NodeInfoList = NodeInfoList

    @property
    def ForceRestart(self):
        r"""更新配置时是否强制重启<li>true强制重启</li><li>false不强制重启</li>默认值为false
        :rtype: bool
        """
        return self._ForceRestart

    @ForceRestart.setter
    def ForceRestart(self, ForceRestart):
        self._ForceRestart = ForceRestart

    @property
    def ScaleType(self):
        r"""0: 蓝绿变更方式扩容，集群不重启 （默认） 1: 磁盘解挂载扩容，集群滚动重启
        :rtype: int
        """
        return self._ScaleType

    @ScaleType.setter
    def ScaleType(self, ScaleType):
        self._ScaleType = ScaleType

    @property
    def MultiZoneInfo(self):
        r"""多可用区部署
        :rtype: list of ZoneDetail
        """
        return self._MultiZoneInfo

    @MultiZoneInfo.setter
    def MultiZoneInfo(self, MultiZoneInfo):
        self._MultiZoneInfo = MultiZoneInfo

    @property
    def WebNodeTypeInfo(self):
        r"""可视化节点配置
        :rtype: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        """
        return self._WebNodeTypeInfo

    @WebNodeTypeInfo.setter
    def WebNodeTypeInfo(self, WebNodeTypeInfo):
        self._WebNodeTypeInfo = WebNodeTypeInfo

    @property
    def CosBackup(self):
        r"""COS自动备份信息
        :rtype: :class:`tencentcloud.es.v20180416.models.CosBackup`
        """
        return self._CosBackup

    @CosBackup.setter
    def CosBackup(self, CosBackup):
        self._CosBackup = CosBackup

    @property
    def ReadWriteMode(self):
        r"""读写分离模式：-1-不开启，1-本地读写分离，2-远端读写分离
        :rtype: int
        """
        return self._ReadWriteMode

    @ReadWriteMode.setter
    def ReadWriteMode(self, ReadWriteMode):
        self._ReadWriteMode = ReadWriteMode


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._NodeNum = params.get("NodeNum")
        self._NodeType = params.get("NodeType")
        self._DiskSize = params.get("DiskSize")
        self._MasterNodeNum = params.get("MasterNodeNum")
        self._MasterNodeType = params.get("MasterNodeType")
        if params.get("NodeInfoList") is not None:
            self._NodeInfoList = []
            for item in params.get("NodeInfoList"):
                obj = NodeInfo()
                obj._deserialize(item)
                self._NodeInfoList.append(obj)
        self._ForceRestart = params.get("ForceRestart")
        self._ScaleType = params.get("ScaleType")
        if params.get("MultiZoneInfo") is not None:
            self._MultiZoneInfo = []
            for item in params.get("MultiZoneInfo"):
                obj = ZoneDetail()
                obj._deserialize(item)
                self._MultiZoneInfo.append(obj)
        if params.get("WebNodeTypeInfo") is not None:
            self._WebNodeTypeInfo = WebNodeTypeInfo()
            self._WebNodeTypeInfo._deserialize(params.get("WebNodeTypeInfo"))
        if params.get("CosBackup") is not None:
            self._CosBackup = CosBackup()
            self._CosBackup._deserialize(params.get("CosBackup"))
        self._ReadWriteMode = params.get("ReadWriteMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CheckUpdateInstanceResponse(AbstractModel):
    r"""CheckUpdateInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AllowUpdate: 是否允许变配操作
        :type AllowUpdate: bool
        :param _ErrMsg: 不允许变配的原因
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrMsg: str
        :param _NeedSetShards: 是否需要设置分片迁移并发相关参数
        :type NeedSetShards: bool
        :param _EnableScheduleRecoverGroupTask: 是否需要开启置放群组异步任务
        :type EnableScheduleRecoverGroupTask: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AllowUpdate = None
        self._ErrMsg = None
        self._NeedSetShards = None
        self._EnableScheduleRecoverGroupTask = None
        self._RequestId = None

    @property
    def AllowUpdate(self):
        r"""是否允许变配操作
        :rtype: bool
        """
        return self._AllowUpdate

    @AllowUpdate.setter
    def AllowUpdate(self, AllowUpdate):
        self._AllowUpdate = AllowUpdate

    @property
    def ErrMsg(self):
        r"""不允许变配的原因
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ErrMsg

    @ErrMsg.setter
    def ErrMsg(self, ErrMsg):
        self._ErrMsg = ErrMsg

    @property
    def NeedSetShards(self):
        r"""是否需要设置分片迁移并发相关参数
        :rtype: bool
        """
        return self._NeedSetShards

    @NeedSetShards.setter
    def NeedSetShards(self, NeedSetShards):
        self._NeedSetShards = NeedSetShards

    @property
    def EnableScheduleRecoverGroupTask(self):
        r"""是否需要开启置放群组异步任务
        :rtype: bool
        """
        return self._EnableScheduleRecoverGroupTask

    @EnableScheduleRecoverGroupTask.setter
    def EnableScheduleRecoverGroupTask(self, EnableScheduleRecoverGroupTask):
        self._EnableScheduleRecoverGroupTask = EnableScheduleRecoverGroupTask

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
        self._AllowUpdate = params.get("AllowUpdate")
        self._ErrMsg = params.get("ErrMsg")
        self._NeedSetShards = params.get("NeedSetShards")
        self._EnableScheduleRecoverGroupTask = params.get("EnableScheduleRecoverGroupTask")
        self._RequestId = params.get("RequestId")


class ClusterView(AbstractModel):
    r"""集群维度视图数据

    """

    def __init__(self):
        r"""
        :param _Health: 集群健康状态
        :type Health: float
        :param _Visible: 集群是否可见
        :type Visible: float
        :param _Break: 集群是否熔断
        :type Break: float
        :param _AvgDiskUsage: 平均磁盘使用率
        :type AvgDiskUsage: float
        :param _AvgMemUsage: 平均内存使用率
        :type AvgMemUsage: float
        :param _AvgCpuUsage: 平均cpu使用率
        :type AvgCpuUsage: float
        :param _TotalDiskSize: 集群总存储大小
        :type TotalDiskSize: int
        :param _TargetNodeTypes: 客户端请求节点
        :type TargetNodeTypes: list of str
        :param _NodeNum: 在线节点数
        :type NodeNum: int
        :param _TotalNodeNum: 总节点数
        :type TotalNodeNum: int
        :param _DataNodeNum: 数据节点数
        :type DataNodeNum: int
        :param _IndexNum: 索引数
        :type IndexNum: int
        :param _DocNum: 文档数
        :type DocNum: int
        :param _DiskUsedInBytes: 磁盘已使用字节数
        :type DiskUsedInBytes: int
        :param _ShardNum: 分片个数
        :type ShardNum: int
        :param _PrimaryShardNum: 主分片个数
        :type PrimaryShardNum: int
        :param _RelocatingShardNum: 迁移中的分片个数
        :type RelocatingShardNum: int
        :param _InitializingShardNum: 初始化中的分片个数
        :type InitializingShardNum: int
        :param _UnassignedShardNum: 未分配的分片个数
        :type UnassignedShardNum: int
        :param _TotalCosStorage: 企业版COS存储容量大小，单位GB
        :type TotalCosStorage: int
        :param _SearchableSnapshotCosBucket: 企业版集群可搜索快照cos存放的bucket名称
注意：此字段可能返回 null，表示取不到有效值。
        :type SearchableSnapshotCosBucket: str
        :param _SearchableSnapshotCosAppId: 企业版集群可搜索快照cos所属appid
注意：此字段可能返回 null，表示取不到有效值。
        :type SearchableSnapshotCosAppId: str
        """
        self._Health = None
        self._Visible = None
        self._Break = None
        self._AvgDiskUsage = None
        self._AvgMemUsage = None
        self._AvgCpuUsage = None
        self._TotalDiskSize = None
        self._TargetNodeTypes = None
        self._NodeNum = None
        self._TotalNodeNum = None
        self._DataNodeNum = None
        self._IndexNum = None
        self._DocNum = None
        self._DiskUsedInBytes = None
        self._ShardNum = None
        self._PrimaryShardNum = None
        self._RelocatingShardNum = None
        self._InitializingShardNum = None
        self._UnassignedShardNum = None
        self._TotalCosStorage = None
        self._SearchableSnapshotCosBucket = None
        self._SearchableSnapshotCosAppId = None

    @property
    def Health(self):
        r"""集群健康状态
        :rtype: float
        """
        return self._Health

    @Health.setter
    def Health(self, Health):
        self._Health = Health

    @property
    def Visible(self):
        r"""集群是否可见
        :rtype: float
        """
        return self._Visible

    @Visible.setter
    def Visible(self, Visible):
        self._Visible = Visible

    @property
    def Break(self):
        r"""集群是否熔断
        :rtype: float
        """
        return self._Break

    @Break.setter
    def Break(self, Break):
        self._Break = Break

    @property
    def AvgDiskUsage(self):
        r"""平均磁盘使用率
        :rtype: float
        """
        return self._AvgDiskUsage

    @AvgDiskUsage.setter
    def AvgDiskUsage(self, AvgDiskUsage):
        self._AvgDiskUsage = AvgDiskUsage

    @property
    def AvgMemUsage(self):
        r"""平均内存使用率
        :rtype: float
        """
        return self._AvgMemUsage

    @AvgMemUsage.setter
    def AvgMemUsage(self, AvgMemUsage):
        self._AvgMemUsage = AvgMemUsage

    @property
    def AvgCpuUsage(self):
        r"""平均cpu使用率
        :rtype: float
        """
        return self._AvgCpuUsage

    @AvgCpuUsage.setter
    def AvgCpuUsage(self, AvgCpuUsage):
        self._AvgCpuUsage = AvgCpuUsage

    @property
    def TotalDiskSize(self):
        r"""集群总存储大小
        :rtype: int
        """
        return self._TotalDiskSize

    @TotalDiskSize.setter
    def TotalDiskSize(self, TotalDiskSize):
        self._TotalDiskSize = TotalDiskSize

    @property
    def TargetNodeTypes(self):
        r"""客户端请求节点
        :rtype: list of str
        """
        return self._TargetNodeTypes

    @TargetNodeTypes.setter
    def TargetNodeTypes(self, TargetNodeTypes):
        self._TargetNodeTypes = TargetNodeTypes

    @property
    def NodeNum(self):
        r"""在线节点数
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def TotalNodeNum(self):
        r"""总节点数
        :rtype: int
        """
        return self._TotalNodeNum

    @TotalNodeNum.setter
    def TotalNodeNum(self, TotalNodeNum):
        self._TotalNodeNum = TotalNodeNum

    @property
    def DataNodeNum(self):
        r"""数据节点数
        :rtype: int
        """
        return self._DataNodeNum

    @DataNodeNum.setter
    def DataNodeNum(self, DataNodeNum):
        self._DataNodeNum = DataNodeNum

    @property
    def IndexNum(self):
        r"""索引数
        :rtype: int
        """
        return self._IndexNum

    @IndexNum.setter
    def IndexNum(self, IndexNum):
        self._IndexNum = IndexNum

    @property
    def DocNum(self):
        r"""文档数
        :rtype: int
        """
        return self._DocNum

    @DocNum.setter
    def DocNum(self, DocNum):
        self._DocNum = DocNum

    @property
    def DiskUsedInBytes(self):
        r"""磁盘已使用字节数
        :rtype: int
        """
        return self._DiskUsedInBytes

    @DiskUsedInBytes.setter
    def DiskUsedInBytes(self, DiskUsedInBytes):
        self._DiskUsedInBytes = DiskUsedInBytes

    @property
    def ShardNum(self):
        r"""分片个数
        :rtype: int
        """
        return self._ShardNum

    @ShardNum.setter
    def ShardNum(self, ShardNum):
        self._ShardNum = ShardNum

    @property
    def PrimaryShardNum(self):
        r"""主分片个数
        :rtype: int
        """
        return self._PrimaryShardNum

    @PrimaryShardNum.setter
    def PrimaryShardNum(self, PrimaryShardNum):
        self._PrimaryShardNum = PrimaryShardNum

    @property
    def RelocatingShardNum(self):
        r"""迁移中的分片个数
        :rtype: int
        """
        return self._RelocatingShardNum

    @RelocatingShardNum.setter
    def RelocatingShardNum(self, RelocatingShardNum):
        self._RelocatingShardNum = RelocatingShardNum

    @property
    def InitializingShardNum(self):
        r"""初始化中的分片个数
        :rtype: int
        """
        return self._InitializingShardNum

    @InitializingShardNum.setter
    def InitializingShardNum(self, InitializingShardNum):
        self._InitializingShardNum = InitializingShardNum

    @property
    def UnassignedShardNum(self):
        r"""未分配的分片个数
        :rtype: int
        """
        return self._UnassignedShardNum

    @UnassignedShardNum.setter
    def UnassignedShardNum(self, UnassignedShardNum):
        self._UnassignedShardNum = UnassignedShardNum

    @property
    def TotalCosStorage(self):
        r"""企业版COS存储容量大小，单位GB
        :rtype: int
        """
        return self._TotalCosStorage

    @TotalCosStorage.setter
    def TotalCosStorage(self, TotalCosStorage):
        self._TotalCosStorage = TotalCosStorage

    @property
    def SearchableSnapshotCosBucket(self):
        r"""企业版集群可搜索快照cos存放的bucket名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SearchableSnapshotCosBucket

    @SearchableSnapshotCosBucket.setter
    def SearchableSnapshotCosBucket(self, SearchableSnapshotCosBucket):
        self._SearchableSnapshotCosBucket = SearchableSnapshotCosBucket

    @property
    def SearchableSnapshotCosAppId(self):
        r"""企业版集群可搜索快照cos所属appid
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SearchableSnapshotCosAppId

    @SearchableSnapshotCosAppId.setter
    def SearchableSnapshotCosAppId(self, SearchableSnapshotCosAppId):
        self._SearchableSnapshotCosAppId = SearchableSnapshotCosAppId


    def _deserialize(self, params):
        self._Health = params.get("Health")
        self._Visible = params.get("Visible")
        self._Break = params.get("Break")
        self._AvgDiskUsage = params.get("AvgDiskUsage")
        self._AvgMemUsage = params.get("AvgMemUsage")
        self._AvgCpuUsage = params.get("AvgCpuUsage")
        self._TotalDiskSize = params.get("TotalDiskSize")
        self._TargetNodeTypes = params.get("TargetNodeTypes")
        self._NodeNum = params.get("NodeNum")
        self._TotalNodeNum = params.get("TotalNodeNum")
        self._DataNodeNum = params.get("DataNodeNum")
        self._IndexNum = params.get("IndexNum")
        self._DocNum = params.get("DocNum")
        self._DiskUsedInBytes = params.get("DiskUsedInBytes")
        self._ShardNum = params.get("ShardNum")
        self._PrimaryShardNum = params.get("PrimaryShardNum")
        self._RelocatingShardNum = params.get("RelocatingShardNum")
        self._InitializingShardNum = params.get("InitializingShardNum")
        self._UnassignedShardNum = params.get("UnassignedShardNum")
        self._TotalCosStorage = params.get("TotalCosStorage")
        self._SearchableSnapshotCosBucket = params.get("SearchableSnapshotCosBucket")
        self._SearchableSnapshotCosAppId = params.get("SearchableSnapshotCosAppId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CollectorConfigInfo(AbstractModel):
    r"""采集器配置项

    """

    def __init__(self):
        r"""
        :param _FileName: 采集器的主配置文件名，如filebeat.yml，metricbeat.yml等
        :type FileName: str
        :param _FileContent: 采集器的主配置文件内容
        :type FileContent: str
        """
        self._FileName = None
        self._FileContent = None

    @property
    def FileName(self):
        r"""采集器的主配置文件名，如filebeat.yml，metricbeat.yml等
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def FileContent(self):
        r"""采集器的主配置文件内容
        :rtype: str
        """
        return self._FileContent

    @FileContent.setter
    def FileContent(self, FileContent):
        self._FileContent = FileContent


    def _deserialize(self, params):
        self._FileName = params.get("FileName")
        self._FileContent = params.get("FileContent")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CollectorOutputInstance(AbstractModel):
    r"""采集器输出的实例信息

    """

    def __init__(self):
        r"""
        :param _Type: <p>采集器输出的实例类型（支持elasticsearch、logstash）</p>
        :type Type: str
        :param _InstanceId: <p>采集器输出的实例ID</p>
        :type InstanceId: str
        :param _ESUserName: <p>采集器输出到的ES实例的用户名</p>
        :type ESUserName: str
        :param _ESUserPasswd: <p>采集器输出到的ES实例的密码</p>
        :type ESUserPasswd: str
        :param _EnableMonitoring: <p>采集器输出到ES实例时，是否开启监控（1为开启，0为不开启，默认为0）</p>
        :type EnableMonitoring: int
        :param _EnableDashboard: <p>采集器输出到ES实例时，是否开启自动在kibana中生成Dashboard（1为开启，0为不开启，默认为0）</p>
        :type EnableDashboard: int
        :param _KafkaEndpoint: <p>Ckafka实例的vip</p>
        :type KafkaEndpoint: str
        :param _KafkaTopic: <p>Ckafka实例中的Topic</p>
        :type KafkaTopic: str
        :param _KafkaVersion: <p>Ckafka实例的版本号</p>
        :type KafkaVersion: str
        :param _SesTopicId: <p>topic id</p>
        :type SesTopicId: str
        :param _SesTopicName: <p>topic name</p>
        :type SesTopicName: str
        :param _SesTopicAddress: <p>topic address</p>
        :type SesTopicAddress: str
        :param _SesTopicUserName: <p>/</p>
        :type SesTopicUserName: str
        :param _SesTopicPasswd: <p>/</p>
        :type SesTopicPasswd: str
        :param _LogstashListenPort: <p>/</p>
        :type LogstashListenPort: int
        :param _SesSpaceId: <p>serverless 的 spaceid</p>
        :type SesSpaceId: str
        """
        self._Type = None
        self._InstanceId = None
        self._ESUserName = None
        self._ESUserPasswd = None
        self._EnableMonitoring = None
        self._EnableDashboard = None
        self._KafkaEndpoint = None
        self._KafkaTopic = None
        self._KafkaVersion = None
        self._SesTopicId = None
        self._SesTopicName = None
        self._SesTopicAddress = None
        self._SesTopicUserName = None
        self._SesTopicPasswd = None
        self._LogstashListenPort = None
        self._SesSpaceId = None

    @property
    def Type(self):
        r"""<p>采集器输出的实例类型（支持elasticsearch、logstash）</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def InstanceId(self):
        r"""<p>采集器输出的实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def ESUserName(self):
        r"""<p>采集器输出到的ES实例的用户名</p>
        :rtype: str
        """
        return self._ESUserName

    @ESUserName.setter
    def ESUserName(self, ESUserName):
        self._ESUserName = ESUserName

    @property
    def ESUserPasswd(self):
        r"""<p>采集器输出到的ES实例的密码</p>
        :rtype: str
        """
        return self._ESUserPasswd

    @ESUserPasswd.setter
    def ESUserPasswd(self, ESUserPasswd):
        self._ESUserPasswd = ESUserPasswd

    @property
    def EnableMonitoring(self):
        r"""<p>采集器输出到ES实例时，是否开启监控（1为开启，0为不开启，默认为0）</p>
        :rtype: int
        """
        return self._EnableMonitoring

    @EnableMonitoring.setter
    def EnableMonitoring(self, EnableMonitoring):
        self._EnableMonitoring = EnableMonitoring

    @property
    def EnableDashboard(self):
        r"""<p>采集器输出到ES实例时，是否开启自动在kibana中生成Dashboard（1为开启，0为不开启，默认为0）</p>
        :rtype: int
        """
        return self._EnableDashboard

    @EnableDashboard.setter
    def EnableDashboard(self, EnableDashboard):
        self._EnableDashboard = EnableDashboard

    @property
    def KafkaEndpoint(self):
        r"""<p>Ckafka实例的vip</p>
        :rtype: str
        """
        return self._KafkaEndpoint

    @KafkaEndpoint.setter
    def KafkaEndpoint(self, KafkaEndpoint):
        self._KafkaEndpoint = KafkaEndpoint

    @property
    def KafkaTopic(self):
        r"""<p>Ckafka实例中的Topic</p>
        :rtype: str
        """
        return self._KafkaTopic

    @KafkaTopic.setter
    def KafkaTopic(self, KafkaTopic):
        self._KafkaTopic = KafkaTopic

    @property
    def KafkaVersion(self):
        r"""<p>Ckafka实例的版本号</p>
        :rtype: str
        """
        return self._KafkaVersion

    @KafkaVersion.setter
    def KafkaVersion(self, KafkaVersion):
        self._KafkaVersion = KafkaVersion

    @property
    def SesTopicId(self):
        r"""<p>topic id</p>
        :rtype: str
        """
        return self._SesTopicId

    @SesTopicId.setter
    def SesTopicId(self, SesTopicId):
        self._SesTopicId = SesTopicId

    @property
    def SesTopicName(self):
        r"""<p>topic name</p>
        :rtype: str
        """
        return self._SesTopicName

    @SesTopicName.setter
    def SesTopicName(self, SesTopicName):
        self._SesTopicName = SesTopicName

    @property
    def SesTopicAddress(self):
        r"""<p>topic address</p>
        :rtype: str
        """
        return self._SesTopicAddress

    @SesTopicAddress.setter
    def SesTopicAddress(self, SesTopicAddress):
        self._SesTopicAddress = SesTopicAddress

    @property
    def SesTopicUserName(self):
        r"""<p>/</p>
        :rtype: str
        """
        return self._SesTopicUserName

    @SesTopicUserName.setter
    def SesTopicUserName(self, SesTopicUserName):
        self._SesTopicUserName = SesTopicUserName

    @property
    def SesTopicPasswd(self):
        r"""<p>/</p>
        :rtype: str
        """
        return self._SesTopicPasswd

    @SesTopicPasswd.setter
    def SesTopicPasswd(self, SesTopicPasswd):
        self._SesTopicPasswd = SesTopicPasswd

    @property
    def LogstashListenPort(self):
        r"""<p>/</p>
        :rtype: int
        """
        return self._LogstashListenPort

    @LogstashListenPort.setter
    def LogstashListenPort(self, LogstashListenPort):
        self._LogstashListenPort = LogstashListenPort

    @property
    def SesSpaceId(self):
        r"""<p>serverless 的 spaceid</p>
        :rtype: str
        """
        return self._SesSpaceId

    @SesSpaceId.setter
    def SesSpaceId(self, SesSpaceId):
        self._SesSpaceId = SesSpaceId


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._InstanceId = params.get("InstanceId")
        self._ESUserName = params.get("ESUserName")
        self._ESUserPasswd = params.get("ESUserPasswd")
        self._EnableMonitoring = params.get("EnableMonitoring")
        self._EnableDashboard = params.get("EnableDashboard")
        self._KafkaEndpoint = params.get("KafkaEndpoint")
        self._KafkaTopic = params.get("KafkaTopic")
        self._KafkaVersion = params.get("KafkaVersion")
        self._SesTopicId = params.get("SesTopicId")
        self._SesTopicName = params.get("SesTopicName")
        self._SesTopicAddress = params.get("SesTopicAddress")
        self._SesTopicUserName = params.get("SesTopicUserName")
        self._SesTopicPasswd = params.get("SesTopicPasswd")
        self._LogstashListenPort = params.get("LogstashListenPort")
        self._SesSpaceId = params.get("SesSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CollectorTarget(AbstractModel):
    r"""容器日志采集配置

    """

    def __init__(self):
        r"""
        :param _TargetName: <p>采集配置名称</p>
        :type TargetName: str
        :param _Namespaces: <p>命名空间列表，包括Include包含和Exclude不包含选项，两者都为空时等同于全部命名空间(包含当前所有的以及未来创建的)。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Namespaces: :class:`tencentcloud.es.v20180416.models.Namespaces`
        :param _PodLabels: <p>Pod标签列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PodLabels: list of PodLabel
        :param _ContainerName: <p>容器名称，支持小写字母、数字、连接符-、下划线_，最多支持63个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ContainerName: str
        :param _IndexPrefix: <p>ES索引名称前缀，如果当前采集配置下的容器日志输出到ES集群，则使用该字段作为ES索引名称的前缀，支持大小写字母、数字、连接符-、下划线_，最多支持50个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexPrefix: str
        :param _LogFilters: <p>日志内容过滤，以逗号分隔，支持大小写字母、数字、连接符-、下划线_以及逗号，最多支持50个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LogFilters: str
        :param _ConfigContent: <p>高级配置，可自定义采集规则，最多支持2048个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ConfigContent: str
        :param _KafkaTopic: <p>Ckafka实例的Topic</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KafkaTopic: str
        :param _IndexAlias: <p>ES索引名称，如果当前采集配置下的容器日志输出到ES集群，则使用该字段作为ES索引名称，支持大小写字母、数字、连接符-、下划线_，最多支持50个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexAlias: str
        :param _InputType: <p>/</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InputType: str
        :param _InputPath: <p>日志采集host路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InputPath: str
        :param _InputsTailFiles: <p>inputs.tail_files</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InputsTailFiles: bool
        :param _InputsMultiLineEnabled: <p>开关inputs.multitline</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InputsMultiLineEnabled: bool
        :param _InputsMultiLineType: <p>inputs.multiline.type</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InputsMultiLineType: str
        :param _InputsMultiLinePattern: <p>inputs.multiline.pattern</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InputsMultiLinePattern: str
        :param _InputsMultiLineNegate: <p>inputs.multiline.negate</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InputsMultiLineNegate: bool
        :param _InputsMultiLineMatch: <p>inputs.multiline.match</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InputsMultiLineMatch: str
        :param _TkeCollectType: <p>按空间采集时 tke 的采集类型，默认为 container，支持 container、filestream</p>
        :type TkeCollectType: str
        """
        self._TargetName = None
        self._Namespaces = None
        self._PodLabels = None
        self._ContainerName = None
        self._IndexPrefix = None
        self._LogFilters = None
        self._ConfigContent = None
        self._KafkaTopic = None
        self._IndexAlias = None
        self._InputType = None
        self._InputPath = None
        self._InputsTailFiles = None
        self._InputsMultiLineEnabled = None
        self._InputsMultiLineType = None
        self._InputsMultiLinePattern = None
        self._InputsMultiLineNegate = None
        self._InputsMultiLineMatch = None
        self._TkeCollectType = None

    @property
    def TargetName(self):
        r"""<p>采集配置名称</p>
        :rtype: str
        """
        return self._TargetName

    @TargetName.setter
    def TargetName(self, TargetName):
        self._TargetName = TargetName

    @property
    def Namespaces(self):
        r"""<p>命名空间列表，包括Include包含和Exclude不包含选项，两者都为空时等同于全部命名空间(包含当前所有的以及未来创建的)。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.Namespaces`
        """
        return self._Namespaces

    @Namespaces.setter
    def Namespaces(self, Namespaces):
        self._Namespaces = Namespaces

    @property
    def PodLabels(self):
        r"""<p>Pod标签列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of PodLabel
        """
        return self._PodLabels

    @PodLabels.setter
    def PodLabels(self, PodLabels):
        self._PodLabels = PodLabels

    @property
    def ContainerName(self):
        r"""<p>容器名称，支持小写字母、数字、连接符-、下划线_，最多支持63个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ContainerName

    @ContainerName.setter
    def ContainerName(self, ContainerName):
        self._ContainerName = ContainerName

    @property
    def IndexPrefix(self):
        r"""<p>ES索引名称前缀，如果当前采集配置下的容器日志输出到ES集群，则使用该字段作为ES索引名称的前缀，支持大小写字母、数字、连接符-、下划线_，最多支持50个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexPrefix

    @IndexPrefix.setter
    def IndexPrefix(self, IndexPrefix):
        self._IndexPrefix = IndexPrefix

    @property
    def LogFilters(self):
        r"""<p>日志内容过滤，以逗号分隔，支持大小写字母、数字、连接符-、下划线_以及逗号，最多支持50个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LogFilters

    @LogFilters.setter
    def LogFilters(self, LogFilters):
        self._LogFilters = LogFilters

    @property
    def ConfigContent(self):
        r"""<p>高级配置，可自定义采集规则，最多支持2048个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ConfigContent

    @ConfigContent.setter
    def ConfigContent(self, ConfigContent):
        self._ConfigContent = ConfigContent

    @property
    def KafkaTopic(self):
        r"""<p>Ckafka实例的Topic</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KafkaTopic

    @KafkaTopic.setter
    def KafkaTopic(self, KafkaTopic):
        self._KafkaTopic = KafkaTopic

    @property
    def IndexAlias(self):
        r"""<p>ES索引名称，如果当前采集配置下的容器日志输出到ES集群，则使用该字段作为ES索引名称，支持大小写字母、数字、连接符-、下划线_，最多支持50个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexAlias

    @IndexAlias.setter
    def IndexAlias(self, IndexAlias):
        self._IndexAlias = IndexAlias

    @property
    def InputType(self):
        r"""<p>/</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InputType

    @InputType.setter
    def InputType(self, InputType):
        self._InputType = InputType

    @property
    def InputPath(self):
        r"""<p>日志采集host路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InputPath

    @InputPath.setter
    def InputPath(self, InputPath):
        self._InputPath = InputPath

    @property
    def InputsTailFiles(self):
        r"""<p>inputs.tail_files</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._InputsTailFiles

    @InputsTailFiles.setter
    def InputsTailFiles(self, InputsTailFiles):
        self._InputsTailFiles = InputsTailFiles

    @property
    def InputsMultiLineEnabled(self):
        r"""<p>开关inputs.multitline</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._InputsMultiLineEnabled

    @InputsMultiLineEnabled.setter
    def InputsMultiLineEnabled(self, InputsMultiLineEnabled):
        self._InputsMultiLineEnabled = InputsMultiLineEnabled

    @property
    def InputsMultiLineType(self):
        r"""<p>inputs.multiline.type</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InputsMultiLineType

    @InputsMultiLineType.setter
    def InputsMultiLineType(self, InputsMultiLineType):
        self._InputsMultiLineType = InputsMultiLineType

    @property
    def InputsMultiLinePattern(self):
        r"""<p>inputs.multiline.pattern</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InputsMultiLinePattern

    @InputsMultiLinePattern.setter
    def InputsMultiLinePattern(self, InputsMultiLinePattern):
        self._InputsMultiLinePattern = InputsMultiLinePattern

    @property
    def InputsMultiLineNegate(self):
        r"""<p>inputs.multiline.negate</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._InputsMultiLineNegate

    @InputsMultiLineNegate.setter
    def InputsMultiLineNegate(self, InputsMultiLineNegate):
        self._InputsMultiLineNegate = InputsMultiLineNegate

    @property
    def InputsMultiLineMatch(self):
        r"""<p>inputs.multiline.match</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InputsMultiLineMatch

    @InputsMultiLineMatch.setter
    def InputsMultiLineMatch(self, InputsMultiLineMatch):
        self._InputsMultiLineMatch = InputsMultiLineMatch

    @property
    def TkeCollectType(self):
        r"""<p>按空间采集时 tke 的采集类型，默认为 container，支持 container、filestream</p>
        :rtype: str
        """
        return self._TkeCollectType

    @TkeCollectType.setter
    def TkeCollectType(self, TkeCollectType):
        self._TkeCollectType = TkeCollectType


    def _deserialize(self, params):
        self._TargetName = params.get("TargetName")
        if params.get("Namespaces") is not None:
            self._Namespaces = Namespaces()
            self._Namespaces._deserialize(params.get("Namespaces"))
        if params.get("PodLabels") is not None:
            self._PodLabels = []
            for item in params.get("PodLabels"):
                obj = PodLabel()
                obj._deserialize(item)
                self._PodLabels.append(obj)
        self._ContainerName = params.get("ContainerName")
        self._IndexPrefix = params.get("IndexPrefix")
        self._LogFilters = params.get("LogFilters")
        self._ConfigContent = params.get("ConfigContent")
        self._KafkaTopic = params.get("KafkaTopic")
        self._IndexAlias = params.get("IndexAlias")
        self._InputType = params.get("InputType")
        self._InputPath = params.get("InputPath")
        self._InputsTailFiles = params.get("InputsTailFiles")
        self._InputsMultiLineEnabled = params.get("InputsMultiLineEnabled")
        self._InputsMultiLineType = params.get("InputsMultiLineType")
        self._InputsMultiLinePattern = params.get("InputsMultiLinePattern")
        self._InputsMultiLineNegate = params.get("InputsMultiLineNegate")
        self._InputsMultiLineMatch = params.get("InputsMultiLineMatch")
        self._TkeCollectType = params.get("TkeCollectType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CommonIndexInfo(AbstractModel):
    r"""普通索引信息列表

    """

    def __init__(self):
        r"""
        :param _IndexName: 普通索引名
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexName: str
        :param _IsShardComplete: 分片状态
注意：此字段可能返回 null，表示取不到有效值。
        :type IsShardComplete: int
        """
        self._IndexName = None
        self._IsShardComplete = None

    @property
    def IndexName(self):
        r"""普通索引名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def IsShardComplete(self):
        r"""分片状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsShardComplete

    @IsShardComplete.setter
    def IsShardComplete(self, IsShardComplete):
        self._IsShardComplete = IsShardComplete


    def _deserialize(self, params):
        self._IndexName = params.get("IndexName")
        self._IsShardComplete = params.get("IsShardComplete")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CosBackup(AbstractModel):
    r"""ES cos自动备份信息

    """

    def __init__(self):
        r"""
        :param _IsAutoBackup: <p>是否开启cos自动备份</p>
        :type IsAutoBackup: bool
        :param _BackupTime: <p>自动备份执行时间（精确到小时）, e.g. &quot;22:00&quot;</p>
        :type BackupTime: str
        :param _SnapshotName: <p>备份快照前缀</p>
        :type SnapshotName: str
        :param _EsRepositoryType: <p>0 腾讯云仓库; 1 客户仓库</p>
        :type EsRepositoryType: int
        :param _PaasEsRepository: <p>托管快照仓库名称</p>
        :type PaasEsRepository: str
        :param _UserEsRepository: <p>客户快照仓库名称</p>
        :type UserEsRepository: str
        :param _CosBasePath: <p>cos存储文件夹目录</p>
        :type CosBasePath: str
        :param _StorageDuration: <p>快照存储周期 单位天</p>
        :type StorageDuration: int
        :param _AutoBackupInterval: <p>自动备份频率单位小时</p>
        :type AutoBackupInterval: int
        :param _CosRetention: <p>备份锁定 0 不锁定; 1 锁定</p>
        :type CosRetention: int
        :param _RetainUntilDate: <p>锁定截止日期 2022-12-10T08:34:48.000Z</p>
        :type RetainUntilDate: str
        :param _RetentionGraceTime: <p>锁定宽限期</p>
        :type RetentionGraceTime: int
        :param _RemoteCos: <p>跨地域备份 0 不跨地域; 1 跨地域</p>
        :type RemoteCos: int
        :param _RemoteCosRegion: <p>跨地域备份地域名称 ap-guangzhou</p>
        :type RemoteCosRegion: str
        :param _StrategyName: <p>策略名称</p>
        :type StrategyName: str
        :param _Indices: <p>备份索引列表，如果不填表示备份所有索引</p>
        :type Indices: str
        :param _MultiAz: <p>cos多AZ备份 0 单AZ; 1 多AZ</p>
        :type MultiAz: int
        :param _MaxSnapshotPerSec: <p>每节点写入仓库的最大速度 max_snapshot_bytes_per_sec, 默认40m</p>
        :type MaxSnapshotPerSec: str
        :param _MaxRestorePerSec: <p>每节点读取仓库的最大速度 max_restore_bytes_per_sec, 710前默认40m, 710及以后默认无限制</p>
        :type MaxRestorePerSec: str
        :param _CreateTime: <p>策略创建时间</p>
        :type CreateTime: str
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        """
        self._IsAutoBackup = None
        self._BackupTime = None
        self._SnapshotName = None
        self._EsRepositoryType = None
        self._PaasEsRepository = None
        self._UserEsRepository = None
        self._CosBasePath = None
        self._StorageDuration = None
        self._AutoBackupInterval = None
        self._CosRetention = None
        self._RetainUntilDate = None
        self._RetentionGraceTime = None
        self._RemoteCos = None
        self._RemoteCosRegion = None
        self._StrategyName = None
        self._Indices = None
        self._MultiAz = None
        self._MaxSnapshotPerSec = None
        self._MaxRestorePerSec = None
        self._CreateTime = None
        self._InstanceId = None

    @property
    def IsAutoBackup(self):
        r"""<p>是否开启cos自动备份</p>
        :rtype: bool
        """
        return self._IsAutoBackup

    @IsAutoBackup.setter
    def IsAutoBackup(self, IsAutoBackup):
        self._IsAutoBackup = IsAutoBackup

    @property
    def BackupTime(self):
        r"""<p>自动备份执行时间（精确到小时）, e.g. &quot;22:00&quot;</p>
        :rtype: str
        """
        return self._BackupTime

    @BackupTime.setter
    def BackupTime(self, BackupTime):
        self._BackupTime = BackupTime

    @property
    def SnapshotName(self):
        r"""<p>备份快照前缀</p>
        :rtype: str
        """
        return self._SnapshotName

    @SnapshotName.setter
    def SnapshotName(self, SnapshotName):
        self._SnapshotName = SnapshotName

    @property
    def EsRepositoryType(self):
        r"""<p>0 腾讯云仓库; 1 客户仓库</p>
        :rtype: int
        """
        return self._EsRepositoryType

    @EsRepositoryType.setter
    def EsRepositoryType(self, EsRepositoryType):
        self._EsRepositoryType = EsRepositoryType

    @property
    def PaasEsRepository(self):
        r"""<p>托管快照仓库名称</p>
        :rtype: str
        """
        return self._PaasEsRepository

    @PaasEsRepository.setter
    def PaasEsRepository(self, PaasEsRepository):
        self._PaasEsRepository = PaasEsRepository

    @property
    def UserEsRepository(self):
        r"""<p>客户快照仓库名称</p>
        :rtype: str
        """
        return self._UserEsRepository

    @UserEsRepository.setter
    def UserEsRepository(self, UserEsRepository):
        self._UserEsRepository = UserEsRepository

    @property
    def CosBasePath(self):
        r"""<p>cos存储文件夹目录</p>
        :rtype: str
        """
        return self._CosBasePath

    @CosBasePath.setter
    def CosBasePath(self, CosBasePath):
        self._CosBasePath = CosBasePath

    @property
    def StorageDuration(self):
        r"""<p>快照存储周期 单位天</p>
        :rtype: int
        """
        return self._StorageDuration

    @StorageDuration.setter
    def StorageDuration(self, StorageDuration):
        self._StorageDuration = StorageDuration

    @property
    def AutoBackupInterval(self):
        r"""<p>自动备份频率单位小时</p>
        :rtype: int
        """
        return self._AutoBackupInterval

    @AutoBackupInterval.setter
    def AutoBackupInterval(self, AutoBackupInterval):
        self._AutoBackupInterval = AutoBackupInterval

    @property
    def CosRetention(self):
        r"""<p>备份锁定 0 不锁定; 1 锁定</p>
        :rtype: int
        """
        return self._CosRetention

    @CosRetention.setter
    def CosRetention(self, CosRetention):
        self._CosRetention = CosRetention

    @property
    def RetainUntilDate(self):
        r"""<p>锁定截止日期 2022-12-10T08:34:48.000Z</p>
        :rtype: str
        """
        return self._RetainUntilDate

    @RetainUntilDate.setter
    def RetainUntilDate(self, RetainUntilDate):
        self._RetainUntilDate = RetainUntilDate

    @property
    def RetentionGraceTime(self):
        r"""<p>锁定宽限期</p>
        :rtype: int
        """
        return self._RetentionGraceTime

    @RetentionGraceTime.setter
    def RetentionGraceTime(self, RetentionGraceTime):
        self._RetentionGraceTime = RetentionGraceTime

    @property
    def RemoteCos(self):
        r"""<p>跨地域备份 0 不跨地域; 1 跨地域</p>
        :rtype: int
        """
        return self._RemoteCos

    @RemoteCos.setter
    def RemoteCos(self, RemoteCos):
        self._RemoteCos = RemoteCos

    @property
    def RemoteCosRegion(self):
        r"""<p>跨地域备份地域名称 ap-guangzhou</p>
        :rtype: str
        """
        return self._RemoteCosRegion

    @RemoteCosRegion.setter
    def RemoteCosRegion(self, RemoteCosRegion):
        self._RemoteCosRegion = RemoteCosRegion

    @property
    def StrategyName(self):
        r"""<p>策略名称</p>
        :rtype: str
        """
        return self._StrategyName

    @StrategyName.setter
    def StrategyName(self, StrategyName):
        self._StrategyName = StrategyName

    @property
    def Indices(self):
        r"""<p>备份索引列表，如果不填表示备份所有索引</p>
        :rtype: str
        """
        return self._Indices

    @Indices.setter
    def Indices(self, Indices):
        self._Indices = Indices

    @property
    def MultiAz(self):
        r"""<p>cos多AZ备份 0 单AZ; 1 多AZ</p>
        :rtype: int
        """
        return self._MultiAz

    @MultiAz.setter
    def MultiAz(self, MultiAz):
        self._MultiAz = MultiAz

    @property
    def MaxSnapshotPerSec(self):
        r"""<p>每节点写入仓库的最大速度 max_snapshot_bytes_per_sec, 默认40m</p>
        :rtype: str
        """
        return self._MaxSnapshotPerSec

    @MaxSnapshotPerSec.setter
    def MaxSnapshotPerSec(self, MaxSnapshotPerSec):
        self._MaxSnapshotPerSec = MaxSnapshotPerSec

    @property
    def MaxRestorePerSec(self):
        r"""<p>每节点读取仓库的最大速度 max_restore_bytes_per_sec, 710前默认40m, 710及以后默认无限制</p>
        :rtype: str
        """
        return self._MaxRestorePerSec

    @MaxRestorePerSec.setter
    def MaxRestorePerSec(self, MaxRestorePerSec):
        self._MaxRestorePerSec = MaxRestorePerSec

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
    def InstanceId(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._IsAutoBackup = params.get("IsAutoBackup")
        self._BackupTime = params.get("BackupTime")
        self._SnapshotName = params.get("SnapshotName")
        self._EsRepositoryType = params.get("EsRepositoryType")
        self._PaasEsRepository = params.get("PaasEsRepository")
        self._UserEsRepository = params.get("UserEsRepository")
        self._CosBasePath = params.get("CosBasePath")
        self._StorageDuration = params.get("StorageDuration")
        self._AutoBackupInterval = params.get("AutoBackupInterval")
        self._CosRetention = params.get("CosRetention")
        self._RetainUntilDate = params.get("RetainUntilDate")
        self._RetentionGraceTime = params.get("RetentionGraceTime")
        self._RemoteCos = params.get("RemoteCos")
        self._RemoteCosRegion = params.get("RemoteCosRegion")
        self._StrategyName = params.get("StrategyName")
        self._Indices = params.get("Indices")
        self._MultiAz = params.get("MultiAz")
        self._MaxSnapshotPerSec = params.get("MaxSnapshotPerSec")
        self._MaxRestorePerSec = params.get("MaxRestorePerSec")
        self._CreateTime = params.get("CreateTime")
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CosSnapShotInfo(AbstractModel):
    r"""无

    """

    def __init__(self):
        r"""
        :param _CosBucket: cos 桶名
注意：此字段可能返回 null，表示取不到有效值。
        :type CosBucket: str
        :param _BasePath: base path
注意：此字段可能返回 null，表示取不到有效值。
        :type BasePath: str
        :param _SnapshotName: 快照名
注意：此字段可能返回 null，表示取不到有效值。
        :type SnapshotName: str
        :param _State: 状态
注意：此字段可能返回 null，表示取不到有效值。
        :type State: str
        :param _Version: 快照版本
注意：此字段可能返回 null，表示取不到有效值。
        :type Version: str
        :param _CommonIndexArr: 普通[{"DataStreamName":"ilm-history-5","Is索引信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :type CommonIndexArr: list of CommonIndexInfo
        :param _DataStreamArr: 自治索引信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :type DataStreamArr: list of DataStreamInfo
        """
        self._CosBucket = None
        self._BasePath = None
        self._SnapshotName = None
        self._State = None
        self._Version = None
        self._CommonIndexArr = None
        self._DataStreamArr = None

    @property
    def CosBucket(self):
        r"""cos 桶名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CosBucket

    @CosBucket.setter
    def CosBucket(self, CosBucket):
        self._CosBucket = CosBucket

    @property
    def BasePath(self):
        r"""base path
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BasePath

    @BasePath.setter
    def BasePath(self, BasePath):
        self._BasePath = BasePath

    @property
    def SnapshotName(self):
        r"""快照名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SnapshotName

    @SnapshotName.setter
    def SnapshotName(self, SnapshotName):
        self._SnapshotName = SnapshotName

    @property
    def State(self):
        r"""状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def Version(self):
        r"""快照版本
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def CommonIndexArr(self):
        r"""普通[{"DataStreamName":"ilm-history-5","Is索引信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CommonIndexInfo
        """
        return self._CommonIndexArr

    @CommonIndexArr.setter
    def CommonIndexArr(self, CommonIndexArr):
        self._CommonIndexArr = CommonIndexArr

    @property
    def DataStreamArr(self):
        r"""自治索引信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DataStreamInfo
        """
        return self._DataStreamArr

    @DataStreamArr.setter
    def DataStreamArr(self, DataStreamArr):
        self._DataStreamArr = DataStreamArr


    def _deserialize(self, params):
        self._CosBucket = params.get("CosBucket")
        self._BasePath = params.get("BasePath")
        self._SnapshotName = params.get("SnapshotName")
        self._State = params.get("State")
        self._Version = params.get("Version")
        if params.get("CommonIndexArr") is not None:
            self._CommonIndexArr = []
            for item in params.get("CommonIndexArr"):
                obj = CommonIndexInfo()
                obj._deserialize(item)
                self._CommonIndexArr.append(obj)
        if params.get("DataStreamArr") is not None:
            self._DataStreamArr = []
            for item in params.get("DataStreamArr"):
                obj = DataStreamInfo()
                obj._deserialize(item)
                self._DataStreamArr.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAutoBackUpStrategyRequest(AbstractModel):
    r"""CreateAutoBackUpStrategy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例名称
        :type InstanceId: str
        :param _CosBackup: 策略信息
        :type CosBackup: :class:`tencentcloud.es.v20180416.models.CosBackup`
        """
        self._InstanceId = None
        self._CosBackup = None

    @property
    def InstanceId(self):
        r"""实例名称
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def CosBackup(self):
        r"""策略信息
        :rtype: :class:`tencentcloud.es.v20180416.models.CosBackup`
        """
        return self._CosBackup

    @CosBackup.setter
    def CosBackup(self, CosBackup):
        self._CosBackup = CosBackup


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        if params.get("CosBackup") is not None:
            self._CosBackup = CosBackup()
            self._CosBackup._deserialize(params.get("CosBackup"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAutoBackUpStrategyResponse(AbstractModel):
    r"""CreateAutoBackUpStrategy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Status: true 成功; false 失败
        :type Status: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Status = None
        self._RequestId = None

    @property
    def Status(self):
        r"""true 成功; false 失败
        :rtype: bool
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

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
        self._Status = params.get("Status")
        self._RequestId = params.get("RequestId")


class CreateClusterSnapshotRequest(AbstractModel):
    r"""CreateClusterSnapshot请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例名称</p>
        :type InstanceId: str
        :param _SnapshotName: <p>快照名称</p>
        :type SnapshotName: str
        :param _Indices: <p>索引名称</p>
        :type Indices: str
        :param _EsRepositoryType: <p>0 腾讯云仓库; 1 客户仓库</p>
        :type EsRepositoryType: int
        :param _UserEsRepository: <p>客户快照仓库名称</p>
        :type UserEsRepository: str
        :param _StorageDuration: <p>快照存储周期 单位天，范围[0, INF), 如果没有设置则默认7天</p>
        :type StorageDuration: int
        :param _CosRetention: <p>备份锁定 0 不锁定; 1 锁定</p>
        :type CosRetention: int
        :param _RetainUntilDate: <p>锁定截止日期 2022-12-10T08:34:48.000Z</p>
        :type RetainUntilDate: str
        :param _RetentionGraceTime: <p>锁定宽限期,单位天</p>
        :type RetentionGraceTime: int
        :param _RemoteCos: <p>跨地域备份 0 不跨地域; 1 跨地域</p>
        :type RemoteCos: int
        :param _RemoteCosRegion: <p>跨地域备份地域名称 ap-guangzhou</p>
        :type RemoteCosRegion: str
        :param _MultiAz: <p>cos多AZ备份 0 单AZ; 1 多AZ</p>
        :type MultiAz: int
        :param _MaxSnapshotPerSec: <p>快照创建速率（单位mb）</p>
        :type MaxSnapshotPerSec: str
        """
        self._InstanceId = None
        self._SnapshotName = None
        self._Indices = None
        self._EsRepositoryType = None
        self._UserEsRepository = None
        self._StorageDuration = None
        self._CosRetention = None
        self._RetainUntilDate = None
        self._RetentionGraceTime = None
        self._RemoteCos = None
        self._RemoteCosRegion = None
        self._MultiAz = None
        self._MaxSnapshotPerSec = None

    @property
    def InstanceId(self):
        r"""<p>实例名称</p>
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
    def Indices(self):
        r"""<p>索引名称</p>
        :rtype: str
        """
        return self._Indices

    @Indices.setter
    def Indices(self, Indices):
        self._Indices = Indices

    @property
    def EsRepositoryType(self):
        r"""<p>0 腾讯云仓库; 1 客户仓库</p>
        :rtype: int
        """
        return self._EsRepositoryType

    @EsRepositoryType.setter
    def EsRepositoryType(self, EsRepositoryType):
        self._EsRepositoryType = EsRepositoryType

    @property
    def UserEsRepository(self):
        r"""<p>客户快照仓库名称</p>
        :rtype: str
        """
        return self._UserEsRepository

    @UserEsRepository.setter
    def UserEsRepository(self, UserEsRepository):
        self._UserEsRepository = UserEsRepository

    @property
    def StorageDuration(self):
        r"""<p>快照存储周期 单位天，范围[0, INF), 如果没有设置则默认7天</p>
        :rtype: int
        """
        return self._StorageDuration

    @StorageDuration.setter
    def StorageDuration(self, StorageDuration):
        self._StorageDuration = StorageDuration

    @property
    def CosRetention(self):
        r"""<p>备份锁定 0 不锁定; 1 锁定</p>
        :rtype: int
        """
        return self._CosRetention

    @CosRetention.setter
    def CosRetention(self, CosRetention):
        self._CosRetention = CosRetention

    @property
    def RetainUntilDate(self):
        r"""<p>锁定截止日期 2022-12-10T08:34:48.000Z</p>
        :rtype: str
        """
        return self._RetainUntilDate

    @RetainUntilDate.setter
    def RetainUntilDate(self, RetainUntilDate):
        self._RetainUntilDate = RetainUntilDate

    @property
    def RetentionGraceTime(self):
        r"""<p>锁定宽限期,单位天</p>
        :rtype: int
        """
        return self._RetentionGraceTime

    @RetentionGraceTime.setter
    def RetentionGraceTime(self, RetentionGraceTime):
        self._RetentionGraceTime = RetentionGraceTime

    @property
    def RemoteCos(self):
        r"""<p>跨地域备份 0 不跨地域; 1 跨地域</p>
        :rtype: int
        """
        return self._RemoteCos

    @RemoteCos.setter
    def RemoteCos(self, RemoteCos):
        self._RemoteCos = RemoteCos

    @property
    def RemoteCosRegion(self):
        r"""<p>跨地域备份地域名称 ap-guangzhou</p>
        :rtype: str
        """
        return self._RemoteCosRegion

    @RemoteCosRegion.setter
    def RemoteCosRegion(self, RemoteCosRegion):
        self._RemoteCosRegion = RemoteCosRegion

    @property
    def MultiAz(self):
        r"""<p>cos多AZ备份 0 单AZ; 1 多AZ</p>
        :rtype: int
        """
        return self._MultiAz

    @MultiAz.setter
    def MultiAz(self, MultiAz):
        self._MultiAz = MultiAz

    @property
    def MaxSnapshotPerSec(self):
        r"""<p>快照创建速率（单位mb）</p>
        :rtype: str
        """
        return self._MaxSnapshotPerSec

    @MaxSnapshotPerSec.setter
    def MaxSnapshotPerSec(self, MaxSnapshotPerSec):
        self._MaxSnapshotPerSec = MaxSnapshotPerSec


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._SnapshotName = params.get("SnapshotName")
        self._Indices = params.get("Indices")
        self._EsRepositoryType = params.get("EsRepositoryType")
        self._UserEsRepository = params.get("UserEsRepository")
        self._StorageDuration = params.get("StorageDuration")
        self._CosRetention = params.get("CosRetention")
        self._RetainUntilDate = params.get("RetainUntilDate")
        self._RetentionGraceTime = params.get("RetentionGraceTime")
        self._RemoteCos = params.get("RemoteCos")
        self._RemoteCosRegion = params.get("RemoteCosRegion")
        self._MultiAz = params.get("MultiAz")
        self._MaxSnapshotPerSec = params.get("MaxSnapshotPerSec")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateClusterSnapshotResponse(AbstractModel):
    r"""CreateClusterSnapshot返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InstanceId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""<p>实例名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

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
        self._RequestId = params.get("RequestId")


class CreateCollectorRequest(AbstractModel):
    r"""CreateCollector请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CollectorName: 采集器名称（1-50 个英文、汉字、数字、连接线-或下划线_）
        :type CollectorName: str
        :param _CollectorVersion: 采集器版本（支持"6.8.15"、"7.10.2"）
        :type CollectorVersion: str
        :param _CollectorType: 采集器类型（支持filebeat、metricbeat、heartbeat、auditbeat、packetbeat）
        :type CollectorType: str
        :param _OutputInstance: 采集器输出的ES实例信息
        :type OutputInstance: :class:`tencentcloud.es.v20180416.models.CollectorOutputInstance`
        :param _CollectorConfigs: 采集器配置
        :type CollectorConfigs: list of CollectorConfigInfo
        :param _CVMInstanceIds: 采集器下发的CVM实例ID列表
        :type CVMInstanceIds: list of str
        :param _TargetType: 采集目标类型，CVM或者TKE
        :type TargetType: str
        :param _ContainerClusterId: 容器集群ID，采集目标为TKE时必填
        :type ContainerClusterId: str
        :param _CollectorTargets: 采集器配置，采集目标为TKE时必填
        :type CollectorTargets: list of CollectorTarget
        :param _TagList: 标签信息
        :type TagList: list of TagInfo
        """
        self._CollectorName = None
        self._CollectorVersion = None
        self._CollectorType = None
        self._OutputInstance = None
        self._CollectorConfigs = None
        self._CVMInstanceIds = None
        self._TargetType = None
        self._ContainerClusterId = None
        self._CollectorTargets = None
        self._TagList = None

    @property
    def CollectorName(self):
        r"""采集器名称（1-50 个英文、汉字、数字、连接线-或下划线_）
        :rtype: str
        """
        return self._CollectorName

    @CollectorName.setter
    def CollectorName(self, CollectorName):
        self._CollectorName = CollectorName

    @property
    def CollectorVersion(self):
        r"""采集器版本（支持"6.8.15"、"7.10.2"）
        :rtype: str
        """
        return self._CollectorVersion

    @CollectorVersion.setter
    def CollectorVersion(self, CollectorVersion):
        self._CollectorVersion = CollectorVersion

    @property
    def CollectorType(self):
        r"""采集器类型（支持filebeat、metricbeat、heartbeat、auditbeat、packetbeat）
        :rtype: str
        """
        return self._CollectorType

    @CollectorType.setter
    def CollectorType(self, CollectorType):
        self._CollectorType = CollectorType

    @property
    def OutputInstance(self):
        r"""采集器输出的ES实例信息
        :rtype: :class:`tencentcloud.es.v20180416.models.CollectorOutputInstance`
        """
        return self._OutputInstance

    @OutputInstance.setter
    def OutputInstance(self, OutputInstance):
        self._OutputInstance = OutputInstance

    @property
    def CollectorConfigs(self):
        r"""采集器配置
        :rtype: list of CollectorConfigInfo
        """
        return self._CollectorConfigs

    @CollectorConfigs.setter
    def CollectorConfigs(self, CollectorConfigs):
        self._CollectorConfigs = CollectorConfigs

    @property
    def CVMInstanceIds(self):
        r"""采集器下发的CVM实例ID列表
        :rtype: list of str
        """
        return self._CVMInstanceIds

    @CVMInstanceIds.setter
    def CVMInstanceIds(self, CVMInstanceIds):
        self._CVMInstanceIds = CVMInstanceIds

    @property
    def TargetType(self):
        r"""采集目标类型，CVM或者TKE
        :rtype: str
        """
        return self._TargetType

    @TargetType.setter
    def TargetType(self, TargetType):
        self._TargetType = TargetType

    @property
    def ContainerClusterId(self):
        r"""容器集群ID，采集目标为TKE时必填
        :rtype: str
        """
        return self._ContainerClusterId

    @ContainerClusterId.setter
    def ContainerClusterId(self, ContainerClusterId):
        self._ContainerClusterId = ContainerClusterId

    @property
    def CollectorTargets(self):
        r"""采集器配置，采集目标为TKE时必填
        :rtype: list of CollectorTarget
        """
        return self._CollectorTargets

    @CollectorTargets.setter
    def CollectorTargets(self, CollectorTargets):
        self._CollectorTargets = CollectorTargets

    @property
    def TagList(self):
        r"""标签信息
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList


    def _deserialize(self, params):
        self._CollectorName = params.get("CollectorName")
        self._CollectorVersion = params.get("CollectorVersion")
        self._CollectorType = params.get("CollectorType")
        if params.get("OutputInstance") is not None:
            self._OutputInstance = CollectorOutputInstance()
            self._OutputInstance._deserialize(params.get("OutputInstance"))
        if params.get("CollectorConfigs") is not None:
            self._CollectorConfigs = []
            for item in params.get("CollectorConfigs"):
                obj = CollectorConfigInfo()
                obj._deserialize(item)
                self._CollectorConfigs.append(obj)
        self._CVMInstanceIds = params.get("CVMInstanceIds")
        self._TargetType = params.get("TargetType")
        self._ContainerClusterId = params.get("ContainerClusterId")
        if params.get("CollectorTargets") is not None:
            self._CollectorTargets = []
            for item in params.get("CollectorTargets"):
                obj = CollectorTarget()
                obj._deserialize(item)
                self._CollectorTargets.append(obj)
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateCollectorResponse(AbstractModel):
    r"""CreateCollector返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CollectorId: 采集器ID
        :type CollectorId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CollectorId = None
        self._RequestId = None

    @property
    def CollectorId(self):
        r"""采集器ID
        :rtype: str
        """
        return self._CollectorId

    @CollectorId.setter
    def CollectorId(self, CollectorId):
        self._CollectorId = CollectorId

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
        self._CollectorId = params.get("CollectorId")
        self._RequestId = params.get("RequestId")


class CreateCosMigrateToServerlessInstanceRequest(AbstractModel):
    r"""CreateCosMigrateToServerlessInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Snapshot: 快照名
        :type Snapshot: str
        :param _ServerlessId: 索引 id
        :type ServerlessId: str
        :param _CosBucket: cos 桶名
        :type CosBucket: str
        :param _BasePath: BasePath 路径
        :type BasePath: str
        :param _ClusterInstanceId: 云上集群 id
        :type ClusterInstanceId: str
        :param _CommonIndexArr: 待迁移普通索引名列表
        :type CommonIndexArr: list of str
        :param _DataStreamArr: 待迁移自治索引名列表
        :type DataStreamArr: list of str
        """
        self._Snapshot = None
        self._ServerlessId = None
        self._CosBucket = None
        self._BasePath = None
        self._ClusterInstanceId = None
        self._CommonIndexArr = None
        self._DataStreamArr = None

    @property
    def Snapshot(self):
        r"""快照名
        :rtype: str
        """
        return self._Snapshot

    @Snapshot.setter
    def Snapshot(self, Snapshot):
        self._Snapshot = Snapshot

    @property
    def ServerlessId(self):
        r"""索引 id
        :rtype: str
        """
        return self._ServerlessId

    @ServerlessId.setter
    def ServerlessId(self, ServerlessId):
        self._ServerlessId = ServerlessId

    @property
    def CosBucket(self):
        r"""cos 桶名
        :rtype: str
        """
        return self._CosBucket

    @CosBucket.setter
    def CosBucket(self, CosBucket):
        self._CosBucket = CosBucket

    @property
    def BasePath(self):
        r"""BasePath 路径
        :rtype: str
        """
        return self._BasePath

    @BasePath.setter
    def BasePath(self, BasePath):
        self._BasePath = BasePath

    @property
    def ClusterInstanceId(self):
        r"""云上集群 id
        :rtype: str
        """
        return self._ClusterInstanceId

    @ClusterInstanceId.setter
    def ClusterInstanceId(self, ClusterInstanceId):
        self._ClusterInstanceId = ClusterInstanceId

    @property
    def CommonIndexArr(self):
        r"""待迁移普通索引名列表
        :rtype: list of str
        """
        return self._CommonIndexArr

    @CommonIndexArr.setter
    def CommonIndexArr(self, CommonIndexArr):
        self._CommonIndexArr = CommonIndexArr

    @property
    def DataStreamArr(self):
        r"""待迁移自治索引名列表
        :rtype: list of str
        """
        return self._DataStreamArr

    @DataStreamArr.setter
    def DataStreamArr(self, DataStreamArr):
        self._DataStreamArr = DataStreamArr


    def _deserialize(self, params):
        self._Snapshot = params.get("Snapshot")
        self._ServerlessId = params.get("ServerlessId")
        self._CosBucket = params.get("CosBucket")
        self._BasePath = params.get("BasePath")
        self._ClusterInstanceId = params.get("ClusterInstanceId")
        self._CommonIndexArr = params.get("CommonIndexArr")
        self._DataStreamArr = params.get("DataStreamArr")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateCosMigrateToServerlessInstanceResponse(AbstractModel):
    r"""CreateCosMigrateToServerlessInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 迁移 taskid
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""迁移 taskid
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


class CreateIndexRequest(AbstractModel):
    r"""CreateIndex请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES集群ID
        :type InstanceId: str
        :param _IndexType: 创建的索引类型。auto：自治索引；normal：普通索引
        :type IndexType: str
        :param _IndexName: 创建的索引名
        :type IndexName: str
        :param _IndexMetaJson: 【必填】创建的索引元数据JSON，如mappings、settings
        :type IndexMetaJson: str
        :param _Username: 集群访问用户名
        :type Username: str
        :param _Password: 集群访问密码
        :type Password: str
        """
        self._InstanceId = None
        self._IndexType = None
        self._IndexName = None
        self._IndexMetaJson = None
        self._Username = None
        self._Password = None

    @property
    def InstanceId(self):
        r"""ES集群ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def IndexType(self):
        r"""创建的索引类型。auto：自治索引；normal：普通索引
        :rtype: str
        """
        return self._IndexType

    @IndexType.setter
    def IndexType(self, IndexType):
        self._IndexType = IndexType

    @property
    def IndexName(self):
        r"""创建的索引名
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def IndexMetaJson(self):
        r"""【必填】创建的索引元数据JSON，如mappings、settings
        :rtype: str
        """
        return self._IndexMetaJson

    @IndexMetaJson.setter
    def IndexMetaJson(self, IndexMetaJson):
        self._IndexMetaJson = IndexMetaJson

    @property
    def Username(self):
        r"""集群访问用户名
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Password(self):
        r"""集群访问密码
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._IndexType = params.get("IndexType")
        self._IndexName = params.get("IndexName")
        self._IndexMetaJson = params.get("IndexMetaJson")
        self._Username = params.get("Username")
        self._Password = params.get("Password")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateIndexResponse(AbstractModel):
    r"""CreateIndex返回参数结构体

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


class CreateInstanceRequest(AbstractModel):
    r"""CreateInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Zone: <p>可用区</p>
        :type Zone: str
        :param _EsVersion: <p>实例版本（支持&quot;5.6.4&quot;、&quot;6.4.3&quot;、&quot;6.8.2&quot;、&quot;7.5.1&quot;、&quot;7.10.1&quot;）</p>
        :type EsVersion: str
        :param _VpcId: <p>私有网络ID</p>
        :type VpcId: str
        :param _SubnetId: <p>子网ID</p>
        :type SubnetId: str
        :param _Password: <p>访问密码（密码需8到16位，至少包括两项（[a-z,A-Z],[0-9]和[-!@#$%&amp;^*+=_:;,.?]的特殊符号）</p>
        :type Password: str
        :param _InstanceName: <p>实例名称（1-50 个英文、汉字、数字、连接线-或下划线_）</p>
        :type InstanceName: str
        :param _NodeNum: <p>已废弃请使用NodeInfoList<br>节点数量（2-50个）</p>
        :type NodeNum: int
        :param _ChargeType: <p>计费类型<li>PREPAID：预付费，即包年包月</li><li>POSTPAID_BY_HOUR：按小时后付费</li>默认值POSTPAID_BY_HOUR</p>
        :type ChargeType: str
        :param _ChargePeriod: <p>包年包月购买时长（单位由参数TimeUnit决定）</p>
        :type ChargePeriod: int
        :param _RenewFlag: <p>自动续费标识<li>RENEW_FLAG_AUTO：自动续费</li><li>RENEW_FLAG_MANUAL：不自动续费，用户手动续费</li>ChargeType为PREPAID时需要设置，如不传递该参数，普通用户默认不自动续费，SVIP用户自动续费</p>
        :type RenewFlag: str
        :param _NodeType: <p>已废弃请使用NodeInfoList<br>节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :type NodeType: str
        :param _DiskType: <p>已废弃请使用NodeInfoList<br>节点磁盘类型<li>CLOUD_SSD：SSD云硬盘</li><li>CLOUD_PREMIUM：高性能云硬盘</li><li> CLOUD_HSSD：增强型SSD云硬盘</li><li> CLOUD_BSSD：通用型SSD云硬盘</li>默认值CLOUD_SSD</p>
        :type DiskType: str
        :param _DiskSize: <p>已废弃请使用NodeInfoList<br>节点磁盘容量（单位GB）</p>
        :type DiskSize: int
        :param _TimeUnit: <p>计费时长单位（ChargeType为PREPAID时需要设置，默认值为“m”，表示月，当前只支持“m”）</p>
        :type TimeUnit: str
        :param _AutoVoucher: <p>是否自动使用代金券<li>0：不自动使用</li><li>1：自动使用</li>默认值0</p>
        :type AutoVoucher: int
        :param _VoucherIds: <p>代金券ID列表（目前仅支持指定一张代金券）</p>
        :type VoucherIds: list of str
        :param _EnableDedicatedMaster: <p>已废弃请使用NodeInfoList<br>是否创建专用主节点<li>true：开启专用主节点</li><li>false：不开启专用主节点</li>默认值false</p>
        :type EnableDedicatedMaster: bool
        :param _MasterNodeNum: <p>已废弃请使用NodeInfoList<br>专用主节点个数（只支持3个和5个，EnableDedicatedMaster为true时该值必传）</p>
        :type MasterNodeNum: int
        :param _MasterNodeType: <p>已废弃请使用NodeInfoList<br>专用主节点类型（EnableDedicatedMaster为true时必传）<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :type MasterNodeType: str
        :param _MasterNodeDiskSize: <p>已废弃请使用NodeInfoList<br>专用主节点磁盘大小（单位GB，非必传，若传递则必须为50，暂不支持自定义）</p>
        :type MasterNodeDiskSize: int
        :param _ClusterNameInConf: <p>集群配置文件中的ClusterName（系统默认配置为实例ID，暂不支持自定义）</p>
        :type ClusterNameInConf: str
        :param _DeployMode: <p>集群部署方式<li>0：单可用区部署</li><li>1：多可用区部署，北京、上海、上海金融、广州、南京、香港、新加坡、法兰克福（白名单控制）</li>默认为0</p>
        :type DeployMode: int
        :param _MultiZoneInfo: <p>多可用区部署时可用区的详细信息(DeployMode为1时必传)</p>
        :type MultiZoneInfo: list of ZoneDetail
        :param _LicenseType: <p>License类型<li>oss：开源版</li><li>basic：基础版</li><li>platinum：白金版</li>默认值platinum</p>
        :type LicenseType: str
        :param _NodeInfoList: <p>节点信息列表， 用于描述集群各类节点的规格信息如节点类型，节点个数，节点规格，磁盘类型，磁盘大小等</p>
        :type NodeInfoList: list of NodeInfo
        :param _TagList: <p>节点标签信息列表</p>
        :type TagList: list of TagInfo
        :param _BasicSecurityType: <p>6.8（及以上版本）基础版是否开启xpack security认证<li>1：不开启</li><li>2：开启</li></p>
        :type BasicSecurityType: int
        :param _SceneType: <p>场景化模板类型 0：不启用 1：通用 2：日志 3：搜索</p>
        :type SceneType: int
        :param _WebNodeTypeInfo: <p>可视化节点配置</p>
        :type WebNodeTypeInfo: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        :param _Protocol: <p>创建https集群，默认是http</p>
        :type Protocol: str
        :param _OperationDuration: <p>可维护时间段</p>
        :type OperationDuration: :class:`tencentcloud.es.v20180416.models.OperationDuration`
        :param _EnableHybridStorage: <p>是否开启存算分离</p>
        :type EnableHybridStorage: bool
        :param _DiskEnhance: <p>硬盘额外性能</p>
        :type DiskEnhance: int
        :param _EnableDiagnose: <p>是否开启智能巡检</p>
        :type EnableDiagnose: bool
        :param _EnableCosBackup: <p>是否开启自动备份</p>
        :type EnableCosBackup: bool
        :param _CdcId: <p>cdcId，使用cdc子网时传递</p>
        :type CdcId: str
        :param _DisasterRecoverGroupAffinity: <p>置放群组亲和度，范围[0,10]，0表示不开启</p>
        :type DisasterRecoverGroupAffinity: int
        :param _SubProductCode: <p>子产品ID枚举值： 开源版：&quot;sp_es_io2&quot;， 基础版：&quot;sp_es_basic&quot;，白金版：&quot;sp_es_platinum&quot;，企业版：&quot;sp_es_enterprise&quot;，CDC白金版：&quot;sp_es_cdc_platinum&quot;，日志增强版：&quot;sp_es_enlogging&quot;，tsearch：&quot;sp_tsearch_io2&quot;，logstash：&quot;sp_es_logstash&quot; ，可以为空，为空的时候后台取LicenseType映射该字段</p>
        :type SubProductCode: str
        :param _ReadWriteMode: <p>读写分离模式：0-不开启，1-本地读写分离，2-远端读写分离</p>
        :type ReadWriteMode: int
        :param _EnableScheduleRecoverGroup: <p>置放群组是否开启异步任务</p>
        :type EnableScheduleRecoverGroup: bool
        :param _EnableScheduleOperationDuration: <p>置放群组开启异步任务的可维护时间段</p>
        :type EnableScheduleOperationDuration: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        :param _AutoScaleDiskInfoList: <p>自动扩盘参数列表</p>
        :type AutoScaleDiskInfoList: list of AutoScaleDiskInfo
        :param _EnableKibanaPublicAccess: <p>是否开启kibana公网访问，不传默认开启</p>
        :type EnableKibanaPublicAccess: str
        :param _AlarmPolicyIds: <p>已有的云监控告警策略 ID</p>
        :type AlarmPolicyIds: list of str
        :param _EnableLvm: <p>LVM 控制台开关，0/不开，1/显式开启</p>
        :type EnableLvm: int
        """
        self._Zone = None
        self._EsVersion = None
        self._VpcId = None
        self._SubnetId = None
        self._Password = None
        self._InstanceName = None
        self._NodeNum = None
        self._ChargeType = None
        self._ChargePeriod = None
        self._RenewFlag = None
        self._NodeType = None
        self._DiskType = None
        self._DiskSize = None
        self._TimeUnit = None
        self._AutoVoucher = None
        self._VoucherIds = None
        self._EnableDedicatedMaster = None
        self._MasterNodeNum = None
        self._MasterNodeType = None
        self._MasterNodeDiskSize = None
        self._ClusterNameInConf = None
        self._DeployMode = None
        self._MultiZoneInfo = None
        self._LicenseType = None
        self._NodeInfoList = None
        self._TagList = None
        self._BasicSecurityType = None
        self._SceneType = None
        self._WebNodeTypeInfo = None
        self._Protocol = None
        self._OperationDuration = None
        self._EnableHybridStorage = None
        self._DiskEnhance = None
        self._EnableDiagnose = None
        self._EnableCosBackup = None
        self._CdcId = None
        self._DisasterRecoverGroupAffinity = None
        self._SubProductCode = None
        self._ReadWriteMode = None
        self._EnableScheduleRecoverGroup = None
        self._EnableScheduleOperationDuration = None
        self._AutoScaleDiskInfoList = None
        self._EnableKibanaPublicAccess = None
        self._AlarmPolicyIds = None
        self._EnableLvm = None

    @property
    def Zone(self):
        r"""<p>可用区</p>
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def EsVersion(self):
        r"""<p>实例版本（支持&quot;5.6.4&quot;、&quot;6.4.3&quot;、&quot;6.8.2&quot;、&quot;7.5.1&quot;、&quot;7.10.1&quot;）</p>
        :rtype: str
        """
        return self._EsVersion

    @EsVersion.setter
    def EsVersion(self, EsVersion):
        self._EsVersion = EsVersion

    @property
    def VpcId(self):
        r"""<p>私有网络ID</p>
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""<p>子网ID</p>
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def Password(self):
        r"""<p>访问密码（密码需8到16位，至少包括两项（[a-z,A-Z],[0-9]和[-!@#$%&amp;^*+=_:;,.?]的特殊符号）</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def InstanceName(self):
        r"""<p>实例名称（1-50 个英文、汉字、数字、连接线-或下划线_）</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def NodeNum(self):
        r"""<p>已废弃请使用NodeInfoList<br>节点数量（2-50个）</p>
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def ChargeType(self):
        r"""<p>计费类型<li>PREPAID：预付费，即包年包月</li><li>POSTPAID_BY_HOUR：按小时后付费</li>默认值POSTPAID_BY_HOUR</p>
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def ChargePeriod(self):
        r"""<p>包年包月购买时长（单位由参数TimeUnit决定）</p>
        :rtype: int
        """
        return self._ChargePeriod

    @ChargePeriod.setter
    def ChargePeriod(self, ChargePeriod):
        self._ChargePeriod = ChargePeriod

    @property
    def RenewFlag(self):
        r"""<p>自动续费标识<li>RENEW_FLAG_AUTO：自动续费</li><li>RENEW_FLAG_MANUAL：不自动续费，用户手动续费</li>ChargeType为PREPAID时需要设置，如不传递该参数，普通用户默认不自动续费，SVIP用户自动续费</p>
        :rtype: str
        """
        return self._RenewFlag

    @RenewFlag.setter
    def RenewFlag(self, RenewFlag):
        self._RenewFlag = RenewFlag

    @property
    def NodeType(self):
        r"""<p>已废弃请使用NodeInfoList<br>节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def DiskType(self):
        r"""<p>已废弃请使用NodeInfoList<br>节点磁盘类型<li>CLOUD_SSD：SSD云硬盘</li><li>CLOUD_PREMIUM：高性能云硬盘</li><li> CLOUD_HSSD：增强型SSD云硬盘</li><li> CLOUD_BSSD：通用型SSD云硬盘</li>默认值CLOUD_SSD</p>
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def DiskSize(self):
        r"""<p>已废弃请使用NodeInfoList<br>节点磁盘容量（单位GB）</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def TimeUnit(self):
        r"""<p>计费时长单位（ChargeType为PREPAID时需要设置，默认值为“m”，表示月，当前只支持“m”）</p>
        :rtype: str
        """
        return self._TimeUnit

    @TimeUnit.setter
    def TimeUnit(self, TimeUnit):
        self._TimeUnit = TimeUnit

    @property
    def AutoVoucher(self):
        r"""<p>是否自动使用代金券<li>0：不自动使用</li><li>1：自动使用</li>默认值0</p>
        :rtype: int
        """
        return self._AutoVoucher

    @AutoVoucher.setter
    def AutoVoucher(self, AutoVoucher):
        self._AutoVoucher = AutoVoucher

    @property
    def VoucherIds(self):
        r"""<p>代金券ID列表（目前仅支持指定一张代金券）</p>
        :rtype: list of str
        """
        return self._VoucherIds

    @VoucherIds.setter
    def VoucherIds(self, VoucherIds):
        self._VoucherIds = VoucherIds

    @property
    def EnableDedicatedMaster(self):
        r"""<p>已废弃请使用NodeInfoList<br>是否创建专用主节点<li>true：开启专用主节点</li><li>false：不开启专用主节点</li>默认值false</p>
        :rtype: bool
        """
        return self._EnableDedicatedMaster

    @EnableDedicatedMaster.setter
    def EnableDedicatedMaster(self, EnableDedicatedMaster):
        self._EnableDedicatedMaster = EnableDedicatedMaster

    @property
    def MasterNodeNum(self):
        r"""<p>已废弃请使用NodeInfoList<br>专用主节点个数（只支持3个和5个，EnableDedicatedMaster为true时该值必传）</p>
        :rtype: int
        """
        return self._MasterNodeNum

    @MasterNodeNum.setter
    def MasterNodeNum(self, MasterNodeNum):
        self._MasterNodeNum = MasterNodeNum

    @property
    def MasterNodeType(self):
        r"""<p>已废弃请使用NodeInfoList<br>专用主节点类型（EnableDedicatedMaster为true时必传）<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :rtype: str
        """
        return self._MasterNodeType

    @MasterNodeType.setter
    def MasterNodeType(self, MasterNodeType):
        self._MasterNodeType = MasterNodeType

    @property
    def MasterNodeDiskSize(self):
        r"""<p>已废弃请使用NodeInfoList<br>专用主节点磁盘大小（单位GB，非必传，若传递则必须为50，暂不支持自定义）</p>
        :rtype: int
        """
        return self._MasterNodeDiskSize

    @MasterNodeDiskSize.setter
    def MasterNodeDiskSize(self, MasterNodeDiskSize):
        self._MasterNodeDiskSize = MasterNodeDiskSize

    @property
    def ClusterNameInConf(self):
        r"""<p>集群配置文件中的ClusterName（系统默认配置为实例ID，暂不支持自定义）</p>
        :rtype: str
        """
        return self._ClusterNameInConf

    @ClusterNameInConf.setter
    def ClusterNameInConf(self, ClusterNameInConf):
        self._ClusterNameInConf = ClusterNameInConf

    @property
    def DeployMode(self):
        r"""<p>集群部署方式<li>0：单可用区部署</li><li>1：多可用区部署，北京、上海、上海金融、广州、南京、香港、新加坡、法兰克福（白名单控制）</li>默认为0</p>
        :rtype: int
        """
        return self._DeployMode

    @DeployMode.setter
    def DeployMode(self, DeployMode):
        self._DeployMode = DeployMode

    @property
    def MultiZoneInfo(self):
        r"""<p>多可用区部署时可用区的详细信息(DeployMode为1时必传)</p>
        :rtype: list of ZoneDetail
        """
        return self._MultiZoneInfo

    @MultiZoneInfo.setter
    def MultiZoneInfo(self, MultiZoneInfo):
        self._MultiZoneInfo = MultiZoneInfo

    @property
    def LicenseType(self):
        r"""<p>License类型<li>oss：开源版</li><li>basic：基础版</li><li>platinum：白金版</li>默认值platinum</p>
        :rtype: str
        """
        return self._LicenseType

    @LicenseType.setter
    def LicenseType(self, LicenseType):
        self._LicenseType = LicenseType

    @property
    def NodeInfoList(self):
        r"""<p>节点信息列表， 用于描述集群各类节点的规格信息如节点类型，节点个数，节点规格，磁盘类型，磁盘大小等</p>
        :rtype: list of NodeInfo
        """
        return self._NodeInfoList

    @NodeInfoList.setter
    def NodeInfoList(self, NodeInfoList):
        self._NodeInfoList = NodeInfoList

    @property
    def TagList(self):
        r"""<p>节点标签信息列表</p>
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList

    @property
    def BasicSecurityType(self):
        r"""<p>6.8（及以上版本）基础版是否开启xpack security认证<li>1：不开启</li><li>2：开启</li></p>
        :rtype: int
        """
        return self._BasicSecurityType

    @BasicSecurityType.setter
    def BasicSecurityType(self, BasicSecurityType):
        self._BasicSecurityType = BasicSecurityType

    @property
    def SceneType(self):
        r"""<p>场景化模板类型 0：不启用 1：通用 2：日志 3：搜索</p>
        :rtype: int
        """
        return self._SceneType

    @SceneType.setter
    def SceneType(self, SceneType):
        self._SceneType = SceneType

    @property
    def WebNodeTypeInfo(self):
        r"""<p>可视化节点配置</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        """
        return self._WebNodeTypeInfo

    @WebNodeTypeInfo.setter
    def WebNodeTypeInfo(self, WebNodeTypeInfo):
        self._WebNodeTypeInfo = WebNodeTypeInfo

    @property
    def Protocol(self):
        r"""<p>创建https集群，默认是http</p>
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def OperationDuration(self):
        r"""<p>可维护时间段</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.OperationDuration`
        """
        return self._OperationDuration

    @OperationDuration.setter
    def OperationDuration(self, OperationDuration):
        self._OperationDuration = OperationDuration

    @property
    def EnableHybridStorage(self):
        r"""<p>是否开启存算分离</p>
        :rtype: bool
        """
        return self._EnableHybridStorage

    @EnableHybridStorage.setter
    def EnableHybridStorage(self, EnableHybridStorage):
        self._EnableHybridStorage = EnableHybridStorage

    @property
    def DiskEnhance(self):
        r"""<p>硬盘额外性能</p>
        :rtype: int
        """
        return self._DiskEnhance

    @DiskEnhance.setter
    def DiskEnhance(self, DiskEnhance):
        self._DiskEnhance = DiskEnhance

    @property
    def EnableDiagnose(self):
        r"""<p>是否开启智能巡检</p>
        :rtype: bool
        """
        return self._EnableDiagnose

    @EnableDiagnose.setter
    def EnableDiagnose(self, EnableDiagnose):
        self._EnableDiagnose = EnableDiagnose

    @property
    def EnableCosBackup(self):
        r"""<p>是否开启自动备份</p>
        :rtype: bool
        """
        return self._EnableCosBackup

    @EnableCosBackup.setter
    def EnableCosBackup(self, EnableCosBackup):
        self._EnableCosBackup = EnableCosBackup

    @property
    def CdcId(self):
        r"""<p>cdcId，使用cdc子网时传递</p>
        :rtype: str
        """
        return self._CdcId

    @CdcId.setter
    def CdcId(self, CdcId):
        self._CdcId = CdcId

    @property
    def DisasterRecoverGroupAffinity(self):
        r"""<p>置放群组亲和度，范围[0,10]，0表示不开启</p>
        :rtype: int
        """
        return self._DisasterRecoverGroupAffinity

    @DisasterRecoverGroupAffinity.setter
    def DisasterRecoverGroupAffinity(self, DisasterRecoverGroupAffinity):
        self._DisasterRecoverGroupAffinity = DisasterRecoverGroupAffinity

    @property
    def SubProductCode(self):
        r"""<p>子产品ID枚举值： 开源版：&quot;sp_es_io2&quot;， 基础版：&quot;sp_es_basic&quot;，白金版：&quot;sp_es_platinum&quot;，企业版：&quot;sp_es_enterprise&quot;，CDC白金版：&quot;sp_es_cdc_platinum&quot;，日志增强版：&quot;sp_es_enlogging&quot;，tsearch：&quot;sp_tsearch_io2&quot;，logstash：&quot;sp_es_logstash&quot; ，可以为空，为空的时候后台取LicenseType映射该字段</p>
        :rtype: str
        """
        return self._SubProductCode

    @SubProductCode.setter
    def SubProductCode(self, SubProductCode):
        self._SubProductCode = SubProductCode

    @property
    def ReadWriteMode(self):
        r"""<p>读写分离模式：0-不开启，1-本地读写分离，2-远端读写分离</p>
        :rtype: int
        """
        return self._ReadWriteMode

    @ReadWriteMode.setter
    def ReadWriteMode(self, ReadWriteMode):
        self._ReadWriteMode = ReadWriteMode

    @property
    def EnableScheduleRecoverGroup(self):
        r"""<p>置放群组是否开启异步任务</p>
        :rtype: bool
        """
        return self._EnableScheduleRecoverGroup

    @EnableScheduleRecoverGroup.setter
    def EnableScheduleRecoverGroup(self, EnableScheduleRecoverGroup):
        self._EnableScheduleRecoverGroup = EnableScheduleRecoverGroup

    @property
    def EnableScheduleOperationDuration(self):
        r"""<p>置放群组开启异步任务的可维护时间段</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        """
        return self._EnableScheduleOperationDuration

    @EnableScheduleOperationDuration.setter
    def EnableScheduleOperationDuration(self, EnableScheduleOperationDuration):
        self._EnableScheduleOperationDuration = EnableScheduleOperationDuration

    @property
    def AutoScaleDiskInfoList(self):
        r"""<p>自动扩盘参数列表</p>
        :rtype: list of AutoScaleDiskInfo
        """
        return self._AutoScaleDiskInfoList

    @AutoScaleDiskInfoList.setter
    def AutoScaleDiskInfoList(self, AutoScaleDiskInfoList):
        self._AutoScaleDiskInfoList = AutoScaleDiskInfoList

    @property
    def EnableKibanaPublicAccess(self):
        r"""<p>是否开启kibana公网访问，不传默认开启</p>
        :rtype: str
        """
        return self._EnableKibanaPublicAccess

    @EnableKibanaPublicAccess.setter
    def EnableKibanaPublicAccess(self, EnableKibanaPublicAccess):
        self._EnableKibanaPublicAccess = EnableKibanaPublicAccess

    @property
    def AlarmPolicyIds(self):
        r"""<p>已有的云监控告警策略 ID</p>
        :rtype: list of str
        """
        return self._AlarmPolicyIds

    @AlarmPolicyIds.setter
    def AlarmPolicyIds(self, AlarmPolicyIds):
        self._AlarmPolicyIds = AlarmPolicyIds

    @property
    def EnableLvm(self):
        r"""<p>LVM 控制台开关，0/不开，1/显式开启</p>
        :rtype: int
        """
        return self._EnableLvm

    @EnableLvm.setter
    def EnableLvm(self, EnableLvm):
        self._EnableLvm = EnableLvm


    def _deserialize(self, params):
        self._Zone = params.get("Zone")
        self._EsVersion = params.get("EsVersion")
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._Password = params.get("Password")
        self._InstanceName = params.get("InstanceName")
        self._NodeNum = params.get("NodeNum")
        self._ChargeType = params.get("ChargeType")
        self._ChargePeriod = params.get("ChargePeriod")
        self._RenewFlag = params.get("RenewFlag")
        self._NodeType = params.get("NodeType")
        self._DiskType = params.get("DiskType")
        self._DiskSize = params.get("DiskSize")
        self._TimeUnit = params.get("TimeUnit")
        self._AutoVoucher = params.get("AutoVoucher")
        self._VoucherIds = params.get("VoucherIds")
        self._EnableDedicatedMaster = params.get("EnableDedicatedMaster")
        self._MasterNodeNum = params.get("MasterNodeNum")
        self._MasterNodeType = params.get("MasterNodeType")
        self._MasterNodeDiskSize = params.get("MasterNodeDiskSize")
        self._ClusterNameInConf = params.get("ClusterNameInConf")
        self._DeployMode = params.get("DeployMode")
        if params.get("MultiZoneInfo") is not None:
            self._MultiZoneInfo = []
            for item in params.get("MultiZoneInfo"):
                obj = ZoneDetail()
                obj._deserialize(item)
                self._MultiZoneInfo.append(obj)
        self._LicenseType = params.get("LicenseType")
        if params.get("NodeInfoList") is not None:
            self._NodeInfoList = []
            for item in params.get("NodeInfoList"):
                obj = NodeInfo()
                obj._deserialize(item)
                self._NodeInfoList.append(obj)
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        self._BasicSecurityType = params.get("BasicSecurityType")
        self._SceneType = params.get("SceneType")
        if params.get("WebNodeTypeInfo") is not None:
            self._WebNodeTypeInfo = WebNodeTypeInfo()
            self._WebNodeTypeInfo._deserialize(params.get("WebNodeTypeInfo"))
        self._Protocol = params.get("Protocol")
        if params.get("OperationDuration") is not None:
            self._OperationDuration = OperationDuration()
            self._OperationDuration._deserialize(params.get("OperationDuration"))
        self._EnableHybridStorage = params.get("EnableHybridStorage")
        self._DiskEnhance = params.get("DiskEnhance")
        self._EnableDiagnose = params.get("EnableDiagnose")
        self._EnableCosBackup = params.get("EnableCosBackup")
        self._CdcId = params.get("CdcId")
        self._DisasterRecoverGroupAffinity = params.get("DisasterRecoverGroupAffinity")
        self._SubProductCode = params.get("SubProductCode")
        self._ReadWriteMode = params.get("ReadWriteMode")
        self._EnableScheduleRecoverGroup = params.get("EnableScheduleRecoverGroup")
        if params.get("EnableScheduleOperationDuration") is not None:
            self._EnableScheduleOperationDuration = EnableScheduleOperationDuration()
            self._EnableScheduleOperationDuration._deserialize(params.get("EnableScheduleOperationDuration"))
        if params.get("AutoScaleDiskInfoList") is not None:
            self._AutoScaleDiskInfoList = []
            for item in params.get("AutoScaleDiskInfoList"):
                obj = AutoScaleDiskInfo()
                obj._deserialize(item)
                self._AutoScaleDiskInfoList.append(obj)
        self._EnableKibanaPublicAccess = params.get("EnableKibanaPublicAccess")
        self._AlarmPolicyIds = params.get("AlarmPolicyIds")
        self._EnableLvm = params.get("EnableLvm")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateInstanceResponse(AbstractModel):
    r"""CreateInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _DealName: <p>订单号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DealName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._DealName = None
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
        r"""<p>订单号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DealName

    @DealName.setter
    def DealName(self, DealName):
        self._DealName = DealName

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
        self._RequestId = params.get("RequestId")


class CreateLogstashInstanceRequest(AbstractModel):
    r"""CreateLogstashInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceName: 实例名称（1-50 个英文、汉字、数字、连接线-或下划线_）
        :type InstanceName: str
        :param _Zone: 可用区
        :type Zone: str
        :param _LogstashVersion: 实例版本（支持"6.8.13"、"7.10.1"）
        :type LogstashVersion: str
        :param _VpcId: 私有网络ID
        :type VpcId: str
        :param _SubnetId: 子网ID
        :type SubnetId: str
        :param _NodeNum: 节点数量（2-50个）
        :type NodeNum: int
        :param _ChargeType: 计费类型<li>PREPAID：预付费，即包年包月</li><li>POSTPAID_BY_HOUR：按小时后付费</li>默认值POSTPAID_BY_HOUR
        :type ChargeType: str
        :param _ChargePeriod: 包年包月购买时长（单位由参数TimeUnit决定）
        :type ChargePeriod: int
        :param _TimeUnit: 计费时长单位（ChargeType为PREPAID时需要设置，默认值为“m”，表示月，当前只支持“m”）
        :type TimeUnit: str
        :param _AutoVoucher: 是否自动使用代金券<li>0：不自动使用</li><li>1：自动使用</li>默认值0
        :type AutoVoucher: int
        :param _VoucherIds: 代金券ID列表（目前仅支持指定一张代金券）
        :type VoucherIds: list of str
        :param _RenewFlag: 自动续费标识<li>RENEW_FLAG_AUTO：自动续费</li><li>RENEW_FLAG_MANUAL：不自动续费，用户手动续费</li>ChargeType为PREPAID时需要设置，如不传递该参数，普通用户默认不自动续费，SVIP用户自动续费
        :type RenewFlag: str
        :param _NodeType: 节点规格<li>LOGSTASH.S1.SMALL2：1核2G</li><li>LOGSTASH.S1.MEDIUM4：2核4G</li><li>LOGSTASH.S1.MEDIUM8：2核8G</li><li>LOGSTASH.S1.LARGE16：4核16G</li><li>LOGSTASH.S1.2XLARGE32：8核32G</li><li>LOGSTASH.S1.4XLARGE32：16核32G</li><li>LOGSTASH.S1.4XLARGE64：16核64G</li>
        :type NodeType: str
        :param _DiskType: 节点磁盘类型<li>CLOUD_SSD：SSD云硬盘</li><li>CLOUD_PREMIUM：高硬能云硬盘</li>默认值CLOUD_SSD
        :type DiskType: str
        :param _DiskSize: 节点磁盘容量（单位GB）
        :type DiskSize: int
        :param _LicenseType: License类型<li>oss：开源版</li><li>xpack：xpack版</li>默认值xpack
        :type LicenseType: str
        :param _TagList: 标签信息列表
        :type TagList: list of TagInfo
        :param _OperationDuration: 可维护时间段
        :type OperationDuration: :class:`tencentcloud.es.v20180416.models.OperationDuration`
        :param _MultiZoneInfo: 多可用区部署时可用区的详细信息
        :type MultiZoneInfo: list of ZoneDetail
        :param _DeployMode: 部署模式，0：单可用区、1：多可用区
        :type DeployMode: int
        """
        self._InstanceName = None
        self._Zone = None
        self._LogstashVersion = None
        self._VpcId = None
        self._SubnetId = None
        self._NodeNum = None
        self._ChargeType = None
        self._ChargePeriod = None
        self._TimeUnit = None
        self._AutoVoucher = None
        self._VoucherIds = None
        self._RenewFlag = None
        self._NodeType = None
        self._DiskType = None
        self._DiskSize = None
        self._LicenseType = None
        self._TagList = None
        self._OperationDuration = None
        self._MultiZoneInfo = None
        self._DeployMode = None

    @property
    def InstanceName(self):
        r"""实例名称（1-50 个英文、汉字、数字、连接线-或下划线_）
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def Zone(self):
        r"""可用区
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def LogstashVersion(self):
        r"""实例版本（支持"6.8.13"、"7.10.1"）
        :rtype: str
        """
        return self._LogstashVersion

    @LogstashVersion.setter
    def LogstashVersion(self, LogstashVersion):
        self._LogstashVersion = LogstashVersion

    @property
    def VpcId(self):
        r"""私有网络ID
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""子网ID
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def NodeNum(self):
        r"""节点数量（2-50个）
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def ChargeType(self):
        r"""计费类型<li>PREPAID：预付费，即包年包月</li><li>POSTPAID_BY_HOUR：按小时后付费</li>默认值POSTPAID_BY_HOUR
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def ChargePeriod(self):
        r"""包年包月购买时长（单位由参数TimeUnit决定）
        :rtype: int
        """
        return self._ChargePeriod

    @ChargePeriod.setter
    def ChargePeriod(self, ChargePeriod):
        self._ChargePeriod = ChargePeriod

    @property
    def TimeUnit(self):
        r"""计费时长单位（ChargeType为PREPAID时需要设置，默认值为“m”，表示月，当前只支持“m”）
        :rtype: str
        """
        return self._TimeUnit

    @TimeUnit.setter
    def TimeUnit(self, TimeUnit):
        self._TimeUnit = TimeUnit

    @property
    def AutoVoucher(self):
        r"""是否自动使用代金券<li>0：不自动使用</li><li>1：自动使用</li>默认值0
        :rtype: int
        """
        return self._AutoVoucher

    @AutoVoucher.setter
    def AutoVoucher(self, AutoVoucher):
        self._AutoVoucher = AutoVoucher

    @property
    def VoucherIds(self):
        r"""代金券ID列表（目前仅支持指定一张代金券）
        :rtype: list of str
        """
        return self._VoucherIds

    @VoucherIds.setter
    def VoucherIds(self, VoucherIds):
        self._VoucherIds = VoucherIds

    @property
    def RenewFlag(self):
        r"""自动续费标识<li>RENEW_FLAG_AUTO：自动续费</li><li>RENEW_FLAG_MANUAL：不自动续费，用户手动续费</li>ChargeType为PREPAID时需要设置，如不传递该参数，普通用户默认不自动续费，SVIP用户自动续费
        :rtype: str
        """
        return self._RenewFlag

    @RenewFlag.setter
    def RenewFlag(self, RenewFlag):
        self._RenewFlag = RenewFlag

    @property
    def NodeType(self):
        r"""节点规格<li>LOGSTASH.S1.SMALL2：1核2G</li><li>LOGSTASH.S1.MEDIUM4：2核4G</li><li>LOGSTASH.S1.MEDIUM8：2核8G</li><li>LOGSTASH.S1.LARGE16：4核16G</li><li>LOGSTASH.S1.2XLARGE32：8核32G</li><li>LOGSTASH.S1.4XLARGE32：16核32G</li><li>LOGSTASH.S1.4XLARGE64：16核64G</li>
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def DiskType(self):
        r"""节点磁盘类型<li>CLOUD_SSD：SSD云硬盘</li><li>CLOUD_PREMIUM：高硬能云硬盘</li>默认值CLOUD_SSD
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def DiskSize(self):
        r"""节点磁盘容量（单位GB）
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def LicenseType(self):
        r"""License类型<li>oss：开源版</li><li>xpack：xpack版</li>默认值xpack
        :rtype: str
        """
        return self._LicenseType

    @LicenseType.setter
    def LicenseType(self, LicenseType):
        self._LicenseType = LicenseType

    @property
    def TagList(self):
        r"""标签信息列表
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList

    @property
    def OperationDuration(self):
        r"""可维护时间段
        :rtype: :class:`tencentcloud.es.v20180416.models.OperationDuration`
        """
        return self._OperationDuration

    @OperationDuration.setter
    def OperationDuration(self, OperationDuration):
        self._OperationDuration = OperationDuration

    @property
    def MultiZoneInfo(self):
        r"""多可用区部署时可用区的详细信息
        :rtype: list of ZoneDetail
        """
        return self._MultiZoneInfo

    @MultiZoneInfo.setter
    def MultiZoneInfo(self, MultiZoneInfo):
        self._MultiZoneInfo = MultiZoneInfo

    @property
    def DeployMode(self):
        r"""部署模式，0：单可用区、1：多可用区
        :rtype: int
        """
        return self._DeployMode

    @DeployMode.setter
    def DeployMode(self, DeployMode):
        self._DeployMode = DeployMode


    def _deserialize(self, params):
        self._InstanceName = params.get("InstanceName")
        self._Zone = params.get("Zone")
        self._LogstashVersion = params.get("LogstashVersion")
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._NodeNum = params.get("NodeNum")
        self._ChargeType = params.get("ChargeType")
        self._ChargePeriod = params.get("ChargePeriod")
        self._TimeUnit = params.get("TimeUnit")
        self._AutoVoucher = params.get("AutoVoucher")
        self._VoucherIds = params.get("VoucherIds")
        self._RenewFlag = params.get("RenewFlag")
        self._NodeType = params.get("NodeType")
        self._DiskType = params.get("DiskType")
        self._DiskSize = params.get("DiskSize")
        self._LicenseType = params.get("LicenseType")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        if params.get("OperationDuration") is not None:
            self._OperationDuration = OperationDuration()
            self._OperationDuration._deserialize(params.get("OperationDuration"))
        if params.get("MultiZoneInfo") is not None:
            self._MultiZoneInfo = []
            for item in params.get("MultiZoneInfo"):
                obj = ZoneDetail()
                obj._deserialize(item)
                self._MultiZoneInfo.append(obj)
        self._DeployMode = params.get("DeployMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateLogstashInstanceResponse(AbstractModel):
    r"""CreateLogstashInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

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
        self._RequestId = params.get("RequestId")


class CreateServerlessInstanceRequest(AbstractModel):
    r"""CreateServerlessInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _IndexName: 索引名，需以-AppId结尾
        :type IndexName: str
        :param _Zone: 可用区
        :type Zone: str
        :param _VpcId: 私有网络ID
        :type VpcId: str
        :param _SubnetId: 子网ID
        :type SubnetId: str
        :param _IndexMetaJson: 创建的索引元数据JSON，如mappings、settings
        :type IndexMetaJson: str
        :param _SpaceId: 创建索引的空间ID
        :type SpaceId: str
        :param _Username: 创建索引的用户名
        :type Username: str
        :param _Password: 创建索引的密码
        :type Password: str
        :param _ServerlessDi: 创建数据接入
        :type ServerlessDi: :class:`tencentcloud.es.v20180416.models.ServerlessDi`
        :param _AutoGetIp: 是否自行添加白名单ip
        :type AutoGetIp: int
        :param _TagList: 标签信息
        :type TagList: list of TagInfo
        :param _KibanaWhiteIpList: kibana公网白名单
        :type KibanaWhiteIpList: list of str
        """
        self._IndexName = None
        self._Zone = None
        self._VpcId = None
        self._SubnetId = None
        self._IndexMetaJson = None
        self._SpaceId = None
        self._Username = None
        self._Password = None
        self._ServerlessDi = None
        self._AutoGetIp = None
        self._TagList = None
        self._KibanaWhiteIpList = None

    @property
    def IndexName(self):
        r"""索引名，需以-AppId结尾
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def Zone(self):
        r"""可用区
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def VpcId(self):
        r"""私有网络ID
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""子网ID
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def IndexMetaJson(self):
        r"""创建的索引元数据JSON，如mappings、settings
        :rtype: str
        """
        return self._IndexMetaJson

    @IndexMetaJson.setter
    def IndexMetaJson(self, IndexMetaJson):
        self._IndexMetaJson = IndexMetaJson

    @property
    def SpaceId(self):
        r"""创建索引的空间ID
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def Username(self):
        r"""创建索引的用户名
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Password(self):
        r"""创建索引的密码
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def ServerlessDi(self):
        r"""创建数据接入
        :rtype: :class:`tencentcloud.es.v20180416.models.ServerlessDi`
        """
        return self._ServerlessDi

    @ServerlessDi.setter
    def ServerlessDi(self, ServerlessDi):
        self._ServerlessDi = ServerlessDi

    @property
    def AutoGetIp(self):
        r"""是否自行添加白名单ip
        :rtype: int
        """
        return self._AutoGetIp

    @AutoGetIp.setter
    def AutoGetIp(self, AutoGetIp):
        self._AutoGetIp = AutoGetIp

    @property
    def TagList(self):
        r"""标签信息
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList

    @property
    def KibanaWhiteIpList(self):
        r"""kibana公网白名单
        :rtype: list of str
        """
        return self._KibanaWhiteIpList

    @KibanaWhiteIpList.setter
    def KibanaWhiteIpList(self, KibanaWhiteIpList):
        self._KibanaWhiteIpList = KibanaWhiteIpList


    def _deserialize(self, params):
        self._IndexName = params.get("IndexName")
        self._Zone = params.get("Zone")
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._IndexMetaJson = params.get("IndexMetaJson")
        self._SpaceId = params.get("SpaceId")
        self._Username = params.get("Username")
        self._Password = params.get("Password")
        if params.get("ServerlessDi") is not None:
            self._ServerlessDi = ServerlessDi()
            self._ServerlessDi._deserialize(params.get("ServerlessDi"))
        self._AutoGetIp = params.get("AutoGetIp")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        self._KibanaWhiteIpList = params.get("KibanaWhiteIpList")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateServerlessInstanceResponse(AbstractModel):
    r"""CreateServerlessInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _DealName: 订单号
注意：此字段可能返回 null，表示取不到有效值。
        :type DealName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._DealName = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def DealName(self):
        r"""订单号
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DealName

    @DealName.setter
    def DealName(self, DealName):
        self._DealName = DealName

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
        self._RequestId = params.get("RequestId")


class CreateServerlessSpaceUserRequest(AbstractModel):
    r"""CreateServerlessSpaceUser请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>空间的ID</p>
        :type SpaceId: str
        :param _Username: <p>创建索引的用户名</p>
        :type Username: str
        :param _Password: <p>创建索引的密码</p>
        :type Password: str
        :param _PrivilegeType: <p>索引权限</p>
        :type PrivilegeType: int
        :param _RoleType: <p>子用户角色类型</p><p>枚举值：</p><ul><li>0： 指定索引 / 部分索引（用户设置）</li><li>1： 所有索引（当前及未来创建的，用户设置）</li></ul>
        :type RoleType: int
        :param _IndicesScope: <p>索引名称数组</p>
        :type IndicesScope: list of str
        """
        self._SpaceId = None
        self._Username = None
        self._Password = None
        self._PrivilegeType = None
        self._RoleType = None
        self._IndicesScope = None

    @property
    def SpaceId(self):
        r"""<p>空间的ID</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def Username(self):
        r"""<p>创建索引的用户名</p>
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Password(self):
        r"""<p>创建索引的密码</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def PrivilegeType(self):
        r"""<p>索引权限</p>
        :rtype: int
        """
        return self._PrivilegeType

    @PrivilegeType.setter
    def PrivilegeType(self, PrivilegeType):
        self._PrivilegeType = PrivilegeType

    @property
    def RoleType(self):
        r"""<p>子用户角色类型</p><p>枚举值：</p><ul><li>0： 指定索引 / 部分索引（用户设置）</li><li>1： 所有索引（当前及未来创建的，用户设置）</li></ul>
        :rtype: int
        """
        return self._RoleType

    @RoleType.setter
    def RoleType(self, RoleType):
        self._RoleType = RoleType

    @property
    def IndicesScope(self):
        r"""<p>索引名称数组</p>
        :rtype: list of str
        """
        return self._IndicesScope

    @IndicesScope.setter
    def IndicesScope(self, IndicesScope):
        self._IndicesScope = IndicesScope


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._Username = params.get("Username")
        self._Password = params.get("Password")
        self._PrivilegeType = params.get("PrivilegeType")
        self._RoleType = params.get("RoleType")
        self._IndicesScope = params.get("IndicesScope")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateServerlessSpaceUserResponse(AbstractModel):
    r"""CreateServerlessSpaceUser返回参数结构体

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


class CreateServerlessSpaceV2Request(AbstractModel):
    r"""CreateServerlessSpaceV2请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VpcInfo: vpc信息
        :type VpcInfo: list of VpcInfo
        :param _SpaceName: 索引空间名
        :type SpaceName: str
        :param _Zone: 空间名称
        :type Zone: str
        :param _KibanaWhiteIpList: 白名单列表
        :type KibanaWhiteIpList: list of str
        :param _ZoneId: 空间id
        :type ZoneId: int
        :param _TagList: 标签信息
        :type TagList: list of TagInfo
        """
        self._VpcInfo = None
        self._SpaceName = None
        self._Zone = None
        self._KibanaWhiteIpList = None
        self._ZoneId = None
        self._TagList = None

    @property
    def VpcInfo(self):
        r"""vpc信息
        :rtype: list of VpcInfo
        """
        return self._VpcInfo

    @VpcInfo.setter
    def VpcInfo(self, VpcInfo):
        self._VpcInfo = VpcInfo

    @property
    def SpaceName(self):
        r"""索引空间名
        :rtype: str
        """
        return self._SpaceName

    @SpaceName.setter
    def SpaceName(self, SpaceName):
        self._SpaceName = SpaceName

    @property
    def Zone(self):
        r"""空间名称
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def KibanaWhiteIpList(self):
        r"""白名单列表
        :rtype: list of str
        """
        return self._KibanaWhiteIpList

    @KibanaWhiteIpList.setter
    def KibanaWhiteIpList(self, KibanaWhiteIpList):
        self._KibanaWhiteIpList = KibanaWhiteIpList

    @property
    def ZoneId(self):
        r"""空间id
        :rtype: int
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def TagList(self):
        r"""标签信息
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList


    def _deserialize(self, params):
        if params.get("VpcInfo") is not None:
            self._VpcInfo = []
            for item in params.get("VpcInfo"):
                obj = VpcInfo()
                obj._deserialize(item)
                self._VpcInfo.append(obj)
        self._SpaceName = params.get("SpaceName")
        self._Zone = params.get("Zone")
        self._KibanaWhiteIpList = params.get("KibanaWhiteIpList")
        self._ZoneId = params.get("ZoneId")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateServerlessSpaceV2Response(AbstractModel):
    r"""CreateServerlessSpaceV2返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: 空间ID
        :type SpaceId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SpaceId = None
        self._RequestId = None

    @property
    def SpaceId(self):
        r"""空间ID
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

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
        self._SpaceId = params.get("SpaceId")
        self._RequestId = params.get("RequestId")


class CrontabTaskInfo(AbstractModel):
    r"""forcemerge任务信息

    """

    def __init__(self):
        r"""
        :param _TaskId: forcemerge任务id
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskId: int
        :param _RegionId: 集群地域
注意：此字段可能返回 null，表示取不到有效值。
        :type RegionId: int
        :param _InstanceId: 集群id
注意：此字段可能返回 null，表示取不到有效值。
        :type InstanceId: int
        :param _TaskName: forcemerge任务名称
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskName: str
        :param _TaskType: 任务类型
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskType: str
        :param _TaskTime: 任务执行时间
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskTime: str
        :param _Target: 执行forcemerge的索引
注意：此字段可能返回 null，表示取不到有效值。
        :type Target: str
        :param _LastExecTime: 上次执行时间
注意：此字段可能返回 null，表示取不到有效值。
        :type LastExecTime: str
        :param _State: 状态
注意：此字段可能返回 null，表示取不到有效值。
        :type State: str
        :param _TaskStatus: 任务状态
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskStatus: int
        :param _CreateTime: 创建任务时间
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _UpdateTime: 任务更新时间
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        :param _TaskDetail: 任务详情
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskDetail: str
        :param _OnlyExpungeDeletes: 是否只合并有deleted标记的索引，对应ES _forcemerge API中的only_expunge_deletes参数,默认值false
注意：此字段可能返回 null，表示取不到有效值。
        :type OnlyExpungeDeletes: bool
        :param _MaxMumSegments: 最大合并Segment数量，对应ES _forcemerge API中的max_num_segments参数
注意：此字段可能返回 null，表示取不到有效值。
        :type MaxMumSegments: int
        """
        self._TaskId = None
        self._RegionId = None
        self._InstanceId = None
        self._TaskName = None
        self._TaskType = None
        self._TaskTime = None
        self._Target = None
        self._LastExecTime = None
        self._State = None
        self._TaskStatus = None
        self._CreateTime = None
        self._UpdateTime = None
        self._TaskDetail = None
        self._OnlyExpungeDeletes = None
        self._MaxMumSegments = None

    @property
    def TaskId(self):
        r"""forcemerge任务id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def RegionId(self):
        r"""集群地域
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RegionId

    @RegionId.setter
    def RegionId(self, RegionId):
        self._RegionId = RegionId

    @property
    def InstanceId(self):
        r"""集群id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def TaskName(self):
        r"""forcemerge任务名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskName

    @TaskName.setter
    def TaskName(self, TaskName):
        self._TaskName = TaskName

    @property
    def TaskType(self):
        r"""任务类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskType

    @TaskType.setter
    def TaskType(self, TaskType):
        self._TaskType = TaskType

    @property
    def TaskTime(self):
        r"""任务执行时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskTime

    @TaskTime.setter
    def TaskTime(self, TaskTime):
        self._TaskTime = TaskTime

    @property
    def Target(self):
        r"""执行forcemerge的索引
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Target

    @Target.setter
    def Target(self, Target):
        self._Target = Target

    @property
    def LastExecTime(self):
        r"""上次执行时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LastExecTime

    @LastExecTime.setter
    def LastExecTime(self, LastExecTime):
        self._LastExecTime = LastExecTime

    @property
    def State(self):
        r"""状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def TaskStatus(self):
        r"""任务状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TaskStatus

    @TaskStatus.setter
    def TaskStatus(self, TaskStatus):
        self._TaskStatus = TaskStatus

    @property
    def CreateTime(self):
        r"""创建任务时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""任务更新时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def TaskDetail(self):
        r"""任务详情
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskDetail

    @TaskDetail.setter
    def TaskDetail(self, TaskDetail):
        self._TaskDetail = TaskDetail

    @property
    def OnlyExpungeDeletes(self):
        r"""是否只合并有deleted标记的索引，对应ES _forcemerge API中的only_expunge_deletes参数,默认值false
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._OnlyExpungeDeletes

    @OnlyExpungeDeletes.setter
    def OnlyExpungeDeletes(self, OnlyExpungeDeletes):
        self._OnlyExpungeDeletes = OnlyExpungeDeletes

    @property
    def MaxMumSegments(self):
        r"""最大合并Segment数量，对应ES _forcemerge API中的max_num_segments参数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MaxMumSegments

    @MaxMumSegments.setter
    def MaxMumSegments(self, MaxMumSegments):
        self._MaxMumSegments = MaxMumSegments


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._RegionId = params.get("RegionId")
        self._InstanceId = params.get("InstanceId")
        self._TaskName = params.get("TaskName")
        self._TaskType = params.get("TaskType")
        self._TaskTime = params.get("TaskTime")
        self._Target = params.get("Target")
        self._LastExecTime = params.get("LastExecTime")
        self._State = params.get("State")
        self._TaskStatus = params.get("TaskStatus")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._TaskDetail = params.get("TaskDetail")
        self._OnlyExpungeDeletes = params.get("OnlyExpungeDeletes")
        self._MaxMumSegments = params.get("MaxMumSegments")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DataStreamInfo(AbstractModel):
    r"""自治索引信息

    """

    def __init__(self):
        r"""
        :param _DataStreamName: 自治索引名
注意：此字段可能返回 null，表示取不到有效值。
        :type DataStreamName: str
        :param _IsShardComplete: 分片状态
注意：此字段可能返回 null，表示取不到有效值。
        :type IsShardComplete: int
        """
        self._DataStreamName = None
        self._IsShardComplete = None

    @property
    def DataStreamName(self):
        r"""自治索引名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataStreamName

    @DataStreamName.setter
    def DataStreamName(self, DataStreamName):
        self._DataStreamName = DataStreamName

    @property
    def IsShardComplete(self):
        r"""分片状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsShardComplete

    @IsShardComplete.setter
    def IsShardComplete(self, IsShardComplete):
        self._IsShardComplete = IsShardComplete


    def _deserialize(self, params):
        self._DataStreamName = params.get("DataStreamName")
        self._IsShardComplete = params.get("IsShardComplete")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteAutoBackUpStrategyRequest(AbstractModel):
    r"""DeleteAutoBackUpStrategy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例名称
        :type InstanceId: str
        :param _StrategyName: 策略名称
        :type StrategyName: list of str
        """
        self._InstanceId = None
        self._StrategyName = None

    @property
    def InstanceId(self):
        r"""实例名称
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StrategyName(self):
        r"""策略名称
        :rtype: list of str
        """
        return self._StrategyName

    @StrategyName.setter
    def StrategyName(self, StrategyName):
        self._StrategyName = StrategyName


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._StrategyName = params.get("StrategyName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteAutoBackUpStrategyResponse(AbstractModel):
    r"""DeleteAutoBackUpStrategy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Status: true 成功; false 失败
        :type Status: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Status = None
        self._RequestId = None

    @property
    def Status(self):
        r"""true 成功; false 失败
        :rtype: bool
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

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
        self._Status = params.get("Status")
        self._RequestId = params.get("RequestId")


class DeleteClusterSnapshotRequest(AbstractModel):
    r"""DeleteClusterSnapshot请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群实例Id，格式：es-xxxx
        :type InstanceId: str
        :param _RepositoryName: 快照仓库名称
        :type RepositoryName: str
        :param _SnapshotName: 集群快照名称
        :type SnapshotName: str
        """
        self._InstanceId = None
        self._RepositoryName = None
        self._SnapshotName = None

    @property
    def InstanceId(self):
        r"""集群实例Id，格式：es-xxxx
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def RepositoryName(self):
        r"""快照仓库名称
        :rtype: str
        """
        return self._RepositoryName

    @RepositoryName.setter
    def RepositoryName(self, RepositoryName):
        self._RepositoryName = RepositoryName

    @property
    def SnapshotName(self):
        r"""集群快照名称
        :rtype: str
        """
        return self._SnapshotName

    @SnapshotName.setter
    def SnapshotName(self, SnapshotName):
        self._SnapshotName = SnapshotName


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._RepositoryName = params.get("RepositoryName")
        self._SnapshotName = params.get("SnapshotName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteClusterSnapshotResponse(AbstractModel):
    r"""DeleteClusterSnapshot返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群id
        :type InstanceId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""集群id
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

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
        self._RequestId = params.get("RequestId")


class DeleteIndexRequest(AbstractModel):
    r"""DeleteIndex请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>ES集群ID</p>
        :type InstanceId: str
        :param _IndexType: <p>删除的索引类型。auto：自治索引；normal：普通索引</p>
        :type IndexType: str
        :param _IndexName: <p>删除的索引名</p>
        :type IndexName: str
        :param _Username: <p>集群访问用户名</p>
        :type Username: str
        :param _Password: <p>集群访问密码</p>
        :type Password: str
        :param _BackingIndexName: <p>后备索引名</p>
        :type BackingIndexName: str
        :param _IndexPhrase: <p>索引生命阶段</p>
        :type IndexPhrase: str
        :param _IndexNames: <p>索引列表</p>
        :type IndexNames: list of str
        """
        self._InstanceId = None
        self._IndexType = None
        self._IndexName = None
        self._Username = None
        self._Password = None
        self._BackingIndexName = None
        self._IndexPhrase = None
        self._IndexNames = None

    @property
    def InstanceId(self):
        r"""<p>ES集群ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def IndexType(self):
        r"""<p>删除的索引类型。auto：自治索引；normal：普通索引</p>
        :rtype: str
        """
        return self._IndexType

    @IndexType.setter
    def IndexType(self, IndexType):
        self._IndexType = IndexType

    @property
    def IndexName(self):
        r"""<p>删除的索引名</p>
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def Username(self):
        r"""<p>集群访问用户名</p>
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Password(self):
        r"""<p>集群访问密码</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def BackingIndexName(self):
        r"""<p>后备索引名</p>
        :rtype: str
        """
        return self._BackingIndexName

    @BackingIndexName.setter
    def BackingIndexName(self, BackingIndexName):
        self._BackingIndexName = BackingIndexName

    @property
    def IndexPhrase(self):
        r"""<p>索引生命阶段</p>
        :rtype: str
        """
        return self._IndexPhrase

    @IndexPhrase.setter
    def IndexPhrase(self, IndexPhrase):
        self._IndexPhrase = IndexPhrase

    @property
    def IndexNames(self):
        r"""<p>索引列表</p>
        :rtype: list of str
        """
        return self._IndexNames

    @IndexNames.setter
    def IndexNames(self, IndexNames):
        self._IndexNames = IndexNames


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._IndexType = params.get("IndexType")
        self._IndexName = params.get("IndexName")
        self._Username = params.get("Username")
        self._Password = params.get("Password")
        self._BackingIndexName = params.get("BackingIndexName")
        self._IndexPhrase = params.get("IndexPhrase")
        self._IndexNames = params.get("IndexNames")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteIndexResponse(AbstractModel):
    r"""DeleteIndex返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>索引数量</p>
        :type TotalCount: int
        :param _SuccessCount: <p>成功数量</p>
        :type SuccessCount: int
        :param _FailedCount: <p>失败数量</p>
        :type FailedCount: int
        :param _Results: <p>无</p>
        :type Results: list of BatchIndexResult
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._SuccessCount = None
        self._FailedCount = None
        self._Results = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>索引数量</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def SuccessCount(self):
        r"""<p>成功数量</p>
        :rtype: int
        """
        return self._SuccessCount

    @SuccessCount.setter
    def SuccessCount(self, SuccessCount):
        self._SuccessCount = SuccessCount

    @property
    def FailedCount(self):
        r"""<p>失败数量</p>
        :rtype: int
        """
        return self._FailedCount

    @FailedCount.setter
    def FailedCount(self, FailedCount):
        self._FailedCount = FailedCount

    @property
    def Results(self):
        r"""<p>无</p>
        :rtype: list of BatchIndexResult
        """
        return self._Results

    @Results.setter
    def Results(self, Results):
        self._Results = Results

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
        self._SuccessCount = params.get("SuccessCount")
        self._FailedCount = params.get("FailedCount")
        if params.get("Results") is not None:
            self._Results = []
            for item in params.get("Results"):
                obj = BatchIndexResult()
                obj._deserialize(item)
                self._Results.append(obj)
        self._RequestId = params.get("RequestId")


class DeleteInstanceRequest(AbstractModel):
    r"""DeleteInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _LockEnabled: <p>回收站锁定设置，true时不可手动销毁，到预设时间后自动销毁</p><p>默认值：false</p>
        :type LockEnabled: bool
        :param _LockDuration: <p>放入回收站的锁定时间</p><p>取值范围：[1, 7]</p><p>单位：天</p><p>默认值：1</p>
        :type LockDuration: int
        """
        self._InstanceId = None
        self._LockEnabled = None
        self._LockDuration = None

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
    def LockEnabled(self):
        r"""<p>回收站锁定设置，true时不可手动销毁，到预设时间后自动销毁</p><p>默认值：false</p>
        :rtype: bool
        """
        return self._LockEnabled

    @LockEnabled.setter
    def LockEnabled(self, LockEnabled):
        self._LockEnabled = LockEnabled

    @property
    def LockDuration(self):
        r"""<p>放入回收站的锁定时间</p><p>取值范围：[1, 7]</p><p>单位：天</p><p>默认值：1</p>
        :rtype: int
        """
        return self._LockDuration

    @LockDuration.setter
    def LockDuration(self, LockDuration):
        self._LockDuration = LockDuration


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._LockEnabled = params.get("LockEnabled")
        self._LockDuration = params.get("LockDuration")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteInstanceResponse(AbstractModel):
    r"""DeleteInstance返回参数结构体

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


class DeleteLogstashInstanceRequest(AbstractModel):
    r"""DeleteLogstashInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""实例ID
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
        


class DeleteLogstashInstanceResponse(AbstractModel):
    r"""DeleteLogstashInstance返回参数结构体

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


class DeleteLogstashPipelinesRequest(AbstractModel):
    r"""DeleteLogstashPipelines请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _PipelineIds: 管道ID列表
        :type PipelineIds: list of str
        """
        self._InstanceId = None
        self._PipelineIds = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def PipelineIds(self):
        r"""管道ID列表
        :rtype: list of str
        """
        return self._PipelineIds

    @PipelineIds.setter
    def PipelineIds(self, PipelineIds):
        self._PipelineIds = PipelineIds


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._PipelineIds = params.get("PipelineIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteLogstashPipelinesResponse(AbstractModel):
    r"""DeleteLogstashPipelines返回参数结构体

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


class DeleteServerlessInstanceRequest(AbstractModel):
    r"""DeleteServerlessInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: serverless实例ID
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""serverless实例ID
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
        


class DeleteServerlessInstanceResponse(AbstractModel):
    r"""DeleteServerlessInstance返回参数结构体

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


class DeleteServerlessSpaceUserRequest(AbstractModel):
    r"""DeleteServerlessSpaceUser请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: 空间的ID
        :type SpaceId: str
        :param _Username: 创建索引的用户名
        :type Username: str
        """
        self._SpaceId = None
        self._Username = None

    @property
    def SpaceId(self):
        r"""空间的ID
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def Username(self):
        r"""创建索引的用户名
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._Username = params.get("Username")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteServerlessSpaceUserResponse(AbstractModel):
    r"""DeleteServerlessSpaceUser返回参数结构体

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


class DescribeAutoBackUpStrategyRequest(AbstractModel):
    r"""DescribeAutoBackUpStrategy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例名称
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""实例名称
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
        


class DescribeAutoBackUpStrategyResponse(AbstractModel):
    r"""DescribeAutoBackUpStrategy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CosBackupList: 策略信息
        :type CosBackupList: list of CosBackup
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CosBackupList = None
        self._RequestId = None

    @property
    def CosBackupList(self):
        r"""策略信息
        :rtype: list of CosBackup
        """
        return self._CosBackupList

    @CosBackupList.setter
    def CosBackupList(self, CosBackupList):
        self._CosBackupList = CosBackupList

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
        if params.get("CosBackupList") is not None:
            self._CosBackupList = []
            for item in params.get("CosBackupList"):
                obj = CosBackup()
                obj._deserialize(item)
                self._CosBackupList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeAutoScaleDiskInfoRequest(AbstractModel):
    r"""DescribeAutoScaleDiskInfo请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例名称
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""实例名称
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
        


class DescribeAutoScaleDiskInfoResponse(AbstractModel):
    r"""DescribeAutoScaleDiskInfo返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AutoScaleDiskInfoList: 自动扩盘参数列表
        :type AutoScaleDiskInfoList: list of AutoScaleDiskInfo
        :param _Status: 0 修改中; 1 正常
        :type Status: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AutoScaleDiskInfoList = None
        self._Status = None
        self._RequestId = None

    @property
    def AutoScaleDiskInfoList(self):
        r"""自动扩盘参数列表
        :rtype: list of AutoScaleDiskInfo
        """
        return self._AutoScaleDiskInfoList

    @AutoScaleDiskInfoList.setter
    def AutoScaleDiskInfoList(self, AutoScaleDiskInfoList):
        self._AutoScaleDiskInfoList = AutoScaleDiskInfoList

    @property
    def Status(self):
        r"""0 修改中; 1 正常
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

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
        if params.get("AutoScaleDiskInfoList") is not None:
            self._AutoScaleDiskInfoList = []
            for item in params.get("AutoScaleDiskInfoList"):
                obj = AutoScaleDiskInfo()
                obj._deserialize(item)
                self._AutoScaleDiskInfoList.append(obj)
        self._Status = params.get("Status")
        self._RequestId = params.get("RequestId")


class DescribeClusterDiskRangeRequest(AbstractModel):
    r"""DescribeClusterDiskRange请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例名称
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""实例名称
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
        


class DescribeClusterDiskRangeResponse(AbstractModel):
    r"""DescribeClusterDiskRange返回参数结构体

    """

    def __init__(self):
        r"""
        :param _NodeTypeDiskSizeRangeList: 节点磁盘大小上下限
        :type NodeTypeDiskSizeRangeList: list of NodeTypeDiskSizeRange
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._NodeTypeDiskSizeRangeList = None
        self._RequestId = None

    @property
    def NodeTypeDiskSizeRangeList(self):
        r"""节点磁盘大小上下限
        :rtype: list of NodeTypeDiskSizeRange
        """
        return self._NodeTypeDiskSizeRangeList

    @NodeTypeDiskSizeRangeList.setter
    def NodeTypeDiskSizeRangeList(self, NodeTypeDiskSizeRangeList):
        self._NodeTypeDiskSizeRangeList = NodeTypeDiskSizeRangeList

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
        if params.get("NodeTypeDiskSizeRangeList") is not None:
            self._NodeTypeDiskSizeRangeList = []
            for item in params.get("NodeTypeDiskSizeRangeList"):
                obj = NodeTypeDiskSizeRange()
                obj._deserialize(item)
                self._NodeTypeDiskSizeRangeList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeClusterSnapshotRequest(AbstractModel):
    r"""DescribeClusterSnapshot请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群实例Id，格式：es-xxxx
        :type InstanceId: str
        :param _RepositoryName: 快照仓库名称
        :type RepositoryName: str
        :param _SnapshotName: 集群快照名称
        :type SnapshotName: str
        """
        self._InstanceId = None
        self._RepositoryName = None
        self._SnapshotName = None

    @property
    def InstanceId(self):
        r"""集群实例Id，格式：es-xxxx
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def RepositoryName(self):
        r"""快照仓库名称
        :rtype: str
        """
        return self._RepositoryName

    @RepositoryName.setter
    def RepositoryName(self, RepositoryName):
        self._RepositoryName = RepositoryName

    @property
    def SnapshotName(self):
        r"""集群快照名称
        :rtype: str
        """
        return self._SnapshotName

    @SnapshotName.setter
    def SnapshotName(self, SnapshotName):
        self._SnapshotName = SnapshotName


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._RepositoryName = params.get("RepositoryName")
        self._SnapshotName = params.get("SnapshotName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeClusterSnapshotResponse(AbstractModel):
    r"""DescribeClusterSnapshot返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群实例Id，格式：es-xxxx
        :type InstanceId: str
        :param _Snapshots: 快照备份详情列表
        :type Snapshots: list of Snapshots
        :param _RepositoryName: 快照仓库名称
        :type RepositoryName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._Snapshots = None
        self._RepositoryName = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""集群实例Id，格式：es-xxxx
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Snapshots(self):
        r"""快照备份详情列表
        :rtype: list of Snapshots
        """
        return self._Snapshots

    @Snapshots.setter
    def Snapshots(self, Snapshots):
        self._Snapshots = Snapshots

    @property
    def RepositoryName(self):
        r"""快照仓库名称
        :rtype: str
        """
        return self._RepositoryName

    @RepositoryName.setter
    def RepositoryName(self, RepositoryName):
        self._RepositoryName = RepositoryName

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
        if params.get("Snapshots") is not None:
            self._Snapshots = []
            for item in params.get("Snapshots"):
                obj = Snapshots()
                obj._deserialize(item)
                self._Snapshots.append(obj)
        self._RepositoryName = params.get("RepositoryName")
        self._RequestId = params.get("RequestId")


class DescribeCosBackupStrategyViewsRequest(AbstractModel):
    r"""DescribeCosBackupStrategyViews请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>集群实例ID</p>
        :type InstanceId: list of str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""<p>集群实例ID</p>
        :rtype: list of str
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
        


class DescribeCosBackupStrategyViewsResponse(AbstractModel):
    r"""DescribeCosBackupStrategyViews返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CosBackupList: <p>自动备份策略列表</p>
        :type CosBackupList: list of CosBackup
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CosBackupList = None
        self._RequestId = None

    @property
    def CosBackupList(self):
        r"""<p>自动备份策略列表</p>
        :rtype: list of CosBackup
        """
        return self._CosBackupList

    @CosBackupList.setter
    def CosBackupList(self, CosBackupList):
        self._CosBackupList = CosBackupList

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
        if params.get("CosBackupList") is not None:
            self._CosBackupList = []
            for item in params.get("CosBackupList"):
                obj = CosBackup()
                obj._deserialize(item)
                self._CosBackupList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeDiagnoseRequest(AbstractModel):
    r"""DescribeDiagnose请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES实例ID
        :type InstanceId: str
        :param _Date: 报告日期，格式20210301
        :type Date: str
        :param _Limit: 报告返回份数
        :type Limit: int
        """
        self._InstanceId = None
        self._Date = None
        self._Limit = None

    @property
    def InstanceId(self):
        r"""ES实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Date(self):
        r"""报告日期，格式20210301
        :rtype: str
        """
        return self._Date

    @Date.setter
    def Date(self, Date):
        self._Date = Date

    @property
    def Limit(self):
        r"""报告返回份数
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Date = params.get("Date")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDiagnoseResponse(AbstractModel):
    r"""DescribeDiagnose返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Total: 诊断报告个数
        :type Total: int
        :param _DiagnoseResults: 诊断报告列表
        :type DiagnoseResults: list of DiagnoseResult
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Total = None
        self._DiagnoseResults = None
        self._RequestId = None

    @property
    def Total(self):
        r"""诊断报告个数
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def DiagnoseResults(self):
        r"""诊断报告列表
        :rtype: list of DiagnoseResult
        """
        return self._DiagnoseResults

    @DiagnoseResults.setter
    def DiagnoseResults(self, DiagnoseResults):
        self._DiagnoseResults = DiagnoseResults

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
        self._Total = params.get("Total")
        if params.get("DiagnoseResults") is not None:
            self._DiagnoseResults = []
            for item in params.get("DiagnoseResults"):
                obj = DiagnoseResult()
                obj._deserialize(item)
                self._DiagnoseResults.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeEsInstanceEventListsRequest(AbstractModel):
    r"""DescribeEsInstanceEventLists请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Limit: 返回数量，默认为20，最大值为100。
        :type Limit: int
        :param _Offset: 偏移量，默认为0。
        :type Offset: int
        :param _StartTime: 起始时间, e.g. "2019-03-07 16:30:39"
        :type StartTime: str
        :param _EndTime: 结束时间, e.g. "2019-03-30 20:18:03"
        :type EndTime: str
        :param _InstanceIds: 集群id，非必填，查询集群相关的事件
        :type InstanceIds: list of str
        :param _EventTypes: 查询的类型，包括：硬件异常、用户变更和智能运维等，默认查询所有。1：硬件异常；2：用户变更；3：智能运维
        :type EventTypes: list of int
        :param _EventStatus: 事件状态
        :type EventStatus: list of int
        """
        self._Limit = None
        self._Offset = None
        self._StartTime = None
        self._EndTime = None
        self._InstanceIds = None
        self._EventTypes = None
        self._EventStatus = None

    @property
    def Limit(self):
        r"""返回数量，默认为20，最大值为100。
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""偏移量，默认为0。
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def StartTime(self):
        r"""起始时间, e.g. "2019-03-07 16:30:39"
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""结束时间, e.g. "2019-03-30 20:18:03"
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def InstanceIds(self):
        r"""集群id，非必填，查询集群相关的事件
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds

    @property
    def EventTypes(self):
        r"""查询的类型，包括：硬件异常、用户变更和智能运维等，默认查询所有。1：硬件异常；2：用户变更；3：智能运维
        :rtype: list of int
        """
        return self._EventTypes

    @EventTypes.setter
    def EventTypes(self, EventTypes):
        self._EventTypes = EventTypes

    @property
    def EventStatus(self):
        r"""事件状态
        :rtype: list of int
        """
        return self._EventStatus

    @EventStatus.setter
    def EventStatus(self, EventStatus):
        self._EventStatus = EventStatus


    def _deserialize(self, params):
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._InstanceIds = params.get("InstanceIds")
        self._EventTypes = params.get("EventTypes")
        self._EventStatus = params.get("EventStatus")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEsInstanceEventListsResponse(AbstractModel):
    r"""DescribeEsInstanceEventLists返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 事件中心记录总数
        :type TotalCount: int
        :param _EventDataInfoList: 事件中心记录信息
注意：此字段可能返回 null，表示取不到有效值。
        :type EventDataInfoList: list of EventDataInfoOverview
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._EventDataInfoList = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""事件中心记录总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def EventDataInfoList(self):
        r"""事件中心记录信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of EventDataInfoOverview
        """
        return self._EventDataInfoList

    @EventDataInfoList.setter
    def EventDataInfoList(self, EventDataInfoList):
        self._EventDataInfoList = EventDataInfoList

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
        if params.get("EventDataInfoList") is not None:
            self._EventDataInfoList = []
            for item in params.get("EventDataInfoList"):
                obj = EventDataInfoOverview()
                obj._deserialize(item)
                self._EventDataInfoList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeEventDataDetailRequest(AbstractModel):
    r"""DescribeEventDataDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES集群Id
        :type InstanceId: str
        :param _EventType: 事件类型,1：硬件异常；2：用户变更；3：智能运维
        :type EventType: int
        :param _EventTaskId: 异常事件任务id
        :type EventTaskId: int
        """
        self._InstanceId = None
        self._EventType = None
        self._EventTaskId = None

    @property
    def InstanceId(self):
        r"""ES集群Id
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def EventType(self):
        r"""事件类型,1：硬件异常；2：用户变更；3：智能运维
        :rtype: int
        """
        return self._EventType

    @EventType.setter
    def EventType(self, EventType):
        self._EventType = EventType

    @property
    def EventTaskId(self):
        r"""异常事件任务id
        :rtype: int
        """
        return self._EventTaskId

    @EventTaskId.setter
    def EventTaskId(self, EventTaskId):
        self._EventTaskId = EventTaskId


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._EventType = params.get("EventType")
        self._EventTaskId = params.get("EventTaskId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEventDataDetailResponse(AbstractModel):
    r"""DescribeEventDataDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EventDataDetail: 异常事件详情
        :type EventDataDetail: :class:`tencentcloud.es.v20180416.models.EventDataDetail`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EventDataDetail = None
        self._RequestId = None

    @property
    def EventDataDetail(self):
        r"""异常事件详情
        :rtype: :class:`tencentcloud.es.v20180416.models.EventDataDetail`
        """
        return self._EventDataDetail

    @EventDataDetail.setter
    def EventDataDetail(self, EventDataDetail):
        self._EventDataDetail = EventDataDetail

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
        if params.get("EventDataDetail") is not None:
            self._EventDataDetail = EventDataDetail()
            self._EventDataDetail._deserialize(params.get("EventDataDetail"))
        self._RequestId = params.get("RequestId")


class DescribeEventInfoListRequest(AbstractModel):
    r"""DescribeEventInfoList请求参数结构体

    """


class DescribeEventInfoListResponse(AbstractModel):
    r"""DescribeEventInfoList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EventTypeInfoList: <p>事件类型详情</p>
        :type EventTypeInfoList: list of EventTypeInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EventTypeInfoList = None
        self._RequestId = None

    @property
    def EventTypeInfoList(self):
        r"""<p>事件类型详情</p>
        :rtype: list of EventTypeInfo
        """
        return self._EventTypeInfoList

    @EventTypeInfoList.setter
    def EventTypeInfoList(self, EventTypeInfoList):
        self._EventTypeInfoList = EventTypeInfoList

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
        if params.get("EventTypeInfoList") is not None:
            self._EventTypeInfoList = []
            for item in params.get("EventTypeInfoList"):
                obj = EventTypeInfo()
                obj._deserialize(item)
                self._EventTypeInfoList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeForceMergeTaskRequest(AbstractModel):
    r"""DescribeForceMergeTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群实例ID
        :type InstanceId: str
        :param _Offset: 分页页数
        :type Offset: int
        :param _Limit: 每页展示记录条数
        :type Limit: int
        """
        self._InstanceId = None
        self._Offset = None
        self._Limit = None

    @property
    def InstanceId(self):
        r"""集群实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Offset(self):
        r"""分页页数
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""每页展示记录条数
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeForceMergeTaskResponse(AbstractModel):
    r"""DescribeForceMergeTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CrontabTaskInfo: 新增的forcemerge任务列表
Uin

        :type CrontabTaskInfo: list of CrontabTaskInfo
        :param _TotalCount: 记录总条数
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CrontabTaskInfo = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def CrontabTaskInfo(self):
        r"""新增的forcemerge任务列表
Uin

        :rtype: list of CrontabTaskInfo
        """
        return self._CrontabTaskInfo

    @CrontabTaskInfo.setter
    def CrontabTaskInfo(self, CrontabTaskInfo):
        self._CrontabTaskInfo = CrontabTaskInfo

    @property
    def TotalCount(self):
        r"""记录总条数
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
        if params.get("CrontabTaskInfo") is not None:
            self._CrontabTaskInfo = []
            for item in params.get("CrontabTaskInfo"):
                obj = CrontabTaskInfo()
                obj._deserialize(item)
                self._CrontabTaskInfo.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeIndexListRequest(AbstractModel):
    r"""DescribeIndexList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _IndexType: <p>索引类型。auto：自治索引；normal：普通索引</p>
        :type IndexType: str
        :param _InstanceId: <p>ES集群ID</p>
        :type InstanceId: str
        :param _IndexName: <p>索引名，若填空则获取所有索引</p>
        :type IndexName: str
        :param _Username: <p>集群访问用户名</p>
        :type Username: str
        :param _Password: <p>集群访问密码</p>
        :type Password: str
        :param _Offset: <p>分页起始位置</p>
        :type Offset: int
        :param _Limit: <p>一页展示数量</p>
        :type Limit: int
        :param _OrderBy: <p>排序字段，支持索引名：IndexName、索引存储量：IndexStorage、索引创建时间：IndexCreateTime</p>
        :type OrderBy: str
        :param _IndexStatusList: <p>过滤索引状态</p>
        :type IndexStatusList: list of str
        :param _Order: <p>排序顺序，支持asc、desc，默认为desc 数据格式&quot;asc&quot;,&quot;desc&quot;</p>
        :type Order: str
        :param _FilterIndexNames: <p>索引名称过滤列表。仅返回列表中指定的索引，常用于事件中心跳转时筛选受影响的索引；不填返回全部索引。单次最多支持100个索引名称。</p>
        :type FilterIndexNames: list of str
        """
        self._IndexType = None
        self._InstanceId = None
        self._IndexName = None
        self._Username = None
        self._Password = None
        self._Offset = None
        self._Limit = None
        self._OrderBy = None
        self._IndexStatusList = None
        self._Order = None
        self._FilterIndexNames = None

    @property
    def IndexType(self):
        r"""<p>索引类型。auto：自治索引；normal：普通索引</p>
        :rtype: str
        """
        return self._IndexType

    @IndexType.setter
    def IndexType(self, IndexType):
        self._IndexType = IndexType

    @property
    def InstanceId(self):
        r"""<p>ES集群ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def IndexName(self):
        r"""<p>索引名，若填空则获取所有索引</p>
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def Username(self):
        r"""<p>集群访问用户名</p>
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Password(self):
        r"""<p>集群访问密码</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def Offset(self):
        r"""<p>分页起始位置</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>一页展示数量</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderBy(self):
        r"""<p>排序字段，支持索引名：IndexName、索引存储量：IndexStorage、索引创建时间：IndexCreateTime</p>
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def IndexStatusList(self):
        r"""<p>过滤索引状态</p>
        :rtype: list of str
        """
        return self._IndexStatusList

    @IndexStatusList.setter
    def IndexStatusList(self, IndexStatusList):
        self._IndexStatusList = IndexStatusList

    @property
    def Order(self):
        r"""<p>排序顺序，支持asc、desc，默认为desc 数据格式&quot;asc&quot;,&quot;desc&quot;</p>
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order

    @property
    def FilterIndexNames(self):
        r"""<p>索引名称过滤列表。仅返回列表中指定的索引，常用于事件中心跳转时筛选受影响的索引；不填返回全部索引。单次最多支持100个索引名称。</p>
        :rtype: list of str
        """
        return self._FilterIndexNames

    @FilterIndexNames.setter
    def FilterIndexNames(self, FilterIndexNames):
        self._FilterIndexNames = FilterIndexNames


    def _deserialize(self, params):
        self._IndexType = params.get("IndexType")
        self._InstanceId = params.get("InstanceId")
        self._IndexName = params.get("IndexName")
        self._Username = params.get("Username")
        self._Password = params.get("Password")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderBy = params.get("OrderBy")
        self._IndexStatusList = params.get("IndexStatusList")
        self._Order = params.get("Order")
        self._FilterIndexNames = params.get("FilterIndexNames")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeIndexListResponse(AbstractModel):
    r"""DescribeIndexList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _IndexMetaFields: <p>索引元数据字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexMetaFields: list of IndexMetaField
        :param _TotalCount: <p>查询总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._IndexMetaFields = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def IndexMetaFields(self):
        r"""<p>索引元数据字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of IndexMetaField
        """
        return self._IndexMetaFields

    @IndexMetaFields.setter
    def IndexMetaFields(self, IndexMetaFields):
        self._IndexMetaFields = IndexMetaFields

    @property
    def TotalCount(self):
        r"""<p>查询总数</p>
注意：此字段可能返回 null，表示取不到有效值。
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
        if params.get("IndexMetaFields") is not None:
            self._IndexMetaFields = []
            for item in params.get("IndexMetaFields"):
                obj = IndexMetaField()
                obj._deserialize(item)
                self._IndexMetaFields.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeIndexMetaRequest(AbstractModel):
    r"""DescribeIndexMeta请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES集群ID
        :type InstanceId: str
        :param _IndexType: 索引类型。auto：自治索引；normal：普通索引
        :type IndexType: str
        :param _IndexName: 索引名，若填空则获取所有索引
        :type IndexName: str
        :param _Username: 集群访问用户名
        :type Username: str
        :param _Password: 集群访问密码
        :type Password: str
        """
        self._InstanceId = None
        self._IndexType = None
        self._IndexName = None
        self._Username = None
        self._Password = None

    @property
    def InstanceId(self):
        r"""ES集群ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def IndexType(self):
        r"""索引类型。auto：自治索引；normal：普通索引
        :rtype: str
        """
        return self._IndexType

    @IndexType.setter
    def IndexType(self, IndexType):
        self._IndexType = IndexType

    @property
    def IndexName(self):
        r"""索引名，若填空则获取所有索引
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def Username(self):
        r"""集群访问用户名
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Password(self):
        r"""集群访问密码
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._IndexType = params.get("IndexType")
        self._IndexName = params.get("IndexName")
        self._Username = params.get("Username")
        self._Password = params.get("Password")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeIndexMetaResponse(AbstractModel):
    r"""DescribeIndexMeta返回参数结构体

    """

    def __init__(self):
        r"""
        :param _IndexMetaField: 索引元数据字段
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexMetaField: :class:`tencentcloud.es.v20180416.models.IndexMetaField`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._IndexMetaField = None
        self._RequestId = None

    @property
    def IndexMetaField(self):
        r"""索引元数据字段
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.IndexMetaField`
        """
        return self._IndexMetaField

    @IndexMetaField.setter
    def IndexMetaField(self, IndexMetaField):
        self._IndexMetaField = IndexMetaField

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
        if params.get("IndexMetaField") is not None:
            self._IndexMetaField = IndexMetaField()
            self._IndexMetaField._deserialize(params.get("IndexMetaField"))
        self._RequestId = params.get("RequestId")


class DescribeInstanceLogsRequest(AbstractModel):
    r"""DescribeInstanceLogs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群实例ID
        :type InstanceId: str
        :param _LogType: 日志类型，默认值为1
<li>1, 主日志</li>
<li>2, 搜索慢日志</li>
<li>3, 索引慢日志</li>
<li>4, GC日志</li>
        :type LogType: int
        :param _SearchKey: 搜索词，支持LUCENE语法，如 level:WARN、ip:1.1.1.1、message:test-index等
        :type SearchKey: str
        :param _StartTime: 日志开始时间，格式为YYYY-MM-DD HH:MM:SS, 如2019-01-22 20:15:53
        :type StartTime: str
        :param _EndTime: 日志结束时间，格式为YYYY-MM-DD HH:MM:SS, 如2019-01-22 20:15:53
        :type EndTime: str
        :param _Offset: 分页起始值, 默认值为0
        :type Offset: int
        :param _Limit: 分页大小，默认值为100，最大值100
        :type Limit: int
        :param _OrderByType: 时间排序方式，默认值为0
<li>0, 降序</li>
<li>1, 升序</li>
        :type OrderByType: int
        :param _LogLevels: 日志级别
        :type LogLevels: list of str
        :param _NodeIds: 节点ID
        :type NodeIds: list of str
        :param _IndexName: 慢日志索引名
        :type IndexName: str
        :param _ShardId: 慢日志索引分片
        :type ShardId: str
        :param _QueryCost: 慢日志查询耗时
        :type QueryCost: int
        """
        self._InstanceId = None
        self._LogType = None
        self._SearchKey = None
        self._StartTime = None
        self._EndTime = None
        self._Offset = None
        self._Limit = None
        self._OrderByType = None
        self._LogLevels = None
        self._NodeIds = None
        self._IndexName = None
        self._ShardId = None
        self._QueryCost = None

    @property
    def InstanceId(self):
        r"""集群实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def LogType(self):
        r"""日志类型，默认值为1
<li>1, 主日志</li>
<li>2, 搜索慢日志</li>
<li>3, 索引慢日志</li>
<li>4, GC日志</li>
        :rtype: int
        """
        return self._LogType

    @LogType.setter
    def LogType(self, LogType):
        self._LogType = LogType

    @property
    def SearchKey(self):
        r"""搜索词，支持LUCENE语法，如 level:WARN、ip:1.1.1.1、message:test-index等
        :rtype: str
        """
        return self._SearchKey

    @SearchKey.setter
    def SearchKey(self, SearchKey):
        self._SearchKey = SearchKey

    @property
    def StartTime(self):
        r"""日志开始时间，格式为YYYY-MM-DD HH:MM:SS, 如2019-01-22 20:15:53
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""日志结束时间，格式为YYYY-MM-DD HH:MM:SS, 如2019-01-22 20:15:53
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Offset(self):
        r"""分页起始值, 默认值为0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页大小，默认值为100，最大值100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderByType(self):
        r"""时间排序方式，默认值为0
<li>0, 降序</li>
<li>1, 升序</li>
        :rtype: int
        """
        return self._OrderByType

    @OrderByType.setter
    def OrderByType(self, OrderByType):
        self._OrderByType = OrderByType

    @property
    def LogLevels(self):
        r"""日志级别
        :rtype: list of str
        """
        return self._LogLevels

    @LogLevels.setter
    def LogLevels(self, LogLevels):
        self._LogLevels = LogLevels

    @property
    def NodeIds(self):
        r"""节点ID
        :rtype: list of str
        """
        return self._NodeIds

    @NodeIds.setter
    def NodeIds(self, NodeIds):
        self._NodeIds = NodeIds

    @property
    def IndexName(self):
        r"""慢日志索引名
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def ShardId(self):
        r"""慢日志索引分片
        :rtype: str
        """
        return self._ShardId

    @ShardId.setter
    def ShardId(self, ShardId):
        self._ShardId = ShardId

    @property
    def QueryCost(self):
        r"""慢日志查询耗时
        :rtype: int
        """
        return self._QueryCost

    @QueryCost.setter
    def QueryCost(self, QueryCost):
        self._QueryCost = QueryCost


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._LogType = params.get("LogType")
        self._SearchKey = params.get("SearchKey")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderByType = params.get("OrderByType")
        self._LogLevels = params.get("LogLevels")
        self._NodeIds = params.get("NodeIds")
        self._IndexName = params.get("IndexName")
        self._ShardId = params.get("ShardId")
        self._QueryCost = params.get("QueryCost")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstanceLogsResponse(AbstractModel):
    r"""DescribeInstanceLogs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 返回的日志条数
        :type TotalCount: int
        :param _InstanceLogList: 日志详细信息列表
        :type InstanceLogList: list of InstanceLog
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._InstanceLogList = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""返回的日志条数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def InstanceLogList(self):
        r"""日志详细信息列表
        :rtype: list of InstanceLog
        """
        return self._InstanceLogList

    @InstanceLogList.setter
    def InstanceLogList(self, InstanceLogList):
        self._InstanceLogList = InstanceLogList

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
        if params.get("InstanceLogList") is not None:
            self._InstanceLogList = []
            for item in params.get("InstanceLogList"):
                obj = InstanceLog()
                obj._deserialize(item)
                self._InstanceLogList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeInstanceOperationsRequest(AbstractModel):
    r"""DescribeInstanceOperations请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群实例ID
        :type InstanceId: str
        :param _StartTime: 起始时间, e.g. "2019-03-07 16:30:39"
        :type StartTime: str
        :param _EndTime: 结束时间, e.g. "2019-03-30 20:18:03"
        :type EndTime: str
        :param _Offset: 分页起始值
        :type Offset: int
        :param _Limit: 分页大小
        :type Limit: int
        """
        self._InstanceId = None
        self._StartTime = None
        self._EndTime = None
        self._Offset = None
        self._Limit = None

    @property
    def InstanceId(self):
        r"""集群实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StartTime(self):
        r"""起始时间, e.g. "2019-03-07 16:30:39"
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""结束时间, e.g. "2019-03-30 20:18:03"
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Offset(self):
        r"""分页起始值
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页大小
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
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
        


class DescribeInstanceOperationsResponse(AbstractModel):
    r"""DescribeInstanceOperations返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 操作记录总数
        :type TotalCount: int
        :param _Operations: 操作记录
        :type Operations: list of Operation
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Operations = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""操作记录总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Operations(self):
        r"""操作记录
        :rtype: list of Operation
        """
        return self._Operations

    @Operations.setter
    def Operations(self, Operations):
        self._Operations = Operations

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
        if params.get("Operations") is not None:
            self._Operations = []
            for item in params.get("Operations"):
                obj = Operation()
                obj._deserialize(item)
                self._Operations.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeInstancePluginInfo(AbstractModel):
    r"""插件信息

    """

    def __init__(self):
        r"""
        :param _PluginName: 插件名
        :type PluginName: str
        :param _PluginVersion: 插件版本
        :type PluginVersion: str
        :param _PluginDesc: 插件描述
        :type PluginDesc: str
        :param _Status: 插件状态：-2 已卸载 -1 卸载中 0 安装中 1 已安装
        :type Status: int
        :param _Removable: 插件是否可卸载
        :type Removable: bool
        :param _PluginType: 0：系统插件
        :type PluginType: int
        :param _PluginUpdateTime: 插件变更时间
        :type PluginUpdateTime: str
        """
        self._PluginName = None
        self._PluginVersion = None
        self._PluginDesc = None
        self._Status = None
        self._Removable = None
        self._PluginType = None
        self._PluginUpdateTime = None

    @property
    def PluginName(self):
        r"""插件名
        :rtype: str
        """
        return self._PluginName

    @PluginName.setter
    def PluginName(self, PluginName):
        self._PluginName = PluginName

    @property
    def PluginVersion(self):
        r"""插件版本
        :rtype: str
        """
        return self._PluginVersion

    @PluginVersion.setter
    def PluginVersion(self, PluginVersion):
        self._PluginVersion = PluginVersion

    @property
    def PluginDesc(self):
        r"""插件描述
        :rtype: str
        """
        return self._PluginDesc

    @PluginDesc.setter
    def PluginDesc(self, PluginDesc):
        self._PluginDesc = PluginDesc

    @property
    def Status(self):
        r"""插件状态：-2 已卸载 -1 卸载中 0 安装中 1 已安装
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Removable(self):
        r"""插件是否可卸载
        :rtype: bool
        """
        return self._Removable

    @Removable.setter
    def Removable(self, Removable):
        self._Removable = Removable

    @property
    def PluginType(self):
        r"""0：系统插件
        :rtype: int
        """
        return self._PluginType

    @PluginType.setter
    def PluginType(self, PluginType):
        self._PluginType = PluginType

    @property
    def PluginUpdateTime(self):
        r"""插件变更时间
        :rtype: str
        """
        return self._PluginUpdateTime

    @PluginUpdateTime.setter
    def PluginUpdateTime(self, PluginUpdateTime):
        self._PluginUpdateTime = PluginUpdateTime


    def _deserialize(self, params):
        self._PluginName = params.get("PluginName")
        self._PluginVersion = params.get("PluginVersion")
        self._PluginDesc = params.get("PluginDesc")
        self._Status = params.get("Status")
        self._Removable = params.get("Removable")
        self._PluginType = params.get("PluginType")
        self._PluginUpdateTime = params.get("PluginUpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstancePluginListRequest(AbstractModel):
    r"""DescribeInstancePluginList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _Offset: 分页起始值, 默认值0
        :type Offset: int
        :param _Limit: 分页大小，默认值10
        :type Limit: int
        :param _OrderBy: 排序字段<li>1：插件名 pluginName</li>
        :type OrderBy: str
        :param _OrderByType: 排序方式<li>0：升序 asc</li><li>1：降序 desc</li>
        :type OrderByType: str
        :param _PluginType: 0：系统插件
        :type PluginType: int
        """
        self._InstanceId = None
        self._Offset = None
        self._Limit = None
        self._OrderBy = None
        self._OrderByType = None
        self._PluginType = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Offset(self):
        r"""分页起始值, 默认值0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页大小，默认值10
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderBy(self):
        r"""排序字段<li>1：插件名 pluginName</li>
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def OrderByType(self):
        r"""排序方式<li>0：升序 asc</li><li>1：降序 desc</li>
        :rtype: str
        """
        return self._OrderByType

    @OrderByType.setter
    def OrderByType(self, OrderByType):
        self._OrderByType = OrderByType

    @property
    def PluginType(self):
        r"""0：系统插件
        :rtype: int
        """
        return self._PluginType

    @PluginType.setter
    def PluginType(self, PluginType):
        self._PluginType = PluginType


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderBy = params.get("OrderBy")
        self._OrderByType = params.get("OrderByType")
        self._PluginType = params.get("PluginType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstancePluginListResponse(AbstractModel):
    r"""DescribeInstancePluginList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 返回的插件个数
        :type TotalCount: int
        :param _PluginList: 插件信息列表
        :type PluginList: list of DescribeInstancePluginInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._PluginList = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""返回的插件个数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def PluginList(self):
        r"""插件信息列表
        :rtype: list of DescribeInstancePluginInfo
        """
        return self._PluginList

    @PluginList.setter
    def PluginList(self, PluginList):
        self._PluginList = PluginList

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
        if params.get("PluginList") is not None:
            self._PluginList = []
            for item in params.get("PluginList"):
                obj = DescribeInstancePluginInfo()
                obj._deserialize(item)
                self._PluginList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeInstancesRequest(AbstractModel):
    r"""DescribeInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Zone: <p>集群实例所属可用区，不传则默认所有可用区</p>
        :type Zone: str
        :param _InstanceIds: <p>集群实例ID列表</p>
        :type InstanceIds: list of str
        :param _InstanceNames: <p>集群实例名称列表</p>
        :type InstanceNames: list of str
        :param _Offset: <p>分页起始值, 默认值0</p>
        :type Offset: int
        :param _Limit: <p>分页大小，默认值20</p>
        :type Limit: int
        :param _OrderByKey: <p>排序字段<li>1：实例ID</li><li>2：实例名称</li><li>3：可用区</li><li>4：创建时间</li>若orderByKey未传递则按创建时间降序排序</p>
        :type OrderByKey: int
        :param _OrderByType: <p>排序方式<li>0：升序</li><li>1：降序</li>若传递了orderByKey未传递orderByType, 则默认升序</p>
        :type OrderByType: int
        :param _TagList: <p>节点标签信息列表</p>
        :type TagList: list of TagInfo
        :param _IpList: <p>私有网络vip列表</p>
        :type IpList: list of str
        :param _NodeIps: <p>集群节点IP列表</p>
        :type NodeIps: list of str
        :param _ZoneList: <p>可用区列表</p>
        :type ZoneList: list of str
        :param _HealthStatus: <p>健康状态筛列表:0表示绿色，1表示黄色，2表示红色,-1表示未知</p>
        :type HealthStatus: list of int
        :param _VpcIds: <p>Vpc列表 筛选项</p>
        :type VpcIds: list of str
        :param _CdcId: <p>cdc集群id</p>
        :type CdcId: str
        """
        self._Zone = None
        self._InstanceIds = None
        self._InstanceNames = None
        self._Offset = None
        self._Limit = None
        self._OrderByKey = None
        self._OrderByType = None
        self._TagList = None
        self._IpList = None
        self._NodeIps = None
        self._ZoneList = None
        self._HealthStatus = None
        self._VpcIds = None
        self._CdcId = None

    @property
    def Zone(self):
        r"""<p>集群实例所属可用区，不传则默认所有可用区</p>
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def InstanceIds(self):
        r"""<p>集群实例ID列表</p>
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds

    @property
    def InstanceNames(self):
        r"""<p>集群实例名称列表</p>
        :rtype: list of str
        """
        return self._InstanceNames

    @InstanceNames.setter
    def InstanceNames(self, InstanceNames):
        self._InstanceNames = InstanceNames

    @property
    def Offset(self):
        r"""<p>分页起始值, 默认值0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>分页大小，默认值20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderByKey(self):
        r"""<p>排序字段<li>1：实例ID</li><li>2：实例名称</li><li>3：可用区</li><li>4：创建时间</li>若orderByKey未传递则按创建时间降序排序</p>
        :rtype: int
        """
        return self._OrderByKey

    @OrderByKey.setter
    def OrderByKey(self, OrderByKey):
        self._OrderByKey = OrderByKey

    @property
    def OrderByType(self):
        r"""<p>排序方式<li>0：升序</li><li>1：降序</li>若传递了orderByKey未传递orderByType, 则默认升序</p>
        :rtype: int
        """
        return self._OrderByType

    @OrderByType.setter
    def OrderByType(self, OrderByType):
        self._OrderByType = OrderByType

    @property
    def TagList(self):
        r"""<p>节点标签信息列表</p>
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList

    @property
    def IpList(self):
        r"""<p>私有网络vip列表</p>
        :rtype: list of str
        """
        return self._IpList

    @IpList.setter
    def IpList(self, IpList):
        self._IpList = IpList

    @property
    def NodeIps(self):
        r"""<p>集群节点IP列表</p>
        :rtype: list of str
        """
        return self._NodeIps

    @NodeIps.setter
    def NodeIps(self, NodeIps):
        self._NodeIps = NodeIps

    @property
    def ZoneList(self):
        r"""<p>可用区列表</p>
        :rtype: list of str
        """
        return self._ZoneList

    @ZoneList.setter
    def ZoneList(self, ZoneList):
        self._ZoneList = ZoneList

    @property
    def HealthStatus(self):
        r"""<p>健康状态筛列表:0表示绿色，1表示黄色，2表示红色,-1表示未知</p>
        :rtype: list of int
        """
        return self._HealthStatus

    @HealthStatus.setter
    def HealthStatus(self, HealthStatus):
        self._HealthStatus = HealthStatus

    @property
    def VpcIds(self):
        r"""<p>Vpc列表 筛选项</p>
        :rtype: list of str
        """
        return self._VpcIds

    @VpcIds.setter
    def VpcIds(self, VpcIds):
        self._VpcIds = VpcIds

    @property
    def CdcId(self):
        r"""<p>cdc集群id</p>
        :rtype: str
        """
        return self._CdcId

    @CdcId.setter
    def CdcId(self, CdcId):
        self._CdcId = CdcId


    def _deserialize(self, params):
        self._Zone = params.get("Zone")
        self._InstanceIds = params.get("InstanceIds")
        self._InstanceNames = params.get("InstanceNames")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderByKey = params.get("OrderByKey")
        self._OrderByType = params.get("OrderByType")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        self._IpList = params.get("IpList")
        self._NodeIps = params.get("NodeIps")
        self._ZoneList = params.get("ZoneList")
        self._HealthStatus = params.get("HealthStatus")
        self._VpcIds = params.get("VpcIds")
        self._CdcId = params.get("CdcId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstancesResponse(AbstractModel):
    r"""DescribeInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>返回的实例个数</p>
        :type TotalCount: int
        :param _InstanceList: <p>实例详细信息列表</p>
        :type InstanceList: list of InstanceInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._InstanceList = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>返回的实例个数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def InstanceList(self):
        r"""<p>实例详细信息列表</p>
        :rtype: list of InstanceInfo
        """
        return self._InstanceList

    @InstanceList.setter
    def InstanceList(self, InstanceList):
        self._InstanceList = InstanceList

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
        if params.get("InstanceList") is not None:
            self._InstanceList = []
            for item in params.get("InstanceList"):
                obj = InstanceInfo()
                obj._deserialize(item)
                self._InstanceList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeLogstashInstanceLogsRequest(AbstractModel):
    r"""DescribeLogstashInstanceLogs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _LogType: 日志类型，默认值为1
<li>1, 主日志</li>
<li>2, 慢日志</li>
<li>3, GC日志</li>
        :type LogType: int
        :param _SearchKey: 搜索词，支持LUCENE语法，如 level:WARN、ip:1.1.1.1、message:test-index等
        :type SearchKey: str
        :param _StartTime: 日志开始时间，格式为YYYY-MM-DD HH:MM:SS, 如2019-01-22 20:15:53
        :type StartTime: str
        :param _EndTime: 日志结束时间，格式为YYYY-MM-DD HH:MM:SS, 如2019-01-22 20:15:53
        :type EndTime: str
        :param _Offset: 分页起始值, 默认值为0
        :type Offset: int
        :param _Limit: 分页大小，默认值为100，最大值100
        :type Limit: int
        :param _OrderByType: 时间排序方式，默认值为0
<li>0, 降序</li>
<li>1, 升序</li>
        :type OrderByType: int
        """
        self._InstanceId = None
        self._LogType = None
        self._SearchKey = None
        self._StartTime = None
        self._EndTime = None
        self._Offset = None
        self._Limit = None
        self._OrderByType = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def LogType(self):
        r"""日志类型，默认值为1
<li>1, 主日志</li>
<li>2, 慢日志</li>
<li>3, GC日志</li>
        :rtype: int
        """
        return self._LogType

    @LogType.setter
    def LogType(self, LogType):
        self._LogType = LogType

    @property
    def SearchKey(self):
        r"""搜索词，支持LUCENE语法，如 level:WARN、ip:1.1.1.1、message:test-index等
        :rtype: str
        """
        return self._SearchKey

    @SearchKey.setter
    def SearchKey(self, SearchKey):
        self._SearchKey = SearchKey

    @property
    def StartTime(self):
        r"""日志开始时间，格式为YYYY-MM-DD HH:MM:SS, 如2019-01-22 20:15:53
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""日志结束时间，格式为YYYY-MM-DD HH:MM:SS, 如2019-01-22 20:15:53
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Offset(self):
        r"""分页起始值, 默认值为0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页大小，默认值为100，最大值100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderByType(self):
        r"""时间排序方式，默认值为0
<li>0, 降序</li>
<li>1, 升序</li>
        :rtype: int
        """
        return self._OrderByType

    @OrderByType.setter
    def OrderByType(self, OrderByType):
        self._OrderByType = OrderByType


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._LogType = params.get("LogType")
        self._SearchKey = params.get("SearchKey")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderByType = params.get("OrderByType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeLogstashInstanceLogsResponse(AbstractModel):
    r"""DescribeLogstashInstanceLogs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 返回的日志条数
        :type TotalCount: int
        :param _InstanceLogList: 日志详细信息列表
        :type InstanceLogList: list of InstanceLog
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._InstanceLogList = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""返回的日志条数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def InstanceLogList(self):
        r"""日志详细信息列表
        :rtype: list of InstanceLog
        """
        return self._InstanceLogList

    @InstanceLogList.setter
    def InstanceLogList(self, InstanceLogList):
        self._InstanceLogList = InstanceLogList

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
        if params.get("InstanceLogList") is not None:
            self._InstanceLogList = []
            for item in params.get("InstanceLogList"):
                obj = InstanceLog()
                obj._deserialize(item)
                self._InstanceLogList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeLogstashInstanceOperationsRequest(AbstractModel):
    r"""DescribeLogstashInstanceOperations请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _StartTime: 起始时间, e.g. "2019-03-07 16:30:39"
        :type StartTime: str
        :param _EndTime: 结束时间, e.g. "2019-03-30 20:18:03"
        :type EndTime: str
        :param _Offset: 分页起始值
        :type Offset: int
        :param _Limit: 分页大小
        :type Limit: int
        """
        self._InstanceId = None
        self._StartTime = None
        self._EndTime = None
        self._Offset = None
        self._Limit = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StartTime(self):
        r"""起始时间, e.g. "2019-03-07 16:30:39"
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""结束时间, e.g. "2019-03-30 20:18:03"
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Offset(self):
        r"""分页起始值
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页大小
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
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
        


class DescribeLogstashInstanceOperationsResponse(AbstractModel):
    r"""DescribeLogstashInstanceOperations返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 操作记录总数
        :type TotalCount: int
        :param _Operations: 操作记录
        :type Operations: list of Operation
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Operations = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""操作记录总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Operations(self):
        r"""操作记录
        :rtype: list of Operation
        """
        return self._Operations

    @Operations.setter
    def Operations(self, Operations):
        self._Operations = Operations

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
        if params.get("Operations") is not None:
            self._Operations = []
            for item in params.get("Operations"):
                obj = Operation()
                obj._deserialize(item)
                self._Operations.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeLogstashInstancesRequest(AbstractModel):
    r"""DescribeLogstashInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Zone: 实例所属可用区，不传则默认所有可用区
        :type Zone: str
        :param _InstanceIds: 实例ID列表
        :type InstanceIds: list of str
        :param _InstanceNames: 实例名称列表
        :type InstanceNames: list of str
        :param _Offset: 分页起始值, 默认值0
        :type Offset: int
        :param _Limit: 分页大小，默认值20
        :type Limit: int
        :param _OrderByKey: 排序字段<li>1：实例ID</li><li>2：实例名称</li><li>3：可用区</li><li>4：创建时间</li>若orderKey未传递则按创建时间降序排序
        :type OrderByKey: int
        :param _OrderByType: 排序方式<li>0：升序</li><li>1：降序</li>若传递了orderByKey未传递orderByType, 则默认升序
        :type OrderByType: int
        :param _VpcIds: VpcId 筛选项
        :type VpcIds: list of str
        :param _TagList: 标签信息列表
        :type TagList: list of TagInfo
        """
        self._Zone = None
        self._InstanceIds = None
        self._InstanceNames = None
        self._Offset = None
        self._Limit = None
        self._OrderByKey = None
        self._OrderByType = None
        self._VpcIds = None
        self._TagList = None

    @property
    def Zone(self):
        r"""实例所属可用区，不传则默认所有可用区
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def InstanceIds(self):
        r"""实例ID列表
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds

    @property
    def InstanceNames(self):
        r"""实例名称列表
        :rtype: list of str
        """
        return self._InstanceNames

    @InstanceNames.setter
    def InstanceNames(self, InstanceNames):
        self._InstanceNames = InstanceNames

    @property
    def Offset(self):
        r"""分页起始值, 默认值0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页大小，默认值20
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderByKey(self):
        r"""排序字段<li>1：实例ID</li><li>2：实例名称</li><li>3：可用区</li><li>4：创建时间</li>若orderKey未传递则按创建时间降序排序
        :rtype: int
        """
        return self._OrderByKey

    @OrderByKey.setter
    def OrderByKey(self, OrderByKey):
        self._OrderByKey = OrderByKey

    @property
    def OrderByType(self):
        r"""排序方式<li>0：升序</li><li>1：降序</li>若传递了orderByKey未传递orderByType, 则默认升序
        :rtype: int
        """
        return self._OrderByType

    @OrderByType.setter
    def OrderByType(self, OrderByType):
        self._OrderByType = OrderByType

    @property
    def VpcIds(self):
        r"""VpcId 筛选项
        :rtype: list of str
        """
        return self._VpcIds

    @VpcIds.setter
    def VpcIds(self, VpcIds):
        self._VpcIds = VpcIds

    @property
    def TagList(self):
        r"""标签信息列表
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList


    def _deserialize(self, params):
        self._Zone = params.get("Zone")
        self._InstanceIds = params.get("InstanceIds")
        self._InstanceNames = params.get("InstanceNames")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderByKey = params.get("OrderByKey")
        self._OrderByType = params.get("OrderByType")
        self._VpcIds = params.get("VpcIds")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeLogstashInstancesResponse(AbstractModel):
    r"""DescribeLogstashInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 返回的实例个数
        :type TotalCount: int
        :param _InstanceList: 实例详细信息列表
        :type InstanceList: list of LogstashInstanceInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._InstanceList = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""返回的实例个数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def InstanceList(self):
        r"""实例详细信息列表
        :rtype: list of LogstashInstanceInfo
        """
        return self._InstanceList

    @InstanceList.setter
    def InstanceList(self, InstanceList):
        self._InstanceList = InstanceList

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
        if params.get("InstanceList") is not None:
            self._InstanceList = []
            for item in params.get("InstanceList"):
                obj = LogstashInstanceInfo()
                obj._deserialize(item)
                self._InstanceList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeLogstashPipelinesRequest(AbstractModel):
    r"""DescribeLogstashPipelines请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""实例ID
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
        


class DescribeLogstashPipelinesResponse(AbstractModel):
    r"""DescribeLogstashPipelines返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 管道总数
        :type TotalCount: int
        :param _LogstashPipelineList: 管道列表
        :type LogstashPipelineList: list of LogstashPipelineInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._LogstashPipelineList = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""管道总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def LogstashPipelineList(self):
        r"""管道列表
        :rtype: list of LogstashPipelineInfo
        """
        return self._LogstashPipelineList

    @LogstashPipelineList.setter
    def LogstashPipelineList(self, LogstashPipelineList):
        self._LogstashPipelineList = LogstashPipelineList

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
        if params.get("LogstashPipelineList") is not None:
            self._LogstashPipelineList = []
            for item in params.get("LogstashPipelineList"):
                obj = LogstashPipelineInfo()
                obj._deserialize(item)
                self._LogstashPipelineList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeLogstashViewsRequest(AbstractModel):
    r"""DescribeLogstashViews请求参数结构体

    """

    def __init__(self):
        r"""
        :param _LogstashInstanceId: longstash集群ID
        :type LogstashInstanceId: str
        """
        self._LogstashInstanceId = None

    @property
    def LogstashInstanceId(self):
        r"""longstash集群ID
        :rtype: str
        """
        return self._LogstashInstanceId

    @LogstashInstanceId.setter
    def LogstashInstanceId(self, LogstashInstanceId):
        self._LogstashInstanceId = LogstashInstanceId


    def _deserialize(self, params):
        self._LogstashInstanceId = params.get("LogstashInstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeLogstashViewsResponse(AbstractModel):
    r"""DescribeLogstashViews返回参数结构体

    """

    def __init__(self):
        r"""
        :param _NodesView: Logstash节点维度视图
        :type NodesView: list of LogstashNodeView
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._NodesView = None
        self._RequestId = None

    @property
    def NodesView(self):
        r"""Logstash节点维度视图
        :rtype: list of LogstashNodeView
        """
        return self._NodesView

    @NodesView.setter
    def NodesView(self, NodesView):
        self._NodesView = NodesView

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
        if params.get("NodesView") is not None:
            self._NodesView = []
            for item in params.get("NodesView"):
                obj = LogstashNodeView()
                obj._deserialize(item)
                self._NodesView.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeRegionsRequest(AbstractModel):
    r"""DescribeRegions请求参数结构体

    """


class DescribeRegionsResponse(AbstractModel):
    r"""DescribeRegions返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 地域总数
        :type TotalCount: int
        :param _RegionSet: 地域详细信息
        :type RegionSet: list of RegionsData
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._RegionSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""地域总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RegionSet(self):
        r"""地域详细信息
        :rtype: list of RegionsData
        """
        return self._RegionSet

    @RegionSet.setter
    def RegionSet(self, RegionSet):
        self._RegionSet = RegionSet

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
        if params.get("RegionSet") is not None:
            self._RegionSet = []
            for item in params.get("RegionSet"):
                obj = RegionsData()
                obj._deserialize(item)
                self._RegionSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeRequestInstancePolicyRequest(AbstractModel):
    r"""DescribeRequestInstancePolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>集群id</p>
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""<p>集群id</p>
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
        


class DescribeRequestInstancePolicyResponse(AbstractModel):
    r"""DescribeRequestInstancePolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _GetPaths: <p>GET路径可请求的命令合集</p>
        :type GetPaths: list of str
        :param _PostPaths: <p>POST路径可请求的命令合集</p>
        :type PostPaths: list of str
        :param _PutPaths: <p>PUT路径可请求的命令合集</p>
        :type PutPaths: list of str
        :param _IsDefault: <p>是否是默认的参数</p>
        :type IsDefault: bool
        :param _UpdateTime: <p>变更时间</p>
        :type UpdateTime: str
        :param _Operator: <p>变更人</p>
        :type Operator: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._GetPaths = None
        self._PostPaths = None
        self._PutPaths = None
        self._IsDefault = None
        self._UpdateTime = None
        self._Operator = None
        self._RequestId = None

    @property
    def GetPaths(self):
        r"""<p>GET路径可请求的命令合集</p>
        :rtype: list of str
        """
        return self._GetPaths

    @GetPaths.setter
    def GetPaths(self, GetPaths):
        self._GetPaths = GetPaths

    @property
    def PostPaths(self):
        r"""<p>POST路径可请求的命令合集</p>
        :rtype: list of str
        """
        return self._PostPaths

    @PostPaths.setter
    def PostPaths(self, PostPaths):
        self._PostPaths = PostPaths

    @property
    def PutPaths(self):
        r"""<p>PUT路径可请求的命令合集</p>
        :rtype: list of str
        """
        return self._PutPaths

    @PutPaths.setter
    def PutPaths(self, PutPaths):
        self._PutPaths = PutPaths

    @property
    def IsDefault(self):
        r"""<p>是否是默认的参数</p>
        :rtype: bool
        """
        return self._IsDefault

    @IsDefault.setter
    def IsDefault(self, IsDefault):
        self._IsDefault = IsDefault

    @property
    def UpdateTime(self):
        r"""<p>变更时间</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Operator(self):
        r"""<p>变更人</p>
        :rtype: str
        """
        return self._Operator

    @Operator.setter
    def Operator(self, Operator):
        self._Operator = Operator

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
        self._GetPaths = params.get("GetPaths")
        self._PostPaths = params.get("PostPaths")
        self._PutPaths = params.get("PutPaths")
        self._IsDefault = params.get("IsDefault")
        self._UpdateTime = params.get("UpdateTime")
        self._Operator = params.get("Operator")
        self._RequestId = params.get("RequestId")


class DescribeServerlessInstancesRequest(AbstractModel):
    r"""DescribeServerlessInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceIds: 索引集群ID
        :type InstanceIds: list of str
        :param _IndexNames: 索引名
        :type IndexNames: list of str
        :param _Offset: 分页起始位置
        :type Offset: int
        :param _Limit: 一页展示数量
        :type Limit: int
        :param _OrderBy: 排序字段，支持索引名：IndexName、索引存储量：IndexStorage、索引创建时间：IndexCreateTime
        :type OrderBy: str
        :param _IndexStatusList: 过滤索引状态
        :type IndexStatusList: list of str
        :param _Order: 排序顺序，支持asc、desc，默认为desc
        :type Order: str
        :param _SpaceIds: 索引空间ID列表
        :type SpaceIds: list of str
        :param _DiSourceTypes: 数据链路数据源类型
        :type DiSourceTypes: list of str
        :param _TagList: 标签信息
        :type TagList: list of TagInfo
        """
        self._InstanceIds = None
        self._IndexNames = None
        self._Offset = None
        self._Limit = None
        self._OrderBy = None
        self._IndexStatusList = None
        self._Order = None
        self._SpaceIds = None
        self._DiSourceTypes = None
        self._TagList = None

    @property
    def InstanceIds(self):
        r"""索引集群ID
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds

    @property
    def IndexNames(self):
        r"""索引名
        :rtype: list of str
        """
        return self._IndexNames

    @IndexNames.setter
    def IndexNames(self, IndexNames):
        self._IndexNames = IndexNames

    @property
    def Offset(self):
        r"""分页起始位置
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""一页展示数量
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderBy(self):
        r"""排序字段，支持索引名：IndexName、索引存储量：IndexStorage、索引创建时间：IndexCreateTime
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def IndexStatusList(self):
        r"""过滤索引状态
        :rtype: list of str
        """
        return self._IndexStatusList

    @IndexStatusList.setter
    def IndexStatusList(self, IndexStatusList):
        self._IndexStatusList = IndexStatusList

    @property
    def Order(self):
        r"""排序顺序，支持asc、desc，默认为desc
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order

    @property
    def SpaceIds(self):
        r"""索引空间ID列表
        :rtype: list of str
        """
        return self._SpaceIds

    @SpaceIds.setter
    def SpaceIds(self, SpaceIds):
        self._SpaceIds = SpaceIds

    @property
    def DiSourceTypes(self):
        r"""数据链路数据源类型
        :rtype: list of str
        """
        return self._DiSourceTypes

    @DiSourceTypes.setter
    def DiSourceTypes(self, DiSourceTypes):
        self._DiSourceTypes = DiSourceTypes

    @property
    def TagList(self):
        r"""标签信息
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList


    def _deserialize(self, params):
        self._InstanceIds = params.get("InstanceIds")
        self._IndexNames = params.get("IndexNames")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderBy = params.get("OrderBy")
        self._IndexStatusList = params.get("IndexStatusList")
        self._Order = params.get("Order")
        self._SpaceIds = params.get("SpaceIds")
        self._DiSourceTypes = params.get("DiSourceTypes")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeServerlessInstancesResponse(AbstractModel):
    r"""DescribeServerlessInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _IndexMetaFields: 索引元数据字段
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexMetaFields: list of ServerlessIndexMetaField
        :param _TotalCount: 查询总数
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._IndexMetaFields = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def IndexMetaFields(self):
        r"""索引元数据字段
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ServerlessIndexMetaField
        """
        return self._IndexMetaFields

    @IndexMetaFields.setter
    def IndexMetaFields(self, IndexMetaFields):
        self._IndexMetaFields = IndexMetaFields

    @property
    def TotalCount(self):
        r"""查询总数
注意：此字段可能返回 null，表示取不到有效值。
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
        if params.get("IndexMetaFields") is not None:
            self._IndexMetaFields = []
            for item in params.get("IndexMetaFields"):
                obj = ServerlessIndexMetaField()
                obj._deserialize(item)
                self._IndexMetaFields.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeServerlessMetricsRequest(AbstractModel):
    r"""DescribeServerlessMetrics请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: space空间id
        :type SpaceId: str
        :param _IndexId: index索引id
        :type IndexId: str
        :param _MetricType: 指标类型，暂时只支持Storage(存储大小),AllMetric(所有存储指标：索引流量、存储大小、文档数量、读请求和写请求)
        :type MetricType: list of str
        :param _DurationType: 时间长度类型DurationType(1: 3小时, 2: 昨天1天,3: 今日0点到现在)
        :type DurationType: int
        :param _BatchIndexList: 索引数据
        :type BatchIndexList: list of str
        """
        self._SpaceId = None
        self._IndexId = None
        self._MetricType = None
        self._DurationType = None
        self._BatchIndexList = None

    @property
    def SpaceId(self):
        r"""space空间id
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def IndexId(self):
        r"""index索引id
        :rtype: str
        """
        return self._IndexId

    @IndexId.setter
    def IndexId(self, IndexId):
        self._IndexId = IndexId

    @property
    def MetricType(self):
        r"""指标类型，暂时只支持Storage(存储大小),AllMetric(所有存储指标：索引流量、存储大小、文档数量、读请求和写请求)
        :rtype: list of str
        """
        return self._MetricType

    @MetricType.setter
    def MetricType(self, MetricType):
        self._MetricType = MetricType

    @property
    def DurationType(self):
        r"""时间长度类型DurationType(1: 3小时, 2: 昨天1天,3: 今日0点到现在)
        :rtype: int
        """
        return self._DurationType

    @DurationType.setter
    def DurationType(self, DurationType):
        self._DurationType = DurationType

    @property
    def BatchIndexList(self):
        r"""索引数据
        :rtype: list of str
        """
        return self._BatchIndexList

    @BatchIndexList.setter
    def BatchIndexList(self, BatchIndexList):
        self._BatchIndexList = BatchIndexList


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._IndexId = params.get("IndexId")
        self._MetricType = params.get("MetricType")
        self._DurationType = params.get("DurationType")
        self._BatchIndexList = params.get("BatchIndexList")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeServerlessMetricsResponse(AbstractModel):
    r"""DescribeServerlessMetrics返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Storage: storage指标值，单位byte
        :type Storage: float
        :param _IndexTraffic: IndexTraffic指标值，单位byte
        :type IndexTraffic: float
        :param _ReadReqTimes: 读请求数，单位次数
        :type ReadReqTimes: int
        :param _WriteReqTimes: 写请求数，单位次数
        :type WriteReqTimes: int
        :param _DocCount: 文档数量，单位个数
        :type DocCount: int
        :param _MetricMapList: 指标数据数据
注意：此字段可能返回 null，表示取不到有效值。
        :type MetricMapList: list of MetricMapByIndexId
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Storage = None
        self._IndexTraffic = None
        self._ReadReqTimes = None
        self._WriteReqTimes = None
        self._DocCount = None
        self._MetricMapList = None
        self._RequestId = None

    @property
    def Storage(self):
        r"""storage指标值，单位byte
        :rtype: float
        """
        return self._Storage

    @Storage.setter
    def Storage(self, Storage):
        self._Storage = Storage

    @property
    def IndexTraffic(self):
        r"""IndexTraffic指标值，单位byte
        :rtype: float
        """
        return self._IndexTraffic

    @IndexTraffic.setter
    def IndexTraffic(self, IndexTraffic):
        self._IndexTraffic = IndexTraffic

    @property
    def ReadReqTimes(self):
        r"""读请求数，单位次数
        :rtype: int
        """
        return self._ReadReqTimes

    @ReadReqTimes.setter
    def ReadReqTimes(self, ReadReqTimes):
        self._ReadReqTimes = ReadReqTimes

    @property
    def WriteReqTimes(self):
        r"""写请求数，单位次数
        :rtype: int
        """
        return self._WriteReqTimes

    @WriteReqTimes.setter
    def WriteReqTimes(self, WriteReqTimes):
        self._WriteReqTimes = WriteReqTimes

    @property
    def DocCount(self):
        r"""文档数量，单位个数
        :rtype: int
        """
        return self._DocCount

    @DocCount.setter
    def DocCount(self, DocCount):
        self._DocCount = DocCount

    @property
    def MetricMapList(self):
        r"""指标数据数据
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of MetricMapByIndexId
        """
        return self._MetricMapList

    @MetricMapList.setter
    def MetricMapList(self, MetricMapList):
        self._MetricMapList = MetricMapList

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
        self._Storage = params.get("Storage")
        self._IndexTraffic = params.get("IndexTraffic")
        self._ReadReqTimes = params.get("ReadReqTimes")
        self._WriteReqTimes = params.get("WriteReqTimes")
        self._DocCount = params.get("DocCount")
        if params.get("MetricMapList") is not None:
            self._MetricMapList = []
            for item in params.get("MetricMapList"):
                obj = MetricMapByIndexId()
                obj._deserialize(item)
                self._MetricMapList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeServerlessSpaceUserRequest(AbstractModel):
    r"""DescribeServerlessSpaceUser请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: 空间的ID
        :type SpaceId: str
        :param _Offset: 游标
        :type Offset: int
        :param _Limit: 页条数
        :type Limit: int
        :param _UserNames: 用户名列表过滤
        :type UserNames: list of str
        :param _UserTypes: 用户类型
        :type UserTypes: list of int
        :param _PrivilegeTypes: 权限类型
        :type PrivilegeTypes: list of int
        """
        self._SpaceId = None
        self._Offset = None
        self._Limit = None
        self._UserNames = None
        self._UserTypes = None
        self._PrivilegeTypes = None

    @property
    def SpaceId(self):
        r"""空间的ID
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def Offset(self):
        r"""游标
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""页条数
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def UserNames(self):
        r"""用户名列表过滤
        :rtype: list of str
        """
        return self._UserNames

    @UserNames.setter
    def UserNames(self, UserNames):
        self._UserNames = UserNames

    @property
    def UserTypes(self):
        r"""用户类型
        :rtype: list of int
        """
        return self._UserTypes

    @UserTypes.setter
    def UserTypes(self, UserTypes):
        self._UserTypes = UserTypes

    @property
    def PrivilegeTypes(self):
        r"""权限类型
        :rtype: list of int
        """
        return self._PrivilegeTypes

    @PrivilegeTypes.setter
    def PrivilegeTypes(self, PrivilegeTypes):
        self._PrivilegeTypes = PrivilegeTypes


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._UserNames = params.get("UserNames")
        self._UserTypes = params.get("UserTypes")
        self._PrivilegeTypes = params.get("PrivilegeTypes")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeServerlessSpaceUserResponse(AbstractModel):
    r"""DescribeServerlessSpaceUser返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ServerlessSpaceUsers: 用户数组
        :type ServerlessSpaceUsers: list of ServerlessSpaceUser
        :param _TotalCount: 用户总数
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ServerlessSpaceUsers = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ServerlessSpaceUsers(self):
        r"""用户数组
        :rtype: list of ServerlessSpaceUser
        """
        return self._ServerlessSpaceUsers

    @ServerlessSpaceUsers.setter
    def ServerlessSpaceUsers(self, ServerlessSpaceUsers):
        self._ServerlessSpaceUsers = ServerlessSpaceUsers

    @property
    def TotalCount(self):
        r"""用户总数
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
        if params.get("ServerlessSpaceUsers") is not None:
            self._ServerlessSpaceUsers = []
            for item in params.get("ServerlessSpaceUsers"):
                obj = ServerlessSpaceUser()
                obj._deserialize(item)
                self._ServerlessSpaceUsers.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeServerlessSpacesRequest(AbstractModel):
    r"""DescribeServerlessSpaces请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceIds: 过滤的空间ID
        :type SpaceIds: list of str
        :param _SpaceNames: 过滤的空间名
        :type SpaceNames: list of str
        :param _Order: 排序顺序，支持升序asc、降序desc
        :type Order: str
        :param _OrderBy: 排序字段，支持空间创建时间SpaceCreateTime
        :type OrderBy: str
        :param _VpcIds: vpcId信息数组
        :type VpcIds: list of str
        :param _Offset: 分页起始
        :type Offset: int
        :param _Limit: 分页条数
        :type Limit: int
        :param _TagList: 标签信息
        :type TagList: list of TagInfo
        """
        self._SpaceIds = None
        self._SpaceNames = None
        self._Order = None
        self._OrderBy = None
        self._VpcIds = None
        self._Offset = None
        self._Limit = None
        self._TagList = None

    @property
    def SpaceIds(self):
        r"""过滤的空间ID
        :rtype: list of str
        """
        return self._SpaceIds

    @SpaceIds.setter
    def SpaceIds(self, SpaceIds):
        self._SpaceIds = SpaceIds

    @property
    def SpaceNames(self):
        r"""过滤的空间名
        :rtype: list of str
        """
        return self._SpaceNames

    @SpaceNames.setter
    def SpaceNames(self, SpaceNames):
        self._SpaceNames = SpaceNames

    @property
    def Order(self):
        r"""排序顺序，支持升序asc、降序desc
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order

    @property
    def OrderBy(self):
        r"""排序字段，支持空间创建时间SpaceCreateTime
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def VpcIds(self):
        r"""vpcId信息数组
        :rtype: list of str
        """
        return self._VpcIds

    @VpcIds.setter
    def VpcIds(self, VpcIds):
        self._VpcIds = VpcIds

    @property
    def Offset(self):
        r"""分页起始
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页条数
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def TagList(self):
        r"""标签信息
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList


    def _deserialize(self, params):
        self._SpaceIds = params.get("SpaceIds")
        self._SpaceNames = params.get("SpaceNames")
        self._Order = params.get("Order")
        self._OrderBy = params.get("OrderBy")
        self._VpcIds = params.get("VpcIds")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeServerlessSpacesResponse(AbstractModel):
    r"""DescribeServerlessSpaces返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 查询总数
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _ServerlessSpaces: Serverless空间信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :type ServerlessSpaces: list of ServerlessSpace
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._ServerlessSpaces = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""查询总数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ServerlessSpaces(self):
        r"""Serverless空间信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ServerlessSpace
        """
        return self._ServerlessSpaces

    @ServerlessSpaces.setter
    def ServerlessSpaces(self, ServerlessSpaces):
        self._ServerlessSpaces = ServerlessSpaces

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
        if params.get("ServerlessSpaces") is not None:
            self._ServerlessSpaces = []
            for item in params.get("ServerlessSpaces"):
                obj = ServerlessSpace()
                obj._deserialize(item)
                self._ServerlessSpaces.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeSnapshotViewsRequest(AbstractModel):
    r"""DescribeSnapshotViews请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>集群实例ID</p>
        :type InstanceId: list of str
        :param _State: <p>快照状态，IN_PROGRESS,SUCCESS,FAILED,PARTIAL</p>
        :type State: list of str
        :param _UserBackUp: <p>创建方式: true(手动备份); false(自动备份); 空字符串表示全部</p>
        :type UserBackUp: str
        :param _Duration: <p>时间范围, 最近多少天, 0表示查询所有时间范围</p>
        :type Duration: int
        """
        self._InstanceId = None
        self._State = None
        self._UserBackUp = None
        self._Duration = None

    @property
    def InstanceId(self):
        r"""<p>集群实例ID</p>
        :rtype: list of str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def State(self):
        r"""<p>快照状态，IN_PROGRESS,SUCCESS,FAILED,PARTIAL</p>
        :rtype: list of str
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def UserBackUp(self):
        r"""<p>创建方式: true(手动备份); false(自动备份); 空字符串表示全部</p>
        :rtype: str
        """
        return self._UserBackUp

    @UserBackUp.setter
    def UserBackUp(self, UserBackUp):
        self._UserBackUp = UserBackUp

    @property
    def Duration(self):
        r"""<p>时间范围, 最近多少天, 0表示查询所有时间范围</p>
        :rtype: int
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._State = params.get("State")
        self._UserBackUp = params.get("UserBackUp")
        self._Duration = params.get("Duration")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSnapshotViewsResponse(AbstractModel):
    r"""DescribeSnapshotViews返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Snapshots: <p>快照信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Snapshots: list of Snapshots
        :param _FailedMsgs: <p>集群快照获取失败信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailedMsgs: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Snapshots = None
        self._FailedMsgs = None
        self._RequestId = None

    @property
    def Snapshots(self):
        r"""<p>快照信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Snapshots
        """
        return self._Snapshots

    @Snapshots.setter
    def Snapshots(self, Snapshots):
        self._Snapshots = Snapshots

    @property
    def FailedMsgs(self):
        r"""<p>集群快照获取失败信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._FailedMsgs

    @FailedMsgs.setter
    def FailedMsgs(self, FailedMsgs):
        self._FailedMsgs = FailedMsgs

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
        if params.get("Snapshots") is not None:
            self._Snapshots = []
            for item in params.get("Snapshots"):
                obj = Snapshots()
                obj._deserialize(item)
                self._Snapshots.append(obj)
        self._FailedMsgs = params.get("FailedMsgs")
        self._RequestId = params.get("RequestId")


class DescribeSpaceKibanaToolsRequest(AbstractModel):
    r"""DescribeSpaceKibanaTools请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: space的ID
        :type SpaceId: str
        """
        self._SpaceId = None

    @property
    def SpaceId(self):
        r"""space的ID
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
        


class DescribeSpaceKibanaToolsResponse(AbstractModel):
    r"""DescribeSpaceKibanaTools返回参数结构体

    """

    def __init__(self):
        r"""
        :param _KibanaToken: 该token用于登录内嵌kibana
        :type KibanaToken: str
        :param _ExpireTime: token的过期时间
        :type ExpireTime: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._KibanaToken = None
        self._ExpireTime = None
        self._RequestId = None

    @property
    def KibanaToken(self):
        r"""该token用于登录内嵌kibana
        :rtype: str
        """
        return self._KibanaToken

    @KibanaToken.setter
    def KibanaToken(self, KibanaToken):
        self._KibanaToken = KibanaToken

    @property
    def ExpireTime(self):
        r"""token的过期时间
        :rtype: int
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
        self._KibanaToken = params.get("KibanaToken")
        self._ExpireTime = params.get("ExpireTime")
        self._RequestId = params.get("RequestId")


class DescribeUpgradeRequest(AbstractModel):
    r"""DescribeUpgrade请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>需要升级的实例ID</p>
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""<p>需要升级的实例ID</p>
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
        


class DescribeUpgradeResponse(AbstractModel):
    r"""DescribeUpgrade返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EsVersions: <p>可以升级到的大版本</p>
        :type EsVersions: list of str
        :param _EsLicenses: <p>可以升级到的商业特性</p>
        :type EsLicenses: list of str
        :param _EsSubProducts: <p>可以升级到的子产品</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EsSubProducts: list of str
        :param _EsRealLicenses: <p>可以升级到的商业特性</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EsRealLicenses: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EsVersions = None
        self._EsLicenses = None
        self._EsSubProducts = None
        self._EsRealLicenses = None
        self._RequestId = None

    @property
    def EsVersions(self):
        r"""<p>可以升级到的大版本</p>
        :rtype: list of str
        """
        return self._EsVersions

    @EsVersions.setter
    def EsVersions(self, EsVersions):
        self._EsVersions = EsVersions

    @property
    def EsLicenses(self):
        r"""<p>可以升级到的商业特性</p>
        :rtype: list of str
        """
        return self._EsLicenses

    @EsLicenses.setter
    def EsLicenses(self, EsLicenses):
        self._EsLicenses = EsLicenses

    @property
    def EsSubProducts(self):
        r"""<p>可以升级到的子产品</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._EsSubProducts

    @EsSubProducts.setter
    def EsSubProducts(self, EsSubProducts):
        self._EsSubProducts = EsSubProducts

    @property
    def EsRealLicenses(self):
        r"""<p>可以升级到的商业特性</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._EsRealLicenses

    @EsRealLicenses.setter
    def EsRealLicenses(self, EsRealLicenses):
        self._EsRealLicenses = EsRealLicenses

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
        self._EsVersions = params.get("EsVersions")
        self._EsLicenses = params.get("EsLicenses")
        self._EsSubProducts = params.get("EsSubProducts")
        self._EsRealLicenses = params.get("EsRealLicenses")
        self._RequestId = params.get("RequestId")


class DescribeUserCosSnapshotListRequest(AbstractModel):
    r"""DescribeUserCosSnapshotList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CosBucket: <p>cos桶名</p>
        :type CosBucket: str
        :param _BasePath: <p>bucket 桶下的备份路径</p>
        :type BasePath: str
        :param _ClusterInstanceId: <p>云上集群迁移集群名</p>
        :type ClusterInstanceId: str
        :param _PaasEsRepository: <p>es 集群仓库</p>
        :type PaasEsRepository: str
        """
        self._CosBucket = None
        self._BasePath = None
        self._ClusterInstanceId = None
        self._PaasEsRepository = None

    @property
    def CosBucket(self):
        r"""<p>cos桶名</p>
        :rtype: str
        """
        return self._CosBucket

    @CosBucket.setter
    def CosBucket(self, CosBucket):
        self._CosBucket = CosBucket

    @property
    def BasePath(self):
        r"""<p>bucket 桶下的备份路径</p>
        :rtype: str
        """
        return self._BasePath

    @BasePath.setter
    def BasePath(self, BasePath):
        self._BasePath = BasePath

    @property
    def ClusterInstanceId(self):
        r"""<p>云上集群迁移集群名</p>
        :rtype: str
        """
        return self._ClusterInstanceId

    @ClusterInstanceId.setter
    def ClusterInstanceId(self, ClusterInstanceId):
        self._ClusterInstanceId = ClusterInstanceId

    @property
    def PaasEsRepository(self):
        r"""<p>es 集群仓库</p>
        :rtype: str
        """
        return self._PaasEsRepository

    @PaasEsRepository.setter
    def PaasEsRepository(self, PaasEsRepository):
        self._PaasEsRepository = PaasEsRepository


    def _deserialize(self, params):
        self._CosBucket = params.get("CosBucket")
        self._BasePath = params.get("BasePath")
        self._ClusterInstanceId = params.get("ClusterInstanceId")
        self._PaasEsRepository = params.get("PaasEsRepository")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeUserCosSnapshotListResponse(AbstractModel):
    r"""DescribeUserCosSnapshotList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _CosSnapshotInfoList: <p>cos 快照信息列表</p>
        :type CosSnapshotInfoList: list of CosSnapShotInfo
        :param _TotalCount: <p>cos 快照数量</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._CosSnapshotInfoList = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def CosSnapshotInfoList(self):
        r"""<p>cos 快照信息列表</p>
        :rtype: list of CosSnapShotInfo
        """
        return self._CosSnapshotInfoList

    @CosSnapshotInfoList.setter
    def CosSnapshotInfoList(self, CosSnapshotInfoList):
        self._CosSnapshotInfoList = CosSnapshotInfoList

    @property
    def TotalCount(self):
        r"""<p>cos 快照数量</p>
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
        if params.get("CosSnapshotInfoList") is not None:
            self._CosSnapshotInfoList = []
            for item in params.get("CosSnapshotInfoList"):
                obj = CosSnapShotInfo()
                obj._deserialize(item)
                self._CosSnapshotInfoList.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeViewsRequest(AbstractModel):
    r"""DescribeViews请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群实例ID
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""集群实例ID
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
        


class DescribeViewsResponse(AbstractModel):
    r"""DescribeViews返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterView: 集群维度视图
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterView: :class:`tencentcloud.es.v20180416.models.ClusterView`
        :param _NodesView: 节点维度视图
注意：此字段可能返回 null，表示取不到有效值。
        :type NodesView: list of NodeView
        :param _KibanasView: Kibana维度视图
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanasView: list of KibanaView
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ClusterView = None
        self._NodesView = None
        self._KibanasView = None
        self._RequestId = None

    @property
    def ClusterView(self):
        r"""集群维度视图
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.ClusterView`
        """
        return self._ClusterView

    @ClusterView.setter
    def ClusterView(self, ClusterView):
        self._ClusterView = ClusterView

    @property
    def NodesView(self):
        r"""节点维度视图
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of NodeView
        """
        return self._NodesView

    @NodesView.setter
    def NodesView(self, NodesView):
        self._NodesView = NodesView

    @property
    def KibanasView(self):
        r"""Kibana维度视图
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of KibanaView
        """
        return self._KibanasView

    @KibanasView.setter
    def KibanasView(self, KibanasView):
        self._KibanasView = KibanasView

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
        if params.get("ClusterView") is not None:
            self._ClusterView = ClusterView()
            self._ClusterView._deserialize(params.get("ClusterView"))
        if params.get("NodesView") is not None:
            self._NodesView = []
            for item in params.get("NodesView"):
                obj = NodeView()
                obj._deserialize(item)
                self._NodesView.append(obj)
        if params.get("KibanasView") is not None:
            self._KibanasView = []
            for item in params.get("KibanasView"):
                obj = KibanaView()
                obj._deserialize(item)
                self._KibanasView.append(obj)
        self._RequestId = params.get("RequestId")


class DiData(AbstractModel):
    r"""数据接入信息

    """

    def __init__(self):
        r"""
        :param _DiId: 数据接入id
注意：此字段可能返回 null，表示取不到有效值。
        :type DiId: str
        :param _CreateTime: 数据接入创建时间
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _Status: 数据接入状态，0处理中，1正常，-2删除中，-3已删除
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _DiDataSourceCvm: cvm数据源信息
注意：此字段可能返回 null，表示取不到有效值。
        :type DiDataSourceCvm: :class:`tencentcloud.es.v20180416.models.DiDataSourceCvm`
        :param _DiDataSourceTke: tke数据源信息
注意：此字段可能返回 null，表示取不到有效值。
        :type DiDataSourceTke: :class:`tencentcloud.es.v20180416.models.DiDataSourceTke`
        :param _DiDataSinkServerless: serverless目的端信息
注意：此字段可能返回 null，表示取不到有效值。
        :type DiDataSinkServerless: :class:`tencentcloud.es.v20180416.models.DiDataSinkServerless`
        :param _DiDataSourceType: 数据接入类型
注意：此字段可能返回 null，表示取不到有效值。
        :type DiDataSourceType: str
        """
        self._DiId = None
        self._CreateTime = None
        self._Status = None
        self._DiDataSourceCvm = None
        self._DiDataSourceTke = None
        self._DiDataSinkServerless = None
        self._DiDataSourceType = None

    @property
    def DiId(self):
        r"""数据接入id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DiId

    @DiId.setter
    def DiId(self, DiId):
        self._DiId = DiId

    @property
    def CreateTime(self):
        r"""数据接入创建时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Status(self):
        r"""数据接入状态，0处理中，1正常，-2删除中，-3已删除
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def DiDataSourceCvm(self):
        r"""cvm数据源信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiDataSourceCvm`
        """
        return self._DiDataSourceCvm

    @DiDataSourceCvm.setter
    def DiDataSourceCvm(self, DiDataSourceCvm):
        self._DiDataSourceCvm = DiDataSourceCvm

    @property
    def DiDataSourceTke(self):
        r"""tke数据源信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiDataSourceTke`
        """
        return self._DiDataSourceTke

    @DiDataSourceTke.setter
    def DiDataSourceTke(self, DiDataSourceTke):
        self._DiDataSourceTke = DiDataSourceTke

    @property
    def DiDataSinkServerless(self):
        r"""serverless目的端信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiDataSinkServerless`
        """
        return self._DiDataSinkServerless

    @DiDataSinkServerless.setter
    def DiDataSinkServerless(self, DiDataSinkServerless):
        self._DiDataSinkServerless = DiDataSinkServerless

    @property
    def DiDataSourceType(self):
        r"""数据接入类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DiDataSourceType

    @DiDataSourceType.setter
    def DiDataSourceType(self, DiDataSourceType):
        self._DiDataSourceType = DiDataSourceType


    def _deserialize(self, params):
        self._DiId = params.get("DiId")
        self._CreateTime = params.get("CreateTime")
        self._Status = params.get("Status")
        if params.get("DiDataSourceCvm") is not None:
            self._DiDataSourceCvm = DiDataSourceCvm()
            self._DiDataSourceCvm._deserialize(params.get("DiDataSourceCvm"))
        if params.get("DiDataSourceTke") is not None:
            self._DiDataSourceTke = DiDataSourceTke()
            self._DiDataSourceTke._deserialize(params.get("DiDataSourceTke"))
        if params.get("DiDataSinkServerless") is not None:
            self._DiDataSinkServerless = DiDataSinkServerless()
            self._DiDataSinkServerless._deserialize(params.get("DiDataSinkServerless"))
        self._DiDataSourceType = params.get("DiDataSourceType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiDataSinkServerless(AbstractModel):
    r"""数据接入serverless目的端信息

    """

    def __init__(self):
        r"""
        :param _ServerlessId: serverless实例id
注意：此字段可能返回 null，表示取不到有效值。
        :type ServerlessId: str
        """
        self._ServerlessId = None

    @property
    def ServerlessId(self):
        r"""serverless实例id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ServerlessId

    @ServerlessId.setter
    def ServerlessId(self, ServerlessId):
        self._ServerlessId = ServerlessId


    def _deserialize(self, params):
        self._ServerlessId = params.get("ServerlessId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiDataSourceCvm(AbstractModel):
    r"""数据接入cvm数据源信息

    """

    def __init__(self):
        r"""
        :param _VpcId: vpc id
注意：此字段可能返回 null，表示取不到有效值。
        :type VpcId: str
        :param _LogPaths: 采集路径列表
注意：此字段可能返回 null，表示取不到有效值。
        :type LogPaths: list of str
        :param _CvmInstances: cvm实例信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :type CvmInstances: list of DiDataSourceCvmInstance
        :param _CollectorId: 采集器id
注意：此字段可能返回 null，表示取不到有效值。
        :type CollectorId: str
        """
        self._VpcId = None
        self._LogPaths = None
        self._CvmInstances = None
        self._CollectorId = None

    @property
    def VpcId(self):
        r"""vpc id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def LogPaths(self):
        r"""采集路径列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._LogPaths

    @LogPaths.setter
    def LogPaths(self, LogPaths):
        self._LogPaths = LogPaths

    @property
    def CvmInstances(self):
        r"""cvm实例信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DiDataSourceCvmInstance
        """
        return self._CvmInstances

    @CvmInstances.setter
    def CvmInstances(self, CvmInstances):
        self._CvmInstances = CvmInstances

    @property
    def CollectorId(self):
        r"""采集器id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CollectorId

    @CollectorId.setter
    def CollectorId(self, CollectorId):
        self._CollectorId = CollectorId


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._LogPaths = params.get("LogPaths")
        if params.get("CvmInstances") is not None:
            self._CvmInstances = []
            for item in params.get("CvmInstances"):
                obj = DiDataSourceCvmInstance()
                obj._deserialize(item)
                self._CvmInstances.append(obj)
        self._CollectorId = params.get("CollectorId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiDataSourceCvmInstance(AbstractModel):
    r"""数据接入cvm实例信息

    """

    def __init__(self):
        r"""
        :param _InstanceId: cvm实例id
注意：此字段可能返回 null，表示取不到有效值。
        :type InstanceId: str
        :param _VpcId: vpc id
注意：此字段可能返回 null，表示取不到有效值。
        :type VpcId: str
        :param _SubnetId: 子网id
注意：此字段可能返回 null，表示取不到有效值。
        :type SubnetId: str
        :param _ErrMsg: 错误信息
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrMsg: str
        """
        self._InstanceId = None
        self._VpcId = None
        self._SubnetId = None
        self._ErrMsg = None

    @property
    def InstanceId(self):
        r"""cvm实例id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def VpcId(self):
        r"""vpc id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""子网id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def ErrMsg(self):
        r"""错误信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ErrMsg

    @ErrMsg.setter
    def ErrMsg(self, ErrMsg):
        self._ErrMsg = ErrMsg


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._ErrMsg = params.get("ErrMsg")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiDataSourceTke(AbstractModel):
    r"""数据接入tke数据源信息

    """

    def __init__(self):
        r"""
        :param _VpcId: vpc id
注意：此字段可能返回 null，表示取不到有效值。
        :type VpcId: str
        :param _TkeId: tke实例id
注意：此字段可能返回 null，表示取不到有效值。
        :type TkeId: str
        :param _CollectorId: 采集器id
注意：此字段可能返回 null，表示取不到有效值。
        :type CollectorId: str
        :param _CollectorName: 采集源名称
注意：此字段可能返回 null，表示取不到有效值。
        :type CollectorName: str
        :param _CollectorType: 采集器类型
注意：此字段可能返回 null，表示取不到有效值。
        :type CollectorType: str
        :param _CollectorVersion: 采集器版本
注意：此字段可能返回 null，表示取不到有效值。
        :type CollectorVersion: str
        :param _IncludeNamespaces: tke包含的命名空间
注意：此字段可能返回 null，表示取不到有效值。
        :type IncludeNamespaces: list of str
        :param _ExcludeNamespaces: tke不包含的命名空间
注意：此字段可能返回 null，表示取不到有效值。
        :type ExcludeNamespaces: list of str
        :param _PodLabelKeys: tke pod标签名
注意：此字段可能返回 null，表示取不到有效值。
        :type PodLabelKeys: list of str
        :param _PodLabelValues: tke pod标签值
注意：此字段可能返回 null，表示取不到有效值。
        :type PodLabelValues: list of str
        :param _ContainerName: tke容器名称
注意：此字段可能返回 null，表示取不到有效值。
        :type ContainerName: str
        :param _ConfigContent: tke采集器beat配置
注意：此字段可能返回 null，表示取不到有效值。
        :type ConfigContent: str
        :param _InputType: /
注意：此字段可能返回 null，表示取不到有效值。
        :type InputType: str
        :param _InputPath: TKE 日志采集路径
注意：此字段可能返回 null，表示取不到有效值。
        :type InputPath: str
        """
        self._VpcId = None
        self._TkeId = None
        self._CollectorId = None
        self._CollectorName = None
        self._CollectorType = None
        self._CollectorVersion = None
        self._IncludeNamespaces = None
        self._ExcludeNamespaces = None
        self._PodLabelKeys = None
        self._PodLabelValues = None
        self._ContainerName = None
        self._ConfigContent = None
        self._InputType = None
        self._InputPath = None

    @property
    def VpcId(self):
        r"""vpc id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def TkeId(self):
        r"""tke实例id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TkeId

    @TkeId.setter
    def TkeId(self, TkeId):
        self._TkeId = TkeId

    @property
    def CollectorId(self):
        r"""采集器id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CollectorId

    @CollectorId.setter
    def CollectorId(self, CollectorId):
        self._CollectorId = CollectorId

    @property
    def CollectorName(self):
        r"""采集源名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CollectorName

    @CollectorName.setter
    def CollectorName(self, CollectorName):
        self._CollectorName = CollectorName

    @property
    def CollectorType(self):
        r"""采集器类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CollectorType

    @CollectorType.setter
    def CollectorType(self, CollectorType):
        self._CollectorType = CollectorType

    @property
    def CollectorVersion(self):
        r"""采集器版本
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CollectorVersion

    @CollectorVersion.setter
    def CollectorVersion(self, CollectorVersion):
        self._CollectorVersion = CollectorVersion

    @property
    def IncludeNamespaces(self):
        r"""tke包含的命名空间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._IncludeNamespaces

    @IncludeNamespaces.setter
    def IncludeNamespaces(self, IncludeNamespaces):
        self._IncludeNamespaces = IncludeNamespaces

    @property
    def ExcludeNamespaces(self):
        r"""tke不包含的命名空间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._ExcludeNamespaces

    @ExcludeNamespaces.setter
    def ExcludeNamespaces(self, ExcludeNamespaces):
        self._ExcludeNamespaces = ExcludeNamespaces

    @property
    def PodLabelKeys(self):
        r"""tke pod标签名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._PodLabelKeys

    @PodLabelKeys.setter
    def PodLabelKeys(self, PodLabelKeys):
        self._PodLabelKeys = PodLabelKeys

    @property
    def PodLabelValues(self):
        r"""tke pod标签值
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._PodLabelValues

    @PodLabelValues.setter
    def PodLabelValues(self, PodLabelValues):
        self._PodLabelValues = PodLabelValues

    @property
    def ContainerName(self):
        r"""tke容器名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ContainerName

    @ContainerName.setter
    def ContainerName(self, ContainerName):
        self._ContainerName = ContainerName

    @property
    def ConfigContent(self):
        r"""tke采集器beat配置
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ConfigContent

    @ConfigContent.setter
    def ConfigContent(self, ConfigContent):
        self._ConfigContent = ConfigContent

    @property
    def InputType(self):
        r"""/
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InputType

    @InputType.setter
    def InputType(self, InputType):
        self._InputType = InputType

    @property
    def InputPath(self):
        r"""TKE 日志采集路径
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InputPath

    @InputPath.setter
    def InputPath(self, InputPath):
        self._InputPath = InputPath


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._TkeId = params.get("TkeId")
        self._CollectorId = params.get("CollectorId")
        self._CollectorName = params.get("CollectorName")
        self._CollectorType = params.get("CollectorType")
        self._CollectorVersion = params.get("CollectorVersion")
        self._IncludeNamespaces = params.get("IncludeNamespaces")
        self._ExcludeNamespaces = params.get("ExcludeNamespaces")
        self._PodLabelKeys = params.get("PodLabelKeys")
        self._PodLabelValues = params.get("PodLabelValues")
        self._ContainerName = params.get("ContainerName")
        self._ConfigContent = params.get("ConfigContent")
        self._InputType = params.get("InputType")
        self._InputPath = params.get("InputPath")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiSinkServerless(AbstractModel):
    r"""数据接入serverless目的端

    """

    def __init__(self):
        r"""
        :param _ServerlessId: serverless实例ID
        :type ServerlessId: str
        """
        self._ServerlessId = None

    @property
    def ServerlessId(self):
        r"""serverless实例ID
        :rtype: str
        """
        return self._ServerlessId

    @ServerlessId.setter
    def ServerlessId(self, ServerlessId):
        self._ServerlessId = ServerlessId


    def _deserialize(self, params):
        self._ServerlessId = params.get("ServerlessId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiSourceCvm(AbstractModel):
    r"""数据接入cvm数据源

    """

    def __init__(self):
        r"""
        :param _VpcId: <p>数据源所属vpc id，创建后不允许修改</p>
        :type VpcId: str
        :param _CvmIds: <p>cvm列表</p>
        :type CvmIds: list of str
        :param _LogPaths: <p>采集路径列表，支持通配符</p>
        :type LogPaths: list of str
        """
        self._VpcId = None
        self._CvmIds = None
        self._LogPaths = None

    @property
    def VpcId(self):
        r"""<p>数据源所属vpc id，创建后不允许修改</p>
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def CvmIds(self):
        r"""<p>cvm列表</p>
        :rtype: list of str
        """
        return self._CvmIds

    @CvmIds.setter
    def CvmIds(self, CvmIds):
        self._CvmIds = CvmIds

    @property
    def LogPaths(self):
        r"""<p>采集路径列表，支持通配符</p>
        :rtype: list of str
        """
        return self._LogPaths

    @LogPaths.setter
    def LogPaths(self, LogPaths):
        self._LogPaths = LogPaths


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._CvmIds = params.get("CvmIds")
        self._LogPaths = params.get("LogPaths")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiSourceTke(AbstractModel):
    r"""数据接入tke数据源

    """

    def __init__(self):
        r"""
        :param _VpcId: <p>数据源所属vpc id，创建后不允许修改</p>
        :type VpcId: str
        :param _TkeId: <p>tke实例id，创建后不允许修改</p>
        :type TkeId: str
        :param _IncludeNamespaces: <p>tke包含的命名空间</p>
        :type IncludeNamespaces: list of str
        :param _ExcludeNamespaces: <p>tke不包含的命名空间</p>
        :type ExcludeNamespaces: list of str
        :param _ContainerName: <p>tke容器名称</p>
        :type ContainerName: str
        :param _LogFilters: <p>tke日志内容过滤</p>
        :type LogFilters: str
        :param _ConfigContent: <p>tke beats配置项</p>
        :type ConfigContent: str
        :param _PodLabel: <p>tke pod标签</p>
        :type PodLabel: list of DiSourceTkePodLabel
        :param _InputType: <p>/</p>
        :type InputType: str
        :param _InputPath: <p>tke 日志采集路径</p>
        :type InputPath: str
        """
        self._VpcId = None
        self._TkeId = None
        self._IncludeNamespaces = None
        self._ExcludeNamespaces = None
        self._ContainerName = None
        self._LogFilters = None
        self._ConfigContent = None
        self._PodLabel = None
        self._InputType = None
        self._InputPath = None

    @property
    def VpcId(self):
        r"""<p>数据源所属vpc id，创建后不允许修改</p>
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def TkeId(self):
        r"""<p>tke实例id，创建后不允许修改</p>
        :rtype: str
        """
        return self._TkeId

    @TkeId.setter
    def TkeId(self, TkeId):
        self._TkeId = TkeId

    @property
    def IncludeNamespaces(self):
        r"""<p>tke包含的命名空间</p>
        :rtype: list of str
        """
        return self._IncludeNamespaces

    @IncludeNamespaces.setter
    def IncludeNamespaces(self, IncludeNamespaces):
        self._IncludeNamespaces = IncludeNamespaces

    @property
    def ExcludeNamespaces(self):
        r"""<p>tke不包含的命名空间</p>
        :rtype: list of str
        """
        return self._ExcludeNamespaces

    @ExcludeNamespaces.setter
    def ExcludeNamespaces(self, ExcludeNamespaces):
        self._ExcludeNamespaces = ExcludeNamespaces

    @property
    def ContainerName(self):
        r"""<p>tke容器名称</p>
        :rtype: str
        """
        return self._ContainerName

    @ContainerName.setter
    def ContainerName(self, ContainerName):
        self._ContainerName = ContainerName

    @property
    def LogFilters(self):
        r"""<p>tke日志内容过滤</p>
        :rtype: str
        """
        return self._LogFilters

    @LogFilters.setter
    def LogFilters(self, LogFilters):
        self._LogFilters = LogFilters

    @property
    def ConfigContent(self):
        r"""<p>tke beats配置项</p>
        :rtype: str
        """
        return self._ConfigContent

    @ConfigContent.setter
    def ConfigContent(self, ConfigContent):
        self._ConfigContent = ConfigContent

    @property
    def PodLabel(self):
        r"""<p>tke pod标签</p>
        :rtype: list of DiSourceTkePodLabel
        """
        return self._PodLabel

    @PodLabel.setter
    def PodLabel(self, PodLabel):
        self._PodLabel = PodLabel

    @property
    def InputType(self):
        r"""<p>/</p>
        :rtype: str
        """
        return self._InputType

    @InputType.setter
    def InputType(self, InputType):
        self._InputType = InputType

    @property
    def InputPath(self):
        r"""<p>tke 日志采集路径</p>
        :rtype: str
        """
        return self._InputPath

    @InputPath.setter
    def InputPath(self, InputPath):
        self._InputPath = InputPath


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._TkeId = params.get("TkeId")
        self._IncludeNamespaces = params.get("IncludeNamespaces")
        self._ExcludeNamespaces = params.get("ExcludeNamespaces")
        self._ContainerName = params.get("ContainerName")
        self._LogFilters = params.get("LogFilters")
        self._ConfigContent = params.get("ConfigContent")
        if params.get("PodLabel") is not None:
            self._PodLabel = []
            for item in params.get("PodLabel"):
                obj = DiSourceTkePodLabel()
                obj._deserialize(item)
                self._PodLabel.append(obj)
        self._InputType = params.get("InputType")
        self._InputPath = params.get("InputPath")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiSourceTkePodLabel(AbstractModel):
    r"""tke pod标签

    """

    def __init__(self):
        r"""
        :param _Key: 标签key
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: 标签value
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""标签key
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""标签value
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
        


class DiagnoseInstanceRequest(AbstractModel):
    r"""DiagnoseInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES实例ID
        :type InstanceId: str
        :param _DiagnoseJobs: 需要触发的诊断项
        :type DiagnoseJobs: list of str
        :param _DiagnoseIndices: 需要诊断的索引，支持通配符
        :type DiagnoseIndices: str
        """
        self._InstanceId = None
        self._DiagnoseJobs = None
        self._DiagnoseIndices = None

    @property
    def InstanceId(self):
        r"""ES实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def DiagnoseJobs(self):
        r"""需要触发的诊断项
        :rtype: list of str
        """
        return self._DiagnoseJobs

    @DiagnoseJobs.setter
    def DiagnoseJobs(self, DiagnoseJobs):
        self._DiagnoseJobs = DiagnoseJobs

    @property
    def DiagnoseIndices(self):
        r"""需要诊断的索引，支持通配符
        :rtype: str
        """
        return self._DiagnoseIndices

    @DiagnoseIndices.setter
    def DiagnoseIndices(self, DiagnoseIndices):
        self._DiagnoseIndices = DiagnoseIndices


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._DiagnoseJobs = params.get("DiagnoseJobs")
        self._DiagnoseIndices = params.get("DiagnoseIndices")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiagnoseInstanceResponse(AbstractModel):
    r"""DiagnoseInstance返回参数结构体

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


class DiagnoseJobMeta(AbstractModel):
    r"""智能运维支持的诊断项和元信息

    """

    def __init__(self):
        r"""
        :param _JobName: 智能运维诊断项英文名
        :type JobName: str
        :param _JobZhName: 智能运维诊断项中文名
        :type JobZhName: str
        :param _JobDescription: 智能运维诊断项描述
        :type JobDescription: str
        """
        self._JobName = None
        self._JobZhName = None
        self._JobDescription = None

    @property
    def JobName(self):
        r"""智能运维诊断项英文名
        :rtype: str
        """
        return self._JobName

    @JobName.setter
    def JobName(self, JobName):
        self._JobName = JobName

    @property
    def JobZhName(self):
        r"""智能运维诊断项中文名
        :rtype: str
        """
        return self._JobZhName

    @JobZhName.setter
    def JobZhName(self, JobZhName):
        self._JobZhName = JobZhName

    @property
    def JobDescription(self):
        r"""智能运维诊断项描述
        :rtype: str
        """
        return self._JobDescription

    @JobDescription.setter
    def JobDescription(self, JobDescription):
        self._JobDescription = JobDescription


    def _deserialize(self, params):
        self._JobName = params.get("JobName")
        self._JobZhName = params.get("JobZhName")
        self._JobDescription = params.get("JobDescription")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiagnoseJobResult(AbstractModel):
    r"""智能运维诊断项结果

    """

    def __init__(self):
        r"""
        :param _JobName: 诊断项名
        :type JobName: str
        :param _Status: 诊断项状态：-2失败，-1待重试，0运行中，1成功
        :type Status: int
        :param _Score: 诊断项得分
        :type Score: int
        :param _Summary: 诊断摘要
        :type Summary: str
        :param _Advise: 诊断建议
        :type Advise: str
        :param _Detail: 诊断详情
        :type Detail: str
        :param _MetricDetails: 诊断指标详情
注意：此字段可能返回 null，表示取不到有效值。
        :type MetricDetails: list of MetricDetail
        :param _LogDetails: 诊断日志详情
注意：此字段可能返回 null，表示取不到有效值。
        :type LogDetails: list of LogDetail
        :param _SettingDetails: 诊断配置详情
注意：此字段可能返回 null，表示取不到有效值。
        :type SettingDetails: list of SettingDetail
        """
        self._JobName = None
        self._Status = None
        self._Score = None
        self._Summary = None
        self._Advise = None
        self._Detail = None
        self._MetricDetails = None
        self._LogDetails = None
        self._SettingDetails = None

    @property
    def JobName(self):
        r"""诊断项名
        :rtype: str
        """
        return self._JobName

    @JobName.setter
    def JobName(self, JobName):
        self._JobName = JobName

    @property
    def Status(self):
        r"""诊断项状态：-2失败，-1待重试，0运行中，1成功
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Score(self):
        r"""诊断项得分
        :rtype: int
        """
        return self._Score

    @Score.setter
    def Score(self, Score):
        self._Score = Score

    @property
    def Summary(self):
        r"""诊断摘要
        :rtype: str
        """
        return self._Summary

    @Summary.setter
    def Summary(self, Summary):
        self._Summary = Summary

    @property
    def Advise(self):
        r"""诊断建议
        :rtype: str
        """
        return self._Advise

    @Advise.setter
    def Advise(self, Advise):
        self._Advise = Advise

    @property
    def Detail(self):
        r"""诊断详情
        :rtype: str
        """
        return self._Detail

    @Detail.setter
    def Detail(self, Detail):
        self._Detail = Detail

    @property
    def MetricDetails(self):
        r"""诊断指标详情
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of MetricDetail
        """
        return self._MetricDetails

    @MetricDetails.setter
    def MetricDetails(self, MetricDetails):
        self._MetricDetails = MetricDetails

    @property
    def LogDetails(self):
        r"""诊断日志详情
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of LogDetail
        """
        return self._LogDetails

    @LogDetails.setter
    def LogDetails(self, LogDetails):
        self._LogDetails = LogDetails

    @property
    def SettingDetails(self):
        r"""诊断配置详情
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SettingDetail
        """
        return self._SettingDetails

    @SettingDetails.setter
    def SettingDetails(self, SettingDetails):
        self._SettingDetails = SettingDetails


    def _deserialize(self, params):
        self._JobName = params.get("JobName")
        self._Status = params.get("Status")
        self._Score = params.get("Score")
        self._Summary = params.get("Summary")
        self._Advise = params.get("Advise")
        self._Detail = params.get("Detail")
        if params.get("MetricDetails") is not None:
            self._MetricDetails = []
            for item in params.get("MetricDetails"):
                obj = MetricDetail()
                obj._deserialize(item)
                self._MetricDetails.append(obj)
        if params.get("LogDetails") is not None:
            self._LogDetails = []
            for item in params.get("LogDetails"):
                obj = LogDetail()
                obj._deserialize(item)
                self._LogDetails.append(obj)
        if params.get("SettingDetails") is not None:
            self._SettingDetails = []
            for item in params.get("SettingDetails"):
                obj = SettingDetail()
                obj._deserialize(item)
                self._SettingDetails.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiagnoseResult(AbstractModel):
    r"""智能运维诊断结果

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES实例ID
        :type InstanceId: str
        :param _RequestId: 诊断报告ID
        :type RequestId: str
        :param _CreateTime: 诊断触发时间
        :type CreateTime: str
        :param _Completed: 诊断是否完成
        :type Completed: bool
        :param _Score: 诊断总得分
        :type Score: int
        :param _JobType: 诊断类型，2 定时诊断，3 客户手动触发诊断
        :type JobType: int
        :param _JobParam: 诊断参数，如诊断时间，诊断索引等
        :type JobParam: :class:`tencentcloud.es.v20180416.models.JobParam`
        :param _JobResults: 诊断项结果列表
        :type JobResults: list of DiagnoseJobResult
        """
        self._InstanceId = None
        self._RequestId = None
        self._CreateTime = None
        self._Completed = None
        self._Score = None
        self._JobType = None
        self._JobParam = None
        self._JobResults = None

    @property
    def InstanceId(self):
        r"""ES实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def RequestId(self):
        r"""诊断报告ID
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId

    @property
    def CreateTime(self):
        r"""诊断触发时间
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Completed(self):
        r"""诊断是否完成
        :rtype: bool
        """
        return self._Completed

    @Completed.setter
    def Completed(self, Completed):
        self._Completed = Completed

    @property
    def Score(self):
        r"""诊断总得分
        :rtype: int
        """
        return self._Score

    @Score.setter
    def Score(self, Score):
        self._Score = Score

    @property
    def JobType(self):
        r"""诊断类型，2 定时诊断，3 客户手动触发诊断
        :rtype: int
        """
        return self._JobType

    @JobType.setter
    def JobType(self, JobType):
        self._JobType = JobType

    @property
    def JobParam(self):
        r"""诊断参数，如诊断时间，诊断索引等
        :rtype: :class:`tencentcloud.es.v20180416.models.JobParam`
        """
        return self._JobParam

    @JobParam.setter
    def JobParam(self, JobParam):
        self._JobParam = JobParam

    @property
    def JobResults(self):
        r"""诊断项结果列表
        :rtype: list of DiagnoseJobResult
        """
        return self._JobResults

    @JobResults.setter
    def JobResults(self, JobResults):
        self._JobResults = JobResults


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._RequestId = params.get("RequestId")
        self._CreateTime = params.get("CreateTime")
        self._Completed = params.get("Completed")
        self._Score = params.get("Score")
        self._JobType = params.get("JobType")
        if params.get("JobParam") is not None:
            self._JobParam = JobParam()
            self._JobParam._deserialize(params.get("JobParam"))
        if params.get("JobResults") is not None:
            self._JobResults = []
            for item in params.get("JobResults"):
                obj = DiagnoseJobResult()
                obj._deserialize(item)
                self._JobResults.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DictInfo(AbstractModel):
    r"""ik插件词典信息

    """

    def __init__(self):
        r"""
        :param _Key: 词典键值
        :type Key: str
        :param _Name: 词典名称
        :type Name: str
        :param _Size: 词典大小，单位B
        :type Size: int
        """
        self._Key = None
        self._Name = None
        self._Size = None

    @property
    def Key(self):
        r"""词典键值
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Name(self):
        r"""词典名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Size(self):
        r"""词典大小，单位B
        :rtype: int
        """
        return self._Size

    @Size.setter
    def Size(self, Size):
        self._Size = Size


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Name = params.get("Name")
        self._Size = params.get("Size")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Dimension(AbstractModel):
    r"""智能运维指标维度

    """

    def __init__(self):
        r"""
        :param _Key: 智能运维指标维度Key
        :type Key: str
        :param _Value: 智能运维指标维度值
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""智能运维指标维度Key
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""智能运维指标维度值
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
        


class DiskCountRange(AbstractModel):
    r"""多盘的取值范围

    """

    def __init__(self):
        r"""
        :param _Min: 云盘块数下限
        :type Min: int
        :param _Max: 云盘块数上限
        :type Max: int
        """
        self._Min = None
        self._Max = None

    @property
    def Min(self):
        r"""云盘块数下限
        :rtype: int
        """
        return self._Min

    @Min.setter
    def Min(self, Min):
        self._Min = Min

    @property
    def Max(self):
        r"""云盘块数上限
        :rtype: int
        """
        return self._Max

    @Max.setter
    def Max(self, Max):
        self._Max = Max


    def _deserialize(self, params):
        self._Min = params.get("Min")
        self._Max = params.get("Max")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DiskSizeRange(AbstractModel):
    r"""磁盘大小范围

    """

    def __init__(self):
        r"""
        :param _Min: 最小值
        :type Min: int
        :param _Sml: 小刻度值
        :type Sml: int
        :param _Med: 中刻度值
        :type Med: int
        :param _Max: 最大值
        :type Max: int
        :param _DiskCountMin: 磁盘块数最小值
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskCountMin: int
        :param _DiskCountMax: 磁盘块数最大值
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskCountMax: int
        """
        self._Min = None
        self._Sml = None
        self._Med = None
        self._Max = None
        self._DiskCountMin = None
        self._DiskCountMax = None

    @property
    def Min(self):
        r"""最小值
        :rtype: int
        """
        return self._Min

    @Min.setter
    def Min(self, Min):
        self._Min = Min

    @property
    def Sml(self):
        r"""小刻度值
        :rtype: int
        """
        return self._Sml

    @Sml.setter
    def Sml(self, Sml):
        self._Sml = Sml

    @property
    def Med(self):
        r"""中刻度值
        :rtype: int
        """
        return self._Med

    @Med.setter
    def Med(self, Med):
        self._Med = Med

    @property
    def Max(self):
        r"""最大值
        :rtype: int
        """
        return self._Max

    @Max.setter
    def Max(self, Max):
        self._Max = Max

    @property
    def DiskCountMin(self):
        r"""磁盘块数最小值
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DiskCountMin

    @DiskCountMin.setter
    def DiskCountMin(self, DiskCountMin):
        self._DiskCountMin = DiskCountMin

    @property
    def DiskCountMax(self):
        r"""磁盘块数最大值
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DiskCountMax

    @DiskCountMax.setter
    def DiskCountMax(self, DiskCountMax):
        self._DiskCountMax = DiskCountMax


    def _deserialize(self, params):
        self._Min = params.get("Min")
        self._Sml = params.get("Sml")
        self._Med = params.get("Med")
        self._Max = params.get("Max")
        self._DiskCountMin = params.get("DiskCountMin")
        self._DiskCountMax = params.get("DiskCountMax")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnableScheduleOperationDuration(AbstractModel):
    r"""置放群组异步任务维护的时间段

    """

    def __init__(self):
        r"""
        :param _Periods: 支持开启异步任务的日期
注意：此字段可能返回 null，表示取不到有效值。
        :type Periods: list of str
        :param _TimeStart: 支持开启异步的开始时间
注意：此字段可能返回 null，表示取不到有效值。
        :type TimeStart: str
        :param _TimeEnd: 支持开启异步的结束时间
注意：此字段可能返回 null，表示取不到有效值。
        :type TimeEnd: str
        :param _TimeZone: 支持开启异步的时区
注意：此字段可能返回 null，表示取不到有效值。
        :type TimeZone: str
        """
        self._Periods = None
        self._TimeStart = None
        self._TimeEnd = None
        self._TimeZone = None

    @property
    def Periods(self):
        r"""支持开启异步任务的日期
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Periods

    @Periods.setter
    def Periods(self, Periods):
        self._Periods = Periods

    @property
    def TimeStart(self):
        r"""支持开启异步的开始时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TimeStart

    @TimeStart.setter
    def TimeStart(self, TimeStart):
        self._TimeStart = TimeStart

    @property
    def TimeEnd(self):
        r"""支持开启异步的结束时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TimeEnd

    @TimeEnd.setter
    def TimeEnd(self, TimeEnd):
        self._TimeEnd = TimeEnd

    @property
    def TimeZone(self):
        r"""支持开启异步的时区
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TimeZone

    @TimeZone.setter
    def TimeZone(self, TimeZone):
        self._TimeZone = TimeZone


    def _deserialize(self, params):
        self._Periods = params.get("Periods")
        self._TimeStart = params.get("TimeStart")
        self._TimeEnd = params.get("TimeEnd")
        self._TimeZone = params.get("TimeZone")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EsAcl(AbstractModel):
    r"""ES集群配置项

    """

    def __init__(self):
        r"""
        :param _BlackIpList: kibana访问黑名单
        :type BlackIpList: list of str
        :param _WhiteIpList: kibana访问白名单
        :type WhiteIpList: list of str
        """
        self._BlackIpList = None
        self._WhiteIpList = None

    @property
    def BlackIpList(self):
        r"""kibana访问黑名单
        :rtype: list of str
        """
        return self._BlackIpList

    @BlackIpList.setter
    def BlackIpList(self, BlackIpList):
        self._BlackIpList = BlackIpList

    @property
    def WhiteIpList(self):
        r"""kibana访问白名单
        :rtype: list of str
        """
        return self._WhiteIpList

    @WhiteIpList.setter
    def WhiteIpList(self, WhiteIpList):
        self._WhiteIpList = WhiteIpList


    def _deserialize(self, params):
        self._BlackIpList = params.get("BlackIpList")
        self._WhiteIpList = params.get("WhiteIpList")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EsConfigSetInfo(AbstractModel):
    r"""配置组信息

    """

    def __init__(self):
        r"""
        :param _Type: 配置组类型，如ldap,ad等
        :type Type: str
        :param _EsConfig: "{\"order\":0,\"url\":\"ldap://10.0.1.72:389\",\"bind_dn\":\"cn=admin,dc=tencent,dc=com\",\"user_search.base_dn\":\"dc=tencent,dc=com\",\"user_search.filter\":\"(cn={0})\",\"group_search.base_dn\":\"dc=tencent,dc=com\"}"
        :type EsConfig: str
        """
        self._Type = None
        self._EsConfig = None

    @property
    def Type(self):
        r"""配置组类型，如ldap,ad等
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def EsConfig(self):
        r""""{\"order\":0,\"url\":\"ldap://10.0.1.72:389\",\"bind_dn\":\"cn=admin,dc=tencent,dc=com\",\"user_search.base_dn\":\"dc=tencent,dc=com\",\"user_search.filter\":\"(cn={0})\",\"group_search.base_dn\":\"dc=tencent,dc=com\"}"
        :rtype: str
        """
        return self._EsConfig

    @EsConfig.setter
    def EsConfig(self, EsConfig):
        self._EsConfig = EsConfig


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._EsConfig = params.get("EsConfig")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EsDictionaryInfo(AbstractModel):
    r"""ES 词库信息

    """

    def __init__(self):
        r"""
        :param _MainDict: 启用词词典列表
        :type MainDict: list of DictInfo
        :param _Stopwords: 停用词词典列表
        :type Stopwords: list of DictInfo
        :param _QQDict: QQ分词词典列表
        :type QQDict: list of DictInfo
        :param _Synonym: 同义词词典列表
        :type Synonym: list of DictInfo
        :param _UpdateType: 更新词典类型
        :type UpdateType: str
        :param _AnsjMain: ansj启用词词典列表
注意：此字段可能返回 null，表示取不到有效值。
        :type AnsjMain: list of DictInfo
        :param _AnsjStop: ansj停用词词典列表
注意：此字段可能返回 null，表示取不到有效值。
        :type AnsjStop: list of DictInfo
        :param _AnsjAmbiguity: ansj歧义词库列表
注意：此字段可能返回 null，表示取不到有效值。
        :type AnsjAmbiguity: list of DictInfo
        :param _AnsjSynonyms: ansj同义词词典列表
注意：此字段可能返回 null，表示取不到有效值。
        :type AnsjSynonyms: list of DictInfo
        """
        self._MainDict = None
        self._Stopwords = None
        self._QQDict = None
        self._Synonym = None
        self._UpdateType = None
        self._AnsjMain = None
        self._AnsjStop = None
        self._AnsjAmbiguity = None
        self._AnsjSynonyms = None

    @property
    def MainDict(self):
        r"""启用词词典列表
        :rtype: list of DictInfo
        """
        return self._MainDict

    @MainDict.setter
    def MainDict(self, MainDict):
        self._MainDict = MainDict

    @property
    def Stopwords(self):
        r"""停用词词典列表
        :rtype: list of DictInfo
        """
        return self._Stopwords

    @Stopwords.setter
    def Stopwords(self, Stopwords):
        self._Stopwords = Stopwords

    @property
    def QQDict(self):
        r"""QQ分词词典列表
        :rtype: list of DictInfo
        """
        return self._QQDict

    @QQDict.setter
    def QQDict(self, QQDict):
        self._QQDict = QQDict

    @property
    def Synonym(self):
        r"""同义词词典列表
        :rtype: list of DictInfo
        """
        return self._Synonym

    @Synonym.setter
    def Synonym(self, Synonym):
        self._Synonym = Synonym

    @property
    def UpdateType(self):
        r"""更新词典类型
        :rtype: str
        """
        return self._UpdateType

    @UpdateType.setter
    def UpdateType(self, UpdateType):
        self._UpdateType = UpdateType

    @property
    def AnsjMain(self):
        r"""ansj启用词词典列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DictInfo
        """
        return self._AnsjMain

    @AnsjMain.setter
    def AnsjMain(self, AnsjMain):
        self._AnsjMain = AnsjMain

    @property
    def AnsjStop(self):
        r"""ansj停用词词典列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DictInfo
        """
        return self._AnsjStop

    @AnsjStop.setter
    def AnsjStop(self, AnsjStop):
        self._AnsjStop = AnsjStop

    @property
    def AnsjAmbiguity(self):
        r"""ansj歧义词库列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DictInfo
        """
        return self._AnsjAmbiguity

    @AnsjAmbiguity.setter
    def AnsjAmbiguity(self, AnsjAmbiguity):
        self._AnsjAmbiguity = AnsjAmbiguity

    @property
    def AnsjSynonyms(self):
        r"""ansj同义词词典列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DictInfo
        """
        return self._AnsjSynonyms

    @AnsjSynonyms.setter
    def AnsjSynonyms(self, AnsjSynonyms):
        self._AnsjSynonyms = AnsjSynonyms


    def _deserialize(self, params):
        if params.get("MainDict") is not None:
            self._MainDict = []
            for item in params.get("MainDict"):
                obj = DictInfo()
                obj._deserialize(item)
                self._MainDict.append(obj)
        if params.get("Stopwords") is not None:
            self._Stopwords = []
            for item in params.get("Stopwords"):
                obj = DictInfo()
                obj._deserialize(item)
                self._Stopwords.append(obj)
        if params.get("QQDict") is not None:
            self._QQDict = []
            for item in params.get("QQDict"):
                obj = DictInfo()
                obj._deserialize(item)
                self._QQDict.append(obj)
        if params.get("Synonym") is not None:
            self._Synonym = []
            for item in params.get("Synonym"):
                obj = DictInfo()
                obj._deserialize(item)
                self._Synonym.append(obj)
        self._UpdateType = params.get("UpdateType")
        if params.get("AnsjMain") is not None:
            self._AnsjMain = []
            for item in params.get("AnsjMain"):
                obj = DictInfo()
                obj._deserialize(item)
                self._AnsjMain.append(obj)
        if params.get("AnsjStop") is not None:
            self._AnsjStop = []
            for item in params.get("AnsjStop"):
                obj = DictInfo()
                obj._deserialize(item)
                self._AnsjStop.append(obj)
        if params.get("AnsjAmbiguity") is not None:
            self._AnsjAmbiguity = []
            for item in params.get("AnsjAmbiguity"):
                obj = DictInfo()
                obj._deserialize(item)
                self._AnsjAmbiguity.append(obj)
        if params.get("AnsjSynonyms") is not None:
            self._AnsjSynonyms = []
            for item in params.get("AnsjSynonyms"):
                obj = DictInfo()
                obj._deserialize(item)
                self._AnsjSynonyms.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EsPublicAcl(AbstractModel):
    r"""ES公网访问控制信息

    """

    def __init__(self):
        r"""
        :param _BlackIpList: 访问黑名单
        :type BlackIpList: list of str
        :param _WhiteIpList: 访问白名单
        :type WhiteIpList: list of str
        """
        self._BlackIpList = None
        self._WhiteIpList = None

    @property
    def BlackIpList(self):
        r"""访问黑名单
        :rtype: list of str
        """
        return self._BlackIpList

    @BlackIpList.setter
    def BlackIpList(self, BlackIpList):
        self._BlackIpList = BlackIpList

    @property
    def WhiteIpList(self):
        r"""访问白名单
        :rtype: list of str
        """
        return self._WhiteIpList

    @WhiteIpList.setter
    def WhiteIpList(self, WhiteIpList):
        self._WhiteIpList = WhiteIpList


    def _deserialize(self, params):
        self._BlackIpList = params.get("BlackIpList")
        self._WhiteIpList = params.get("WhiteIpList")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventDataDetail(AbstractModel):
    r"""事件详情

    """

    def __init__(self):
        r"""
        :param _EventName: <p>事件名称</p>
        :type EventName: str
        :param _EventImportance: <p>事件重要程度;0: 一般  1: 重要</p>
        :type EventImportance: int
        :param _EventContent: <p>事件内容</p>
        :type EventContent: str
        :param _InstanceId: <p>ES集群id</p>
        :type InstanceId: str
        :param _InstanceName: <p>集群名称</p>
        :type InstanceName: str
        :param _NodeId: <p>节点Id</p>
        :type NodeId: str
        :param _NodeRole: <p>节点类型</p>
        :type NodeRole: str
        :param _EventStatus: <p>事件状态,0:待处理，1:处理中，2:处理完成</p>
        :type EventStatus: int
        :param _EventType: <p>事件类型;1：硬件异常；2：用户变更；3：智能运维</p>
        :type EventType: int
        :param _EventTaskId: <p>事件任务id</p>
        :type EventTaskId: int
        :param _EventIsolationStatus: <p>节点隔离状态，0:未隔离；1:已隔离</p>
        :type EventIsolationStatus: int
        :param _StartTime: <p>开始时间</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间</p>
        :type EndTime: str
        :param _SubEventType: <p>子事件异常类型</p>
        :type SubEventType: int
        :param _CvmRepairId: <p>cvm维修任务Id</p>
        :type CvmRepairId: str
        :param _ProcessType: <p>处理类型</p>
        :type ProcessType: str
        :param _SubEventName: <p>子事件名称</p>
        :type SubEventName: str
        """
        self._EventName = None
        self._EventImportance = None
        self._EventContent = None
        self._InstanceId = None
        self._InstanceName = None
        self._NodeId = None
        self._NodeRole = None
        self._EventStatus = None
        self._EventType = None
        self._EventTaskId = None
        self._EventIsolationStatus = None
        self._StartTime = None
        self._EndTime = None
        self._SubEventType = None
        self._CvmRepairId = None
        self._ProcessType = None
        self._SubEventName = None

    @property
    def EventName(self):
        r"""<p>事件名称</p>
        :rtype: str
        """
        return self._EventName

    @EventName.setter
    def EventName(self, EventName):
        self._EventName = EventName

    @property
    def EventImportance(self):
        r"""<p>事件重要程度;0: 一般  1: 重要</p>
        :rtype: int
        """
        return self._EventImportance

    @EventImportance.setter
    def EventImportance(self, EventImportance):
        self._EventImportance = EventImportance

    @property
    def EventContent(self):
        r"""<p>事件内容</p>
        :rtype: str
        """
        return self._EventContent

    @EventContent.setter
    def EventContent(self, EventContent):
        self._EventContent = EventContent

    @property
    def InstanceId(self):
        r"""<p>ES集群id</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceName(self):
        r"""<p>集群名称</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def NodeId(self):
        r"""<p>节点Id</p>
        :rtype: str
        """
        return self._NodeId

    @NodeId.setter
    def NodeId(self, NodeId):
        self._NodeId = NodeId

    @property
    def NodeRole(self):
        r"""<p>节点类型</p>
        :rtype: str
        """
        return self._NodeRole

    @NodeRole.setter
    def NodeRole(self, NodeRole):
        self._NodeRole = NodeRole

    @property
    def EventStatus(self):
        r"""<p>事件状态,0:待处理，1:处理中，2:处理完成</p>
        :rtype: int
        """
        return self._EventStatus

    @EventStatus.setter
    def EventStatus(self, EventStatus):
        self._EventStatus = EventStatus

    @property
    def EventType(self):
        r"""<p>事件类型;1：硬件异常；2：用户变更；3：智能运维</p>
        :rtype: int
        """
        return self._EventType

    @EventType.setter
    def EventType(self, EventType):
        self._EventType = EventType

    @property
    def EventTaskId(self):
        r"""<p>事件任务id</p>
        :rtype: int
        """
        return self._EventTaskId

    @EventTaskId.setter
    def EventTaskId(self, EventTaskId):
        self._EventTaskId = EventTaskId

    @property
    def EventIsolationStatus(self):
        r"""<p>节点隔离状态，0:未隔离；1:已隔离</p>
        :rtype: int
        """
        return self._EventIsolationStatus

    @EventIsolationStatus.setter
    def EventIsolationStatus(self, EventIsolationStatus):
        self._EventIsolationStatus = EventIsolationStatus

    @property
    def StartTime(self):
        r"""<p>开始时间</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def SubEventType(self):
        r"""<p>子事件异常类型</p>
        :rtype: int
        """
        return self._SubEventType

    @SubEventType.setter
    def SubEventType(self, SubEventType):
        self._SubEventType = SubEventType

    @property
    def CvmRepairId(self):
        r"""<p>cvm维修任务Id</p>
        :rtype: str
        """
        return self._CvmRepairId

    @CvmRepairId.setter
    def CvmRepairId(self, CvmRepairId):
        self._CvmRepairId = CvmRepairId

    @property
    def ProcessType(self):
        r"""<p>处理类型</p>
        :rtype: str
        """
        return self._ProcessType

    @ProcessType.setter
    def ProcessType(self, ProcessType):
        self._ProcessType = ProcessType

    @property
    def SubEventName(self):
        r"""<p>子事件名称</p>
        :rtype: str
        """
        return self._SubEventName

    @SubEventName.setter
    def SubEventName(self, SubEventName):
        self._SubEventName = SubEventName


    def _deserialize(self, params):
        self._EventName = params.get("EventName")
        self._EventImportance = params.get("EventImportance")
        self._EventContent = params.get("EventContent")
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._NodeId = params.get("NodeId")
        self._NodeRole = params.get("NodeRole")
        self._EventStatus = params.get("EventStatus")
        self._EventType = params.get("EventType")
        self._EventTaskId = params.get("EventTaskId")
        self._EventIsolationStatus = params.get("EventIsolationStatus")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._SubEventType = params.get("SubEventType")
        self._CvmRepairId = params.get("CvmRepairId")
        self._ProcessType = params.get("ProcessType")
        self._SubEventName = params.get("SubEventName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventDataInfoOverview(AbstractModel):
    r"""事件中心记录信息

    """

    def __init__(self):
        r"""
        :param _EventType: <p>1：硬件异常；2：用户变更；3：智能运维</p>
        :type EventType: int
        :param _EventTaskId: <p>事件任务Id</p>
        :type EventTaskId: int
        :param _EventName: <p>事件名称</p>
        :type EventName: str
        :param _EventImportance: <p>事件重要程度;0: 一般  1: 重要</p>
        :type EventImportance: int
        :param _EventContent: <p>事件内容</p>
        :type EventContent: str
        :param _InstanceId: <p>ES集群Id</p>
        :type InstanceId: str
        :param _InstanceName: <p>集群名称</p>
        :type InstanceName: str
        :param _NodeId: <p>ES集群节点id</p>
        :type NodeId: str
        :param _NodeRole: <p>节点类型</p>
        :type NodeRole: str
        :param _EventStatus: <p>事件状态：0:待处理，1:处理中，2:处理完成</p>
        :type EventStatus: int
        :param _StartTime: <p>事件发生时间</p>
        :type StartTime: str
        :param _EndTime: <p>事件结束时间</p>
        :type EndTime: str
        :param _SubEventType: <p>子事件类型</p>
        :type SubEventType: int
        :param _SubEventName: <p>子事件名称</p>
        :type SubEventName: str
        :param _EventScope: <p>事件范围</p><p>枚举值：</p><ul><li>0： 实例级</li><li>1： 账号级</li></ul>
        :type EventScope: int
        :param _ExpandDetail: <p>展开详情</p>
        :type ExpandDetail: str
        """
        self._EventType = None
        self._EventTaskId = None
        self._EventName = None
        self._EventImportance = None
        self._EventContent = None
        self._InstanceId = None
        self._InstanceName = None
        self._NodeId = None
        self._NodeRole = None
        self._EventStatus = None
        self._StartTime = None
        self._EndTime = None
        self._SubEventType = None
        self._SubEventName = None
        self._EventScope = None
        self._ExpandDetail = None

    @property
    def EventType(self):
        r"""<p>1：硬件异常；2：用户变更；3：智能运维</p>
        :rtype: int
        """
        return self._EventType

    @EventType.setter
    def EventType(self, EventType):
        self._EventType = EventType

    @property
    def EventTaskId(self):
        r"""<p>事件任务Id</p>
        :rtype: int
        """
        return self._EventTaskId

    @EventTaskId.setter
    def EventTaskId(self, EventTaskId):
        self._EventTaskId = EventTaskId

    @property
    def EventName(self):
        r"""<p>事件名称</p>
        :rtype: str
        """
        return self._EventName

    @EventName.setter
    def EventName(self, EventName):
        self._EventName = EventName

    @property
    def EventImportance(self):
        r"""<p>事件重要程度;0: 一般  1: 重要</p>
        :rtype: int
        """
        return self._EventImportance

    @EventImportance.setter
    def EventImportance(self, EventImportance):
        self._EventImportance = EventImportance

    @property
    def EventContent(self):
        r"""<p>事件内容</p>
        :rtype: str
        """
        return self._EventContent

    @EventContent.setter
    def EventContent(self, EventContent):
        self._EventContent = EventContent

    @property
    def InstanceId(self):
        r"""<p>ES集群Id</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceName(self):
        r"""<p>集群名称</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def NodeId(self):
        r"""<p>ES集群节点id</p>
        :rtype: str
        """
        return self._NodeId

    @NodeId.setter
    def NodeId(self, NodeId):
        self._NodeId = NodeId

    @property
    def NodeRole(self):
        r"""<p>节点类型</p>
        :rtype: str
        """
        return self._NodeRole

    @NodeRole.setter
    def NodeRole(self, NodeRole):
        self._NodeRole = NodeRole

    @property
    def EventStatus(self):
        r"""<p>事件状态：0:待处理，1:处理中，2:处理完成</p>
        :rtype: int
        """
        return self._EventStatus

    @EventStatus.setter
    def EventStatus(self, EventStatus):
        self._EventStatus = EventStatus

    @property
    def StartTime(self):
        r"""<p>事件发生时间</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>事件结束时间</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def SubEventType(self):
        r"""<p>子事件类型</p>
        :rtype: int
        """
        return self._SubEventType

    @SubEventType.setter
    def SubEventType(self, SubEventType):
        self._SubEventType = SubEventType

    @property
    def SubEventName(self):
        r"""<p>子事件名称</p>
        :rtype: str
        """
        return self._SubEventName

    @SubEventName.setter
    def SubEventName(self, SubEventName):
        self._SubEventName = SubEventName

    @property
    def EventScope(self):
        r"""<p>事件范围</p><p>枚举值：</p><ul><li>0： 实例级</li><li>1： 账号级</li></ul>
        :rtype: int
        """
        return self._EventScope

    @EventScope.setter
    def EventScope(self, EventScope):
        self._EventScope = EventScope

    @property
    def ExpandDetail(self):
        r"""<p>展开详情</p>
        :rtype: str
        """
        return self._ExpandDetail

    @ExpandDetail.setter
    def ExpandDetail(self, ExpandDetail):
        self._ExpandDetail = ExpandDetail


    def _deserialize(self, params):
        self._EventType = params.get("EventType")
        self._EventTaskId = params.get("EventTaskId")
        self._EventName = params.get("EventName")
        self._EventImportance = params.get("EventImportance")
        self._EventContent = params.get("EventContent")
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._NodeId = params.get("NodeId")
        self._NodeRole = params.get("NodeRole")
        self._EventStatus = params.get("EventStatus")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._SubEventType = params.get("SubEventType")
        self._SubEventName = params.get("SubEventName")
        self._EventScope = params.get("EventScope")
        self._ExpandDetail = params.get("ExpandDetail")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventTypeInfo(AbstractModel):
    r"""事件类型详情结构

    """

    def __init__(self):
        r"""
        :param _EventType: <p>事件类型</p>
        :type EventType: int
        :param _EventTypeName: <p>事件名称</p>
        :type EventTypeName: str
        """
        self._EventType = None
        self._EventTypeName = None

    @property
    def EventType(self):
        r"""<p>事件类型</p>
        :rtype: int
        """
        return self._EventType

    @EventType.setter
    def EventType(self, EventType):
        self._EventType = EventType

    @property
    def EventTypeName(self):
        r"""<p>事件名称</p>
        :rtype: str
        """
        return self._EventTypeName

    @EventTypeName.setter
    def EventTypeName(self, EventTypeName):
        self._EventTypeName = EventTypeName


    def _deserialize(self, params):
        self._EventType = params.get("EventType")
        self._EventTypeName = params.get("EventTypeName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ExportIpTraceLogRequest(AbstractModel):
    r"""ExportIpTraceLog请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>ES集群ID</p>
        :type InstanceId: str
        :param _StartTime: <p>开始时间</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间</p>
        :type EndTime: str
        :param _Offset: <p>起始偏移量</p>
        :type Offset: int
        :param _Limit: <p>数据条数</p>
        :type Limit: int
        :param _RemoteIp: <p>访问IP</p>
        :type RemoteIp: list of str
        :param _TraceType: <p>Request/Response 请求/返回, 非必填</p>
        :type TraceType: list of str
        :param _NetType: <p>Public/Private 公网访问/内网访问, 非必填</p>
        :type NetType: list of str
        :param _ReqTypeOrRspStatus: <p>POST/GET/PUT/DELETE/HEAD/OPTIONS/PATCH/CONNECT/TRACE/CONNECT等, 非必填</p>
        :type ReqTypeOrRspStatus: list of str
        :param _SearchKey: <p>关键字模糊查询，支持Lucene Query String</p>
        :type SearchKey: str
        :param _Uri: <p>uri搜索</p>
        :type Uri: str
        :param _NodeIp: <p>集群节点IP</p>
        :type NodeIp: list of str
        """
        self._InstanceId = None
        self._StartTime = None
        self._EndTime = None
        self._Offset = None
        self._Limit = None
        self._RemoteIp = None
        self._TraceType = None
        self._NetType = None
        self._ReqTypeOrRspStatus = None
        self._SearchKey = None
        self._Uri = None
        self._NodeIp = None

    @property
    def InstanceId(self):
        r"""<p>ES集群ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StartTime(self):
        r"""<p>开始时间</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Offset(self):
        r"""<p>起始偏移量</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>数据条数</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def RemoteIp(self):
        r"""<p>访问IP</p>
        :rtype: list of str
        """
        return self._RemoteIp

    @RemoteIp.setter
    def RemoteIp(self, RemoteIp):
        self._RemoteIp = RemoteIp

    @property
    def TraceType(self):
        r"""<p>Request/Response 请求/返回, 非必填</p>
        :rtype: list of str
        """
        return self._TraceType

    @TraceType.setter
    def TraceType(self, TraceType):
        self._TraceType = TraceType

    @property
    def NetType(self):
        r"""<p>Public/Private 公网访问/内网访问, 非必填</p>
        :rtype: list of str
        """
        return self._NetType

    @NetType.setter
    def NetType(self, NetType):
        self._NetType = NetType

    @property
    def ReqTypeOrRspStatus(self):
        r"""<p>POST/GET/PUT/DELETE/HEAD/OPTIONS/PATCH/CONNECT/TRACE/CONNECT等, 非必填</p>
        :rtype: list of str
        """
        return self._ReqTypeOrRspStatus

    @ReqTypeOrRspStatus.setter
    def ReqTypeOrRspStatus(self, ReqTypeOrRspStatus):
        self._ReqTypeOrRspStatus = ReqTypeOrRspStatus

    @property
    def SearchKey(self):
        r"""<p>关键字模糊查询，支持Lucene Query String</p>
        :rtype: str
        """
        return self._SearchKey

    @SearchKey.setter
    def SearchKey(self, SearchKey):
        self._SearchKey = SearchKey

    @property
    def Uri(self):
        r"""<p>uri搜索</p>
        :rtype: str
        """
        return self._Uri

    @Uri.setter
    def Uri(self, Uri):
        self._Uri = Uri

    @property
    def NodeIp(self):
        r"""<p>集群节点IP</p>
        :rtype: list of str
        """
        return self._NodeIp

    @NodeIp.setter
    def NodeIp(self, NodeIp):
        self._NodeIp = NodeIp


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._RemoteIp = params.get("RemoteIp")
        self._TraceType = params.get("TraceType")
        self._NetType = params.get("NetType")
        self._ReqTypeOrRspStatus = params.get("ReqTypeOrRspStatus")
        self._SearchKey = params.get("SearchKey")
        self._Uri = params.get("Uri")
        self._NodeIp = params.get("NodeIp")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ExportIpTraceLogResponse(AbstractModel):
    r"""ExportIpTraceLog返回参数结构体

    """

    def __init__(self):
        r"""
        :param _IpTraceList: <p>IP时间列表</p>
        :type IpTraceList: list of IpTimePair
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._IpTraceList = None
        self._RequestId = None

    @property
    def IpTraceList(self):
        r"""<p>IP时间列表</p>
        :rtype: list of IpTimePair
        """
        return self._IpTraceList

    @IpTraceList.setter
    def IpTraceList(self, IpTraceList):
        self._IpTraceList = IpTraceList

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
        if params.get("IpTraceList") is not None:
            self._IpTraceList = []
            for item in params.get("IpTraceList"):
                obj = IpTimePair()
                obj._deserialize(item)
                self._IpTraceList.append(obj)
        self._RequestId = params.get("RequestId")


class Failures(AbstractModel):
    r"""索引备份失败的数据结构

    """

    def __init__(self):
        r"""
        :param _Index: 备份失败的索引名称
注意：此字段可能返回 null，表示取不到有效值。
        :type Index: str
        :param _ShardId: 快照失败的分片号
注意：此字段可能返回 null，表示取不到有效值。
        :type ShardId: int
        :param _Reason: 快照失败的原因
注意：此字段可能返回 null，表示取不到有效值。
        :type Reason: str
        :param _Status: 快照失败的状态
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        """
        self._Index = None
        self._ShardId = None
        self._Reason = None
        self._Status = None

    @property
    def Index(self):
        r"""备份失败的索引名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Index

    @Index.setter
    def Index(self, Index):
        self._Index = Index

    @property
    def ShardId(self):
        r"""快照失败的分片号
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ShardId

    @ShardId.setter
    def ShardId(self, ShardId):
        self._ShardId = ShardId

    @property
    def Reason(self):
        r"""快照失败的原因
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Reason

    @Reason.setter
    def Reason(self, Reason):
        self._Reason = Reason

    @property
    def Status(self):
        r"""快照失败的状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._Index = params.get("Index")
        self._ShardId = params.get("ShardId")
        self._Reason = params.get("Reason")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class FamilyResourceStat(AbstractModel):
    r"""机型族下单个机型族的资源可用性明细

    """

    def __init__(self):
        r"""
        :param _InsFamily: <p>机型族，如 &quot;SA5&quot;</p>
        :type InsFamily: str
        :param _CvmAvailable: <p>CVM资源是否有货</p>
        :type CvmAvailable: bool
        :param _SysDiskAvailable: <p>系统盘资源是否有货</p>
        :type SysDiskAvailable: bool
        :param _DiskAvailable: <p>该盘型数据盘资源是否有货</p>
        :type DiskAvailable: bool
        :param _Purchasable: <p>三类资源是否全部有货(可直接购买)</p>
        :type Purchasable: bool
        :param _MissingResources: <p>缺少的资源，取值 CVM/SYSDISK/DISK；为空表示不缺</p>
        :type MissingResources: list of str
        """
        self._InsFamily = None
        self._CvmAvailable = None
        self._SysDiskAvailable = None
        self._DiskAvailable = None
        self._Purchasable = None
        self._MissingResources = None

    @property
    def InsFamily(self):
        r"""<p>机型族，如 &quot;SA5&quot;</p>
        :rtype: str
        """
        return self._InsFamily

    @InsFamily.setter
    def InsFamily(self, InsFamily):
        self._InsFamily = InsFamily

    @property
    def CvmAvailable(self):
        r"""<p>CVM资源是否有货</p>
        :rtype: bool
        """
        return self._CvmAvailable

    @CvmAvailable.setter
    def CvmAvailable(self, CvmAvailable):
        self._CvmAvailable = CvmAvailable

    @property
    def SysDiskAvailable(self):
        r"""<p>系统盘资源是否有货</p>
        :rtype: bool
        """
        return self._SysDiskAvailable

    @SysDiskAvailable.setter
    def SysDiskAvailable(self, SysDiskAvailable):
        self._SysDiskAvailable = SysDiskAvailable

    @property
    def DiskAvailable(self):
        r"""<p>该盘型数据盘资源是否有货</p>
        :rtype: bool
        """
        return self._DiskAvailable

    @DiskAvailable.setter
    def DiskAvailable(self, DiskAvailable):
        self._DiskAvailable = DiskAvailable

    @property
    def Purchasable(self):
        r"""<p>三类资源是否全部有货(可直接购买)</p>
        :rtype: bool
        """
        return self._Purchasable

    @Purchasable.setter
    def Purchasable(self, Purchasable):
        self._Purchasable = Purchasable

    @property
    def MissingResources(self):
        r"""<p>缺少的资源，取值 CVM/SYSDISK/DISK；为空表示不缺</p>
        :rtype: list of str
        """
        return self._MissingResources

    @MissingResources.setter
    def MissingResources(self, MissingResources):
        self._MissingResources = MissingResources


    def _deserialize(self, params):
        self._InsFamily = params.get("InsFamily")
        self._CvmAvailable = params.get("CvmAvailable")
        self._SysDiskAvailable = params.get("SysDiskAvailable")
        self._DiskAvailable = params.get("DiskAvailable")
        self._Purchasable = params.get("Purchasable")
        self._MissingResources = params.get("MissingResources")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetDiagnoseSettingsRequest(AbstractModel):
    r"""GetDiagnoseSettings请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES实例ID
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""ES实例ID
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
        


class GetDiagnoseSettingsResponse(AbstractModel):
    r"""GetDiagnoseSettings返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DiagnoseJobMetas: 智能运维诊断项和元信息
        :type DiagnoseJobMetas: list of DiagnoseJobMeta
        :param _Status: 0：开启智能运维；-1：关闭智能运维
        :type Status: int
        :param _CronTime: 智能运维每天定时巡检时间
        :type CronTime: str
        :param _Count: 智能运维当天已手动触发诊断次数
        :type Count: int
        :param _MaxCount: 智能运维每天最大可手动触发次数
        :type MaxCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DiagnoseJobMetas = None
        self._Status = None
        self._CronTime = None
        self._Count = None
        self._MaxCount = None
        self._RequestId = None

    @property
    def DiagnoseJobMetas(self):
        r"""智能运维诊断项和元信息
        :rtype: list of DiagnoseJobMeta
        """
        return self._DiagnoseJobMetas

    @DiagnoseJobMetas.setter
    def DiagnoseJobMetas(self, DiagnoseJobMetas):
        self._DiagnoseJobMetas = DiagnoseJobMetas

    @property
    def Status(self):
        r"""0：开启智能运维；-1：关闭智能运维
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CronTime(self):
        r"""智能运维每天定时巡检时间
        :rtype: str
        """
        return self._CronTime

    @CronTime.setter
    def CronTime(self, CronTime):
        self._CronTime = CronTime

    @property
    def Count(self):
        r"""智能运维当天已手动触发诊断次数
        :rtype: int
        """
        return self._Count

    @Count.setter
    def Count(self, Count):
        self._Count = Count

    @property
    def MaxCount(self):
        r"""智能运维每天最大可手动触发次数
        :rtype: int
        """
        return self._MaxCount

    @MaxCount.setter
    def MaxCount(self, MaxCount):
        self._MaxCount = MaxCount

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
        if params.get("DiagnoseJobMetas") is not None:
            self._DiagnoseJobMetas = []
            for item in params.get("DiagnoseJobMetas"):
                obj = DiagnoseJobMeta()
                obj._deserialize(item)
                self._DiagnoseJobMetas.append(obj)
        self._Status = params.get("Status")
        self._CronTime = params.get("CronTime")
        self._Count = params.get("Count")
        self._MaxCount = params.get("MaxCount")
        self._RequestId = params.get("RequestId")


class GetIpTraceStatusRequest(AbstractModel):
    r"""GetIpTraceStatus请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>集群ID</p>
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""<p>集群ID</p>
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
        


class GetIpTraceStatusResponse(AbstractModel):
    r"""GetIpTraceStatus返回参数结构体

    """

    def __init__(self):
        r"""
        :param _OpenIpTrace: <p>是否开启IP溯源</p>
        :type OpenIpTrace: bool
        :param _DurationTime: <p>IP溯源开启持续时间，单位：秒</p>
        :type DurationTime: int
        :param _IpTraceConfig: <p>IP溯源配置</p>
        :type IpTraceConfig: :class:`tencentcloud.es.v20180416.models.IpTraceConfig`
        :param _LastStartTime: <p>上次执行时间</p>
        :type LastStartTime: str
        :param _LastEndTime: <p>上次关闭时间</p>
        :type LastEndTime: str
        :param _FilterKibanaIp: <p>是否过滤Kibana节点IP</p>
        :type FilterKibanaIp: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._OpenIpTrace = None
        self._DurationTime = None
        self._IpTraceConfig = None
        self._LastStartTime = None
        self._LastEndTime = None
        self._FilterKibanaIp = None
        self._RequestId = None

    @property
    def OpenIpTrace(self):
        r"""<p>是否开启IP溯源</p>
        :rtype: bool
        """
        return self._OpenIpTrace

    @OpenIpTrace.setter
    def OpenIpTrace(self, OpenIpTrace):
        self._OpenIpTrace = OpenIpTrace

    @property
    def DurationTime(self):
        r"""<p>IP溯源开启持续时间，单位：秒</p>
        :rtype: int
        """
        return self._DurationTime

    @DurationTime.setter
    def DurationTime(self, DurationTime):
        self._DurationTime = DurationTime

    @property
    def IpTraceConfig(self):
        r"""<p>IP溯源配置</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.IpTraceConfig`
        """
        return self._IpTraceConfig

    @IpTraceConfig.setter
    def IpTraceConfig(self, IpTraceConfig):
        self._IpTraceConfig = IpTraceConfig

    @property
    def LastStartTime(self):
        r"""<p>上次执行时间</p>
        :rtype: str
        """
        return self._LastStartTime

    @LastStartTime.setter
    def LastStartTime(self, LastStartTime):
        self._LastStartTime = LastStartTime

    @property
    def LastEndTime(self):
        r"""<p>上次关闭时间</p>
        :rtype: str
        """
        return self._LastEndTime

    @LastEndTime.setter
    def LastEndTime(self, LastEndTime):
        self._LastEndTime = LastEndTime

    @property
    def FilterKibanaIp(self):
        r"""<p>是否过滤Kibana节点IP</p>
        :rtype: bool
        """
        return self._FilterKibanaIp

    @FilterKibanaIp.setter
    def FilterKibanaIp(self, FilterKibanaIp):
        self._FilterKibanaIp = FilterKibanaIp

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
        self._OpenIpTrace = params.get("OpenIpTrace")
        self._DurationTime = params.get("DurationTime")
        if params.get("IpTraceConfig") is not None:
            self._IpTraceConfig = IpTraceConfig()
            self._IpTraceConfig._deserialize(params.get("IpTraceConfig"))
        self._LastStartTime = params.get("LastStartTime")
        self._LastEndTime = params.get("LastEndTime")
        self._FilterKibanaIp = params.get("FilterKibanaIp")
        self._RequestId = params.get("RequestId")


class GetRequestTargetNodeTypesRequest(AbstractModel):
    r"""GetRequestTargetNodeTypes请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""实例ID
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
        


class GetRequestTargetNodeTypesResponse(AbstractModel):
    r"""GetRequestTargetNodeTypes返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TargetNodeTypes: 接收请求的目标节点类型列表
        :type TargetNodeTypes: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TargetNodeTypes = None
        self._RequestId = None

    @property
    def TargetNodeTypes(self):
        r"""接收请求的目标节点类型列表
        :rtype: list of str
        """
        return self._TargetNodeTypes

    @TargetNodeTypes.setter
    def TargetNodeTypes(self, TargetNodeTypes):
        self._TargetNodeTypes = TargetNodeTypes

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
        self._TargetNodeTypes = params.get("TargetNodeTypes")
        self._RequestId = params.get("RequestId")


class GpuInfo(AbstractModel):
    r"""节点Gpu信息

    """

    def __init__(self):
        r"""
        :param _GpuCount: Gpu块数
        :type GpuCount: int
        :param _GpuType: Gpu类型
        :type GpuType: str
        """
        self._GpuCount = None
        self._GpuType = None

    @property
    def GpuCount(self):
        r"""Gpu块数
        :rtype: int
        """
        return self._GpuCount

    @GpuCount.setter
    def GpuCount(self, GpuCount):
        self._GpuCount = GpuCount

    @property
    def GpuType(self):
        r"""Gpu类型
        :rtype: str
        """
        return self._GpuType

    @GpuType.setter
    def GpuType(self, GpuType):
        self._GpuType = GpuType


    def _deserialize(self, params):
        self._GpuCount = params.get("GpuCount")
        self._GpuType = params.get("GpuType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GrayBatch(AbstractModel):
    r"""灰度计划中的一个执行批次。

    """

    def __init__(self):
        r"""
        :param _BatchIndex: <p>灰度批次</p>
        :type BatchIndex: int
        :param _Nodes: <p>节点灰度状态</p>
        :type Nodes: list of GrayNodeState
        """
        self._BatchIndex = None
        self._Nodes = None

    @property
    def BatchIndex(self):
        r"""<p>灰度批次</p>
        :rtype: int
        """
        return self._BatchIndex

    @BatchIndex.setter
    def BatchIndex(self, BatchIndex):
        self._BatchIndex = BatchIndex

    @property
    def Nodes(self):
        r"""<p>节点灰度状态</p>
        :rtype: list of GrayNodeState
        """
        return self._Nodes

    @Nodes.setter
    def Nodes(self, Nodes):
        self._Nodes = Nodes


    def _deserialize(self, params):
        self._BatchIndex = params.get("BatchIndex")
        if params.get("Nodes") is not None:
            self._Nodes = []
            for item in params.get("Nodes"):
                obj = GrayNodeState()
                obj._deserialize(item)
                self._Nodes.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GrayNodeState(AbstractModel):
    r"""单个节点在灰度流程中的灰度状态。

    """

    def __init__(self):
        r"""
        :param _NodeId: <p>节点ID</p>
        :type NodeId: str
        :param _Status: <p>节点灰度状态</p><p>枚举值：</p><ul><li>todo： 待开始</li><li>running： 进行中</li><li>done： 已完成</li><li>failed： 失败</li></ul>
        :type Status: str
        """
        self._NodeId = None
        self._Status = None

    @property
    def NodeId(self):
        r"""<p>节点ID</p>
        :rtype: str
        """
        return self._NodeId

    @NodeId.setter
    def NodeId(self, NodeId):
        self._NodeId = NodeId

    @property
    def Status(self):
        r"""<p>节点灰度状态</p><p>枚举值：</p><ul><li>todo： 待开始</li><li>running： 进行中</li><li>done： 已完成</li><li>failed： 失败</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._NodeId = params.get("NodeId")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GrayUpgradeOperation(AbstractModel):
    r"""灰度升级流程详情

    """

    def __init__(self):
        r"""
        :param _Status: <p>灰度升级流程状态</p><p>枚举值：</p><ul><li>rolling： 滚动中</li><li>waiting_decision： 待决策</li><li>rolling_back： 回滚中</li><li>succeeded： 已成功</li><li>rolled_back： 已回滚</li><li>failed： 失败</li></ul>
        :type Status: str
        :param _AvailableActions: <p>灰度流程当前节点可执行动作</p><p>枚举值：</p><ul><li>continue： 继续</li><li>replace： 下线并补扩恢复</li><li>pause： 暂停</li></ul>
        :type AvailableActions: list of str
        :param _Batches: <p>灰度批次详情</p>
        :type Batches: list of GrayBatch
        """
        self._Status = None
        self._AvailableActions = None
        self._Batches = None

    @property
    def Status(self):
        r"""<p>灰度升级流程状态</p><p>枚举值：</p><ul><li>rolling： 滚动中</li><li>waiting_decision： 待决策</li><li>rolling_back： 回滚中</li><li>succeeded： 已成功</li><li>rolled_back： 已回滚</li><li>failed： 失败</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def AvailableActions(self):
        r"""<p>灰度流程当前节点可执行动作</p><p>枚举值：</p><ul><li>continue： 继续</li><li>replace： 下线并补扩恢复</li><li>pause： 暂停</li></ul>
        :rtype: list of str
        """
        return self._AvailableActions

    @AvailableActions.setter
    def AvailableActions(self, AvailableActions):
        self._AvailableActions = AvailableActions

    @property
    def Batches(self):
        r"""<p>灰度批次详情</p>
        :rtype: list of GrayBatch
        """
        return self._Batches

    @Batches.setter
    def Batches(self, Batches):
        self._Batches = Batches


    def _deserialize(self, params):
        self._Status = params.get("Status")
        self._AvailableActions = params.get("AvailableActions")
        if params.get("Batches") is not None:
            self._Batches = []
            for item in params.get("Batches"):
                obj = GrayBatch()
                obj._deserialize(item)
                self._Batches.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IndexMetaField(AbstractModel):
    r"""索引元数据字段

    """

    def __init__(self):
        r"""
        :param _IndexType: <p>索引类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexType: str
        :param _IndexName: <p>索引名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexName: str
        :param _IndexMetaJson: <p>索引元数据JSON</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexMetaJson: str
        :param _IndexStatus: <p>索引状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexStatus: str
        :param _IndexStorage: <p>索引存储大小，单位Byte</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexStorage: int
        :param _IndexCreateTime: <p>索引创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexCreateTime: str
        :param _BackingIndices: <p>后备索引</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BackingIndices: list of BackingIndexMetaField
        :param _ClusterId: <p>索引所属集群ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterId: str
        :param _ClusterName: <p>索引所属集群名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterName: str
        :param _ClusterVersion: <p>索引所属集群版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterVersion: str
        :param _IndexPolicyField: <p>索引生命周期字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexPolicyField: :class:`tencentcloud.es.v20180416.models.IndexPolicyField`
        :param _IndexOptionsField: <p>索引自治字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexOptionsField: :class:`tencentcloud.es.v20180416.models.IndexOptionsField`
        :param _IndexSettingsField: <p>索引配置字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexSettingsField: :class:`tencentcloud.es.v20180416.models.IndexSettingsField`
        :param _IndexAliasesField: <p>索引别名字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexAliasesField: list of str
        :param _AppId: <p>索引所属集群APP ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: int
        :param _IndexDocs: <p>索引文档数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexDocs: int
        :param _FieldCount: <p>当前字段数</p>
        :type FieldCount: int
        :param _FieldLimit: <p>当前上限</p>
        :type FieldLimit: int
        :param _FieldUsageRatio: <p>使用率</p>
        :type FieldUsageRatio: str
        :param _OccupiedShards: <p>占用分片数</p>
        :type OccupiedShards: int
        :param _IndexOpenStatus: <p>索引开启状态</p>
        :type IndexOpenStatus: str
        :param _FieldLimitHardCap: <p>索引字段数硬上限</p>
        :type FieldLimitHardCap: int
        :param _FieldLimitMin: <p>上限可调整最小值</p>
        :type FieldLimitMin: int
        :param _FieldAutoAdjustRemaining: <p>剩余调整次数</p>
        :type FieldAutoAdjustRemaining: int
        """
        self._IndexType = None
        self._IndexName = None
        self._IndexMetaJson = None
        self._IndexStatus = None
        self._IndexStorage = None
        self._IndexCreateTime = None
        self._BackingIndices = None
        self._ClusterId = None
        self._ClusterName = None
        self._ClusterVersion = None
        self._IndexPolicyField = None
        self._IndexOptionsField = None
        self._IndexSettingsField = None
        self._IndexAliasesField = None
        self._AppId = None
        self._IndexDocs = None
        self._FieldCount = None
        self._FieldLimit = None
        self._FieldUsageRatio = None
        self._OccupiedShards = None
        self._IndexOpenStatus = None
        self._FieldLimitHardCap = None
        self._FieldLimitMin = None
        self._FieldAutoAdjustRemaining = None

    @property
    def IndexType(self):
        r"""<p>索引类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexType

    @IndexType.setter
    def IndexType(self, IndexType):
        self._IndexType = IndexType

    @property
    def IndexName(self):
        r"""<p>索引名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def IndexMetaJson(self):
        r"""<p>索引元数据JSON</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexMetaJson

    @IndexMetaJson.setter
    def IndexMetaJson(self, IndexMetaJson):
        self._IndexMetaJson = IndexMetaJson

    @property
    def IndexStatus(self):
        r"""<p>索引状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexStatus

    @IndexStatus.setter
    def IndexStatus(self, IndexStatus):
        self._IndexStatus = IndexStatus

    @property
    def IndexStorage(self):
        r"""<p>索引存储大小，单位Byte</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IndexStorage

    @IndexStorage.setter
    def IndexStorage(self, IndexStorage):
        self._IndexStorage = IndexStorage

    @property
    def IndexCreateTime(self):
        r"""<p>索引创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexCreateTime

    @IndexCreateTime.setter
    def IndexCreateTime(self, IndexCreateTime):
        self._IndexCreateTime = IndexCreateTime

    @property
    def BackingIndices(self):
        r"""<p>后备索引</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of BackingIndexMetaField
        """
        return self._BackingIndices

    @BackingIndices.setter
    def BackingIndices(self, BackingIndices):
        self._BackingIndices = BackingIndices

    @property
    def ClusterId(self):
        r"""<p>索引所属集群ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def ClusterName(self):
        r"""<p>索引所属集群名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def ClusterVersion(self):
        r"""<p>索引所属集群版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterVersion

    @ClusterVersion.setter
    def ClusterVersion(self, ClusterVersion):
        self._ClusterVersion = ClusterVersion

    @property
    def IndexPolicyField(self):
        r"""<p>索引生命周期字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.IndexPolicyField`
        """
        return self._IndexPolicyField

    @IndexPolicyField.setter
    def IndexPolicyField(self, IndexPolicyField):
        self._IndexPolicyField = IndexPolicyField

    @property
    def IndexOptionsField(self):
        r"""<p>索引自治字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.IndexOptionsField`
        """
        return self._IndexOptionsField

    @IndexOptionsField.setter
    def IndexOptionsField(self, IndexOptionsField):
        self._IndexOptionsField = IndexOptionsField

    @property
    def IndexSettingsField(self):
        r"""<p>索引配置字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.IndexSettingsField`
        """
        return self._IndexSettingsField

    @IndexSettingsField.setter
    def IndexSettingsField(self, IndexSettingsField):
        self._IndexSettingsField = IndexSettingsField

    @property
    def IndexAliasesField(self):
        r"""<p>索引别名字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._IndexAliasesField

    @IndexAliasesField.setter
    def IndexAliasesField(self, IndexAliasesField):
        self._IndexAliasesField = IndexAliasesField

    @property
    def AppId(self):
        r"""<p>索引所属集群APP ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def IndexDocs(self):
        r"""<p>索引文档数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IndexDocs

    @IndexDocs.setter
    def IndexDocs(self, IndexDocs):
        self._IndexDocs = IndexDocs

    @property
    def FieldCount(self):
        r"""<p>当前字段数</p>
        :rtype: int
        """
        return self._FieldCount

    @FieldCount.setter
    def FieldCount(self, FieldCount):
        self._FieldCount = FieldCount

    @property
    def FieldLimit(self):
        r"""<p>当前上限</p>
        :rtype: int
        """
        return self._FieldLimit

    @FieldLimit.setter
    def FieldLimit(self, FieldLimit):
        self._FieldLimit = FieldLimit

    @property
    def FieldUsageRatio(self):
        r"""<p>使用率</p>
        :rtype: str
        """
        return self._FieldUsageRatio

    @FieldUsageRatio.setter
    def FieldUsageRatio(self, FieldUsageRatio):
        self._FieldUsageRatio = FieldUsageRatio

    @property
    def OccupiedShards(self):
        r"""<p>占用分片数</p>
        :rtype: int
        """
        return self._OccupiedShards

    @OccupiedShards.setter
    def OccupiedShards(self, OccupiedShards):
        self._OccupiedShards = OccupiedShards

    @property
    def IndexOpenStatus(self):
        r"""<p>索引开启状态</p>
        :rtype: str
        """
        return self._IndexOpenStatus

    @IndexOpenStatus.setter
    def IndexOpenStatus(self, IndexOpenStatus):
        self._IndexOpenStatus = IndexOpenStatus

    @property
    def FieldLimitHardCap(self):
        r"""<p>索引字段数硬上限</p>
        :rtype: int
        """
        return self._FieldLimitHardCap

    @FieldLimitHardCap.setter
    def FieldLimitHardCap(self, FieldLimitHardCap):
        self._FieldLimitHardCap = FieldLimitHardCap

    @property
    def FieldLimitMin(self):
        r"""<p>上限可调整最小值</p>
        :rtype: int
        """
        return self._FieldLimitMin

    @FieldLimitMin.setter
    def FieldLimitMin(self, FieldLimitMin):
        self._FieldLimitMin = FieldLimitMin

    @property
    def FieldAutoAdjustRemaining(self):
        r"""<p>剩余调整次数</p>
        :rtype: int
        """
        return self._FieldAutoAdjustRemaining

    @FieldAutoAdjustRemaining.setter
    def FieldAutoAdjustRemaining(self, FieldAutoAdjustRemaining):
        self._FieldAutoAdjustRemaining = FieldAutoAdjustRemaining


    def _deserialize(self, params):
        self._IndexType = params.get("IndexType")
        self._IndexName = params.get("IndexName")
        self._IndexMetaJson = params.get("IndexMetaJson")
        self._IndexStatus = params.get("IndexStatus")
        self._IndexStorage = params.get("IndexStorage")
        self._IndexCreateTime = params.get("IndexCreateTime")
        if params.get("BackingIndices") is not None:
            self._BackingIndices = []
            for item in params.get("BackingIndices"):
                obj = BackingIndexMetaField()
                obj._deserialize(item)
                self._BackingIndices.append(obj)
        self._ClusterId = params.get("ClusterId")
        self._ClusterName = params.get("ClusterName")
        self._ClusterVersion = params.get("ClusterVersion")
        if params.get("IndexPolicyField") is not None:
            self._IndexPolicyField = IndexPolicyField()
            self._IndexPolicyField._deserialize(params.get("IndexPolicyField"))
        if params.get("IndexOptionsField") is not None:
            self._IndexOptionsField = IndexOptionsField()
            self._IndexOptionsField._deserialize(params.get("IndexOptionsField"))
        if params.get("IndexSettingsField") is not None:
            self._IndexSettingsField = IndexSettingsField()
            self._IndexSettingsField._deserialize(params.get("IndexSettingsField"))
        self._IndexAliasesField = params.get("IndexAliasesField")
        self._AppId = params.get("AppId")
        self._IndexDocs = params.get("IndexDocs")
        self._FieldCount = params.get("FieldCount")
        self._FieldLimit = params.get("FieldLimit")
        self._FieldUsageRatio = params.get("FieldUsageRatio")
        self._OccupiedShards = params.get("OccupiedShards")
        self._IndexOpenStatus = params.get("IndexOpenStatus")
        self._FieldLimitHardCap = params.get("FieldLimitHardCap")
        self._FieldLimitMin = params.get("FieldLimitMin")
        self._FieldAutoAdjustRemaining = params.get("FieldAutoAdjustRemaining")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IndexOptionsField(AbstractModel):
    r"""索引自治字段

    """

    def __init__(self):
        r"""
        :param _ExpireMaxAge: <p>过期时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpireMaxAge: str
        :param _ExpireMaxSize: <p>过期大小</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpireMaxSize: str
        :param _RolloverMaxAge: <p>滚动周期</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RolloverMaxAge: str
        :param _RolloverDynamic: <p>是否开启动态滚动</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RolloverDynamic: str
        :param _ShardNumDynamic: <p>是否开启动态分片</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ShardNumDynamic: str
        :param _TimestampField: <p>时间分区字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TimestampField: str
        :param _WriteMode: <p>写入模式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WriteMode: str
        :param _FullOffloadedEnable: <p>是否开启完全卸载</p><p>枚举值：</p><ul><li>true： 开启完全卸载</li><li>false： 关闭完全卸载</li></ul>
        :type FullOffloadedEnable: str
        :param _FullOffloadedMaxAge: <p>完全卸载生命周期</p>
        :type FullOffloadedMaxAge: str
        :param _FullOffloadedRetrieveMaxAge: <p>完全卸载后备索引取回后生命周期</p>
        :type FullOffloadedRetrieveMaxAge: str
        """
        self._ExpireMaxAge = None
        self._ExpireMaxSize = None
        self._RolloverMaxAge = None
        self._RolloverDynamic = None
        self._ShardNumDynamic = None
        self._TimestampField = None
        self._WriteMode = None
        self._FullOffloadedEnable = None
        self._FullOffloadedMaxAge = None
        self._FullOffloadedRetrieveMaxAge = None

    @property
    def ExpireMaxAge(self):
        r"""<p>过期时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpireMaxAge

    @ExpireMaxAge.setter
    def ExpireMaxAge(self, ExpireMaxAge):
        self._ExpireMaxAge = ExpireMaxAge

    @property
    def ExpireMaxSize(self):
        r"""<p>过期大小</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpireMaxSize

    @ExpireMaxSize.setter
    def ExpireMaxSize(self, ExpireMaxSize):
        self._ExpireMaxSize = ExpireMaxSize

    @property
    def RolloverMaxAge(self):
        r"""<p>滚动周期</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RolloverMaxAge

    @RolloverMaxAge.setter
    def RolloverMaxAge(self, RolloverMaxAge):
        self._RolloverMaxAge = RolloverMaxAge

    @property
    def RolloverDynamic(self):
        r"""<p>是否开启动态滚动</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RolloverDynamic

    @RolloverDynamic.setter
    def RolloverDynamic(self, RolloverDynamic):
        self._RolloverDynamic = RolloverDynamic

    @property
    def ShardNumDynamic(self):
        r"""<p>是否开启动态分片</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ShardNumDynamic

    @ShardNumDynamic.setter
    def ShardNumDynamic(self, ShardNumDynamic):
        self._ShardNumDynamic = ShardNumDynamic

    @property
    def TimestampField(self):
        r"""<p>时间分区字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TimestampField

    @TimestampField.setter
    def TimestampField(self, TimestampField):
        self._TimestampField = TimestampField

    @property
    def WriteMode(self):
        r"""<p>写入模式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WriteMode

    @WriteMode.setter
    def WriteMode(self, WriteMode):
        self._WriteMode = WriteMode

    @property
    def FullOffloadedEnable(self):
        r"""<p>是否开启完全卸载</p><p>枚举值：</p><ul><li>true： 开启完全卸载</li><li>false： 关闭完全卸载</li></ul>
        :rtype: str
        """
        return self._FullOffloadedEnable

    @FullOffloadedEnable.setter
    def FullOffloadedEnable(self, FullOffloadedEnable):
        self._FullOffloadedEnable = FullOffloadedEnable

    @property
    def FullOffloadedMaxAge(self):
        r"""<p>完全卸载生命周期</p>
        :rtype: str
        """
        return self._FullOffloadedMaxAge

    @FullOffloadedMaxAge.setter
    def FullOffloadedMaxAge(self, FullOffloadedMaxAge):
        self._FullOffloadedMaxAge = FullOffloadedMaxAge

    @property
    def FullOffloadedRetrieveMaxAge(self):
        r"""<p>完全卸载后备索引取回后生命周期</p>
        :rtype: str
        """
        return self._FullOffloadedRetrieveMaxAge

    @FullOffloadedRetrieveMaxAge.setter
    def FullOffloadedRetrieveMaxAge(self, FullOffloadedRetrieveMaxAge):
        self._FullOffloadedRetrieveMaxAge = FullOffloadedRetrieveMaxAge


    def _deserialize(self, params):
        self._ExpireMaxAge = params.get("ExpireMaxAge")
        self._ExpireMaxSize = params.get("ExpireMaxSize")
        self._RolloverMaxAge = params.get("RolloverMaxAge")
        self._RolloverDynamic = params.get("RolloverDynamic")
        self._ShardNumDynamic = params.get("ShardNumDynamic")
        self._TimestampField = params.get("TimestampField")
        self._WriteMode = params.get("WriteMode")
        self._FullOffloadedEnable = params.get("FullOffloadedEnable")
        self._FullOffloadedMaxAge = params.get("FullOffloadedMaxAge")
        self._FullOffloadedRetrieveMaxAge = params.get("FullOffloadedRetrieveMaxAge")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IndexPolicyField(AbstractModel):
    r"""索引生命周期字段

    """

    def __init__(self):
        r"""
        :param _WarmEnable: 是否开启warm阶段
注意：此字段可能返回 null，表示取不到有效值。
        :type WarmEnable: str
        :param _WarmMinAge: warm阶段转入时间
注意：此字段可能返回 null，表示取不到有效值。
        :type WarmMinAge: str
        :param _ColdEnable: 是否开启cold阶段
注意：此字段可能返回 null，表示取不到有效值。
        :type ColdEnable: str
        :param _ColdMinAge: cold阶段转入时间
注意：此字段可能返回 null，表示取不到有效值。
        :type ColdMinAge: str
        :param _FrozenEnable: 是否开启frozen阶段
注意：此字段可能返回 null，表示取不到有效值。
        :type FrozenEnable: str
        :param _FrozenMinAge: frozen阶段转入时间
注意：此字段可能返回 null，表示取不到有效值。
        :type FrozenMinAge: str
        :param _ColdAction: /
注意：此字段可能返回 null，表示取不到有效值。
        :type ColdAction: str
        """
        self._WarmEnable = None
        self._WarmMinAge = None
        self._ColdEnable = None
        self._ColdMinAge = None
        self._FrozenEnable = None
        self._FrozenMinAge = None
        self._ColdAction = None

    @property
    def WarmEnable(self):
        r"""是否开启warm阶段
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WarmEnable

    @WarmEnable.setter
    def WarmEnable(self, WarmEnable):
        self._WarmEnable = WarmEnable

    @property
    def WarmMinAge(self):
        r"""warm阶段转入时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WarmMinAge

    @WarmMinAge.setter
    def WarmMinAge(self, WarmMinAge):
        self._WarmMinAge = WarmMinAge

    @property
    def ColdEnable(self):
        r"""是否开启cold阶段
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ColdEnable

    @ColdEnable.setter
    def ColdEnable(self, ColdEnable):
        self._ColdEnable = ColdEnable

    @property
    def ColdMinAge(self):
        r"""cold阶段转入时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ColdMinAge

    @ColdMinAge.setter
    def ColdMinAge(self, ColdMinAge):
        self._ColdMinAge = ColdMinAge

    @property
    def FrozenEnable(self):
        r"""是否开启frozen阶段
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FrozenEnable

    @FrozenEnable.setter
    def FrozenEnable(self, FrozenEnable):
        self._FrozenEnable = FrozenEnable

    @property
    def FrozenMinAge(self):
        r"""frozen阶段转入时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FrozenMinAge

    @FrozenMinAge.setter
    def FrozenMinAge(self, FrozenMinAge):
        self._FrozenMinAge = FrozenMinAge

    @property
    def ColdAction(self):
        r"""/
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ColdAction

    @ColdAction.setter
    def ColdAction(self, ColdAction):
        self._ColdAction = ColdAction


    def _deserialize(self, params):
        self._WarmEnable = params.get("WarmEnable")
        self._WarmMinAge = params.get("WarmMinAge")
        self._ColdEnable = params.get("ColdEnable")
        self._ColdMinAge = params.get("ColdMinAge")
        self._FrozenEnable = params.get("FrozenEnable")
        self._FrozenMinAge = params.get("FrozenMinAge")
        self._ColdAction = params.get("ColdAction")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IndexSettingsField(AbstractModel):
    r"""索引配置字段

    """

    def __init__(self):
        r"""
        :param _NumberOfShards: <p>索引主分片数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NumberOfShards: str
        :param _NumberOfReplicas: <p>索引副本分片数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NumberOfReplicas: str
        :param _RefreshInterval: <p>索引刷新频率</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RefreshInterval: str
        :param _Dynamic: <p>动态字段识别开关</p>
        :type Dynamic: str
        :param _TotalFieldsLimit: <p>索引字段数上限</p>
        :type TotalFieldsLimit: str
        """
        self._NumberOfShards = None
        self._NumberOfReplicas = None
        self._RefreshInterval = None
        self._Dynamic = None
        self._TotalFieldsLimit = None

    @property
    def NumberOfShards(self):
        r"""<p>索引主分片数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NumberOfShards

    @NumberOfShards.setter
    def NumberOfShards(self, NumberOfShards):
        self._NumberOfShards = NumberOfShards

    @property
    def NumberOfReplicas(self):
        r"""<p>索引副本分片数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NumberOfReplicas

    @NumberOfReplicas.setter
    def NumberOfReplicas(self, NumberOfReplicas):
        self._NumberOfReplicas = NumberOfReplicas

    @property
    def RefreshInterval(self):
        r"""<p>索引刷新频率</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RefreshInterval

    @RefreshInterval.setter
    def RefreshInterval(self, RefreshInterval):
        self._RefreshInterval = RefreshInterval

    @property
    def Dynamic(self):
        r"""<p>动态字段识别开关</p>
        :rtype: str
        """
        return self._Dynamic

    @Dynamic.setter
    def Dynamic(self, Dynamic):
        self._Dynamic = Dynamic

    @property
    def TotalFieldsLimit(self):
        r"""<p>索引字段数上限</p>
        :rtype: str
        """
        return self._TotalFieldsLimit

    @TotalFieldsLimit.setter
    def TotalFieldsLimit(self, TotalFieldsLimit):
        self._TotalFieldsLimit = TotalFieldsLimit


    def _deserialize(self, params):
        self._NumberOfShards = params.get("NumberOfShards")
        self._NumberOfReplicas = params.get("NumberOfReplicas")
        self._RefreshInterval = params.get("RefreshInterval")
        self._Dynamic = params.get("Dynamic")
        self._TotalFieldsLimit = params.get("TotalFieldsLimit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class InquirePriceRenewInstanceRequest(AbstractModel):
    r"""InquirePriceRenewInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群实例Id
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""集群实例Id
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
        


class InquirePriceRenewInstanceResponse(AbstractModel):
    r"""InquirePriceRenewInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _OriginalPrice: 刊例价，即集群原始价格
        :type OriginalPrice: float
        :param _DiscountPrice: 折后价
        :type DiscountPrice: float
        :param _Discount: 折扣，如65折
        :type Discount: float
        :param _Currency: 货币，如CNY代表人民币
        :type Currency: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._OriginalPrice = None
        self._DiscountPrice = None
        self._Discount = None
        self._Currency = None
        self._RequestId = None

    @property
    def OriginalPrice(self):
        r"""刊例价，即集群原始价格
        :rtype: float
        """
        return self._OriginalPrice

    @OriginalPrice.setter
    def OriginalPrice(self, OriginalPrice):
        self._OriginalPrice = OriginalPrice

    @property
    def DiscountPrice(self):
        r"""折后价
        :rtype: float
        """
        return self._DiscountPrice

    @DiscountPrice.setter
    def DiscountPrice(self, DiscountPrice):
        self._DiscountPrice = DiscountPrice

    @property
    def Discount(self):
        r"""折扣，如65折
        :rtype: float
        """
        return self._Discount

    @Discount.setter
    def Discount(self, Discount):
        self._Discount = Discount

    @property
    def Currency(self):
        r"""货币，如CNY代表人民币
        :rtype: str
        """
        return self._Currency

    @Currency.setter
    def Currency(self, Currency):
        self._Currency = Currency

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
        self._OriginalPrice = params.get("OriginalPrice")
        self._DiscountPrice = params.get("DiscountPrice")
        self._Discount = params.get("Discount")
        self._Currency = params.get("Currency")
        self._RequestId = params.get("RequestId")


class InstallInstanceModelRequest(AbstractModel):
    r"""InstallInstanceModel请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _UsrCosModelUrlList: 客户上传到cos的模型地址，单次请求限制一个。cos文件为压缩文件，格式包括：zip、tgz和tar.gz
        :type UsrCosModelUrlList: list of str
        :param _ModelNames: 客户指定安装的模型名称，可为空，默认为模型文件名
        :type ModelNames: list of str
        :param _TaskTypes: 模型使用的任务类型，包括：fill_mask, ner, question_answering, text_classification, text_embedding, text_expansion, text_similarity和zero_shot_classification，默认为text_embedding
        :type TaskTypes: list of str
        :param _HuggingFaceModelNames: HuggingFace模型名称
        :type HuggingFaceModelNames: list of str
        :param _ModelDescription: 模型描述
        :type ModelDescription: str
        :param _ModelSourceType: 模型来源：UserModel、HuggingFace和PlatformModel
        :type ModelSourceType: str
        :param _UploadedCosPaths: 已上传的模型路径
        :type UploadedCosPaths: list of str
        """
        self._InstanceId = None
        self._UsrCosModelUrlList = None
        self._ModelNames = None
        self._TaskTypes = None
        self._HuggingFaceModelNames = None
        self._ModelDescription = None
        self._ModelSourceType = None
        self._UploadedCosPaths = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def UsrCosModelUrlList(self):
        r"""客户上传到cos的模型地址，单次请求限制一个。cos文件为压缩文件，格式包括：zip、tgz和tar.gz
        :rtype: list of str
        """
        return self._UsrCosModelUrlList

    @UsrCosModelUrlList.setter
    def UsrCosModelUrlList(self, UsrCosModelUrlList):
        self._UsrCosModelUrlList = UsrCosModelUrlList

    @property
    def ModelNames(self):
        r"""客户指定安装的模型名称，可为空，默认为模型文件名
        :rtype: list of str
        """
        return self._ModelNames

    @ModelNames.setter
    def ModelNames(self, ModelNames):
        self._ModelNames = ModelNames

    @property
    def TaskTypes(self):
        r"""模型使用的任务类型，包括：fill_mask, ner, question_answering, text_classification, text_embedding, text_expansion, text_similarity和zero_shot_classification，默认为text_embedding
        :rtype: list of str
        """
        return self._TaskTypes

    @TaskTypes.setter
    def TaskTypes(self, TaskTypes):
        self._TaskTypes = TaskTypes

    @property
    def HuggingFaceModelNames(self):
        r"""HuggingFace模型名称
        :rtype: list of str
        """
        return self._HuggingFaceModelNames

    @HuggingFaceModelNames.setter
    def HuggingFaceModelNames(self, HuggingFaceModelNames):
        self._HuggingFaceModelNames = HuggingFaceModelNames

    @property
    def ModelDescription(self):
        r"""模型描述
        :rtype: str
        """
        return self._ModelDescription

    @ModelDescription.setter
    def ModelDescription(self, ModelDescription):
        self._ModelDescription = ModelDescription

    @property
    def ModelSourceType(self):
        r"""模型来源：UserModel、HuggingFace和PlatformModel
        :rtype: str
        """
        return self._ModelSourceType

    @ModelSourceType.setter
    def ModelSourceType(self, ModelSourceType):
        self._ModelSourceType = ModelSourceType

    @property
    def UploadedCosPaths(self):
        r"""已上传的模型路径
        :rtype: list of str
        """
        return self._UploadedCosPaths

    @UploadedCosPaths.setter
    def UploadedCosPaths(self, UploadedCosPaths):
        self._UploadedCosPaths = UploadedCosPaths


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._UsrCosModelUrlList = params.get("UsrCosModelUrlList")
        self._ModelNames = params.get("ModelNames")
        self._TaskTypes = params.get("TaskTypes")
        self._HuggingFaceModelNames = params.get("HuggingFaceModelNames")
        self._ModelDescription = params.get("ModelDescription")
        self._ModelSourceType = params.get("ModelSourceType")
        self._UploadedCosPaths = params.get("UploadedCosPaths")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class InstallInstanceModelResponse(AbstractModel):
    r"""InstallInstanceModel返回参数结构体

    """

    def __init__(self):
        r"""
        :param _FlowId: 发起异步流程的flowId
        :type FlowId: str
        :param _ErrMsg: 调用接口的错误信息
        :type ErrMsg: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._FlowId = None
        self._ErrMsg = None
        self._RequestId = None

    @property
    def FlowId(self):
        r"""发起异步流程的flowId
        :rtype: str
        """
        return self._FlowId

    @FlowId.setter
    def FlowId(self, FlowId):
        self._FlowId = FlowId

    @property
    def ErrMsg(self):
        r"""调用接口的错误信息
        :rtype: str
        """
        return self._ErrMsg

    @ErrMsg.setter
    def ErrMsg(self, ErrMsg):
        self._ErrMsg = ErrMsg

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
        self._FlowId = params.get("FlowId")
        self._ErrMsg = params.get("ErrMsg")
        self._RequestId = params.get("RequestId")


class InstanceInfo(AbstractModel):
    r"""实例详细信息

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _InstanceName: <p>实例名称</p>
        :type InstanceName: str
        :param _Region: <p>地域</p>
        :type Region: str
        :param _Zone: <p>可用区</p>
        :type Zone: str
        :param _AppId: <p>用户ID</p>
        :type AppId: int
        :param _Uin: <p>用户UIN</p>
        :type Uin: str
        :param _VpcUid: <p>实例所属VPC的UID</p>
        :type VpcUid: str
        :param _SubnetUid: <p>实例所属子网的UID</p>
        :type SubnetUid: str
        :param _Status: <p>实例状态，0:处理中,1:正常,-1:停止,-2:销毁中,-3:已销毁, -4:隔离中,2:创建集群时初始化中</p>
        :type Status: int
        :param _RenewFlag: <p>自动续费标识。取值范围：<br>RENEW_FLAG_AUTO：自动续费<br>RENEW_FLAG_MANUAL：不自动续费<br>默认取值：<br>RENEW_FLAG_DEFAULT：不自动续费<br>若该参数指定为 RENEW_FLAG_AUTO，在账户余额充足的情况下，实例到期后将按月自动续费。</p>
        :type RenewFlag: str
        :param _ChargeType: <p>实例计费模式。取值范围：  PREPAID：表示预付费，即包年包月  POSTPAID_BY_HOUR：表示后付费，即按量计费  CDHPAID：CDH付费，即只对CDH计费，不对CDH上的实例计费。</p>
        :type ChargeType: str
        :param _ChargePeriod: <p>包年包月购买时长,单位:月</p>
        :type ChargePeriod: int
        :param _NodeType: <p>节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :type NodeType: str
        :param _NodeNum: <p>节点个数</p>
        :type NodeNum: int
        :param _CpuNum: <p>节点CPU核数</p>
        :type CpuNum: int
        :param _MemSize: <p>节点内存大小，单位GB</p>
        :type MemSize: int
        :param _DiskType: <p>节点磁盘类型</p>
        :type DiskType: str
        :param _DiskSize: <p>节点磁盘大小，单位GB</p>
        :type DiskSize: int
        :param _EsDomain: <p>ES域名</p>
        :type EsDomain: str
        :param _EsVip: <p>ES VIP</p>
        :type EsVip: str
        :param _EsPort: <p>ES端口</p>
        :type EsPort: int
        :param _KibanaUrl: <p>Kibana访问url</p>
        :type KibanaUrl: str
        :param _EsVersion: <p>ES版本号</p>
        :type EsVersion: str
        :param _EsConfig: <p>ES配置项</p>
        :type EsConfig: str
        :param _EsAcl: <p>Kibana访问控制配置</p>
        :type EsAcl: :class:`tencentcloud.es.v20180416.models.EsAcl`
        :param _CreateTime: <p>实例创建时间</p>
        :type CreateTime: str
        :param _UpdateTime: <p>实例最后修改操作时间</p>
        :type UpdateTime: str
        :param _Deadline: <p>实例到期时间</p>
        :type Deadline: str
        :param _InstanceType: <p>实例类型（实例类型标识，当前只有1,2两种）</p>
        :type InstanceType: int
        :param _IkConfig: <p>Ik分词器配置</p>
        :type IkConfig: :class:`tencentcloud.es.v20180416.models.EsDictionaryInfo`
        :param _MasterNodeInfo: <p>专用主节点配置</p>
        :type MasterNodeInfo: :class:`tencentcloud.es.v20180416.models.MasterNodeInfo`
        :param _CosBackup: <p>cos自动备份配置</p>
        :type CosBackup: :class:`tencentcloud.es.v20180416.models.CosBackup`
        :param _AllowCosBackup: <p>是否允许cos自动备份</p>
        :type AllowCosBackup: bool
        :param _TagList: <p>实例拥有的标签列表</p>
        :type TagList: list of TagInfo
        :param _LicenseType: <p>License类型<li>oss：开源版</li><li>basic：基础版</li><li>platinum：白金版</li>默认值platinum</p>
        :type LicenseType: str
        :param _RealLicenseType: <p>License类型<li>oss：开源版</li><li>basic：基础版</li><li>platinum：白金版</li><li>enterprise：企业版</li>默认值platinum</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RealLicenseType: str
        :param _EnableHotWarmMode: <p>是否为冷热集群<li>true: 冷热集群</li><li>false: 非冷热集群</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableHotWarmMode: bool
        :param _WarmNodeType: <p>温节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WarmNodeType: str
        :param _WarmNodeNum: <p>温节点个数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WarmNodeNum: int
        :param _WarmCpuNum: <p>温节点CPU核数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WarmCpuNum: int
        :param _WarmMemSize: <p>温节点内存内存大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WarmMemSize: int
        :param _WarmDiskType: <p>温节点磁盘类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WarmDiskType: str
        :param _WarmDiskSize: <p>温节点磁盘大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WarmDiskSize: int
        :param _NodeInfoList: <p>集群节点信息列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NodeInfoList: list of NodeInfo
        :param _EsPublicUrl: <p>Es公网地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EsPublicUrl: str
        :param _MultiZoneInfo: <p>多可用区网络信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MultiZoneInfo: list of ZoneDetail
        :param _DeployMode: <p>部署模式<li>0：单可用区</li><li>1：多可用区，北京、上海、上海金融、广州、南京、香港、新加坡、法兰克福（白名单控制）</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeployMode: int
        :param _PublicAccess: <p>ES公网访问状态<li>OPEN：开启</li><li>CLOSE：关闭</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PublicAccess: str
        :param _EsPublicAcl: <p>ES公网访问控制配置</p>
        :type EsPublicAcl: :class:`tencentcloud.es.v20180416.models.EsAcl`
        :param _KibanaPrivateUrl: <p>Kibana内网地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaPrivateUrl: str
        :param _KibanaPublicAccess: <p>Kibana公网访问状态<li>OPEN：开启</li><li>CLOSE：关闭</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaPublicAccess: str
        :param _KibanaPrivateAccess: <p>Kibana内网访问状态<li>OPEN：开启</li><li>CLOSE：关闭</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaPrivateAccess: str
        :param _SecurityType: <p>6.8（及以上版本）基础版是否开启xpack security认证<li>1：不开启</li><li>2：开启</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SecurityType: int
        :param _SceneType: <p>场景化模板类型：0、不开启；1、通用场景；2、日志场景；3、搜索场景</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SceneType: int
        :param _KibanaConfig: <p>Kibana配置项</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaConfig: str
        :param _KibanaNodeInfo: <p>Kibana节点信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaNodeInfo: :class:`tencentcloud.es.v20180416.models.KibanaNodeInfo`
        :param _WebNodeTypeInfo: <p>可视化节点配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WebNodeTypeInfo: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        :param _Jdk: <p>JDK类型，oracle或kona</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Jdk: str
        :param _Protocol: <p>集群网络通讯协议</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Protocol: str
        :param _SecurityGroups: <p>安全组id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SecurityGroups: list of str
        :param _ColdNodeType: <p>冷节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ColdNodeType: str
        :param _ColdNodeNum: <p>冷节点个数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ColdNodeNum: int
        :param _ColdCpuNum: <p>冷节点CPU核数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ColdCpuNum: int
        :param _ColdMemSize: <p>冷节点内存大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ColdMemSize: int
        :param _ColdDiskType: <p>冷节点磁盘类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ColdDiskType: str
        :param _ColdDiskSize: <p>冷节点磁盘大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ColdDiskSize: int
        :param _FrozenNodeType: <p>冻节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FrozenNodeType: str
        :param _FrozenNodeNum: <p>冻节点个数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FrozenNodeNum: int
        :param _FrozenCpuNum: <p>冻节点CPU核数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FrozenCpuNum: int
        :param _FrozenMemSize: <p>冻节点内存大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FrozenMemSize: int
        :param _FrozenDiskType: <p>冻节点磁盘类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FrozenDiskType: str
        :param _FrozenDiskSize: <p>冻节点磁盘大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FrozenDiskSize: int
        :param _HealthStatus: <p>集群健康状态 -1 未知；0 Green; 1 Yellow; 2 Red</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HealthStatus: int
        :param _EsPrivateUrl: <p>https集群内网url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EsPrivateUrl: str
        :param _EsPrivateDomain: <p>https集群内网域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EsPrivateDomain: str
        :param _EsConfigSets: <p>集群的配置组信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EsConfigSets: list of EsConfigSetInfo
        :param _OperationDuration: <p>集群可维护时间段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OperationDuration: :class:`tencentcloud.es.v20180416.models.OperationDuration`
        :param _OptionalWebServiceInfos: <p>web节点列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OptionalWebServiceInfos: list of OptionalWebServiceInfo
        :param _AutoIndexEnabled: <p>自治索引开关</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AutoIndexEnabled: bool
        :param _EnableHybridStorage: <p>是否支持存储计算分离</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableHybridStorage: bool
        :param _ProcessPercent: <p>流程进度</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProcessPercent: float
        :param _KibanaAlteringPublicAccess: <p>Kibana的alerting外网告警策略<li>OPEN：开启</li><li>CLOSE：关闭</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaAlteringPublicAccess: str
        :param _HasKernelUpgrade: <p>本月是否有内核可以更新：false-无，true-有</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HasKernelUpgrade: bool
        :param _CdcId: <p>cdcId，使用cdc子网时传递</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CdcId: str
        :param _KibanaPrivateVip: <p>kibana内网vip</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaPrivateVip: str
        :param _CustomKibanaPrivateUrl: <p>自定义kibana内网url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CustomKibanaPrivateUrl: str
        :param _OutboundPublicAcls: <p>节点出站访问详细信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OutboundPublicAcls: list of OutboundPublicAcl
        :param _NetConnectScheme: <p>网络连接方案</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NetConnectScheme: str
        :param _DisasterRecoverGroupAffinity: <p>置放群组相关参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DisasterRecoverGroupAffinity: int
        :param _SubProductCode: <p>子产品ID枚举值： 开源版：&quot;sp_es_io2&quot;， 基础版：&quot;sp_es_basic&quot;，白金版：&quot;sp_es_platinum&quot;，AI搜索增强版：&quot;sp_es_aisearch&quot;，企业版：&quot;sp_es_enterprise&quot;，CDC白金版：&quot;sp_es_cdc_platinum&quot;，日志增强版：&quot;sp_es_enlogging&quot;，tsearch：&quot;sp_tsearch_io2&quot;，logstash：&quot;sp_es_logstash&quot; ，可以为空，为空的时候后台取LicenseType映射该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SubProductCode: str
        :param _CosBucketStorageSize: <p>存算分离cos用量，单位M</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CosBucketStorageSize: int
        :param _ReadWriteMode: <p>读写分离模式：0-不开启，1-本地读写分离，2-远端读写分离</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ReadWriteMode: int
        :param _EnableScheduleRecoverGroup: <p>是否有置放群组异步调度任务</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableScheduleRecoverGroup: bool
        :param _EnableScheduleOperationDuration: <p>异步调度任务的时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableScheduleOperationDuration: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        :param _EnableDestroyProtection: <p>开启集群保护：OPEN-开启，CLOSE-关闭</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableDestroyProtection: str
        :param _ShowKibanaIpPort: <p>kibana内网访问地址</p>
        :type ShowKibanaIpPort: str
        :param _IsCdzLite: <p>是否为CDZLite可用区</p>
        :type IsCdzLite: bool
        :param _EsPrivateTcpUrl: <p>集群内网tcp地址</p>
        :type EsPrivateTcpUrl: str
        :param _IsInRecycleBin: <p>是否在回收站内</p><p>默认值：false</p>
        :type IsInRecycleBin: bool
        :param _RecycleLockEnabled: <p>回收站内是否锁定</p><p>默认值：false</p>
        :type RecycleLockEnabled: bool
        :param _MayDestroyPoint: <p>预计销毁的时间</p><p>参数格式：YYYY-MM-DD hh:mm:ss</p>
        :type MayDestroyPoint: str
        :param _DelayDestroyInterval: <p>延迟销毁的时间</p><p>单位：天</p>
        :type DelayDestroyInterval: int
        :param _EnableAutoReplace: <p>开启异常节点自动替换，0关闭，1开启</p>
        :type EnableAutoReplace: int
        :param _OpenMTLS: <p>开启mtls，0关闭，1开启</p>
        :type OpenMTLS: int
        :param _ServerCertSource: <p>证书类型</p>
        :type ServerCertSource: str
        :param _OldEsVip: <p>集群待迁移的VIP</p>
        :type OldEsVip: str
        :param _OldEsPrivateTcpUrl: <p>集群待迁移的TCP地址</p>
        :type OldEsPrivateTcpUrl: str
        :param _NeedOfflineOldNodesNotify: <p>是否需要从VIP下线旧节点</p>
        :type NeedOfflineOldNodesNotify: bool
        :param _LvmStatus: <p>0 未开启 / 1 已开启 / 2 切换中</p>
        :type LvmStatus: int
        :param _LvmSwitchFlowId: <p>仅 LvmStatus=2 时返回，值为流程id</p>
        :type LvmSwitchFlowId: int
        :param _TlsVersion: <p>TLS版本</p>
        :type TlsVersion: str
        """
        self._InstanceId = None
        self._InstanceName = None
        self._Region = None
        self._Zone = None
        self._AppId = None
        self._Uin = None
        self._VpcUid = None
        self._SubnetUid = None
        self._Status = None
        self._RenewFlag = None
        self._ChargeType = None
        self._ChargePeriod = None
        self._NodeType = None
        self._NodeNum = None
        self._CpuNum = None
        self._MemSize = None
        self._DiskType = None
        self._DiskSize = None
        self._EsDomain = None
        self._EsVip = None
        self._EsPort = None
        self._KibanaUrl = None
        self._EsVersion = None
        self._EsConfig = None
        self._EsAcl = None
        self._CreateTime = None
        self._UpdateTime = None
        self._Deadline = None
        self._InstanceType = None
        self._IkConfig = None
        self._MasterNodeInfo = None
        self._CosBackup = None
        self._AllowCosBackup = None
        self._TagList = None
        self._LicenseType = None
        self._RealLicenseType = None
        self._EnableHotWarmMode = None
        self._WarmNodeType = None
        self._WarmNodeNum = None
        self._WarmCpuNum = None
        self._WarmMemSize = None
        self._WarmDiskType = None
        self._WarmDiskSize = None
        self._NodeInfoList = None
        self._EsPublicUrl = None
        self._MultiZoneInfo = None
        self._DeployMode = None
        self._PublicAccess = None
        self._EsPublicAcl = None
        self._KibanaPrivateUrl = None
        self._KibanaPublicAccess = None
        self._KibanaPrivateAccess = None
        self._SecurityType = None
        self._SceneType = None
        self._KibanaConfig = None
        self._KibanaNodeInfo = None
        self._WebNodeTypeInfo = None
        self._Jdk = None
        self._Protocol = None
        self._SecurityGroups = None
        self._ColdNodeType = None
        self._ColdNodeNum = None
        self._ColdCpuNum = None
        self._ColdMemSize = None
        self._ColdDiskType = None
        self._ColdDiskSize = None
        self._FrozenNodeType = None
        self._FrozenNodeNum = None
        self._FrozenCpuNum = None
        self._FrozenMemSize = None
        self._FrozenDiskType = None
        self._FrozenDiskSize = None
        self._HealthStatus = None
        self._EsPrivateUrl = None
        self._EsPrivateDomain = None
        self._EsConfigSets = None
        self._OperationDuration = None
        self._OptionalWebServiceInfos = None
        self._AutoIndexEnabled = None
        self._EnableHybridStorage = None
        self._ProcessPercent = None
        self._KibanaAlteringPublicAccess = None
        self._HasKernelUpgrade = None
        self._CdcId = None
        self._KibanaPrivateVip = None
        self._CustomKibanaPrivateUrl = None
        self._OutboundPublicAcls = None
        self._NetConnectScheme = None
        self._DisasterRecoverGroupAffinity = None
        self._SubProductCode = None
        self._CosBucketStorageSize = None
        self._ReadWriteMode = None
        self._EnableScheduleRecoverGroup = None
        self._EnableScheduleOperationDuration = None
        self._EnableDestroyProtection = None
        self._ShowKibanaIpPort = None
        self._IsCdzLite = None
        self._EsPrivateTcpUrl = None
        self._IsInRecycleBin = None
        self._RecycleLockEnabled = None
        self._MayDestroyPoint = None
        self._DelayDestroyInterval = None
        self._EnableAutoReplace = None
        self._OpenMTLS = None
        self._ServerCertSource = None
        self._OldEsVip = None
        self._OldEsPrivateTcpUrl = None
        self._NeedOfflineOldNodesNotify = None
        self._LvmStatus = None
        self._LvmSwitchFlowId = None
        self._TlsVersion = None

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
    def InstanceName(self):
        r"""<p>实例名称</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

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
    def Zone(self):
        r"""<p>可用区</p>
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def AppId(self):
        r"""<p>用户ID</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""<p>用户UIN</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def VpcUid(self):
        r"""<p>实例所属VPC的UID</p>
        :rtype: str
        """
        return self._VpcUid

    @VpcUid.setter
    def VpcUid(self, VpcUid):
        self._VpcUid = VpcUid

    @property
    def SubnetUid(self):
        r"""<p>实例所属子网的UID</p>
        :rtype: str
        """
        return self._SubnetUid

    @SubnetUid.setter
    def SubnetUid(self, SubnetUid):
        self._SubnetUid = SubnetUid

    @property
    def Status(self):
        r"""<p>实例状态，0:处理中,1:正常,-1:停止,-2:销毁中,-3:已销毁, -4:隔离中,2:创建集群时初始化中</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def RenewFlag(self):
        r"""<p>自动续费标识。取值范围：<br>RENEW_FLAG_AUTO：自动续费<br>RENEW_FLAG_MANUAL：不自动续费<br>默认取值：<br>RENEW_FLAG_DEFAULT：不自动续费<br>若该参数指定为 RENEW_FLAG_AUTO，在账户余额充足的情况下，实例到期后将按月自动续费。</p>
        :rtype: str
        """
        return self._RenewFlag

    @RenewFlag.setter
    def RenewFlag(self, RenewFlag):
        self._RenewFlag = RenewFlag

    @property
    def ChargeType(self):
        r"""<p>实例计费模式。取值范围：  PREPAID：表示预付费，即包年包月  POSTPAID_BY_HOUR：表示后付费，即按量计费  CDHPAID：CDH付费，即只对CDH计费，不对CDH上的实例计费。</p>
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def ChargePeriod(self):
        r"""<p>包年包月购买时长,单位:月</p>
        :rtype: int
        """
        return self._ChargePeriod

    @ChargePeriod.setter
    def ChargePeriod(self, ChargePeriod):
        self._ChargePeriod = ChargePeriod

    @property
    def NodeType(self):
        r"""<p>节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def NodeNum(self):
        r"""<p>节点个数</p>
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def CpuNum(self):
        r"""<p>节点CPU核数</p>
        :rtype: int
        """
        return self._CpuNum

    @CpuNum.setter
    def CpuNum(self, CpuNum):
        self._CpuNum = CpuNum

    @property
    def MemSize(self):
        r"""<p>节点内存大小，单位GB</p>
        :rtype: int
        """
        return self._MemSize

    @MemSize.setter
    def MemSize(self, MemSize):
        self._MemSize = MemSize

    @property
    def DiskType(self):
        r"""<p>节点磁盘类型</p>
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def DiskSize(self):
        r"""<p>节点磁盘大小，单位GB</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def EsDomain(self):
        r"""<p>ES域名</p>
        :rtype: str
        """
        return self._EsDomain

    @EsDomain.setter
    def EsDomain(self, EsDomain):
        self._EsDomain = EsDomain

    @property
    def EsVip(self):
        r"""<p>ES VIP</p>
        :rtype: str
        """
        return self._EsVip

    @EsVip.setter
    def EsVip(self, EsVip):
        self._EsVip = EsVip

    @property
    def EsPort(self):
        r"""<p>ES端口</p>
        :rtype: int
        """
        return self._EsPort

    @EsPort.setter
    def EsPort(self, EsPort):
        self._EsPort = EsPort

    @property
    def KibanaUrl(self):
        r"""<p>Kibana访问url</p>
        :rtype: str
        """
        return self._KibanaUrl

    @KibanaUrl.setter
    def KibanaUrl(self, KibanaUrl):
        self._KibanaUrl = KibanaUrl

    @property
    def EsVersion(self):
        r"""<p>ES版本号</p>
        :rtype: str
        """
        return self._EsVersion

    @EsVersion.setter
    def EsVersion(self, EsVersion):
        self._EsVersion = EsVersion

    @property
    def EsConfig(self):
        r"""<p>ES配置项</p>
        :rtype: str
        """
        return self._EsConfig

    @EsConfig.setter
    def EsConfig(self, EsConfig):
        self._EsConfig = EsConfig

    @property
    def EsAcl(self):
        r"""<p>Kibana访问控制配置</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.EsAcl`
        """
        return self._EsAcl

    @EsAcl.setter
    def EsAcl(self, EsAcl):
        self._EsAcl = EsAcl

    @property
    def CreateTime(self):
        r"""<p>实例创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>实例最后修改操作时间</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Deadline(self):
        r"""<p>实例到期时间</p>
        :rtype: str
        """
        return self._Deadline

    @Deadline.setter
    def Deadline(self, Deadline):
        self._Deadline = Deadline

    @property
    def InstanceType(self):
        r"""<p>实例类型（实例类型标识，当前只有1,2两种）</p>
        :rtype: int
        """
        return self._InstanceType

    @InstanceType.setter
    def InstanceType(self, InstanceType):
        self._InstanceType = InstanceType

    @property
    def IkConfig(self):
        r"""<p>Ik分词器配置</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.EsDictionaryInfo`
        """
        return self._IkConfig

    @IkConfig.setter
    def IkConfig(self, IkConfig):
        self._IkConfig = IkConfig

    @property
    def MasterNodeInfo(self):
        r"""<p>专用主节点配置</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.MasterNodeInfo`
        """
        return self._MasterNodeInfo

    @MasterNodeInfo.setter
    def MasterNodeInfo(self, MasterNodeInfo):
        self._MasterNodeInfo = MasterNodeInfo

    @property
    def CosBackup(self):
        r"""<p>cos自动备份配置</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.CosBackup`
        """
        return self._CosBackup

    @CosBackup.setter
    def CosBackup(self, CosBackup):
        self._CosBackup = CosBackup

    @property
    def AllowCosBackup(self):
        r"""<p>是否允许cos自动备份</p>
        :rtype: bool
        """
        return self._AllowCosBackup

    @AllowCosBackup.setter
    def AllowCosBackup(self, AllowCosBackup):
        self._AllowCosBackup = AllowCosBackup

    @property
    def TagList(self):
        r"""<p>实例拥有的标签列表</p>
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList

    @property
    def LicenseType(self):
        r"""<p>License类型<li>oss：开源版</li><li>basic：基础版</li><li>platinum：白金版</li>默认值platinum</p>
        :rtype: str
        """
        return self._LicenseType

    @LicenseType.setter
    def LicenseType(self, LicenseType):
        self._LicenseType = LicenseType

    @property
    def RealLicenseType(self):
        r"""<p>License类型<li>oss：开源版</li><li>basic：基础版</li><li>platinum：白金版</li><li>enterprise：企业版</li>默认值platinum</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RealLicenseType

    @RealLicenseType.setter
    def RealLicenseType(self, RealLicenseType):
        self._RealLicenseType = RealLicenseType

    @property
    def EnableHotWarmMode(self):
        r"""<p>是否为冷热集群<li>true: 冷热集群</li><li>false: 非冷热集群</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._EnableHotWarmMode

    @EnableHotWarmMode.setter
    def EnableHotWarmMode(self, EnableHotWarmMode):
        self._EnableHotWarmMode = EnableHotWarmMode

    @property
    def WarmNodeType(self):
        r"""<p>温节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WarmNodeType

    @WarmNodeType.setter
    def WarmNodeType(self, WarmNodeType):
        self._WarmNodeType = WarmNodeType

    @property
    def WarmNodeNum(self):
        r"""<p>温节点个数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._WarmNodeNum

    @WarmNodeNum.setter
    def WarmNodeNum(self, WarmNodeNum):
        self._WarmNodeNum = WarmNodeNum

    @property
    def WarmCpuNum(self):
        r"""<p>温节点CPU核数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._WarmCpuNum

    @WarmCpuNum.setter
    def WarmCpuNum(self, WarmCpuNum):
        self._WarmCpuNum = WarmCpuNum

    @property
    def WarmMemSize(self):
        r"""<p>温节点内存内存大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._WarmMemSize

    @WarmMemSize.setter
    def WarmMemSize(self, WarmMemSize):
        self._WarmMemSize = WarmMemSize

    @property
    def WarmDiskType(self):
        r"""<p>温节点磁盘类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WarmDiskType

    @WarmDiskType.setter
    def WarmDiskType(self, WarmDiskType):
        self._WarmDiskType = WarmDiskType

    @property
    def WarmDiskSize(self):
        r"""<p>温节点磁盘大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._WarmDiskSize

    @WarmDiskSize.setter
    def WarmDiskSize(self, WarmDiskSize):
        self._WarmDiskSize = WarmDiskSize

    @property
    def NodeInfoList(self):
        r"""<p>集群节点信息列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of NodeInfo
        """
        return self._NodeInfoList

    @NodeInfoList.setter
    def NodeInfoList(self, NodeInfoList):
        self._NodeInfoList = NodeInfoList

    @property
    def EsPublicUrl(self):
        r"""<p>Es公网地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EsPublicUrl

    @EsPublicUrl.setter
    def EsPublicUrl(self, EsPublicUrl):
        self._EsPublicUrl = EsPublicUrl

    @property
    def MultiZoneInfo(self):
        r"""<p>多可用区网络信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ZoneDetail
        """
        return self._MultiZoneInfo

    @MultiZoneInfo.setter
    def MultiZoneInfo(self, MultiZoneInfo):
        self._MultiZoneInfo = MultiZoneInfo

    @property
    def DeployMode(self):
        r"""<p>部署模式<li>0：单可用区</li><li>1：多可用区，北京、上海、上海金融、广州、南京、香港、新加坡、法兰克福（白名单控制）</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DeployMode

    @DeployMode.setter
    def DeployMode(self, DeployMode):
        self._DeployMode = DeployMode

    @property
    def PublicAccess(self):
        r"""<p>ES公网访问状态<li>OPEN：开启</li><li>CLOSE：关闭</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PublicAccess

    @PublicAccess.setter
    def PublicAccess(self, PublicAccess):
        self._PublicAccess = PublicAccess

    @property
    def EsPublicAcl(self):
        r"""<p>ES公网访问控制配置</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.EsAcl`
        """
        return self._EsPublicAcl

    @EsPublicAcl.setter
    def EsPublicAcl(self, EsPublicAcl):
        self._EsPublicAcl = EsPublicAcl

    @property
    def KibanaPrivateUrl(self):
        r"""<p>Kibana内网地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaPrivateUrl

    @KibanaPrivateUrl.setter
    def KibanaPrivateUrl(self, KibanaPrivateUrl):
        self._KibanaPrivateUrl = KibanaPrivateUrl

    @property
    def KibanaPublicAccess(self):
        r"""<p>Kibana公网访问状态<li>OPEN：开启</li><li>CLOSE：关闭</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaPublicAccess

    @KibanaPublicAccess.setter
    def KibanaPublicAccess(self, KibanaPublicAccess):
        self._KibanaPublicAccess = KibanaPublicAccess

    @property
    def KibanaPrivateAccess(self):
        r"""<p>Kibana内网访问状态<li>OPEN：开启</li><li>CLOSE：关闭</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaPrivateAccess

    @KibanaPrivateAccess.setter
    def KibanaPrivateAccess(self, KibanaPrivateAccess):
        self._KibanaPrivateAccess = KibanaPrivateAccess

    @property
    def SecurityType(self):
        r"""<p>6.8（及以上版本）基础版是否开启xpack security认证<li>1：不开启</li><li>2：开启</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SecurityType

    @SecurityType.setter
    def SecurityType(self, SecurityType):
        self._SecurityType = SecurityType

    @property
    def SceneType(self):
        r"""<p>场景化模板类型：0、不开启；1、通用场景；2、日志场景；3、搜索场景</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SceneType

    @SceneType.setter
    def SceneType(self, SceneType):
        self._SceneType = SceneType

    @property
    def KibanaConfig(self):
        r"""<p>Kibana配置项</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaConfig

    @KibanaConfig.setter
    def KibanaConfig(self, KibanaConfig):
        self._KibanaConfig = KibanaConfig

    @property
    def KibanaNodeInfo(self):
        r"""<p>Kibana节点信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.KibanaNodeInfo`
        """
        return self._KibanaNodeInfo

    @KibanaNodeInfo.setter
    def KibanaNodeInfo(self, KibanaNodeInfo):
        self._KibanaNodeInfo = KibanaNodeInfo

    @property
    def WebNodeTypeInfo(self):
        r"""<p>可视化节点配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        """
        return self._WebNodeTypeInfo

    @WebNodeTypeInfo.setter
    def WebNodeTypeInfo(self, WebNodeTypeInfo):
        self._WebNodeTypeInfo = WebNodeTypeInfo

    @property
    def Jdk(self):
        r"""<p>JDK类型，oracle或kona</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Jdk

    @Jdk.setter
    def Jdk(self, Jdk):
        self._Jdk = Jdk

    @property
    def Protocol(self):
        r"""<p>集群网络通讯协议</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def SecurityGroups(self):
        r"""<p>安全组id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._SecurityGroups

    @SecurityGroups.setter
    def SecurityGroups(self, SecurityGroups):
        self._SecurityGroups = SecurityGroups

    @property
    def ColdNodeType(self):
        r"""<p>冷节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ColdNodeType

    @ColdNodeType.setter
    def ColdNodeType(self, ColdNodeType):
        self._ColdNodeType = ColdNodeType

    @property
    def ColdNodeNum(self):
        r"""<p>冷节点个数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ColdNodeNum

    @ColdNodeNum.setter
    def ColdNodeNum(self, ColdNodeNum):
        self._ColdNodeNum = ColdNodeNum

    @property
    def ColdCpuNum(self):
        r"""<p>冷节点CPU核数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ColdCpuNum

    @ColdCpuNum.setter
    def ColdCpuNum(self, ColdCpuNum):
        self._ColdCpuNum = ColdCpuNum

    @property
    def ColdMemSize(self):
        r"""<p>冷节点内存大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ColdMemSize

    @ColdMemSize.setter
    def ColdMemSize(self, ColdMemSize):
        self._ColdMemSize = ColdMemSize

    @property
    def ColdDiskType(self):
        r"""<p>冷节点磁盘类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ColdDiskType

    @ColdDiskType.setter
    def ColdDiskType(self, ColdDiskType):
        self._ColdDiskType = ColdDiskType

    @property
    def ColdDiskSize(self):
        r"""<p>冷节点磁盘大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ColdDiskSize

    @ColdDiskSize.setter
    def ColdDiskSize(self, ColdDiskSize):
        self._ColdDiskSize = ColdDiskSize

    @property
    def FrozenNodeType(self):
        r"""<p>冻节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FrozenNodeType

    @FrozenNodeType.setter
    def FrozenNodeType(self, FrozenNodeType):
        self._FrozenNodeType = FrozenNodeType

    @property
    def FrozenNodeNum(self):
        r"""<p>冻节点个数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FrozenNodeNum

    @FrozenNodeNum.setter
    def FrozenNodeNum(self, FrozenNodeNum):
        self._FrozenNodeNum = FrozenNodeNum

    @property
    def FrozenCpuNum(self):
        r"""<p>冻节点CPU核数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FrozenCpuNum

    @FrozenCpuNum.setter
    def FrozenCpuNum(self, FrozenCpuNum):
        self._FrozenCpuNum = FrozenCpuNum

    @property
    def FrozenMemSize(self):
        r"""<p>冻节点内存大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FrozenMemSize

    @FrozenMemSize.setter
    def FrozenMemSize(self, FrozenMemSize):
        self._FrozenMemSize = FrozenMemSize

    @property
    def FrozenDiskType(self):
        r"""<p>冻节点磁盘类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FrozenDiskType

    @FrozenDiskType.setter
    def FrozenDiskType(self, FrozenDiskType):
        self._FrozenDiskType = FrozenDiskType

    @property
    def FrozenDiskSize(self):
        r"""<p>冻节点磁盘大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FrozenDiskSize

    @FrozenDiskSize.setter
    def FrozenDiskSize(self, FrozenDiskSize):
        self._FrozenDiskSize = FrozenDiskSize

    @property
    def HealthStatus(self):
        r"""<p>集群健康状态 -1 未知；0 Green; 1 Yellow; 2 Red</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._HealthStatus

    @HealthStatus.setter
    def HealthStatus(self, HealthStatus):
        self._HealthStatus = HealthStatus

    @property
    def EsPrivateUrl(self):
        r"""<p>https集群内网url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EsPrivateUrl

    @EsPrivateUrl.setter
    def EsPrivateUrl(self, EsPrivateUrl):
        self._EsPrivateUrl = EsPrivateUrl

    @property
    def EsPrivateDomain(self):
        r"""<p>https集群内网域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EsPrivateDomain

    @EsPrivateDomain.setter
    def EsPrivateDomain(self, EsPrivateDomain):
        self._EsPrivateDomain = EsPrivateDomain

    @property
    def EsConfigSets(self):
        r"""<p>集群的配置组信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of EsConfigSetInfo
        """
        return self._EsConfigSets

    @EsConfigSets.setter
    def EsConfigSets(self, EsConfigSets):
        self._EsConfigSets = EsConfigSets

    @property
    def OperationDuration(self):
        r"""<p>集群可维护时间段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.OperationDuration`
        """
        return self._OperationDuration

    @OperationDuration.setter
    def OperationDuration(self, OperationDuration):
        self._OperationDuration = OperationDuration

    @property
    def OptionalWebServiceInfos(self):
        r"""<p>web节点列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of OptionalWebServiceInfo
        """
        return self._OptionalWebServiceInfos

    @OptionalWebServiceInfos.setter
    def OptionalWebServiceInfos(self, OptionalWebServiceInfos):
        self._OptionalWebServiceInfos = OptionalWebServiceInfos

    @property
    def AutoIndexEnabled(self):
        r"""<p>自治索引开关</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._AutoIndexEnabled

    @AutoIndexEnabled.setter
    def AutoIndexEnabled(self, AutoIndexEnabled):
        self._AutoIndexEnabled = AutoIndexEnabled

    @property
    def EnableHybridStorage(self):
        r"""<p>是否支持存储计算分离</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._EnableHybridStorage

    @EnableHybridStorage.setter
    def EnableHybridStorage(self, EnableHybridStorage):
        self._EnableHybridStorage = EnableHybridStorage

    @property
    def ProcessPercent(self):
        r"""<p>流程进度</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._ProcessPercent

    @ProcessPercent.setter
    def ProcessPercent(self, ProcessPercent):
        self._ProcessPercent = ProcessPercent

    @property
    def KibanaAlteringPublicAccess(self):
        r"""<p>Kibana的alerting外网告警策略<li>OPEN：开启</li><li>CLOSE：关闭</li></p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaAlteringPublicAccess

    @KibanaAlteringPublicAccess.setter
    def KibanaAlteringPublicAccess(self, KibanaAlteringPublicAccess):
        self._KibanaAlteringPublicAccess = KibanaAlteringPublicAccess

    @property
    def HasKernelUpgrade(self):
        r"""<p>本月是否有内核可以更新：false-无，true-有</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._HasKernelUpgrade

    @HasKernelUpgrade.setter
    def HasKernelUpgrade(self, HasKernelUpgrade):
        self._HasKernelUpgrade = HasKernelUpgrade

    @property
    def CdcId(self):
        r"""<p>cdcId，使用cdc子网时传递</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CdcId

    @CdcId.setter
    def CdcId(self, CdcId):
        self._CdcId = CdcId

    @property
    def KibanaPrivateVip(self):
        r"""<p>kibana内网vip</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaPrivateVip

    @KibanaPrivateVip.setter
    def KibanaPrivateVip(self, KibanaPrivateVip):
        self._KibanaPrivateVip = KibanaPrivateVip

    @property
    def CustomKibanaPrivateUrl(self):
        r"""<p>自定义kibana内网url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CustomKibanaPrivateUrl

    @CustomKibanaPrivateUrl.setter
    def CustomKibanaPrivateUrl(self, CustomKibanaPrivateUrl):
        self._CustomKibanaPrivateUrl = CustomKibanaPrivateUrl

    @property
    def OutboundPublicAcls(self):
        r"""<p>节点出站访问详细信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of OutboundPublicAcl
        """
        return self._OutboundPublicAcls

    @OutboundPublicAcls.setter
    def OutboundPublicAcls(self, OutboundPublicAcls):
        self._OutboundPublicAcls = OutboundPublicAcls

    @property
    def NetConnectScheme(self):
        r"""<p>网络连接方案</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NetConnectScheme

    @NetConnectScheme.setter
    def NetConnectScheme(self, NetConnectScheme):
        self._NetConnectScheme = NetConnectScheme

    @property
    def DisasterRecoverGroupAffinity(self):
        r"""<p>置放群组相关参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DisasterRecoverGroupAffinity

    @DisasterRecoverGroupAffinity.setter
    def DisasterRecoverGroupAffinity(self, DisasterRecoverGroupAffinity):
        self._DisasterRecoverGroupAffinity = DisasterRecoverGroupAffinity

    @property
    def SubProductCode(self):
        r"""<p>子产品ID枚举值： 开源版：&quot;sp_es_io2&quot;， 基础版：&quot;sp_es_basic&quot;，白金版：&quot;sp_es_platinum&quot;，AI搜索增强版：&quot;sp_es_aisearch&quot;，企业版：&quot;sp_es_enterprise&quot;，CDC白金版：&quot;sp_es_cdc_platinum&quot;，日志增强版：&quot;sp_es_enlogging&quot;，tsearch：&quot;sp_tsearch_io2&quot;，logstash：&quot;sp_es_logstash&quot; ，可以为空，为空的时候后台取LicenseType映射该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubProductCode

    @SubProductCode.setter
    def SubProductCode(self, SubProductCode):
        self._SubProductCode = SubProductCode

    @property
    def CosBucketStorageSize(self):
        r"""<p>存算分离cos用量，单位M</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CosBucketStorageSize

    @CosBucketStorageSize.setter
    def CosBucketStorageSize(self, CosBucketStorageSize):
        self._CosBucketStorageSize = CosBucketStorageSize

    @property
    def ReadWriteMode(self):
        r"""<p>读写分离模式：0-不开启，1-本地读写分离，2-远端读写分离</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ReadWriteMode

    @ReadWriteMode.setter
    def ReadWriteMode(self, ReadWriteMode):
        self._ReadWriteMode = ReadWriteMode

    @property
    def EnableScheduleRecoverGroup(self):
        r"""<p>是否有置放群组异步调度任务</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._EnableScheduleRecoverGroup

    @EnableScheduleRecoverGroup.setter
    def EnableScheduleRecoverGroup(self, EnableScheduleRecoverGroup):
        self._EnableScheduleRecoverGroup = EnableScheduleRecoverGroup

    @property
    def EnableScheduleOperationDuration(self):
        r"""<p>异步调度任务的时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        """
        return self._EnableScheduleOperationDuration

    @EnableScheduleOperationDuration.setter
    def EnableScheduleOperationDuration(self, EnableScheduleOperationDuration):
        self._EnableScheduleOperationDuration = EnableScheduleOperationDuration

    @property
    def EnableDestroyProtection(self):
        r"""<p>开启集群保护：OPEN-开启，CLOSE-关闭</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EnableDestroyProtection

    @EnableDestroyProtection.setter
    def EnableDestroyProtection(self, EnableDestroyProtection):
        self._EnableDestroyProtection = EnableDestroyProtection

    @property
    def ShowKibanaIpPort(self):
        r"""<p>kibana内网访问地址</p>
        :rtype: str
        """
        return self._ShowKibanaIpPort

    @ShowKibanaIpPort.setter
    def ShowKibanaIpPort(self, ShowKibanaIpPort):
        self._ShowKibanaIpPort = ShowKibanaIpPort

    @property
    def IsCdzLite(self):
        r"""<p>是否为CDZLite可用区</p>
        :rtype: bool
        """
        return self._IsCdzLite

    @IsCdzLite.setter
    def IsCdzLite(self, IsCdzLite):
        self._IsCdzLite = IsCdzLite

    @property
    def EsPrivateTcpUrl(self):
        r"""<p>集群内网tcp地址</p>
        :rtype: str
        """
        return self._EsPrivateTcpUrl

    @EsPrivateTcpUrl.setter
    def EsPrivateTcpUrl(self, EsPrivateTcpUrl):
        self._EsPrivateTcpUrl = EsPrivateTcpUrl

    @property
    def IsInRecycleBin(self):
        r"""<p>是否在回收站内</p><p>默认值：false</p>
        :rtype: bool
        """
        return self._IsInRecycleBin

    @IsInRecycleBin.setter
    def IsInRecycleBin(self, IsInRecycleBin):
        self._IsInRecycleBin = IsInRecycleBin

    @property
    def RecycleLockEnabled(self):
        r"""<p>回收站内是否锁定</p><p>默认值：false</p>
        :rtype: bool
        """
        return self._RecycleLockEnabled

    @RecycleLockEnabled.setter
    def RecycleLockEnabled(self, RecycleLockEnabled):
        self._RecycleLockEnabled = RecycleLockEnabled

    @property
    def MayDestroyPoint(self):
        r"""<p>预计销毁的时间</p><p>参数格式：YYYY-MM-DD hh:mm:ss</p>
        :rtype: str
        """
        return self._MayDestroyPoint

    @MayDestroyPoint.setter
    def MayDestroyPoint(self, MayDestroyPoint):
        self._MayDestroyPoint = MayDestroyPoint

    @property
    def DelayDestroyInterval(self):
        r"""<p>延迟销毁的时间</p><p>单位：天</p>
        :rtype: int
        """
        return self._DelayDestroyInterval

    @DelayDestroyInterval.setter
    def DelayDestroyInterval(self, DelayDestroyInterval):
        self._DelayDestroyInterval = DelayDestroyInterval

    @property
    def EnableAutoReplace(self):
        r"""<p>开启异常节点自动替换，0关闭，1开启</p>
        :rtype: int
        """
        return self._EnableAutoReplace

    @EnableAutoReplace.setter
    def EnableAutoReplace(self, EnableAutoReplace):
        self._EnableAutoReplace = EnableAutoReplace

    @property
    def OpenMTLS(self):
        r"""<p>开启mtls，0关闭，1开启</p>
        :rtype: int
        """
        return self._OpenMTLS

    @OpenMTLS.setter
    def OpenMTLS(self, OpenMTLS):
        self._OpenMTLS = OpenMTLS

    @property
    def ServerCertSource(self):
        r"""<p>证书类型</p>
        :rtype: str
        """
        return self._ServerCertSource

    @ServerCertSource.setter
    def ServerCertSource(self, ServerCertSource):
        self._ServerCertSource = ServerCertSource

    @property
    def OldEsVip(self):
        r"""<p>集群待迁移的VIP</p>
        :rtype: str
        """
        return self._OldEsVip

    @OldEsVip.setter
    def OldEsVip(self, OldEsVip):
        self._OldEsVip = OldEsVip

    @property
    def OldEsPrivateTcpUrl(self):
        r"""<p>集群待迁移的TCP地址</p>
        :rtype: str
        """
        return self._OldEsPrivateTcpUrl

    @OldEsPrivateTcpUrl.setter
    def OldEsPrivateTcpUrl(self, OldEsPrivateTcpUrl):
        self._OldEsPrivateTcpUrl = OldEsPrivateTcpUrl

    @property
    def NeedOfflineOldNodesNotify(self):
        r"""<p>是否需要从VIP下线旧节点</p>
        :rtype: bool
        """
        return self._NeedOfflineOldNodesNotify

    @NeedOfflineOldNodesNotify.setter
    def NeedOfflineOldNodesNotify(self, NeedOfflineOldNodesNotify):
        self._NeedOfflineOldNodesNotify = NeedOfflineOldNodesNotify

    @property
    def LvmStatus(self):
        r"""<p>0 未开启 / 1 已开启 / 2 切换中</p>
        :rtype: int
        """
        return self._LvmStatus

    @LvmStatus.setter
    def LvmStatus(self, LvmStatus):
        self._LvmStatus = LvmStatus

    @property
    def LvmSwitchFlowId(self):
        r"""<p>仅 LvmStatus=2 时返回，值为流程id</p>
        :rtype: int
        """
        return self._LvmSwitchFlowId

    @LvmSwitchFlowId.setter
    def LvmSwitchFlowId(self, LvmSwitchFlowId):
        self._LvmSwitchFlowId = LvmSwitchFlowId

    @property
    def TlsVersion(self):
        r"""<p>TLS版本</p>
        :rtype: str
        """
        return self._TlsVersion

    @TlsVersion.setter
    def TlsVersion(self, TlsVersion):
        self._TlsVersion = TlsVersion


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._Region = params.get("Region")
        self._Zone = params.get("Zone")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._VpcUid = params.get("VpcUid")
        self._SubnetUid = params.get("SubnetUid")
        self._Status = params.get("Status")
        self._RenewFlag = params.get("RenewFlag")
        self._ChargeType = params.get("ChargeType")
        self._ChargePeriod = params.get("ChargePeriod")
        self._NodeType = params.get("NodeType")
        self._NodeNum = params.get("NodeNum")
        self._CpuNum = params.get("CpuNum")
        self._MemSize = params.get("MemSize")
        self._DiskType = params.get("DiskType")
        self._DiskSize = params.get("DiskSize")
        self._EsDomain = params.get("EsDomain")
        self._EsVip = params.get("EsVip")
        self._EsPort = params.get("EsPort")
        self._KibanaUrl = params.get("KibanaUrl")
        self._EsVersion = params.get("EsVersion")
        self._EsConfig = params.get("EsConfig")
        if params.get("EsAcl") is not None:
            self._EsAcl = EsAcl()
            self._EsAcl._deserialize(params.get("EsAcl"))
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._Deadline = params.get("Deadline")
        self._InstanceType = params.get("InstanceType")
        if params.get("IkConfig") is not None:
            self._IkConfig = EsDictionaryInfo()
            self._IkConfig._deserialize(params.get("IkConfig"))
        if params.get("MasterNodeInfo") is not None:
            self._MasterNodeInfo = MasterNodeInfo()
            self._MasterNodeInfo._deserialize(params.get("MasterNodeInfo"))
        if params.get("CosBackup") is not None:
            self._CosBackup = CosBackup()
            self._CosBackup._deserialize(params.get("CosBackup"))
        self._AllowCosBackup = params.get("AllowCosBackup")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        self._LicenseType = params.get("LicenseType")
        self._RealLicenseType = params.get("RealLicenseType")
        self._EnableHotWarmMode = params.get("EnableHotWarmMode")
        self._WarmNodeType = params.get("WarmNodeType")
        self._WarmNodeNum = params.get("WarmNodeNum")
        self._WarmCpuNum = params.get("WarmCpuNum")
        self._WarmMemSize = params.get("WarmMemSize")
        self._WarmDiskType = params.get("WarmDiskType")
        self._WarmDiskSize = params.get("WarmDiskSize")
        if params.get("NodeInfoList") is not None:
            self._NodeInfoList = []
            for item in params.get("NodeInfoList"):
                obj = NodeInfo()
                obj._deserialize(item)
                self._NodeInfoList.append(obj)
        self._EsPublicUrl = params.get("EsPublicUrl")
        if params.get("MultiZoneInfo") is not None:
            self._MultiZoneInfo = []
            for item in params.get("MultiZoneInfo"):
                obj = ZoneDetail()
                obj._deserialize(item)
                self._MultiZoneInfo.append(obj)
        self._DeployMode = params.get("DeployMode")
        self._PublicAccess = params.get("PublicAccess")
        if params.get("EsPublicAcl") is not None:
            self._EsPublicAcl = EsAcl()
            self._EsPublicAcl._deserialize(params.get("EsPublicAcl"))
        self._KibanaPrivateUrl = params.get("KibanaPrivateUrl")
        self._KibanaPublicAccess = params.get("KibanaPublicAccess")
        self._KibanaPrivateAccess = params.get("KibanaPrivateAccess")
        self._SecurityType = params.get("SecurityType")
        self._SceneType = params.get("SceneType")
        self._KibanaConfig = params.get("KibanaConfig")
        if params.get("KibanaNodeInfo") is not None:
            self._KibanaNodeInfo = KibanaNodeInfo()
            self._KibanaNodeInfo._deserialize(params.get("KibanaNodeInfo"))
        if params.get("WebNodeTypeInfo") is not None:
            self._WebNodeTypeInfo = WebNodeTypeInfo()
            self._WebNodeTypeInfo._deserialize(params.get("WebNodeTypeInfo"))
        self._Jdk = params.get("Jdk")
        self._Protocol = params.get("Protocol")
        self._SecurityGroups = params.get("SecurityGroups")
        self._ColdNodeType = params.get("ColdNodeType")
        self._ColdNodeNum = params.get("ColdNodeNum")
        self._ColdCpuNum = params.get("ColdCpuNum")
        self._ColdMemSize = params.get("ColdMemSize")
        self._ColdDiskType = params.get("ColdDiskType")
        self._ColdDiskSize = params.get("ColdDiskSize")
        self._FrozenNodeType = params.get("FrozenNodeType")
        self._FrozenNodeNum = params.get("FrozenNodeNum")
        self._FrozenCpuNum = params.get("FrozenCpuNum")
        self._FrozenMemSize = params.get("FrozenMemSize")
        self._FrozenDiskType = params.get("FrozenDiskType")
        self._FrozenDiskSize = params.get("FrozenDiskSize")
        self._HealthStatus = params.get("HealthStatus")
        self._EsPrivateUrl = params.get("EsPrivateUrl")
        self._EsPrivateDomain = params.get("EsPrivateDomain")
        if params.get("EsConfigSets") is not None:
            self._EsConfigSets = []
            for item in params.get("EsConfigSets"):
                obj = EsConfigSetInfo()
                obj._deserialize(item)
                self._EsConfigSets.append(obj)
        if params.get("OperationDuration") is not None:
            self._OperationDuration = OperationDuration()
            self._OperationDuration._deserialize(params.get("OperationDuration"))
        if params.get("OptionalWebServiceInfos") is not None:
            self._OptionalWebServiceInfos = []
            for item in params.get("OptionalWebServiceInfos"):
                obj = OptionalWebServiceInfo()
                obj._deserialize(item)
                self._OptionalWebServiceInfos.append(obj)
        self._AutoIndexEnabled = params.get("AutoIndexEnabled")
        self._EnableHybridStorage = params.get("EnableHybridStorage")
        self._ProcessPercent = params.get("ProcessPercent")
        self._KibanaAlteringPublicAccess = params.get("KibanaAlteringPublicAccess")
        self._HasKernelUpgrade = params.get("HasKernelUpgrade")
        self._CdcId = params.get("CdcId")
        self._KibanaPrivateVip = params.get("KibanaPrivateVip")
        self._CustomKibanaPrivateUrl = params.get("CustomKibanaPrivateUrl")
        if params.get("OutboundPublicAcls") is not None:
            self._OutboundPublicAcls = []
            for item in params.get("OutboundPublicAcls"):
                obj = OutboundPublicAcl()
                obj._deserialize(item)
                self._OutboundPublicAcls.append(obj)
        self._NetConnectScheme = params.get("NetConnectScheme")
        self._DisasterRecoverGroupAffinity = params.get("DisasterRecoverGroupAffinity")
        self._SubProductCode = params.get("SubProductCode")
        self._CosBucketStorageSize = params.get("CosBucketStorageSize")
        self._ReadWriteMode = params.get("ReadWriteMode")
        self._EnableScheduleRecoverGroup = params.get("EnableScheduleRecoverGroup")
        if params.get("EnableScheduleOperationDuration") is not None:
            self._EnableScheduleOperationDuration = EnableScheduleOperationDuration()
            self._EnableScheduleOperationDuration._deserialize(params.get("EnableScheduleOperationDuration"))
        self._EnableDestroyProtection = params.get("EnableDestroyProtection")
        self._ShowKibanaIpPort = params.get("ShowKibanaIpPort")
        self._IsCdzLite = params.get("IsCdzLite")
        self._EsPrivateTcpUrl = params.get("EsPrivateTcpUrl")
        self._IsInRecycleBin = params.get("IsInRecycleBin")
        self._RecycleLockEnabled = params.get("RecycleLockEnabled")
        self._MayDestroyPoint = params.get("MayDestroyPoint")
        self._DelayDestroyInterval = params.get("DelayDestroyInterval")
        self._EnableAutoReplace = params.get("EnableAutoReplace")
        self._OpenMTLS = params.get("OpenMTLS")
        self._ServerCertSource = params.get("ServerCertSource")
        self._OldEsVip = params.get("OldEsVip")
        self._OldEsPrivateTcpUrl = params.get("OldEsPrivateTcpUrl")
        self._NeedOfflineOldNodesNotify = params.get("NeedOfflineOldNodesNotify")
        self._LvmStatus = params.get("LvmStatus")
        self._LvmSwitchFlowId = params.get("LvmSwitchFlowId")
        self._TlsVersion = params.get("TlsVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class InstanceLog(AbstractModel):
    r"""ES集群日志详细信息

    """

    def __init__(self):
        r"""
        :param _Time: 日志时间
        :type Time: str
        :param _Level: 日志级别
        :type Level: str
        :param _Ip: 集群节点ip
        :type Ip: str
        :param _Message: 日志内容
        :type Message: str
        :param _NodeID: 集群节点ID
        :type NodeID: str
        :param _IndexName: 慢日志索引名
        :type IndexName: str
        :param _Shard: 慢日志索引分片
        :type Shard: str
        :param _QueryCost: 慢日志索引查询耗时
        :type QueryCost: str
        """
        self._Time = None
        self._Level = None
        self._Ip = None
        self._Message = None
        self._NodeID = None
        self._IndexName = None
        self._Shard = None
        self._QueryCost = None

    @property
    def Time(self):
        r"""日志时间
        :rtype: str
        """
        return self._Time

    @Time.setter
    def Time(self, Time):
        self._Time = Time

    @property
    def Level(self):
        r"""日志级别
        :rtype: str
        """
        return self._Level

    @Level.setter
    def Level(self, Level):
        self._Level = Level

    @property
    def Ip(self):
        r"""集群节点ip
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def Message(self):
        r"""日志内容
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def NodeID(self):
        r"""集群节点ID
        :rtype: str
        """
        return self._NodeID

    @NodeID.setter
    def NodeID(self, NodeID):
        self._NodeID = NodeID

    @property
    def IndexName(self):
        r"""慢日志索引名
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def Shard(self):
        r"""慢日志索引分片
        :rtype: str
        """
        return self._Shard

    @Shard.setter
    def Shard(self, Shard):
        self._Shard = Shard

    @property
    def QueryCost(self):
        r"""慢日志索引查询耗时
        :rtype: str
        """
        return self._QueryCost

    @QueryCost.setter
    def QueryCost(self, QueryCost):
        self._QueryCost = QueryCost


    def _deserialize(self, params):
        self._Time = params.get("Time")
        self._Level = params.get("Level")
        self._Ip = params.get("Ip")
        self._Message = params.get("Message")
        self._NodeID = params.get("NodeID")
        self._IndexName = params.get("IndexName")
        self._Shard = params.get("Shard")
        self._QueryCost = params.get("QueryCost")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IpTimePair(AbstractModel):
    r"""节点IP、访问IP、访问时间

    """

    def __init__(self):
        r"""
        :param _Ip: IP地址
        :type Ip: str
        :param _Timestamp: 时间戳，毫秒
        :type Timestamp: int
        :param _NodeIp: 集群节点IP
        :type NodeIp: str
        """
        self._Ip = None
        self._Timestamp = None
        self._NodeIp = None

    @property
    def Ip(self):
        r"""IP地址
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def Timestamp(self):
        r"""时间戳，毫秒
        :rtype: int
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp

    @property
    def NodeIp(self):
        r"""集群节点IP
        :rtype: str
        """
        return self._NodeIp

    @NodeIp.setter
    def NodeIp(self, NodeIp):
        self._NodeIp = NodeIp


    def _deserialize(self, params):
        self._Ip = params.get("Ip")
        self._Timestamp = params.get("Timestamp")
        self._NodeIp = params.get("NodeIp")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IpTraceConfig(AbstractModel):
    r"""IP溯源配置

    """

    def __init__(self):
        r"""
        :param _EnableRequest: 请求溯源开关
        :type EnableRequest: bool
        :param _EnableResponse: 返回溯源开关
        :type EnableResponse: bool
        :param _EnableRequestBody: 请求消息体溯源开关
        :type EnableRequestBody: bool
        :param _EnableResponseBody: 返回消息体溯源开关
        :type EnableResponseBody: bool
        :param _RemoteIpInclude: 排除IP
        :type RemoteIpInclude: list of str
        :param _RemoteIpExclude: 包含IP
        :type RemoteIpExclude: list of str
        :param _UriInclude: 排除uri
        :type UriInclude: list of str
        :param _UriExclude: 包含uri
        :type UriExclude: list of str
        """
        self._EnableRequest = None
        self._EnableResponse = None
        self._EnableRequestBody = None
        self._EnableResponseBody = None
        self._RemoteIpInclude = None
        self._RemoteIpExclude = None
        self._UriInclude = None
        self._UriExclude = None

    @property
    def EnableRequest(self):
        r"""请求溯源开关
        :rtype: bool
        """
        return self._EnableRequest

    @EnableRequest.setter
    def EnableRequest(self, EnableRequest):
        self._EnableRequest = EnableRequest

    @property
    def EnableResponse(self):
        r"""返回溯源开关
        :rtype: bool
        """
        return self._EnableResponse

    @EnableResponse.setter
    def EnableResponse(self, EnableResponse):
        self._EnableResponse = EnableResponse

    @property
    def EnableRequestBody(self):
        r"""请求消息体溯源开关
        :rtype: bool
        """
        return self._EnableRequestBody

    @EnableRequestBody.setter
    def EnableRequestBody(self, EnableRequestBody):
        self._EnableRequestBody = EnableRequestBody

    @property
    def EnableResponseBody(self):
        r"""返回消息体溯源开关
        :rtype: bool
        """
        return self._EnableResponseBody

    @EnableResponseBody.setter
    def EnableResponseBody(self, EnableResponseBody):
        self._EnableResponseBody = EnableResponseBody

    @property
    def RemoteIpInclude(self):
        r"""排除IP
        :rtype: list of str
        """
        return self._RemoteIpInclude

    @RemoteIpInclude.setter
    def RemoteIpInclude(self, RemoteIpInclude):
        self._RemoteIpInclude = RemoteIpInclude

    @property
    def RemoteIpExclude(self):
        r"""包含IP
        :rtype: list of str
        """
        return self._RemoteIpExclude

    @RemoteIpExclude.setter
    def RemoteIpExclude(self, RemoteIpExclude):
        self._RemoteIpExclude = RemoteIpExclude

    @property
    def UriInclude(self):
        r"""排除uri
        :rtype: list of str
        """
        return self._UriInclude

    @UriInclude.setter
    def UriInclude(self, UriInclude):
        self._UriInclude = UriInclude

    @property
    def UriExclude(self):
        r"""包含uri
        :rtype: list of str
        """
        return self._UriExclude

    @UriExclude.setter
    def UriExclude(self, UriExclude):
        self._UriExclude = UriExclude


    def _deserialize(self, params):
        self._EnableRequest = params.get("EnableRequest")
        self._EnableResponse = params.get("EnableResponse")
        self._EnableRequestBody = params.get("EnableRequestBody")
        self._EnableResponseBody = params.get("EnableResponseBody")
        self._RemoteIpInclude = params.get("RemoteIpInclude")
        self._RemoteIpExclude = params.get("RemoteIpExclude")
        self._UriInclude = params.get("UriInclude")
        self._UriExclude = params.get("UriExclude")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IpTraceLogEntry(AbstractModel):
    r"""IP溯源日志

    """

    def __init__(self):
        r"""
        :param _Timestamp: 时间
        :type Timestamp: str
        :param _RemoteIp: 访问IP
        :type RemoteIp: str
        :param _TraceType: 溯源类型rsp/req
        :type TraceType: str
        :param _NetType: 访问网络类型，公网/私网
        :type NetType: str
        :param _Message: 原始消息
        :type Message: str
        :param _Uri: 访问uri
        :type Uri: str
        :param _PublicIp: 公网IP
        :type PublicIp: str
        :param _ReqTypeOrRspStatus: 请求类型或返回状态
        :type ReqTypeOrRspStatus: str
        :param _NodeIp: 集群节点IP
        :type NodeIp: str
        """
        self._Timestamp = None
        self._RemoteIp = None
        self._TraceType = None
        self._NetType = None
        self._Message = None
        self._Uri = None
        self._PublicIp = None
        self._ReqTypeOrRspStatus = None
        self._NodeIp = None

    @property
    def Timestamp(self):
        r"""时间
        :rtype: str
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp

    @property
    def RemoteIp(self):
        r"""访问IP
        :rtype: str
        """
        return self._RemoteIp

    @RemoteIp.setter
    def RemoteIp(self, RemoteIp):
        self._RemoteIp = RemoteIp

    @property
    def TraceType(self):
        r"""溯源类型rsp/req
        :rtype: str
        """
        return self._TraceType

    @TraceType.setter
    def TraceType(self, TraceType):
        self._TraceType = TraceType

    @property
    def NetType(self):
        r"""访问网络类型，公网/私网
        :rtype: str
        """
        return self._NetType

    @NetType.setter
    def NetType(self, NetType):
        self._NetType = NetType

    @property
    def Message(self):
        r"""原始消息
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def Uri(self):
        r"""访问uri
        :rtype: str
        """
        return self._Uri

    @Uri.setter
    def Uri(self, Uri):
        self._Uri = Uri

    @property
    def PublicIp(self):
        r"""公网IP
        :rtype: str
        """
        return self._PublicIp

    @PublicIp.setter
    def PublicIp(self, PublicIp):
        self._PublicIp = PublicIp

    @property
    def ReqTypeOrRspStatus(self):
        r"""请求类型或返回状态
        :rtype: str
        """
        return self._ReqTypeOrRspStatus

    @ReqTypeOrRspStatus.setter
    def ReqTypeOrRspStatus(self, ReqTypeOrRspStatus):
        self._ReqTypeOrRspStatus = ReqTypeOrRspStatus

    @property
    def NodeIp(self):
        r"""集群节点IP
        :rtype: str
        """
        return self._NodeIp

    @NodeIp.setter
    def NodeIp(self, NodeIp):
        self._NodeIp = NodeIp


    def _deserialize(self, params):
        self._Timestamp = params.get("Timestamp")
        self._RemoteIp = params.get("RemoteIp")
        self._TraceType = params.get("TraceType")
        self._NetType = params.get("NetType")
        self._Message = params.get("Message")
        self._Uri = params.get("Uri")
        self._PublicIp = params.get("PublicIp")
        self._ReqTypeOrRspStatus = params.get("ReqTypeOrRspStatus")
        self._NodeIp = params.get("NodeIp")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobParam(AbstractModel):
    r"""智能运维诊断参数

    """

    def __init__(self):
        r"""
        :param _Jobs: 诊断项列表
注意：此字段可能返回 null，表示取不到有效值。
        :type Jobs: list of str
        :param _Indices: 诊断索引
        :type Indices: str
        :param _Interval: 历史诊断时间
        :type Interval: int
        """
        self._Jobs = None
        self._Indices = None
        self._Interval = None

    @property
    def Jobs(self):
        r"""诊断项列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Jobs

    @Jobs.setter
    def Jobs(self, Jobs):
        self._Jobs = Jobs

    @property
    def Indices(self):
        r"""诊断索引
        :rtype: str
        """
        return self._Indices

    @Indices.setter
    def Indices(self, Indices):
        self._Indices = Indices

    @property
    def Interval(self):
        r"""历史诊断时间
        :rtype: int
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval


    def _deserialize(self, params):
        self._Jobs = params.get("Jobs")
        self._Indices = params.get("Indices")
        self._Interval = params.get("Interval")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class KeyValue(AbstractModel):
    r"""OperationDetail使用此结构的数组描述新旧配置

    """

    def __init__(self):
        r"""
        :param _Key: 键
        :type Key: str
        :param _Value: 值
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""键
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""值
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
        


class KibanaNodeInfo(AbstractModel):
    r"""实例Kibana节点相关信息

    """

    def __init__(self):
        r"""
        :param _KibanaNodeType: Kibana节点规格
        :type KibanaNodeType: str
        :param _KibanaNodeNum: Kibana节点个数
        :type KibanaNodeNum: int
        :param _KibanaNodeCpuNum: Kibana节点CPU数
        :type KibanaNodeCpuNum: int
        :param _KibanaNodeMemSize: Kibana节点内存GB
        :type KibanaNodeMemSize: int
        :param _KibanaNodeDiskType: Kibana节点磁盘类型
        :type KibanaNodeDiskType: str
        :param _KibanaNodeDiskSize: Kibana节点磁盘大小
        :type KibanaNodeDiskSize: int
        """
        self._KibanaNodeType = None
        self._KibanaNodeNum = None
        self._KibanaNodeCpuNum = None
        self._KibanaNodeMemSize = None
        self._KibanaNodeDiskType = None
        self._KibanaNodeDiskSize = None

    @property
    def KibanaNodeType(self):
        r"""Kibana节点规格
        :rtype: str
        """
        return self._KibanaNodeType

    @KibanaNodeType.setter
    def KibanaNodeType(self, KibanaNodeType):
        self._KibanaNodeType = KibanaNodeType

    @property
    def KibanaNodeNum(self):
        r"""Kibana节点个数
        :rtype: int
        """
        return self._KibanaNodeNum

    @KibanaNodeNum.setter
    def KibanaNodeNum(self, KibanaNodeNum):
        self._KibanaNodeNum = KibanaNodeNum

    @property
    def KibanaNodeCpuNum(self):
        r"""Kibana节点CPU数
        :rtype: int
        """
        return self._KibanaNodeCpuNum

    @KibanaNodeCpuNum.setter
    def KibanaNodeCpuNum(self, KibanaNodeCpuNum):
        self._KibanaNodeCpuNum = KibanaNodeCpuNum

    @property
    def KibanaNodeMemSize(self):
        r"""Kibana节点内存GB
        :rtype: int
        """
        return self._KibanaNodeMemSize

    @KibanaNodeMemSize.setter
    def KibanaNodeMemSize(self, KibanaNodeMemSize):
        self._KibanaNodeMemSize = KibanaNodeMemSize

    @property
    def KibanaNodeDiskType(self):
        r"""Kibana节点磁盘类型
        :rtype: str
        """
        return self._KibanaNodeDiskType

    @KibanaNodeDiskType.setter
    def KibanaNodeDiskType(self, KibanaNodeDiskType):
        self._KibanaNodeDiskType = KibanaNodeDiskType

    @property
    def KibanaNodeDiskSize(self):
        r"""Kibana节点磁盘大小
        :rtype: int
        """
        return self._KibanaNodeDiskSize

    @KibanaNodeDiskSize.setter
    def KibanaNodeDiskSize(self, KibanaNodeDiskSize):
        self._KibanaNodeDiskSize = KibanaNodeDiskSize


    def _deserialize(self, params):
        self._KibanaNodeType = params.get("KibanaNodeType")
        self._KibanaNodeNum = params.get("KibanaNodeNum")
        self._KibanaNodeCpuNum = params.get("KibanaNodeCpuNum")
        self._KibanaNodeMemSize = params.get("KibanaNodeMemSize")
        self._KibanaNodeDiskType = params.get("KibanaNodeDiskType")
        self._KibanaNodeDiskSize = params.get("KibanaNodeDiskSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class KibanaPublicAcl(AbstractModel):
    r"""kibana公网域名白名单参数

    """

    def __init__(self):
        r"""
        :param _WhiteIpList: kibana访问白名单
        :type WhiteIpList: list of str
        """
        self._WhiteIpList = None

    @property
    def WhiteIpList(self):
        r"""kibana访问白名单
        :rtype: list of str
        """
        return self._WhiteIpList

    @WhiteIpList.setter
    def WhiteIpList(self, WhiteIpList):
        self._WhiteIpList = WhiteIpList


    def _deserialize(self, params):
        self._WhiteIpList = params.get("WhiteIpList")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class KibanaView(AbstractModel):
    r"""Kibana视图数据

    """

    def __init__(self):
        r"""
        :param _Ip: <p>Kibana节点IP</p>
        :type Ip: str
        :param _DiskSize: <p>节点总磁盘大小</p>
        :type DiskSize: int
        :param _DiskUsage: <p>磁盘使用率</p>
        :type DiskUsage: float
        :param _MemSize: <p>节点内存大小</p>
        :type MemSize: int
        :param _MemUsage: <p>内存使用率</p>
        :type MemUsage: float
        :param _CpuNum: <p>节点cpu个数</p>
        :type CpuNum: int
        :param _CpuUsage: <p>cpu使用率</p>
        :type CpuUsage: float
        :param _Zone: <p>可用区</p>
        :type Zone: str
        :param _NodeId: <p>ts-0noqayxu-az6-hot-03222010-0</p>
        :type NodeId: str
        :param _UserIp: <p>客户侧Ip信息</p>
        :type UserIp: str
        """
        self._Ip = None
        self._DiskSize = None
        self._DiskUsage = None
        self._MemSize = None
        self._MemUsage = None
        self._CpuNum = None
        self._CpuUsage = None
        self._Zone = None
        self._NodeId = None
        self._UserIp = None

    @property
    def Ip(self):
        r"""<p>Kibana节点IP</p>
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def DiskSize(self):
        r"""<p>节点总磁盘大小</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def DiskUsage(self):
        r"""<p>磁盘使用率</p>
        :rtype: float
        """
        return self._DiskUsage

    @DiskUsage.setter
    def DiskUsage(self, DiskUsage):
        self._DiskUsage = DiskUsage

    @property
    def MemSize(self):
        r"""<p>节点内存大小</p>
        :rtype: int
        """
        return self._MemSize

    @MemSize.setter
    def MemSize(self, MemSize):
        self._MemSize = MemSize

    @property
    def MemUsage(self):
        r"""<p>内存使用率</p>
        :rtype: float
        """
        return self._MemUsage

    @MemUsage.setter
    def MemUsage(self, MemUsage):
        self._MemUsage = MemUsage

    @property
    def CpuNum(self):
        r"""<p>节点cpu个数</p>
        :rtype: int
        """
        return self._CpuNum

    @CpuNum.setter
    def CpuNum(self, CpuNum):
        self._CpuNum = CpuNum

    @property
    def CpuUsage(self):
        r"""<p>cpu使用率</p>
        :rtype: float
        """
        return self._CpuUsage

    @CpuUsage.setter
    def CpuUsage(self, CpuUsage):
        self._CpuUsage = CpuUsage

    @property
    def Zone(self):
        r"""<p>可用区</p>
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def NodeId(self):
        r"""<p>ts-0noqayxu-az6-hot-03222010-0</p>
        :rtype: str
        """
        return self._NodeId

    @NodeId.setter
    def NodeId(self, NodeId):
        self._NodeId = NodeId

    @property
    def UserIp(self):
        r"""<p>客户侧Ip信息</p>
        :rtype: str
        """
        return self._UserIp

    @UserIp.setter
    def UserIp(self, UserIp):
        self._UserIp = UserIp


    def _deserialize(self, params):
        self._Ip = params.get("Ip")
        self._DiskSize = params.get("DiskSize")
        self._DiskUsage = params.get("DiskUsage")
        self._MemSize = params.get("MemSize")
        self._MemUsage = params.get("MemUsage")
        self._CpuNum = params.get("CpuNum")
        self._CpuUsage = params.get("CpuUsage")
        self._Zone = params.get("Zone")
        self._NodeId = params.get("NodeId")
        self._UserIp = params.get("UserIp")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LocalDiskInfo(AbstractModel):
    r"""节点本地盘信息

    """

    def __init__(self):
        r"""
        :param _LocalDiskType: 本地盘类型<li>LOCAL_SATA：大数据型</li><li>NVME_SSD：高IO型</li>
        :type LocalDiskType: str
        :param _LocalDiskSize: 本地盘单盘大小
        :type LocalDiskSize: int
        :param _LocalDiskCount: 本地盘块数
        :type LocalDiskCount: int
        """
        self._LocalDiskType = None
        self._LocalDiskSize = None
        self._LocalDiskCount = None

    @property
    def LocalDiskType(self):
        r"""本地盘类型<li>LOCAL_SATA：大数据型</li><li>NVME_SSD：高IO型</li>
        :rtype: str
        """
        return self._LocalDiskType

    @LocalDiskType.setter
    def LocalDiskType(self, LocalDiskType):
        self._LocalDiskType = LocalDiskType

    @property
    def LocalDiskSize(self):
        r"""本地盘单盘大小
        :rtype: int
        """
        return self._LocalDiskSize

    @LocalDiskSize.setter
    def LocalDiskSize(self, LocalDiskSize):
        self._LocalDiskSize = LocalDiskSize

    @property
    def LocalDiskCount(self):
        r"""本地盘块数
        :rtype: int
        """
        return self._LocalDiskCount

    @LocalDiskCount.setter
    def LocalDiskCount(self, LocalDiskCount):
        self._LocalDiskCount = LocalDiskCount


    def _deserialize(self, params):
        self._LocalDiskType = params.get("LocalDiskType")
        self._LocalDiskSize = params.get("LocalDiskSize")
        self._LocalDiskCount = params.get("LocalDiskCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogDetail(AbstractModel):
    r"""智能运维日志详情

    """

    def __init__(self):
        r"""
        :param _Key: 日志异常名
        :type Key: str
        :param _Advise: 日志异常处理建议
        :type Advise: str
        :param _Count: 日志异常名出现次数
        :type Count: int
        """
        self._Key = None
        self._Advise = None
        self._Count = None

    @property
    def Key(self):
        r"""日志异常名
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Advise(self):
        r"""日志异常处理建议
        :rtype: str
        """
        return self._Advise

    @Advise.setter
    def Advise(self, Advise):
        self._Advise = Advise

    @property
    def Count(self):
        r"""日志异常名出现次数
        :rtype: int
        """
        return self._Count

    @Count.setter
    def Count(self, Count):
        self._Count = Count


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Advise = params.get("Advise")
        self._Count = params.get("Count")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogstashBindedES(AbstractModel):
    r"""Logstash绑定的ES集群信息

    """

    def __init__(self):
        r"""
        :param _ESInstanceId: ES集群ID
        :type ESInstanceId: str
        :param _ESUserName: ES集群用户名
        :type ESUserName: str
        :param _ESPassword: ES集群密码
        :type ESPassword: str
        """
        self._ESInstanceId = None
        self._ESUserName = None
        self._ESPassword = None

    @property
    def ESInstanceId(self):
        r"""ES集群ID
        :rtype: str
        """
        return self._ESInstanceId

    @ESInstanceId.setter
    def ESInstanceId(self, ESInstanceId):
        self._ESInstanceId = ESInstanceId

    @property
    def ESUserName(self):
        r"""ES集群用户名
        :rtype: str
        """
        return self._ESUserName

    @ESUserName.setter
    def ESUserName(self, ESUserName):
        self._ESUserName = ESUserName

    @property
    def ESPassword(self):
        r"""ES集群密码
        :rtype: str
        """
        return self._ESPassword

    @ESPassword.setter
    def ESPassword(self, ESPassword):
        self._ESPassword = ESPassword


    def _deserialize(self, params):
        self._ESInstanceId = params.get("ESInstanceId")
        self._ESUserName = params.get("ESUserName")
        self._ESPassword = params.get("ESPassword")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogstashExtendedFile(AbstractModel):
    r"""Logstash扩展文件信息

    """

    def __init__(self):
        r"""
        :param _Name: 扩展文件名称
        :type Name: str
        :param _Size: 扩展文件大小，单位B
        :type Size: int
        """
        self._Name = None
        self._Size = None

    @property
    def Name(self):
        r"""扩展文件名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Size(self):
        r"""扩展文件大小，单位B
        :rtype: int
        """
        return self._Size

    @Size.setter
    def Size(self, Size):
        self._Size = Size


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Size = params.get("Size")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogstashInstanceInfo(AbstractModel):
    r"""Logstash实例详细信息

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _InstanceName: 实例名称
        :type InstanceName: str
        :param _Region: 地域
        :type Region: str
        :param _Zone: 可用区
        :type Zone: str
        :param _AppId: 用户ID
        :type AppId: int
        :param _Uin: 用户UIN
        :type Uin: str
        :param _VpcId: 实例所属VPC的ID
        :type VpcId: str
        :param _SubnetId: 实例所属子网的ID
        :type SubnetId: str
        :param _Status: 实例状态，0:处理中,1:正常,-1停止,-2:销毁中,-3:已销毁
        :type Status: int
        :param _ChargeType: 实例计费模式。取值范围：  PREPAID：表示预付费，即包年包月  POSTPAID_BY_HOUR：表示后付费，即按量计费  CDHPAID：CDH付费，即只对CDH计费，不对CDH上的实例计费。
        :type ChargeType: str
        :param _ChargePeriod: 包年包月购买时长,单位:月
        :type ChargePeriod: int
        :param _RenewFlag: 自动续费标识。取值范围：  NOTIFY_AND_AUTO_RENEW：通知过期且自动续费  NOTIFY_AND_MANUAL_RENEW：通知过期不自动续费  DISABLE_NOTIFY_AND_MANUAL_RENEW：不通知过期不自动续费  默认取值：NOTIFY_AND_AUTO_RENEW。若该参数指定为NOTIFY_AND_AUTO_RENEW，在账户余额充足的情况下，实例到期后将按月自动续费。
        :type RenewFlag: str
        :param _NodeType: 节点规格<li>LOGSTASH.S1.SMALL2：1核2G</li><li>LOGSTASH.S1.MEDIUM4：2核4G</li><li>LOGSTASH.S1.MEDIUM8：2核8G</li><li>LOGSTASH.S1.LARGE16：4核16G</li><li>LOGSTASH.S1.2XLARGE32：8核32G</li><li>LOGSTASH.S1.4XLARGE32：16核32G</li><li>LOGSTASH.S1.4XLARGE64：16核64G</li>
        :type NodeType: str
        :param _NodeNum: 节点个数
        :type NodeNum: int
        :param _DiskType: 节点磁盘类型
        :type DiskType: str
        :param _DiskSize: 节点磁盘大小，单位GB
        :type DiskSize: int
        :param _LogstashVersion: Logstash版本号
        :type LogstashVersion: str
        :param _LicenseType: License类型<li>oss：开源版</li><li>xpack：基础版</li>默认值xpack
        :type LicenseType: str
        :param _CreateTime: 实例创建时间
        :type CreateTime: str
        :param _UpdateTime: 实例最后修改操作时间
        :type UpdateTime: str
        :param _Deadline: 实例到期时间
        :type Deadline: str
        :param _Nodes: 实例节点类型
        :type Nodes: list of LogstashNodeInfo
        :param _BindedESInstanceId: 实例绑定的ES集群ID
        :type BindedESInstanceId: str
        :param _YMLConfig: 实例的YML配置
注意：此字段可能返回 null，表示取不到有效值。
        :type YMLConfig: str
        :param _ExtendedFiles: 扩展文件列表
注意：此字段可能返回 null，表示取不到有效值。
        :type ExtendedFiles: list of LogstashExtendedFile
        :param _OperationDuration: 可维护时间段
注意：此字段可能返回 null，表示取不到有效值。
        :type OperationDuration: :class:`tencentcloud.es.v20180416.models.OperationDuration`
        :param _CpuNum: CPU数量
注意：此字段可能返回 null，表示取不到有效值。
        :type CpuNum: int
        :param _TagList: 实例标签信息
注意：此字段可能返回 null，表示取不到有效值。
        :type TagList: list of TagInfo
        :param _MemSize: 内存大小
注意：此字段可能返回 null，表示取不到有效值。
        :type MemSize: int
        :param _DeployMode: 部署模式，0：单可用区、1：多可用区
        :type DeployMode: int
        :param _MultiZoneInfo: 多可用区部署时可用区的详细信息
        :type MultiZoneInfo: list of ZoneDetail
        :param _UserDnsIp: 客户自定义dns配置
注意：此字段可能返回 null，表示取不到有效值。
        :type UserDnsIp: str
        """
        self._InstanceId = None
        self._InstanceName = None
        self._Region = None
        self._Zone = None
        self._AppId = None
        self._Uin = None
        self._VpcId = None
        self._SubnetId = None
        self._Status = None
        self._ChargeType = None
        self._ChargePeriod = None
        self._RenewFlag = None
        self._NodeType = None
        self._NodeNum = None
        self._DiskType = None
        self._DiskSize = None
        self._LogstashVersion = None
        self._LicenseType = None
        self._CreateTime = None
        self._UpdateTime = None
        self._Deadline = None
        self._Nodes = None
        self._BindedESInstanceId = None
        self._YMLConfig = None
        self._ExtendedFiles = None
        self._OperationDuration = None
        self._CpuNum = None
        self._TagList = None
        self._MemSize = None
        self._DeployMode = None
        self._MultiZoneInfo = None
        self._UserDnsIp = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceName(self):
        r"""实例名称
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def Region(self):
        r"""地域
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Zone(self):
        r"""可用区
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def AppId(self):
        r"""用户ID
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""用户UIN
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def VpcId(self):
        r"""实例所属VPC的ID
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""实例所属子网的ID
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def Status(self):
        r"""实例状态，0:处理中,1:正常,-1停止,-2:销毁中,-3:已销毁
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ChargeType(self):
        r"""实例计费模式。取值范围：  PREPAID：表示预付费，即包年包月  POSTPAID_BY_HOUR：表示后付费，即按量计费  CDHPAID：CDH付费，即只对CDH计费，不对CDH上的实例计费。
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def ChargePeriod(self):
        r"""包年包月购买时长,单位:月
        :rtype: int
        """
        return self._ChargePeriod

    @ChargePeriod.setter
    def ChargePeriod(self, ChargePeriod):
        self._ChargePeriod = ChargePeriod

    @property
    def RenewFlag(self):
        r"""自动续费标识。取值范围：  NOTIFY_AND_AUTO_RENEW：通知过期且自动续费  NOTIFY_AND_MANUAL_RENEW：通知过期不自动续费  DISABLE_NOTIFY_AND_MANUAL_RENEW：不通知过期不自动续费  默认取值：NOTIFY_AND_AUTO_RENEW。若该参数指定为NOTIFY_AND_AUTO_RENEW，在账户余额充足的情况下，实例到期后将按月自动续费。
        :rtype: str
        """
        return self._RenewFlag

    @RenewFlag.setter
    def RenewFlag(self, RenewFlag):
        self._RenewFlag = RenewFlag

    @property
    def NodeType(self):
        r"""节点规格<li>LOGSTASH.S1.SMALL2：1核2G</li><li>LOGSTASH.S1.MEDIUM4：2核4G</li><li>LOGSTASH.S1.MEDIUM8：2核8G</li><li>LOGSTASH.S1.LARGE16：4核16G</li><li>LOGSTASH.S1.2XLARGE32：8核32G</li><li>LOGSTASH.S1.4XLARGE32：16核32G</li><li>LOGSTASH.S1.4XLARGE64：16核64G</li>
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def NodeNum(self):
        r"""节点个数
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def DiskType(self):
        r"""节点磁盘类型
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def DiskSize(self):
        r"""节点磁盘大小，单位GB
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def LogstashVersion(self):
        r"""Logstash版本号
        :rtype: str
        """
        return self._LogstashVersion

    @LogstashVersion.setter
    def LogstashVersion(self, LogstashVersion):
        self._LogstashVersion = LogstashVersion

    @property
    def LicenseType(self):
        r"""License类型<li>oss：开源版</li><li>xpack：基础版</li>默认值xpack
        :rtype: str
        """
        return self._LicenseType

    @LicenseType.setter
    def LicenseType(self, LicenseType):
        self._LicenseType = LicenseType

    @property
    def CreateTime(self):
        r"""实例创建时间
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""实例最后修改操作时间
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Deadline(self):
        r"""实例到期时间
        :rtype: str
        """
        return self._Deadline

    @Deadline.setter
    def Deadline(self, Deadline):
        self._Deadline = Deadline

    @property
    def Nodes(self):
        r"""实例节点类型
        :rtype: list of LogstashNodeInfo
        """
        return self._Nodes

    @Nodes.setter
    def Nodes(self, Nodes):
        self._Nodes = Nodes

    @property
    def BindedESInstanceId(self):
        r"""实例绑定的ES集群ID
        :rtype: str
        """
        return self._BindedESInstanceId

    @BindedESInstanceId.setter
    def BindedESInstanceId(self, BindedESInstanceId):
        self._BindedESInstanceId = BindedESInstanceId

    @property
    def YMLConfig(self):
        r"""实例的YML配置
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._YMLConfig

    @YMLConfig.setter
    def YMLConfig(self, YMLConfig):
        self._YMLConfig = YMLConfig

    @property
    def ExtendedFiles(self):
        r"""扩展文件列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of LogstashExtendedFile
        """
        return self._ExtendedFiles

    @ExtendedFiles.setter
    def ExtendedFiles(self, ExtendedFiles):
        self._ExtendedFiles = ExtendedFiles

    @property
    def OperationDuration(self):
        r"""可维护时间段
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.OperationDuration`
        """
        return self._OperationDuration

    @OperationDuration.setter
    def OperationDuration(self, OperationDuration):
        self._OperationDuration = OperationDuration

    @property
    def CpuNum(self):
        r"""CPU数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CpuNum

    @CpuNum.setter
    def CpuNum(self, CpuNum):
        self._CpuNum = CpuNum

    @property
    def TagList(self):
        r"""实例标签信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList

    @property
    def MemSize(self):
        r"""内存大小
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MemSize

    @MemSize.setter
    def MemSize(self, MemSize):
        self._MemSize = MemSize

    @property
    def DeployMode(self):
        r"""部署模式，0：单可用区、1：多可用区
        :rtype: int
        """
        return self._DeployMode

    @DeployMode.setter
    def DeployMode(self, DeployMode):
        self._DeployMode = DeployMode

    @property
    def MultiZoneInfo(self):
        r"""多可用区部署时可用区的详细信息
        :rtype: list of ZoneDetail
        """
        return self._MultiZoneInfo

    @MultiZoneInfo.setter
    def MultiZoneInfo(self, MultiZoneInfo):
        self._MultiZoneInfo = MultiZoneInfo

    @property
    def UserDnsIp(self):
        r"""客户自定义dns配置
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UserDnsIp

    @UserDnsIp.setter
    def UserDnsIp(self, UserDnsIp):
        self._UserDnsIp = UserDnsIp


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._Region = params.get("Region")
        self._Zone = params.get("Zone")
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._Status = params.get("Status")
        self._ChargeType = params.get("ChargeType")
        self._ChargePeriod = params.get("ChargePeriod")
        self._RenewFlag = params.get("RenewFlag")
        self._NodeType = params.get("NodeType")
        self._NodeNum = params.get("NodeNum")
        self._DiskType = params.get("DiskType")
        self._DiskSize = params.get("DiskSize")
        self._LogstashVersion = params.get("LogstashVersion")
        self._LicenseType = params.get("LicenseType")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._Deadline = params.get("Deadline")
        if params.get("Nodes") is not None:
            self._Nodes = []
            for item in params.get("Nodes"):
                obj = LogstashNodeInfo()
                obj._deserialize(item)
                self._Nodes.append(obj)
        self._BindedESInstanceId = params.get("BindedESInstanceId")
        self._YMLConfig = params.get("YMLConfig")
        if params.get("ExtendedFiles") is not None:
            self._ExtendedFiles = []
            for item in params.get("ExtendedFiles"):
                obj = LogstashExtendedFile()
                obj._deserialize(item)
                self._ExtendedFiles.append(obj)
        if params.get("OperationDuration") is not None:
            self._OperationDuration = OperationDuration()
            self._OperationDuration._deserialize(params.get("OperationDuration"))
        self._CpuNum = params.get("CpuNum")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        self._MemSize = params.get("MemSize")
        self._DeployMode = params.get("DeployMode")
        if params.get("MultiZoneInfo") is not None:
            self._MultiZoneInfo = []
            for item in params.get("MultiZoneInfo"):
                obj = ZoneDetail()
                obj._deserialize(item)
                self._MultiZoneInfo.append(obj)
        self._UserDnsIp = params.get("UserDnsIp")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogstashNodeInfo(AbstractModel):
    r"""Logstash节点信息

    """

    def __init__(self):
        r"""
        :param _NodeId: 节点ID
        :type NodeId: str
        :param _Ip: 节点IP
        :type Ip: str
        :param _Port: 节点端口
        :type Port: int
        :param _Zone: 节点所在zone
        :type Zone: str
        """
        self._NodeId = None
        self._Ip = None
        self._Port = None
        self._Zone = None

    @property
    def NodeId(self):
        r"""节点ID
        :rtype: str
        """
        return self._NodeId

    @NodeId.setter
    def NodeId(self, NodeId):
        self._NodeId = NodeId

    @property
    def Ip(self):
        r"""节点IP
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def Port(self):
        r"""节点端口
        :rtype: int
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def Zone(self):
        r"""节点所在zone
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone


    def _deserialize(self, params):
        self._NodeId = params.get("NodeId")
        self._Ip = params.get("Ip")
        self._Port = params.get("Port")
        self._Zone = params.get("Zone")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogstashNodeTypeResource(AbstractModel):
    r"""Logstash节点规格资源描述

    """

    def __init__(self):
        r"""
        :param _NodeTypeName: <p>规格名称</p>
        :type NodeTypeName: str
        :param _Available: <p>是否可售</p>
        :type Available: bool
        :param _NodeTypeInfo: <p>规格信息</p>
        :type NodeTypeInfo: :class:`tencentcloud.es.v20180416.models.NodeTypeInfo`
        :param _SsdAvailable: <p>SSD盘是否可售</p>
        :type SsdAvailable: bool
        :param _SsdDiskSizeRange: <p>SSD磁盘取值范围</p>
        :type SsdDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _SsdSoldOutDetail: <p>SSD云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SsdSoldOutDetail: list of FamilyResourceStat
        :param _SataAvailable: <p>SATA盘是否可售</p>
        :type SataAvailable: bool
        :param _SataDiskSizeRange: <p>SATA磁盘取值范围</p>
        :type SataDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _SsdSoldOutReason: <p>SSD机型售罄原因</p>
        :type SsdSoldOutReason: str
        :param _SataSoldOutReason: <p>SATA机型售罄原因</p>
        :type SataSoldOutReason: str
        :param _SataSoldOutDetail: <p>高性能云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SataSoldOutDetail: list of FamilyResourceStat
        :param _LocalDiskInfo: <p>本地盘信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LocalDiskInfo: :class:`tencentcloud.es.v20180416.models.LocalDiskInfo`
        :param _DiskCountRange: <p>云盘块数取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskCountRange: :class:`tencentcloud.es.v20180416.models.DiskCountRange`
        :param _HSsdAvailable: <p>增强型SSD是否可用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HSsdAvailable: bool
        :param _HSsdSoldOutReason: <p>增强型SSD机型售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HSsdSoldOutReason: str
        :param _HSsdSoldOutDetail: <p>增强型SSD售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HSsdSoldOutDetail: list of FamilyResourceStat
        :param _HSsdDiskSizeRange: <p>增强型SSD磁盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HSsdDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _ThroughputAvailable: <p>吞吐型云盘是否可用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ThroughputAvailable: bool
        :param _ThroughputSoldOutReason: <p>吞吐型云盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ThroughputSoldOutReason: str
        :param _ThroughputSoldOutDetail: <p>吞吐型云硬盘售罄</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ThroughputSoldOutDetail: list of FamilyResourceStat
        :param _ThroughputDiskSizeRange: <p>吞吐型云盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ThroughputDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _BigDataAvailable: <p>BigData盘是否可售</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BigDataAvailable: bool
        :param _BigDataSoldOutReason: <p>BigData盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BigDataSoldOutReason: str
        :param _BigDataSoldOutDetail: <p>大数据型云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BigDataSoldOutDetail: list of FamilyResourceStat
        :param _BigDataDiskSizeRange: <p>BigData磁盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BigDataDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _HighIOAvailable: <p>HighIO盘是否可售</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HighIOAvailable: bool
        :param _HighIOSoldOutReason: <p>HighIO盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HighIOSoldOutReason: str
        :param _HighIOSoldOutDetail: <p>高IO型云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HighIOSoldOutDetail: list of FamilyResourceStat
        :param _HighIODiskSizeRange: <p>HighIO磁盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HighIODiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _BssdAvailable: <p>Bssd盘是否可售</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BssdAvailable: bool
        :param _BssdSoldOutReason: <p>Bssd盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BssdSoldOutReason: str
        :param _BssdDiskSizeRange: <p>Bssd盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BssdDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _BssdSoldOutDetail: <p>通用型SSD云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BssdSoldOutDetail: list of FamilyResourceStat
        :param _GpuInfo: <p>GpuInfo</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type GpuInfo: :class:`tencentcloud.es.v20180416.models.GpuInfo`
        """
        self._NodeTypeName = None
        self._Available = None
        self._NodeTypeInfo = None
        self._SsdAvailable = None
        self._SsdDiskSizeRange = None
        self._SsdSoldOutDetail = None
        self._SataAvailable = None
        self._SataDiskSizeRange = None
        self._SsdSoldOutReason = None
        self._SataSoldOutReason = None
        self._SataSoldOutDetail = None
        self._LocalDiskInfo = None
        self._DiskCountRange = None
        self._HSsdAvailable = None
        self._HSsdSoldOutReason = None
        self._HSsdSoldOutDetail = None
        self._HSsdDiskSizeRange = None
        self._ThroughputAvailable = None
        self._ThroughputSoldOutReason = None
        self._ThroughputSoldOutDetail = None
        self._ThroughputDiskSizeRange = None
        self._BigDataAvailable = None
        self._BigDataSoldOutReason = None
        self._BigDataSoldOutDetail = None
        self._BigDataDiskSizeRange = None
        self._HighIOAvailable = None
        self._HighIOSoldOutReason = None
        self._HighIOSoldOutDetail = None
        self._HighIODiskSizeRange = None
        self._BssdAvailable = None
        self._BssdSoldOutReason = None
        self._BssdDiskSizeRange = None
        self._BssdSoldOutDetail = None
        self._GpuInfo = None

    @property
    def NodeTypeName(self):
        r"""<p>规格名称</p>
        :rtype: str
        """
        return self._NodeTypeName

    @NodeTypeName.setter
    def NodeTypeName(self, NodeTypeName):
        self._NodeTypeName = NodeTypeName

    @property
    def Available(self):
        r"""<p>是否可售</p>
        :rtype: bool
        """
        return self._Available

    @Available.setter
    def Available(self, Available):
        self._Available = Available

    @property
    def NodeTypeInfo(self):
        r"""<p>规格信息</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.NodeTypeInfo`
        """
        return self._NodeTypeInfo

    @NodeTypeInfo.setter
    def NodeTypeInfo(self, NodeTypeInfo):
        self._NodeTypeInfo = NodeTypeInfo

    @property
    def SsdAvailable(self):
        r"""<p>SSD盘是否可售</p>
        :rtype: bool
        """
        return self._SsdAvailable

    @SsdAvailable.setter
    def SsdAvailable(self, SsdAvailable):
        self._SsdAvailable = SsdAvailable

    @property
    def SsdDiskSizeRange(self):
        r"""<p>SSD磁盘取值范围</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._SsdDiskSizeRange

    @SsdDiskSizeRange.setter
    def SsdDiskSizeRange(self, SsdDiskSizeRange):
        self._SsdDiskSizeRange = SsdDiskSizeRange

    @property
    def SsdSoldOutDetail(self):
        r"""<p>SSD云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._SsdSoldOutDetail

    @SsdSoldOutDetail.setter
    def SsdSoldOutDetail(self, SsdSoldOutDetail):
        self._SsdSoldOutDetail = SsdSoldOutDetail

    @property
    def SataAvailable(self):
        r"""<p>SATA盘是否可售</p>
        :rtype: bool
        """
        return self._SataAvailable

    @SataAvailable.setter
    def SataAvailable(self, SataAvailable):
        self._SataAvailable = SataAvailable

    @property
    def SataDiskSizeRange(self):
        r"""<p>SATA磁盘取值范围</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._SataDiskSizeRange

    @SataDiskSizeRange.setter
    def SataDiskSizeRange(self, SataDiskSizeRange):
        self._SataDiskSizeRange = SataDiskSizeRange

    @property
    def SsdSoldOutReason(self):
        r"""<p>SSD机型售罄原因</p>
        :rtype: str
        """
        return self._SsdSoldOutReason

    @SsdSoldOutReason.setter
    def SsdSoldOutReason(self, SsdSoldOutReason):
        self._SsdSoldOutReason = SsdSoldOutReason

    @property
    def SataSoldOutReason(self):
        r"""<p>SATA机型售罄原因</p>
        :rtype: str
        """
        return self._SataSoldOutReason

    @SataSoldOutReason.setter
    def SataSoldOutReason(self, SataSoldOutReason):
        self._SataSoldOutReason = SataSoldOutReason

    @property
    def SataSoldOutDetail(self):
        r"""<p>高性能云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._SataSoldOutDetail

    @SataSoldOutDetail.setter
    def SataSoldOutDetail(self, SataSoldOutDetail):
        self._SataSoldOutDetail = SataSoldOutDetail

    @property
    def LocalDiskInfo(self):
        r"""<p>本地盘信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.LocalDiskInfo`
        """
        return self._LocalDiskInfo

    @LocalDiskInfo.setter
    def LocalDiskInfo(self, LocalDiskInfo):
        self._LocalDiskInfo = LocalDiskInfo

    @property
    def DiskCountRange(self):
        r"""<p>云盘块数取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskCountRange`
        """
        return self._DiskCountRange

    @DiskCountRange.setter
    def DiskCountRange(self, DiskCountRange):
        self._DiskCountRange = DiskCountRange

    @property
    def HSsdAvailable(self):
        r"""<p>增强型SSD是否可用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._HSsdAvailable

    @HSsdAvailable.setter
    def HSsdAvailable(self, HSsdAvailable):
        self._HSsdAvailable = HSsdAvailable

    @property
    def HSsdSoldOutReason(self):
        r"""<p>增强型SSD机型售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._HSsdSoldOutReason

    @HSsdSoldOutReason.setter
    def HSsdSoldOutReason(self, HSsdSoldOutReason):
        self._HSsdSoldOutReason = HSsdSoldOutReason

    @property
    def HSsdSoldOutDetail(self):
        r"""<p>增强型SSD售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._HSsdSoldOutDetail

    @HSsdSoldOutDetail.setter
    def HSsdSoldOutDetail(self, HSsdSoldOutDetail):
        self._HSsdSoldOutDetail = HSsdSoldOutDetail

    @property
    def HSsdDiskSizeRange(self):
        r"""<p>增强型SSD磁盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._HSsdDiskSizeRange

    @HSsdDiskSizeRange.setter
    def HSsdDiskSizeRange(self, HSsdDiskSizeRange):
        self._HSsdDiskSizeRange = HSsdDiskSizeRange

    @property
    def ThroughputAvailable(self):
        r"""<p>吞吐型云盘是否可用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._ThroughputAvailable

    @ThroughputAvailable.setter
    def ThroughputAvailable(self, ThroughputAvailable):
        self._ThroughputAvailable = ThroughputAvailable

    @property
    def ThroughputSoldOutReason(self):
        r"""<p>吞吐型云盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ThroughputSoldOutReason

    @ThroughputSoldOutReason.setter
    def ThroughputSoldOutReason(self, ThroughputSoldOutReason):
        self._ThroughputSoldOutReason = ThroughputSoldOutReason

    @property
    def ThroughputSoldOutDetail(self):
        r"""<p>吞吐型云硬盘售罄</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._ThroughputSoldOutDetail

    @ThroughputSoldOutDetail.setter
    def ThroughputSoldOutDetail(self, ThroughputSoldOutDetail):
        self._ThroughputSoldOutDetail = ThroughputSoldOutDetail

    @property
    def ThroughputDiskSizeRange(self):
        r"""<p>吞吐型云盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._ThroughputDiskSizeRange

    @ThroughputDiskSizeRange.setter
    def ThroughputDiskSizeRange(self, ThroughputDiskSizeRange):
        self._ThroughputDiskSizeRange = ThroughputDiskSizeRange

    @property
    def BigDataAvailable(self):
        r"""<p>BigData盘是否可售</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._BigDataAvailable

    @BigDataAvailable.setter
    def BigDataAvailable(self, BigDataAvailable):
        self._BigDataAvailable = BigDataAvailable

    @property
    def BigDataSoldOutReason(self):
        r"""<p>BigData盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BigDataSoldOutReason

    @BigDataSoldOutReason.setter
    def BigDataSoldOutReason(self, BigDataSoldOutReason):
        self._BigDataSoldOutReason = BigDataSoldOutReason

    @property
    def BigDataSoldOutDetail(self):
        r"""<p>大数据型云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._BigDataSoldOutDetail

    @BigDataSoldOutDetail.setter
    def BigDataSoldOutDetail(self, BigDataSoldOutDetail):
        self._BigDataSoldOutDetail = BigDataSoldOutDetail

    @property
    def BigDataDiskSizeRange(self):
        r"""<p>BigData磁盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._BigDataDiskSizeRange

    @BigDataDiskSizeRange.setter
    def BigDataDiskSizeRange(self, BigDataDiskSizeRange):
        self._BigDataDiskSizeRange = BigDataDiskSizeRange

    @property
    def HighIOAvailable(self):
        r"""<p>HighIO盘是否可售</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._HighIOAvailable

    @HighIOAvailable.setter
    def HighIOAvailable(self, HighIOAvailable):
        self._HighIOAvailable = HighIOAvailable

    @property
    def HighIOSoldOutReason(self):
        r"""<p>HighIO盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._HighIOSoldOutReason

    @HighIOSoldOutReason.setter
    def HighIOSoldOutReason(self, HighIOSoldOutReason):
        self._HighIOSoldOutReason = HighIOSoldOutReason

    @property
    def HighIOSoldOutDetail(self):
        r"""<p>高IO型云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._HighIOSoldOutDetail

    @HighIOSoldOutDetail.setter
    def HighIOSoldOutDetail(self, HighIOSoldOutDetail):
        self._HighIOSoldOutDetail = HighIOSoldOutDetail

    @property
    def HighIODiskSizeRange(self):
        r"""<p>HighIO磁盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._HighIODiskSizeRange

    @HighIODiskSizeRange.setter
    def HighIODiskSizeRange(self, HighIODiskSizeRange):
        self._HighIODiskSizeRange = HighIODiskSizeRange

    @property
    def BssdAvailable(self):
        r"""<p>Bssd盘是否可售</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._BssdAvailable

    @BssdAvailable.setter
    def BssdAvailable(self, BssdAvailable):
        self._BssdAvailable = BssdAvailable

    @property
    def BssdSoldOutReason(self):
        r"""<p>Bssd盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BssdSoldOutReason

    @BssdSoldOutReason.setter
    def BssdSoldOutReason(self, BssdSoldOutReason):
        self._BssdSoldOutReason = BssdSoldOutReason

    @property
    def BssdDiskSizeRange(self):
        r"""<p>Bssd盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._BssdDiskSizeRange

    @BssdDiskSizeRange.setter
    def BssdDiskSizeRange(self, BssdDiskSizeRange):
        self._BssdDiskSizeRange = BssdDiskSizeRange

    @property
    def BssdSoldOutDetail(self):
        r"""<p>通用型SSD云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._BssdSoldOutDetail

    @BssdSoldOutDetail.setter
    def BssdSoldOutDetail(self, BssdSoldOutDetail):
        self._BssdSoldOutDetail = BssdSoldOutDetail

    @property
    def GpuInfo(self):
        r"""<p>GpuInfo</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.GpuInfo`
        """
        return self._GpuInfo

    @GpuInfo.setter
    def GpuInfo(self, GpuInfo):
        self._GpuInfo = GpuInfo


    def _deserialize(self, params):
        self._NodeTypeName = params.get("NodeTypeName")
        self._Available = params.get("Available")
        if params.get("NodeTypeInfo") is not None:
            self._NodeTypeInfo = NodeTypeInfo()
            self._NodeTypeInfo._deserialize(params.get("NodeTypeInfo"))
        self._SsdAvailable = params.get("SsdAvailable")
        if params.get("SsdDiskSizeRange") is not None:
            self._SsdDiskSizeRange = DiskSizeRange()
            self._SsdDiskSizeRange._deserialize(params.get("SsdDiskSizeRange"))
        if params.get("SsdSoldOutDetail") is not None:
            self._SsdSoldOutDetail = []
            for item in params.get("SsdSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._SsdSoldOutDetail.append(obj)
        self._SataAvailable = params.get("SataAvailable")
        if params.get("SataDiskSizeRange") is not None:
            self._SataDiskSizeRange = DiskSizeRange()
            self._SataDiskSizeRange._deserialize(params.get("SataDiskSizeRange"))
        self._SsdSoldOutReason = params.get("SsdSoldOutReason")
        self._SataSoldOutReason = params.get("SataSoldOutReason")
        if params.get("SataSoldOutDetail") is not None:
            self._SataSoldOutDetail = []
            for item in params.get("SataSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._SataSoldOutDetail.append(obj)
        if params.get("LocalDiskInfo") is not None:
            self._LocalDiskInfo = LocalDiskInfo()
            self._LocalDiskInfo._deserialize(params.get("LocalDiskInfo"))
        if params.get("DiskCountRange") is not None:
            self._DiskCountRange = DiskCountRange()
            self._DiskCountRange._deserialize(params.get("DiskCountRange"))
        self._HSsdAvailable = params.get("HSsdAvailable")
        self._HSsdSoldOutReason = params.get("HSsdSoldOutReason")
        if params.get("HSsdSoldOutDetail") is not None:
            self._HSsdSoldOutDetail = []
            for item in params.get("HSsdSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._HSsdSoldOutDetail.append(obj)
        if params.get("HSsdDiskSizeRange") is not None:
            self._HSsdDiskSizeRange = DiskSizeRange()
            self._HSsdDiskSizeRange._deserialize(params.get("HSsdDiskSizeRange"))
        self._ThroughputAvailable = params.get("ThroughputAvailable")
        self._ThroughputSoldOutReason = params.get("ThroughputSoldOutReason")
        if params.get("ThroughputSoldOutDetail") is not None:
            self._ThroughputSoldOutDetail = []
            for item in params.get("ThroughputSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._ThroughputSoldOutDetail.append(obj)
        if params.get("ThroughputDiskSizeRange") is not None:
            self._ThroughputDiskSizeRange = DiskSizeRange()
            self._ThroughputDiskSizeRange._deserialize(params.get("ThroughputDiskSizeRange"))
        self._BigDataAvailable = params.get("BigDataAvailable")
        self._BigDataSoldOutReason = params.get("BigDataSoldOutReason")
        if params.get("BigDataSoldOutDetail") is not None:
            self._BigDataSoldOutDetail = []
            for item in params.get("BigDataSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._BigDataSoldOutDetail.append(obj)
        if params.get("BigDataDiskSizeRange") is not None:
            self._BigDataDiskSizeRange = DiskSizeRange()
            self._BigDataDiskSizeRange._deserialize(params.get("BigDataDiskSizeRange"))
        self._HighIOAvailable = params.get("HighIOAvailable")
        self._HighIOSoldOutReason = params.get("HighIOSoldOutReason")
        if params.get("HighIOSoldOutDetail") is not None:
            self._HighIOSoldOutDetail = []
            for item in params.get("HighIOSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._HighIOSoldOutDetail.append(obj)
        if params.get("HighIODiskSizeRange") is not None:
            self._HighIODiskSizeRange = DiskSizeRange()
            self._HighIODiskSizeRange._deserialize(params.get("HighIODiskSizeRange"))
        self._BssdAvailable = params.get("BssdAvailable")
        self._BssdSoldOutReason = params.get("BssdSoldOutReason")
        if params.get("BssdDiskSizeRange") is not None:
            self._BssdDiskSizeRange = DiskSizeRange()
            self._BssdDiskSizeRange._deserialize(params.get("BssdDiskSizeRange"))
        if params.get("BssdSoldOutDetail") is not None:
            self._BssdSoldOutDetail = []
            for item in params.get("BssdSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._BssdSoldOutDetail.append(obj)
        if params.get("GpuInfo") is not None:
            self._GpuInfo = GpuInfo()
            self._GpuInfo._deserialize(params.get("GpuInfo"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogstashNodeView(AbstractModel):
    r"""Logstash节点维度视图数据

    """

    def __init__(self):
        r"""
        :param _NodeId: 节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :type NodeId: str
        :param _NodeIp: 节点IP	
注意：此字段可能返回 null，表示取不到有效值。
        :type NodeIp: str
        :param _NodeHttpIp: 节点HTTP IP
注意：此字段可能返回 null，表示取不到有效值。
        :type NodeHttpIp: str
        :param _Zone: 可用区
注意：此字段可能返回 null，表示取不到有效值。
        :type Zone: str
        :param _DiskSize: 节点总磁盘大小
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskSize: int
        :param _DiskUsage: 磁盘使用率
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskUsage: float
        :param _MemSize: 节点内存大小，单位GB
注意：此字段可能返回 null，表示取不到有效值。
        :type MemSize: int
        :param _MemUsage: 内存使用率
注意：此字段可能返回 null，表示取不到有效值。
        :type MemUsage: float
        :param _JvmMemUsage: JVM内存使用率
注意：此字段可能返回 null，表示取不到有效值。
        :type JvmMemUsage: float
        :param _CpuNum: 节点cpu个数
注意：此字段可能返回 null，表示取不到有效值。
        :type CpuNum: int
        :param _CpuUsage: cpu使用率
注意：此字段可能返回 null，表示取不到有效值。
        :type CpuUsage: float
        """
        self._NodeId = None
        self._NodeIp = None
        self._NodeHttpIp = None
        self._Zone = None
        self._DiskSize = None
        self._DiskUsage = None
        self._MemSize = None
        self._MemUsage = None
        self._JvmMemUsage = None
        self._CpuNum = None
        self._CpuUsage = None

    @property
    def NodeId(self):
        r"""节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NodeId

    @NodeId.setter
    def NodeId(self, NodeId):
        self._NodeId = NodeId

    @property
    def NodeIp(self):
        r"""节点IP	
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NodeIp

    @NodeIp.setter
    def NodeIp(self, NodeIp):
        self._NodeIp = NodeIp

    @property
    def NodeHttpIp(self):
        r"""节点HTTP IP
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NodeHttpIp

    @NodeHttpIp.setter
    def NodeHttpIp(self, NodeHttpIp):
        self._NodeHttpIp = NodeHttpIp

    @property
    def Zone(self):
        r"""可用区
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def DiskSize(self):
        r"""节点总磁盘大小
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def DiskUsage(self):
        r"""磁盘使用率
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._DiskUsage

    @DiskUsage.setter
    def DiskUsage(self, DiskUsage):
        self._DiskUsage = DiskUsage

    @property
    def MemSize(self):
        r"""节点内存大小，单位GB
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MemSize

    @MemSize.setter
    def MemSize(self, MemSize):
        self._MemSize = MemSize

    @property
    def MemUsage(self):
        r"""内存使用率
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._MemUsage

    @MemUsage.setter
    def MemUsage(self, MemUsage):
        self._MemUsage = MemUsage

    @property
    def JvmMemUsage(self):
        r"""JVM内存使用率
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._JvmMemUsage

    @JvmMemUsage.setter
    def JvmMemUsage(self, JvmMemUsage):
        self._JvmMemUsage = JvmMemUsage

    @property
    def CpuNum(self):
        r"""节点cpu个数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CpuNum

    @CpuNum.setter
    def CpuNum(self, CpuNum):
        self._CpuNum = CpuNum

    @property
    def CpuUsage(self):
        r"""cpu使用率
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._CpuUsage

    @CpuUsage.setter
    def CpuUsage(self, CpuUsage):
        self._CpuUsage = CpuUsage


    def _deserialize(self, params):
        self._NodeId = params.get("NodeId")
        self._NodeIp = params.get("NodeIp")
        self._NodeHttpIp = params.get("NodeHttpIp")
        self._Zone = params.get("Zone")
        self._DiskSize = params.get("DiskSize")
        self._DiskUsage = params.get("DiskUsage")
        self._MemSize = params.get("MemSize")
        self._MemUsage = params.get("MemUsage")
        self._JvmMemUsage = params.get("JvmMemUsage")
        self._CpuNum = params.get("CpuNum")
        self._CpuUsage = params.get("CpuUsage")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogstashPipeline(AbstractModel):
    r"""Logstash管道信息

    """

    def __init__(self):
        r"""
        :param _PipelineId: 管道ID
        :type PipelineId: str
        :param _PipelineDesc: 管道描述信息
注意：此字段可能返回 null，表示取不到有效值。
        :type PipelineDesc: str
        :param _Config: 管道配置内容
        :type Config: str
        :param _Workers: 管道的Worker数量
注意：此字段可能返回 null，表示取不到有效值。
        :type Workers: int
        :param _BatchSize: 管道批处理大小
注意：此字段可能返回 null，表示取不到有效值。
        :type BatchSize: int
        :param _BatchDelay: 管道批处理延迟
注意：此字段可能返回 null，表示取不到有效值。
        :type BatchDelay: int
        :param _QueueType: 管道缓冲队列类型
注意：此字段可能返回 null，表示取不到有效值。
        :type QueueType: str
        :param _QueueMaxBytes: 管道缓冲队列大小
注意：此字段可能返回 null，表示取不到有效值。
        :type QueueMaxBytes: str
        :param _QueueCheckPointWrites: 管道缓冲队列检查点写入数
注意：此字段可能返回 null，表示取不到有效值。
        :type QueueCheckPointWrites: int
        """
        self._PipelineId = None
        self._PipelineDesc = None
        self._Config = None
        self._Workers = None
        self._BatchSize = None
        self._BatchDelay = None
        self._QueueType = None
        self._QueueMaxBytes = None
        self._QueueCheckPointWrites = None

    @property
    def PipelineId(self):
        r"""管道ID
        :rtype: str
        """
        return self._PipelineId

    @PipelineId.setter
    def PipelineId(self, PipelineId):
        self._PipelineId = PipelineId

    @property
    def PipelineDesc(self):
        r"""管道描述信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PipelineDesc

    @PipelineDesc.setter
    def PipelineDesc(self, PipelineDesc):
        self._PipelineDesc = PipelineDesc

    @property
    def Config(self):
        r"""管道配置内容
        :rtype: str
        """
        return self._Config

    @Config.setter
    def Config(self, Config):
        self._Config = Config

    @property
    def Workers(self):
        r"""管道的Worker数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Workers

    @Workers.setter
    def Workers(self, Workers):
        self._Workers = Workers

    @property
    def BatchSize(self):
        r"""管道批处理大小
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._BatchSize

    @BatchSize.setter
    def BatchSize(self, BatchSize):
        self._BatchSize = BatchSize

    @property
    def BatchDelay(self):
        r"""管道批处理延迟
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._BatchDelay

    @BatchDelay.setter
    def BatchDelay(self, BatchDelay):
        self._BatchDelay = BatchDelay

    @property
    def QueueType(self):
        r"""管道缓冲队列类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._QueueType

    @QueueType.setter
    def QueueType(self, QueueType):
        self._QueueType = QueueType

    @property
    def QueueMaxBytes(self):
        r"""管道缓冲队列大小
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._QueueMaxBytes

    @QueueMaxBytes.setter
    def QueueMaxBytes(self, QueueMaxBytes):
        self._QueueMaxBytes = QueueMaxBytes

    @property
    def QueueCheckPointWrites(self):
        r"""管道缓冲队列检查点写入数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._QueueCheckPointWrites

    @QueueCheckPointWrites.setter
    def QueueCheckPointWrites(self, QueueCheckPointWrites):
        self._QueueCheckPointWrites = QueueCheckPointWrites


    def _deserialize(self, params):
        self._PipelineId = params.get("PipelineId")
        self._PipelineDesc = params.get("PipelineDesc")
        self._Config = params.get("Config")
        self._Workers = params.get("Workers")
        self._BatchSize = params.get("BatchSize")
        self._BatchDelay = params.get("BatchDelay")
        self._QueueType = params.get("QueueType")
        self._QueueMaxBytes = params.get("QueueMaxBytes")
        self._QueueCheckPointWrites = params.get("QueueCheckPointWrites")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogstashPipelineInfo(AbstractModel):
    r"""Logstash管道信息

    """

    def __init__(self):
        r"""
        :param _PipelineId: 管道ID
        :type PipelineId: str
        :param _PipelineDesc: 管道描述信息
注意：此字段可能返回 null，表示取不到有效值。
        :type PipelineDesc: str
        :param _Config: 管道配置内容
        :type Config: str
        :param _Status: 管道状态
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _Workers: 管道的Worker数量
注意：此字段可能返回 null，表示取不到有效值。
        :type Workers: int
        :param _BatchSize: 管道批处理大小
注意：此字段可能返回 null，表示取不到有效值。
        :type BatchSize: int
        :param _BatchDelay: 管道批处理延迟
注意：此字段可能返回 null，表示取不到有效值。
        :type BatchDelay: int
        :param _QueueType: 管道缓冲队列类型
注意：此字段可能返回 null，表示取不到有效值。
        :type QueueType: str
        :param _QueueMaxBytes: 管道缓冲队列大小
注意：此字段可能返回 null，表示取不到有效值。
        :type QueueMaxBytes: str
        :param _QueueCheckPointWrites: 管道缓冲队列检查点写入数
注意：此字段可能返回 null，表示取不到有效值。
        :type QueueCheckPointWrites: int
        :param _CreateTime: 创建时间
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _UpdateTime: 更新时间
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        """
        self._PipelineId = None
        self._PipelineDesc = None
        self._Config = None
        self._Status = None
        self._Workers = None
        self._BatchSize = None
        self._BatchDelay = None
        self._QueueType = None
        self._QueueMaxBytes = None
        self._QueueCheckPointWrites = None
        self._CreateTime = None
        self._UpdateTime = None

    @property
    def PipelineId(self):
        r"""管道ID
        :rtype: str
        """
        return self._PipelineId

    @PipelineId.setter
    def PipelineId(self, PipelineId):
        self._PipelineId = PipelineId

    @property
    def PipelineDesc(self):
        r"""管道描述信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PipelineDesc

    @PipelineDesc.setter
    def PipelineDesc(self, PipelineDesc):
        self._PipelineDesc = PipelineDesc

    @property
    def Config(self):
        r"""管道配置内容
        :rtype: str
        """
        return self._Config

    @Config.setter
    def Config(self, Config):
        self._Config = Config

    @property
    def Status(self):
        r"""管道状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Workers(self):
        r"""管道的Worker数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Workers

    @Workers.setter
    def Workers(self, Workers):
        self._Workers = Workers

    @property
    def BatchSize(self):
        r"""管道批处理大小
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._BatchSize

    @BatchSize.setter
    def BatchSize(self, BatchSize):
        self._BatchSize = BatchSize

    @property
    def BatchDelay(self):
        r"""管道批处理延迟
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._BatchDelay

    @BatchDelay.setter
    def BatchDelay(self, BatchDelay):
        self._BatchDelay = BatchDelay

    @property
    def QueueType(self):
        r"""管道缓冲队列类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._QueueType

    @QueueType.setter
    def QueueType(self, QueueType):
        self._QueueType = QueueType

    @property
    def QueueMaxBytes(self):
        r"""管道缓冲队列大小
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._QueueMaxBytes

    @QueueMaxBytes.setter
    def QueueMaxBytes(self, QueueMaxBytes):
        self._QueueMaxBytes = QueueMaxBytes

    @property
    def QueueCheckPointWrites(self):
        r"""管道缓冲队列检查点写入数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._QueueCheckPointWrites

    @QueueCheckPointWrites.setter
    def QueueCheckPointWrites(self, QueueCheckPointWrites):
        self._QueueCheckPointWrites = QueueCheckPointWrites

    @property
    def CreateTime(self):
        r"""创建时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""更新时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime


    def _deserialize(self, params):
        self._PipelineId = params.get("PipelineId")
        self._PipelineDesc = params.get("PipelineDesc")
        self._Config = params.get("Config")
        self._Status = params.get("Status")
        self._Workers = params.get("Workers")
        self._BatchSize = params.get("BatchSize")
        self._BatchDelay = params.get("BatchDelay")
        self._QueueType = params.get("QueueType")
        self._QueueMaxBytes = params.get("QueueMaxBytes")
        self._QueueCheckPointWrites = params.get("QueueCheckPointWrites")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogstashZoneResource(AbstractModel):
    r"""Logstash可用区资源描述

    """

    def __init__(self):
        r"""
        :param _ZoneName: 可用区名称
        :type ZoneName: str
        :param _Available: 是否可售
        :type Available: bool
        :param _NodeTypeList: 节点规格资源列表
        :type NodeTypeList: list of LogstashNodeTypeResource
        :param _AvailNodeFamilies: 可用节点机型族列表
        :type AvailNodeFamilies: list of str
        """
        self._ZoneName = None
        self._Available = None
        self._NodeTypeList = None
        self._AvailNodeFamilies = None

    @property
    def ZoneName(self):
        r"""可用区名称
        :rtype: str
        """
        return self._ZoneName

    @ZoneName.setter
    def ZoneName(self, ZoneName):
        self._ZoneName = ZoneName

    @property
    def Available(self):
        r"""是否可售
        :rtype: bool
        """
        return self._Available

    @Available.setter
    def Available(self, Available):
        self._Available = Available

    @property
    def NodeTypeList(self):
        r"""节点规格资源列表
        :rtype: list of LogstashNodeTypeResource
        """
        return self._NodeTypeList

    @NodeTypeList.setter
    def NodeTypeList(self, NodeTypeList):
        self._NodeTypeList = NodeTypeList

    @property
    def AvailNodeFamilies(self):
        r"""可用节点机型族列表
        :rtype: list of str
        """
        return self._AvailNodeFamilies

    @AvailNodeFamilies.setter
    def AvailNodeFamilies(self, AvailNodeFamilies):
        self._AvailNodeFamilies = AvailNodeFamilies


    def _deserialize(self, params):
        self._ZoneName = params.get("ZoneName")
        self._Available = params.get("Available")
        if params.get("NodeTypeList") is not None:
            self._NodeTypeList = []
            for item in params.get("NodeTypeList"):
                obj = LogstashNodeTypeResource()
                obj._deserialize(item)
                self._NodeTypeList.append(obj)
        self._AvailNodeFamilies = params.get("AvailNodeFamilies")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MasterNodeInfo(AbstractModel):
    r"""实例专用主节点相关信息

    """

    def __init__(self):
        r"""
        :param _EnableDedicatedMaster: 是否启用了专用主节点
        :type EnableDedicatedMaster: bool
        :param _MasterNodeType: 专用主节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :type MasterNodeType: str
        :param _MasterNodeNum: 专用主节点个数
        :type MasterNodeNum: int
        :param _MasterNodeCpuNum: 专用主节点CPU核数
        :type MasterNodeCpuNum: int
        :param _MasterNodeMemSize: 专用主节点内存大小，单位GB
        :type MasterNodeMemSize: int
        :param _MasterNodeDiskSize: 专用主节点磁盘大小，单位GB
        :type MasterNodeDiskSize: int
        :param _MasterNodeDiskType: 专用主节点磁盘类型
        :type MasterNodeDiskType: str
        """
        self._EnableDedicatedMaster = None
        self._MasterNodeType = None
        self._MasterNodeNum = None
        self._MasterNodeCpuNum = None
        self._MasterNodeMemSize = None
        self._MasterNodeDiskSize = None
        self._MasterNodeDiskType = None

    @property
    def EnableDedicatedMaster(self):
        r"""是否启用了专用主节点
        :rtype: bool
        """
        return self._EnableDedicatedMaster

    @EnableDedicatedMaster.setter
    def EnableDedicatedMaster(self, EnableDedicatedMaster):
        self._EnableDedicatedMaster = EnableDedicatedMaster

    @property
    def MasterNodeType(self):
        r"""专用主节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :rtype: str
        """
        return self._MasterNodeType

    @MasterNodeType.setter
    def MasterNodeType(self, MasterNodeType):
        self._MasterNodeType = MasterNodeType

    @property
    def MasterNodeNum(self):
        r"""专用主节点个数
        :rtype: int
        """
        return self._MasterNodeNum

    @MasterNodeNum.setter
    def MasterNodeNum(self, MasterNodeNum):
        self._MasterNodeNum = MasterNodeNum

    @property
    def MasterNodeCpuNum(self):
        r"""专用主节点CPU核数
        :rtype: int
        """
        return self._MasterNodeCpuNum

    @MasterNodeCpuNum.setter
    def MasterNodeCpuNum(self, MasterNodeCpuNum):
        self._MasterNodeCpuNum = MasterNodeCpuNum

    @property
    def MasterNodeMemSize(self):
        r"""专用主节点内存大小，单位GB
        :rtype: int
        """
        return self._MasterNodeMemSize

    @MasterNodeMemSize.setter
    def MasterNodeMemSize(self, MasterNodeMemSize):
        self._MasterNodeMemSize = MasterNodeMemSize

    @property
    def MasterNodeDiskSize(self):
        r"""专用主节点磁盘大小，单位GB
        :rtype: int
        """
        return self._MasterNodeDiskSize

    @MasterNodeDiskSize.setter
    def MasterNodeDiskSize(self, MasterNodeDiskSize):
        self._MasterNodeDiskSize = MasterNodeDiskSize

    @property
    def MasterNodeDiskType(self):
        r"""专用主节点磁盘类型
        :rtype: str
        """
        return self._MasterNodeDiskType

    @MasterNodeDiskType.setter
    def MasterNodeDiskType(self, MasterNodeDiskType):
        self._MasterNodeDiskType = MasterNodeDiskType


    def _deserialize(self, params):
        self._EnableDedicatedMaster = params.get("EnableDedicatedMaster")
        self._MasterNodeType = params.get("MasterNodeType")
        self._MasterNodeNum = params.get("MasterNodeNum")
        self._MasterNodeCpuNum = params.get("MasterNodeCpuNum")
        self._MasterNodeMemSize = params.get("MasterNodeMemSize")
        self._MasterNodeDiskSize = params.get("MasterNodeDiskSize")
        self._MasterNodeDiskType = params.get("MasterNodeDiskType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Metric(AbstractModel):
    r"""智能运维指标

    """

    def __init__(self):
        r"""
        :param _Dimensions: 指标维度族
        :type Dimensions: list of Dimension
        :param _Value: 指标值
        :type Value: float
        """
        self._Dimensions = None
        self._Value = None

    @property
    def Dimensions(self):
        r"""指标维度族
        :rtype: list of Dimension
        """
        return self._Dimensions

    @Dimensions.setter
    def Dimensions(self, Dimensions):
        self._Dimensions = Dimensions

    @property
    def Value(self):
        r"""指标值
        :rtype: float
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        if params.get("Dimensions") is not None:
            self._Dimensions = []
            for item in params.get("Dimensions"):
                obj = Dimension()
                obj._deserialize(item)
                self._Dimensions.append(obj)
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MetricAllData(AbstractModel):
    r"""全部指标数据

    """

    def __init__(self):
        r"""
        :param _IndexTraffic: 索引流量
        :type IndexTraffic: float
        :param _Storage: 存储大小
        :type Storage: float
        :param _ReadReqTimes: 读请求次数
        :type ReadReqTimes: int
        :param _WriteReqTimes: 写请求次数
        :type WriteReqTimes: int
        :param _DocCount: 文档数量
        :type DocCount: int
        """
        self._IndexTraffic = None
        self._Storage = None
        self._ReadReqTimes = None
        self._WriteReqTimes = None
        self._DocCount = None

    @property
    def IndexTraffic(self):
        r"""索引流量
        :rtype: float
        """
        return self._IndexTraffic

    @IndexTraffic.setter
    def IndexTraffic(self, IndexTraffic):
        self._IndexTraffic = IndexTraffic

    @property
    def Storage(self):
        r"""存储大小
        :rtype: float
        """
        return self._Storage

    @Storage.setter
    def Storage(self, Storage):
        self._Storage = Storage

    @property
    def ReadReqTimes(self):
        r"""读请求次数
        :rtype: int
        """
        return self._ReadReqTimes

    @ReadReqTimes.setter
    def ReadReqTimes(self, ReadReqTimes):
        self._ReadReqTimes = ReadReqTimes

    @property
    def WriteReqTimes(self):
        r"""写请求次数
        :rtype: int
        """
        return self._WriteReqTimes

    @WriteReqTimes.setter
    def WriteReqTimes(self, WriteReqTimes):
        self._WriteReqTimes = WriteReqTimes

    @property
    def DocCount(self):
        r"""文档数量
        :rtype: int
        """
        return self._DocCount

    @DocCount.setter
    def DocCount(self, DocCount):
        self._DocCount = DocCount


    def _deserialize(self, params):
        self._IndexTraffic = params.get("IndexTraffic")
        self._Storage = params.get("Storage")
        self._ReadReqTimes = params.get("ReadReqTimes")
        self._WriteReqTimes = params.get("WriteReqTimes")
        self._DocCount = params.get("DocCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MetricDetail(AbstractModel):
    r"""智能运维指标详情

    """

    def __init__(self):
        r"""
        :param _Key: 指标详情名
        :type Key: str
        :param _Metrics: 指标详情值
        :type Metrics: list of Metric
        """
        self._Key = None
        self._Metrics = None

    @property
    def Key(self):
        r"""指标详情名
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Metrics(self):
        r"""指标详情值
        :rtype: list of Metric
        """
        return self._Metrics

    @Metrics.setter
    def Metrics(self, Metrics):
        self._Metrics = Metrics


    def _deserialize(self, params):
        self._Key = params.get("Key")
        if params.get("Metrics") is not None:
            self._Metrics = []
            for item in params.get("Metrics"):
                obj = Metric()
                obj._deserialize(item)
                self._Metrics.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MetricMapByIndexId(AbstractModel):
    r"""指标数据map

    """

    def __init__(self):
        r"""
        :param _IndexId: 实例id
        :type IndexId: str
        :param _MetricAllData: 指标数据
        :type MetricAllData: :class:`tencentcloud.es.v20180416.models.MetricAllData`
        """
        self._IndexId = None
        self._MetricAllData = None

    @property
    def IndexId(self):
        r"""实例id
        :rtype: str
        """
        return self._IndexId

    @IndexId.setter
    def IndexId(self, IndexId):
        self._IndexId = IndexId

    @property
    def MetricAllData(self):
        r"""指标数据
        :rtype: :class:`tencentcloud.es.v20180416.models.MetricAllData`
        """
        return self._MetricAllData

    @MetricAllData.setter
    def MetricAllData(self, MetricAllData):
        self._MetricAllData = MetricAllData


    def _deserialize(self, params):
        self._IndexId = params.get("IndexId")
        if params.get("MetricAllData") is not None:
            self._MetricAllData = MetricAllData()
            self._MetricAllData._deserialize(params.get("MetricAllData"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAutoBackUpCommonInfoRequest(AbstractModel):
    r"""ModifyAutoBackUpCommonInfo请求参数结构体

    """


class ModifyAutoBackUpCommonInfoResponse(AbstractModel):
    r"""ModifyAutoBackUpCommonInfo返回参数结构体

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


class ModifyAutoBackUpStrategyRequest(AbstractModel):
    r"""ModifyAutoBackUpStrategy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例名称
        :type InstanceId: str
        :param _StrategyName: 当前策略名称
        :type StrategyName: str
        :param _CosBackup: 策略信息
        :type CosBackup: :class:`tencentcloud.es.v20180416.models.CosBackup`
        """
        self._InstanceId = None
        self._StrategyName = None
        self._CosBackup = None

    @property
    def InstanceId(self):
        r"""实例名称
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StrategyName(self):
        r"""当前策略名称
        :rtype: str
        """
        return self._StrategyName

    @StrategyName.setter
    def StrategyName(self, StrategyName):
        self._StrategyName = StrategyName

    @property
    def CosBackup(self):
        r"""策略信息
        :rtype: :class:`tencentcloud.es.v20180416.models.CosBackup`
        """
        return self._CosBackup

    @CosBackup.setter
    def CosBackup(self, CosBackup):
        self._CosBackup = CosBackup


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._StrategyName = params.get("StrategyName")
        if params.get("CosBackup") is not None:
            self._CosBackup = CosBackup()
            self._CosBackup._deserialize(params.get("CosBackup"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAutoBackUpStrategyResponse(AbstractModel):
    r"""ModifyAutoBackUpStrategy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Status: true 成功; false 失败
        :type Status: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Status = None
        self._RequestId = None

    @property
    def Status(self):
        r"""true 成功; false 失败
        :rtype: bool
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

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
        self._Status = params.get("Status")
        self._RequestId = params.get("RequestId")


class ModifyAutoScaleDiskInfoRequest(AbstractModel):
    r"""ModifyAutoScaleDiskInfo请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例名称
        :type InstanceId: str
        :param _AutoScaleDiskInfoList: 自动扩盘参数列表
        :type AutoScaleDiskInfoList: list of AutoScaleDiskInfo
        :param _DeleteNodeTypeList: 需要删除的自动扩盘节点类型
        :type DeleteNodeTypeList: list of str
        """
        self._InstanceId = None
        self._AutoScaleDiskInfoList = None
        self._DeleteNodeTypeList = None

    @property
    def InstanceId(self):
        r"""实例名称
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def AutoScaleDiskInfoList(self):
        r"""自动扩盘参数列表
        :rtype: list of AutoScaleDiskInfo
        """
        return self._AutoScaleDiskInfoList

    @AutoScaleDiskInfoList.setter
    def AutoScaleDiskInfoList(self, AutoScaleDiskInfoList):
        self._AutoScaleDiskInfoList = AutoScaleDiskInfoList

    @property
    def DeleteNodeTypeList(self):
        r"""需要删除的自动扩盘节点类型
        :rtype: list of str
        """
        return self._DeleteNodeTypeList

    @DeleteNodeTypeList.setter
    def DeleteNodeTypeList(self, DeleteNodeTypeList):
        self._DeleteNodeTypeList = DeleteNodeTypeList


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        if params.get("AutoScaleDiskInfoList") is not None:
            self._AutoScaleDiskInfoList = []
            for item in params.get("AutoScaleDiskInfoList"):
                obj = AutoScaleDiskInfo()
                obj._deserialize(item)
                self._AutoScaleDiskInfoList.append(obj)
        self._DeleteNodeTypeList = params.get("DeleteNodeTypeList")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAutoScaleDiskInfoResponse(AbstractModel):
    r"""ModifyAutoScaleDiskInfo返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Status: true 成功; false 失败
        :type Status: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Status = None
        self._RequestId = None

    @property
    def Status(self):
        r"""true 成功; false 失败
        :rtype: bool
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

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
        self._Status = params.get("Status")
        self._RequestId = params.get("RequestId")


class ModifyEsVipSecurityGroupRequest(AbstractModel):
    r"""ModifyEsVipSecurityGroup请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: es集群的实例id
        :type InstanceId: str
        :param _SecurityGroupIds: 安全组id列表
        :type SecurityGroupIds: list of str
        """
        self._InstanceId = None
        self._SecurityGroupIds = None

    @property
    def InstanceId(self):
        r"""es集群的实例id
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def SecurityGroupIds(self):
        r"""安全组id列表
        :rtype: list of str
        """
        return self._SecurityGroupIds

    @SecurityGroupIds.setter
    def SecurityGroupIds(self, SecurityGroupIds):
        self._SecurityGroupIds = SecurityGroupIds


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._SecurityGroupIds = params.get("SecurityGroupIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyEsVipSecurityGroupResponse(AbstractModel):
    r"""ModifyEsVipSecurityGroup返回参数结构体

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


class Namespaces(AbstractModel):
    r"""TKE命名空间

    """

    def __init__(self):
        r"""
        :param _Include: 包含的命名空间的列表，单个命名空间支持小写字母、数字、连接符-、下划线_，最多支持63个字符
        :type Include: list of str
        :param _Exclude: 不包含的命名空间列表，单个命名空间支持小写字母、数字、连接符-、下划线_，最多支持63个字符
        :type Exclude: list of str
        """
        self._Include = None
        self._Exclude = None

    @property
    def Include(self):
        r"""包含的命名空间的列表，单个命名空间支持小写字母、数字、连接符-、下划线_，最多支持63个字符
        :rtype: list of str
        """
        return self._Include

    @Include.setter
    def Include(self, Include):
        self._Include = Include

    @property
    def Exclude(self):
        r"""不包含的命名空间列表，单个命名空间支持小写字母、数字、连接符-、下划线_，最多支持63个字符
        :rtype: list of str
        """
        return self._Exclude

    @Exclude.setter
    def Exclude(self, Exclude):
        self._Exclude = Exclude


    def _deserialize(self, params):
        self._Include = params.get("Include")
        self._Exclude = params.get("Exclude")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class NodeInfo(AbstractModel):
    r"""集群中一种节点类型（如热数据节点，冷数据节点，专用主节点等）的规格描述信息，包括节点类型，节点个数，节点规格，磁盘类型，磁盘大小等, Type不指定时默认为热数据节点；如果节点为master节点，则DiskType和DiskSize参数会被忽略（主节点无数据盘）

    """

    def __init__(self):
        r"""
        :param _NodeNum: <p>节点数量</p>
        :type NodeNum: int
        :param _NodeType: <p>节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :type NodeType: str
        :param _Type: <p>节点类型</p><p>枚举值：</p><ul><li>hotData： 热数据节点</li><li>warmData： 冷数据节点</li><li>dedicatedMaster： 专用主节点</li><li>dedicatedCoordinating： 专用协调节点</li><li>dedicatedMl： 专用机器学习节点</li></ul>
        :type Type: str
        :param _DiskType: <p>节点磁盘类型<li>CLOUD_SSD：SSD云硬盘</li><li>CLOUD_PREMIUM：高硬能云硬盘</li>默认值CLOUD_SSD</p>
        :type DiskType: str
        :param _DiskSize: <p>节点磁盘容量（单位GB）</p>
        :type DiskSize: int
        :param _LocalDiskInfo: <p>节点本地盘信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LocalDiskInfo: :class:`tencentcloud.es.v20180416.models.LocalDiskInfo`
        :param _DiskCount: <p>节点磁盘块数</p>
        :type DiskCount: int
        :param _DiskEncrypt: <p>节点磁盘是否加密 0: 不加密，1: 加密；默认不加密</p>
        :type DiskEncrypt: int
        :param _KmsKeyId: <p>自定义加密密钥id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KmsKeyId: str
        :param _KmsKeyName: <p>自定义加密密钥name</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KmsKeyName: str
        :param _CpuNum: <p>cpu数目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CpuNum: int
        :param _MemSize: <p>内存大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MemSize: int
        :param _DiskEnhance: <p>硬盘额外性能</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskEnhance: int
        :param _GpuInfo: <p>节点Gpu信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type GpuInfo: :class:`tencentcloud.es.v20180416.models.GpuInfo`
        """
        self._NodeNum = None
        self._NodeType = None
        self._Type = None
        self._DiskType = None
        self._DiskSize = None
        self._LocalDiskInfo = None
        self._DiskCount = None
        self._DiskEncrypt = None
        self._KmsKeyId = None
        self._KmsKeyName = None
        self._CpuNum = None
        self._MemSize = None
        self._DiskEnhance = None
        self._GpuInfo = None

    @property
    def NodeNum(self):
        r"""<p>节点数量</p>
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def NodeType(self):
        r"""<p>节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def Type(self):
        r"""<p>节点类型</p><p>枚举值：</p><ul><li>hotData： 热数据节点</li><li>warmData： 冷数据节点</li><li>dedicatedMaster： 专用主节点</li><li>dedicatedCoordinating： 专用协调节点</li><li>dedicatedMl： 专用机器学习节点</li></ul>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def DiskType(self):
        r"""<p>节点磁盘类型<li>CLOUD_SSD：SSD云硬盘</li><li>CLOUD_PREMIUM：高硬能云硬盘</li>默认值CLOUD_SSD</p>
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def DiskSize(self):
        r"""<p>节点磁盘容量（单位GB）</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def LocalDiskInfo(self):
        r"""<p>节点本地盘信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.LocalDiskInfo`
        """
        return self._LocalDiskInfo

    @LocalDiskInfo.setter
    def LocalDiskInfo(self, LocalDiskInfo):
        self._LocalDiskInfo = LocalDiskInfo

    @property
    def DiskCount(self):
        r"""<p>节点磁盘块数</p>
        :rtype: int
        """
        return self._DiskCount

    @DiskCount.setter
    def DiskCount(self, DiskCount):
        self._DiskCount = DiskCount

    @property
    def DiskEncrypt(self):
        r"""<p>节点磁盘是否加密 0: 不加密，1: 加密；默认不加密</p>
        :rtype: int
        """
        return self._DiskEncrypt

    @DiskEncrypt.setter
    def DiskEncrypt(self, DiskEncrypt):
        self._DiskEncrypt = DiskEncrypt

    @property
    def KmsKeyId(self):
        r"""<p>自定义加密密钥id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KmsKeyId

    @KmsKeyId.setter
    def KmsKeyId(self, KmsKeyId):
        self._KmsKeyId = KmsKeyId

    @property
    def KmsKeyName(self):
        r"""<p>自定义加密密钥name</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KmsKeyName

    @KmsKeyName.setter
    def KmsKeyName(self, KmsKeyName):
        self._KmsKeyName = KmsKeyName

    @property
    def CpuNum(self):
        r"""<p>cpu数目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CpuNum

    @CpuNum.setter
    def CpuNum(self, CpuNum):
        self._CpuNum = CpuNum

    @property
    def MemSize(self):
        r"""<p>内存大小，单位GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MemSize

    @MemSize.setter
    def MemSize(self, MemSize):
        self._MemSize = MemSize

    @property
    def DiskEnhance(self):
        r"""<p>硬盘额外性能</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DiskEnhance

    @DiskEnhance.setter
    def DiskEnhance(self, DiskEnhance):
        self._DiskEnhance = DiskEnhance

    @property
    def GpuInfo(self):
        r"""<p>节点Gpu信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.GpuInfo`
        """
        return self._GpuInfo

    @GpuInfo.setter
    def GpuInfo(self, GpuInfo):
        self._GpuInfo = GpuInfo


    def _deserialize(self, params):
        self._NodeNum = params.get("NodeNum")
        self._NodeType = params.get("NodeType")
        self._Type = params.get("Type")
        self._DiskType = params.get("DiskType")
        self._DiskSize = params.get("DiskSize")
        if params.get("LocalDiskInfo") is not None:
            self._LocalDiskInfo = LocalDiskInfo()
            self._LocalDiskInfo._deserialize(params.get("LocalDiskInfo"))
        self._DiskCount = params.get("DiskCount")
        self._DiskEncrypt = params.get("DiskEncrypt")
        self._KmsKeyId = params.get("KmsKeyId")
        self._KmsKeyName = params.get("KmsKeyName")
        self._CpuNum = params.get("CpuNum")
        self._MemSize = params.get("MemSize")
        self._DiskEnhance = params.get("DiskEnhance")
        if params.get("GpuInfo") is not None:
            self._GpuInfo = GpuInfo()
            self._GpuInfo._deserialize(params.get("GpuInfo"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class NodeTypeDiskSizeRange(AbstractModel):
    r"""磁盘上下限

    """

    def __init__(self):
        r"""
        :param _NodeType: 机器类型
        :type NodeType: str
        :param _Type: 节点类型
        :type Type: str
        :param _DiskType: 磁盘类型
        :type DiskType: str
        :param _Min: 磁盘最小值
        :type Min: int
        :param _Med: 中刻度值
        :type Med: int
        :param _Max: 磁盘最大值
        :type Max: int
        :param _DiskCountMin: 磁盘最小个数
        :type DiskCountMin: int
        :param _DiskCountMax: 磁盘最大个数
        :type DiskCountMax: int
        :param _DiskEncrypt: 是否加密盘
        :type DiskEncrypt: int
        :param _DiskEnhance: 是否增强
        :type DiskEnhance: int
        :param _IsLvm: 是否lvm
        :type IsLvm: int
        :param _IsLocalDiskType: 是否本地盘
        :type IsLocalDiskType: bool
        """
        self._NodeType = None
        self._Type = None
        self._DiskType = None
        self._Min = None
        self._Med = None
        self._Max = None
        self._DiskCountMin = None
        self._DiskCountMax = None
        self._DiskEncrypt = None
        self._DiskEnhance = None
        self._IsLvm = None
        self._IsLocalDiskType = None

    @property
    def NodeType(self):
        r"""机器类型
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def Type(self):
        r"""节点类型
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def DiskType(self):
        r"""磁盘类型
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def Min(self):
        r"""磁盘最小值
        :rtype: int
        """
        return self._Min

    @Min.setter
    def Min(self, Min):
        self._Min = Min

    @property
    def Med(self):
        r"""中刻度值
        :rtype: int
        """
        return self._Med

    @Med.setter
    def Med(self, Med):
        self._Med = Med

    @property
    def Max(self):
        r"""磁盘最大值
        :rtype: int
        """
        return self._Max

    @Max.setter
    def Max(self, Max):
        self._Max = Max

    @property
    def DiskCountMin(self):
        r"""磁盘最小个数
        :rtype: int
        """
        return self._DiskCountMin

    @DiskCountMin.setter
    def DiskCountMin(self, DiskCountMin):
        self._DiskCountMin = DiskCountMin

    @property
    def DiskCountMax(self):
        r"""磁盘最大个数
        :rtype: int
        """
        return self._DiskCountMax

    @DiskCountMax.setter
    def DiskCountMax(self, DiskCountMax):
        self._DiskCountMax = DiskCountMax

    @property
    def DiskEncrypt(self):
        r"""是否加密盘
        :rtype: int
        """
        return self._DiskEncrypt

    @DiskEncrypt.setter
    def DiskEncrypt(self, DiskEncrypt):
        self._DiskEncrypt = DiskEncrypt

    @property
    def DiskEnhance(self):
        r"""是否增强
        :rtype: int
        """
        return self._DiskEnhance

    @DiskEnhance.setter
    def DiskEnhance(self, DiskEnhance):
        self._DiskEnhance = DiskEnhance

    @property
    def IsLvm(self):
        r"""是否lvm
        :rtype: int
        """
        return self._IsLvm

    @IsLvm.setter
    def IsLvm(self, IsLvm):
        self._IsLvm = IsLvm

    @property
    def IsLocalDiskType(self):
        r"""是否本地盘
        :rtype: bool
        """
        return self._IsLocalDiskType

    @IsLocalDiskType.setter
    def IsLocalDiskType(self, IsLocalDiskType):
        self._IsLocalDiskType = IsLocalDiskType


    def _deserialize(self, params):
        self._NodeType = params.get("NodeType")
        self._Type = params.get("Type")
        self._DiskType = params.get("DiskType")
        self._Min = params.get("Min")
        self._Med = params.get("Med")
        self._Max = params.get("Max")
        self._DiskCountMin = params.get("DiskCountMin")
        self._DiskCountMax = params.get("DiskCountMax")
        self._DiskEncrypt = params.get("DiskEncrypt")
        self._DiskEnhance = params.get("DiskEnhance")
        self._IsLvm = params.get("IsLvm")
        self._IsLocalDiskType = params.get("IsLocalDiskType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class NodeTypeInfo(AbstractModel):
    r"""节点规格信息

    """

    def __init__(self):
        r"""
        :param _Cpu: CPU核数
        :type Cpu: int
        :param _Mem: 内存大小，单位GB
        :type Mem: int
        :param _Desc: 规格描述
        :type Desc: str
        """
        self._Cpu = None
        self._Mem = None
        self._Desc = None

    @property
    def Cpu(self):
        r"""CPU核数
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Mem(self):
        r"""内存大小，单位GB
        :rtype: int
        """
        return self._Mem

    @Mem.setter
    def Mem(self, Mem):
        self._Mem = Mem

    @property
    def Desc(self):
        r"""规格描述
        :rtype: str
        """
        return self._Desc

    @Desc.setter
    def Desc(self, Desc):
        self._Desc = Desc


    def _deserialize(self, params):
        self._Cpu = params.get("Cpu")
        self._Mem = params.get("Mem")
        self._Desc = params.get("Desc")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class NodeTypeResource(AbstractModel):
    r"""节点规格资源描述

    """

    def __init__(self):
        r"""
        :param _NodeTypeName: <p>规格名称</p>
        :type NodeTypeName: str
        :param _Available: <p>是否可售</p>
        :type Available: bool
        :param _NodeTypeInfo: <p>规格信息</p>
        :type NodeTypeInfo: :class:`tencentcloud.es.v20180416.models.NodeTypeInfo`
        :param _SsdAvailable: <p>SSD盘是否可售</p>
        :type SsdAvailable: bool
        :param _SsdDiskSizeRange: <p>SSD磁盘取值范围</p>
        :type SsdDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _SsdSoldOutReason: <p>SSD机型售罄原因</p>
        :type SsdSoldOutReason: str
        :param _SsdSoldOutDetail: <p>SSD云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SsdSoldOutDetail: list of FamilyResourceStat
        :param _SataAvailable: <p>SATA盘是否可售</p>
        :type SataAvailable: bool
        :param _SataDiskSizeRange: <p>SATA磁盘取值范围</p>
        :type SataDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _SataSoldOutReason: <p>SATA机型售罄原因</p>
        :type SataSoldOutReason: str
        :param _SataSoldOutDetail: <p>高性能云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SataSoldOutDetail: list of FamilyResourceStat
        :param _LocalDiskInfo: <p>本地盘信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LocalDiskInfo: :class:`tencentcloud.es.v20180416.models.LocalDiskInfo`
        :param _DiskCountRange: <p>云盘块数取值范围</p>
        :type DiskCountRange: :class:`tencentcloud.es.v20180416.models.DiskCountRange`
        :param _HSsdAvailable: <p>HSSD盘是否可售</p>
        :type HSsdAvailable: bool
        :param _HSsdDiskSizeRange: <p>HSSD磁盘取值范围</p>
        :type HSsdDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _HSsdSoldOutReason: <p>HSSD机型售罄原因</p>
        :type HSsdSoldOutReason: str
        :param _HSsdSoldOutDetail: <p>增强型SSD售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HSsdSoldOutDetail: list of FamilyResourceStat
        :param _ThroughputAvailable: <p>Throughput盘是否可售</p>
        :type ThroughputAvailable: bool
        :param _ThroughputDiskSizeRange: <p>Throughput磁盘取值范围</p>
        :type ThroughputDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _ThroughputSoldOutReason: <p>Throughput机型售罄原因</p>
        :type ThroughputSoldOutReason: str
        :param _ThroughputSoldOutDetail: <p>吞吐型云硬盘售罄</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ThroughputSoldOutDetail: list of FamilyResourceStat
        :param _BigDataAvailable: <p>BigData盘是否可售</p>
        :type BigDataAvailable: bool
        :param _BigDataDiskSizeRange: <p>BigData磁盘取值范围</p>
        :type BigDataDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _BigDataSoldOutReason: <p>BigData盘售罄原因</p>
        :type BigDataSoldOutReason: str
        :param _BigDataSoldOutDetail: <p>大数据型云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BigDataSoldOutDetail: list of FamilyResourceStat
        :param _HighIOAvailable: <p>HighIO盘是否可售</p>
        :type HighIOAvailable: bool
        :param _HighIOSoldOutReason: <p>HighIO盘售罄原因</p>
        :type HighIOSoldOutReason: str
        :param _HighIODiskSizeRange: <p>HighIO磁盘取值范围</p>
        :type HighIODiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _HighIOSoldOutDetail: <p>高IO型云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HighIOSoldOutDetail: list of FamilyResourceStat
        :param _BssdAvailable: <p>Bssd盘是否可售</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BssdAvailable: bool
        :param _BssdDiskSizeRange: <p>Bssd盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BssdDiskSizeRange: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        :param _BssdSoldOutReason: <p>Bssd盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BssdSoldOutReason: str
        :param _BssdSoldOutDetail: <p>通用型SSD云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BssdSoldOutDetail: list of FamilyResourceStat
        :param _GpuInfo: <p>节点Gpu信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type GpuInfo: :class:`tencentcloud.es.v20180416.models.GpuInfo`
        """
        self._NodeTypeName = None
        self._Available = None
        self._NodeTypeInfo = None
        self._SsdAvailable = None
        self._SsdDiskSizeRange = None
        self._SsdSoldOutReason = None
        self._SsdSoldOutDetail = None
        self._SataAvailable = None
        self._SataDiskSizeRange = None
        self._SataSoldOutReason = None
        self._SataSoldOutDetail = None
        self._LocalDiskInfo = None
        self._DiskCountRange = None
        self._HSsdAvailable = None
        self._HSsdDiskSizeRange = None
        self._HSsdSoldOutReason = None
        self._HSsdSoldOutDetail = None
        self._ThroughputAvailable = None
        self._ThroughputDiskSizeRange = None
        self._ThroughputSoldOutReason = None
        self._ThroughputSoldOutDetail = None
        self._BigDataAvailable = None
        self._BigDataDiskSizeRange = None
        self._BigDataSoldOutReason = None
        self._BigDataSoldOutDetail = None
        self._HighIOAvailable = None
        self._HighIOSoldOutReason = None
        self._HighIODiskSizeRange = None
        self._HighIOSoldOutDetail = None
        self._BssdAvailable = None
        self._BssdDiskSizeRange = None
        self._BssdSoldOutReason = None
        self._BssdSoldOutDetail = None
        self._GpuInfo = None

    @property
    def NodeTypeName(self):
        r"""<p>规格名称</p>
        :rtype: str
        """
        return self._NodeTypeName

    @NodeTypeName.setter
    def NodeTypeName(self, NodeTypeName):
        self._NodeTypeName = NodeTypeName

    @property
    def Available(self):
        r"""<p>是否可售</p>
        :rtype: bool
        """
        return self._Available

    @Available.setter
    def Available(self, Available):
        self._Available = Available

    @property
    def NodeTypeInfo(self):
        r"""<p>规格信息</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.NodeTypeInfo`
        """
        return self._NodeTypeInfo

    @NodeTypeInfo.setter
    def NodeTypeInfo(self, NodeTypeInfo):
        self._NodeTypeInfo = NodeTypeInfo

    @property
    def SsdAvailable(self):
        r"""<p>SSD盘是否可售</p>
        :rtype: bool
        """
        return self._SsdAvailable

    @SsdAvailable.setter
    def SsdAvailable(self, SsdAvailable):
        self._SsdAvailable = SsdAvailable

    @property
    def SsdDiskSizeRange(self):
        r"""<p>SSD磁盘取值范围</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._SsdDiskSizeRange

    @SsdDiskSizeRange.setter
    def SsdDiskSizeRange(self, SsdDiskSizeRange):
        self._SsdDiskSizeRange = SsdDiskSizeRange

    @property
    def SsdSoldOutReason(self):
        r"""<p>SSD机型售罄原因</p>
        :rtype: str
        """
        return self._SsdSoldOutReason

    @SsdSoldOutReason.setter
    def SsdSoldOutReason(self, SsdSoldOutReason):
        self._SsdSoldOutReason = SsdSoldOutReason

    @property
    def SsdSoldOutDetail(self):
        r"""<p>SSD云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._SsdSoldOutDetail

    @SsdSoldOutDetail.setter
    def SsdSoldOutDetail(self, SsdSoldOutDetail):
        self._SsdSoldOutDetail = SsdSoldOutDetail

    @property
    def SataAvailable(self):
        r"""<p>SATA盘是否可售</p>
        :rtype: bool
        """
        return self._SataAvailable

    @SataAvailable.setter
    def SataAvailable(self, SataAvailable):
        self._SataAvailable = SataAvailable

    @property
    def SataDiskSizeRange(self):
        r"""<p>SATA磁盘取值范围</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._SataDiskSizeRange

    @SataDiskSizeRange.setter
    def SataDiskSizeRange(self, SataDiskSizeRange):
        self._SataDiskSizeRange = SataDiskSizeRange

    @property
    def SataSoldOutReason(self):
        r"""<p>SATA机型售罄原因</p>
        :rtype: str
        """
        return self._SataSoldOutReason

    @SataSoldOutReason.setter
    def SataSoldOutReason(self, SataSoldOutReason):
        self._SataSoldOutReason = SataSoldOutReason

    @property
    def SataSoldOutDetail(self):
        r"""<p>高性能云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._SataSoldOutDetail

    @SataSoldOutDetail.setter
    def SataSoldOutDetail(self, SataSoldOutDetail):
        self._SataSoldOutDetail = SataSoldOutDetail

    @property
    def LocalDiskInfo(self):
        r"""<p>本地盘信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.LocalDiskInfo`
        """
        return self._LocalDiskInfo

    @LocalDiskInfo.setter
    def LocalDiskInfo(self, LocalDiskInfo):
        self._LocalDiskInfo = LocalDiskInfo

    @property
    def DiskCountRange(self):
        r"""<p>云盘块数取值范围</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskCountRange`
        """
        return self._DiskCountRange

    @DiskCountRange.setter
    def DiskCountRange(self, DiskCountRange):
        self._DiskCountRange = DiskCountRange

    @property
    def HSsdAvailable(self):
        r"""<p>HSSD盘是否可售</p>
        :rtype: bool
        """
        return self._HSsdAvailable

    @HSsdAvailable.setter
    def HSsdAvailable(self, HSsdAvailable):
        self._HSsdAvailable = HSsdAvailable

    @property
    def HSsdDiskSizeRange(self):
        r"""<p>HSSD磁盘取值范围</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._HSsdDiskSizeRange

    @HSsdDiskSizeRange.setter
    def HSsdDiskSizeRange(self, HSsdDiskSizeRange):
        self._HSsdDiskSizeRange = HSsdDiskSizeRange

    @property
    def HSsdSoldOutReason(self):
        r"""<p>HSSD机型售罄原因</p>
        :rtype: str
        """
        return self._HSsdSoldOutReason

    @HSsdSoldOutReason.setter
    def HSsdSoldOutReason(self, HSsdSoldOutReason):
        self._HSsdSoldOutReason = HSsdSoldOutReason

    @property
    def HSsdSoldOutDetail(self):
        r"""<p>增强型SSD售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._HSsdSoldOutDetail

    @HSsdSoldOutDetail.setter
    def HSsdSoldOutDetail(self, HSsdSoldOutDetail):
        self._HSsdSoldOutDetail = HSsdSoldOutDetail

    @property
    def ThroughputAvailable(self):
        r"""<p>Throughput盘是否可售</p>
        :rtype: bool
        """
        return self._ThroughputAvailable

    @ThroughputAvailable.setter
    def ThroughputAvailable(self, ThroughputAvailable):
        self._ThroughputAvailable = ThroughputAvailable

    @property
    def ThroughputDiskSizeRange(self):
        r"""<p>Throughput磁盘取值范围</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._ThroughputDiskSizeRange

    @ThroughputDiskSizeRange.setter
    def ThroughputDiskSizeRange(self, ThroughputDiskSizeRange):
        self._ThroughputDiskSizeRange = ThroughputDiskSizeRange

    @property
    def ThroughputSoldOutReason(self):
        r"""<p>Throughput机型售罄原因</p>
        :rtype: str
        """
        return self._ThroughputSoldOutReason

    @ThroughputSoldOutReason.setter
    def ThroughputSoldOutReason(self, ThroughputSoldOutReason):
        self._ThroughputSoldOutReason = ThroughputSoldOutReason

    @property
    def ThroughputSoldOutDetail(self):
        r"""<p>吞吐型云硬盘售罄</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._ThroughputSoldOutDetail

    @ThroughputSoldOutDetail.setter
    def ThroughputSoldOutDetail(self, ThroughputSoldOutDetail):
        self._ThroughputSoldOutDetail = ThroughputSoldOutDetail

    @property
    def BigDataAvailable(self):
        r"""<p>BigData盘是否可售</p>
        :rtype: bool
        """
        return self._BigDataAvailable

    @BigDataAvailable.setter
    def BigDataAvailable(self, BigDataAvailable):
        self._BigDataAvailable = BigDataAvailable

    @property
    def BigDataDiskSizeRange(self):
        r"""<p>BigData磁盘取值范围</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._BigDataDiskSizeRange

    @BigDataDiskSizeRange.setter
    def BigDataDiskSizeRange(self, BigDataDiskSizeRange):
        self._BigDataDiskSizeRange = BigDataDiskSizeRange

    @property
    def BigDataSoldOutReason(self):
        r"""<p>BigData盘售罄原因</p>
        :rtype: str
        """
        return self._BigDataSoldOutReason

    @BigDataSoldOutReason.setter
    def BigDataSoldOutReason(self, BigDataSoldOutReason):
        self._BigDataSoldOutReason = BigDataSoldOutReason

    @property
    def BigDataSoldOutDetail(self):
        r"""<p>大数据型云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._BigDataSoldOutDetail

    @BigDataSoldOutDetail.setter
    def BigDataSoldOutDetail(self, BigDataSoldOutDetail):
        self._BigDataSoldOutDetail = BigDataSoldOutDetail

    @property
    def HighIOAvailable(self):
        r"""<p>HighIO盘是否可售</p>
        :rtype: bool
        """
        return self._HighIOAvailable

    @HighIOAvailable.setter
    def HighIOAvailable(self, HighIOAvailable):
        self._HighIOAvailable = HighIOAvailable

    @property
    def HighIOSoldOutReason(self):
        r"""<p>HighIO盘售罄原因</p>
        :rtype: str
        """
        return self._HighIOSoldOutReason

    @HighIOSoldOutReason.setter
    def HighIOSoldOutReason(self, HighIOSoldOutReason):
        self._HighIOSoldOutReason = HighIOSoldOutReason

    @property
    def HighIODiskSizeRange(self):
        r"""<p>HighIO磁盘取值范围</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._HighIODiskSizeRange

    @HighIODiskSizeRange.setter
    def HighIODiskSizeRange(self, HighIODiskSizeRange):
        self._HighIODiskSizeRange = HighIODiskSizeRange

    @property
    def HighIOSoldOutDetail(self):
        r"""<p>高IO型云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._HighIOSoldOutDetail

    @HighIOSoldOutDetail.setter
    def HighIOSoldOutDetail(self, HighIOSoldOutDetail):
        self._HighIOSoldOutDetail = HighIOSoldOutDetail

    @property
    def BssdAvailable(self):
        r"""<p>Bssd盘是否可售</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._BssdAvailable

    @BssdAvailable.setter
    def BssdAvailable(self, BssdAvailable):
        self._BssdAvailable = BssdAvailable

    @property
    def BssdDiskSizeRange(self):
        r"""<p>Bssd盘取值范围</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiskSizeRange`
        """
        return self._BssdDiskSizeRange

    @BssdDiskSizeRange.setter
    def BssdDiskSizeRange(self, BssdDiskSizeRange):
        self._BssdDiskSizeRange = BssdDiskSizeRange

    @property
    def BssdSoldOutReason(self):
        r"""<p>Bssd盘售罄原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BssdSoldOutReason

    @BssdSoldOutReason.setter
    def BssdSoldOutReason(self, BssdSoldOutReason):
        self._BssdSoldOutReason = BssdSoldOutReason

    @property
    def BssdSoldOutDetail(self):
        r"""<p>通用型SSD云硬盘售罄明细</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of FamilyResourceStat
        """
        return self._BssdSoldOutDetail

    @BssdSoldOutDetail.setter
    def BssdSoldOutDetail(self, BssdSoldOutDetail):
        self._BssdSoldOutDetail = BssdSoldOutDetail

    @property
    def GpuInfo(self):
        r"""<p>节点Gpu信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.GpuInfo`
        """
        return self._GpuInfo

    @GpuInfo.setter
    def GpuInfo(self, GpuInfo):
        self._GpuInfo = GpuInfo


    def _deserialize(self, params):
        self._NodeTypeName = params.get("NodeTypeName")
        self._Available = params.get("Available")
        if params.get("NodeTypeInfo") is not None:
            self._NodeTypeInfo = NodeTypeInfo()
            self._NodeTypeInfo._deserialize(params.get("NodeTypeInfo"))
        self._SsdAvailable = params.get("SsdAvailable")
        if params.get("SsdDiskSizeRange") is not None:
            self._SsdDiskSizeRange = DiskSizeRange()
            self._SsdDiskSizeRange._deserialize(params.get("SsdDiskSizeRange"))
        self._SsdSoldOutReason = params.get("SsdSoldOutReason")
        if params.get("SsdSoldOutDetail") is not None:
            self._SsdSoldOutDetail = []
            for item in params.get("SsdSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._SsdSoldOutDetail.append(obj)
        self._SataAvailable = params.get("SataAvailable")
        if params.get("SataDiskSizeRange") is not None:
            self._SataDiskSizeRange = DiskSizeRange()
            self._SataDiskSizeRange._deserialize(params.get("SataDiskSizeRange"))
        self._SataSoldOutReason = params.get("SataSoldOutReason")
        if params.get("SataSoldOutDetail") is not None:
            self._SataSoldOutDetail = []
            for item in params.get("SataSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._SataSoldOutDetail.append(obj)
        if params.get("LocalDiskInfo") is not None:
            self._LocalDiskInfo = LocalDiskInfo()
            self._LocalDiskInfo._deserialize(params.get("LocalDiskInfo"))
        if params.get("DiskCountRange") is not None:
            self._DiskCountRange = DiskCountRange()
            self._DiskCountRange._deserialize(params.get("DiskCountRange"))
        self._HSsdAvailable = params.get("HSsdAvailable")
        if params.get("HSsdDiskSizeRange") is not None:
            self._HSsdDiskSizeRange = DiskSizeRange()
            self._HSsdDiskSizeRange._deserialize(params.get("HSsdDiskSizeRange"))
        self._HSsdSoldOutReason = params.get("HSsdSoldOutReason")
        if params.get("HSsdSoldOutDetail") is not None:
            self._HSsdSoldOutDetail = []
            for item in params.get("HSsdSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._HSsdSoldOutDetail.append(obj)
        self._ThroughputAvailable = params.get("ThroughputAvailable")
        if params.get("ThroughputDiskSizeRange") is not None:
            self._ThroughputDiskSizeRange = DiskSizeRange()
            self._ThroughputDiskSizeRange._deserialize(params.get("ThroughputDiskSizeRange"))
        self._ThroughputSoldOutReason = params.get("ThroughputSoldOutReason")
        if params.get("ThroughputSoldOutDetail") is not None:
            self._ThroughputSoldOutDetail = []
            for item in params.get("ThroughputSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._ThroughputSoldOutDetail.append(obj)
        self._BigDataAvailable = params.get("BigDataAvailable")
        if params.get("BigDataDiskSizeRange") is not None:
            self._BigDataDiskSizeRange = DiskSizeRange()
            self._BigDataDiskSizeRange._deserialize(params.get("BigDataDiskSizeRange"))
        self._BigDataSoldOutReason = params.get("BigDataSoldOutReason")
        if params.get("BigDataSoldOutDetail") is not None:
            self._BigDataSoldOutDetail = []
            for item in params.get("BigDataSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._BigDataSoldOutDetail.append(obj)
        self._HighIOAvailable = params.get("HighIOAvailable")
        self._HighIOSoldOutReason = params.get("HighIOSoldOutReason")
        if params.get("HighIODiskSizeRange") is not None:
            self._HighIODiskSizeRange = DiskSizeRange()
            self._HighIODiskSizeRange._deserialize(params.get("HighIODiskSizeRange"))
        if params.get("HighIOSoldOutDetail") is not None:
            self._HighIOSoldOutDetail = []
            for item in params.get("HighIOSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._HighIOSoldOutDetail.append(obj)
        self._BssdAvailable = params.get("BssdAvailable")
        if params.get("BssdDiskSizeRange") is not None:
            self._BssdDiskSizeRange = DiskSizeRange()
            self._BssdDiskSizeRange._deserialize(params.get("BssdDiskSizeRange"))
        self._BssdSoldOutReason = params.get("BssdSoldOutReason")
        if params.get("BssdSoldOutDetail") is not None:
            self._BssdSoldOutDetail = []
            for item in params.get("BssdSoldOutDetail"):
                obj = FamilyResourceStat()
                obj._deserialize(item)
                self._BssdSoldOutDetail.append(obj)
        if params.get("GpuInfo") is not None:
            self._GpuInfo = GpuInfo()
            self._GpuInfo._deserialize(params.get("GpuInfo"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class NodeView(AbstractModel):
    r"""节点维度视图数据

    """

    def __init__(self):
        r"""
        :param _NodeId: 节点ID
        :type NodeId: str
        :param _NodeIp: 节点IP
        :type NodeIp: str
        :param _Visible: 节点是否可见
        :type Visible: float
        :param _Break: 是否熔断
        :type Break: float
        :param _DiskSize: 节点总磁盘大小
        :type DiskSize: int
        :param _DiskUsage: 磁盘使用率
        :type DiskUsage: float
        :param _MemSize: 节点内存大小，单位GB
        :type MemSize: int
        :param _MemUsage: 内存使用率
        :type MemUsage: float
        :param _CpuNum: 节点cpu个数
        :type CpuNum: int
        :param _CpuUsage: cpu使用率
        :type CpuUsage: float
        :param _Zone: 可用区
        :type Zone: str
        :param _NodeRole: 节点角色
        :type NodeRole: str
        :param _NodeHttpIp: 节点HTTP IP
        :type NodeHttpIp: str
        :param _JvmMemUsage: JVM内存使用率
        :type JvmMemUsage: float
        :param _ShardNum: 节点分片数
        :type ShardNum: int
        :param _DiskIds: 节点上磁盘ID列表
        :type DiskIds: list of str
        :param _Hidden: 是否为隐藏可用区
        :type Hidden: bool
        :param _IsCoordinationNode: 是否充当协调节点的角色
        :type IsCoordinationNode: bool
        :param _CVMStatus: CVM运行状态
        :type CVMStatus: str
        :param _CVMDisasterRecoverGroupId: cvm绑定的置放群组的id
注意：此字段可能返回 null，表示取不到有效值。
        :type CVMDisasterRecoverGroupId: str
        :param _CVMDisasterRecoverGroupStatus: cvm绑定置放群组的状态。2: 已绑定；1: 绑定中；0: 未开启
注意：此字段可能返回 null，表示取不到有效值。
        :type CVMDisasterRecoverGroupStatus: int
        """
        self._NodeId = None
        self._NodeIp = None
        self._Visible = None
        self._Break = None
        self._DiskSize = None
        self._DiskUsage = None
        self._MemSize = None
        self._MemUsage = None
        self._CpuNum = None
        self._CpuUsage = None
        self._Zone = None
        self._NodeRole = None
        self._NodeHttpIp = None
        self._JvmMemUsage = None
        self._ShardNum = None
        self._DiskIds = None
        self._Hidden = None
        self._IsCoordinationNode = None
        self._CVMStatus = None
        self._CVMDisasterRecoverGroupId = None
        self._CVMDisasterRecoverGroupStatus = None

    @property
    def NodeId(self):
        r"""节点ID
        :rtype: str
        """
        return self._NodeId

    @NodeId.setter
    def NodeId(self, NodeId):
        self._NodeId = NodeId

    @property
    def NodeIp(self):
        r"""节点IP
        :rtype: str
        """
        return self._NodeIp

    @NodeIp.setter
    def NodeIp(self, NodeIp):
        self._NodeIp = NodeIp

    @property
    def Visible(self):
        r"""节点是否可见
        :rtype: float
        """
        return self._Visible

    @Visible.setter
    def Visible(self, Visible):
        self._Visible = Visible

    @property
    def Break(self):
        r"""是否熔断
        :rtype: float
        """
        return self._Break

    @Break.setter
    def Break(self, Break):
        self._Break = Break

    @property
    def DiskSize(self):
        r"""节点总磁盘大小
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def DiskUsage(self):
        r"""磁盘使用率
        :rtype: float
        """
        return self._DiskUsage

    @DiskUsage.setter
    def DiskUsage(self, DiskUsage):
        self._DiskUsage = DiskUsage

    @property
    def MemSize(self):
        r"""节点内存大小，单位GB
        :rtype: int
        """
        return self._MemSize

    @MemSize.setter
    def MemSize(self, MemSize):
        self._MemSize = MemSize

    @property
    def MemUsage(self):
        r"""内存使用率
        :rtype: float
        """
        return self._MemUsage

    @MemUsage.setter
    def MemUsage(self, MemUsage):
        self._MemUsage = MemUsage

    @property
    def CpuNum(self):
        r"""节点cpu个数
        :rtype: int
        """
        return self._CpuNum

    @CpuNum.setter
    def CpuNum(self, CpuNum):
        self._CpuNum = CpuNum

    @property
    def CpuUsage(self):
        r"""cpu使用率
        :rtype: float
        """
        return self._CpuUsage

    @CpuUsage.setter
    def CpuUsage(self, CpuUsage):
        self._CpuUsage = CpuUsage

    @property
    def Zone(self):
        r"""可用区
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def NodeRole(self):
        r"""节点角色
        :rtype: str
        """
        return self._NodeRole

    @NodeRole.setter
    def NodeRole(self, NodeRole):
        self._NodeRole = NodeRole

    @property
    def NodeHttpIp(self):
        r"""节点HTTP IP
        :rtype: str
        """
        return self._NodeHttpIp

    @NodeHttpIp.setter
    def NodeHttpIp(self, NodeHttpIp):
        self._NodeHttpIp = NodeHttpIp

    @property
    def JvmMemUsage(self):
        r"""JVM内存使用率
        :rtype: float
        """
        return self._JvmMemUsage

    @JvmMemUsage.setter
    def JvmMemUsage(self, JvmMemUsage):
        self._JvmMemUsage = JvmMemUsage

    @property
    def ShardNum(self):
        r"""节点分片数
        :rtype: int
        """
        return self._ShardNum

    @ShardNum.setter
    def ShardNum(self, ShardNum):
        self._ShardNum = ShardNum

    @property
    def DiskIds(self):
        r"""节点上磁盘ID列表
        :rtype: list of str
        """
        return self._DiskIds

    @DiskIds.setter
    def DiskIds(self, DiskIds):
        self._DiskIds = DiskIds

    @property
    def Hidden(self):
        r"""是否为隐藏可用区
        :rtype: bool
        """
        return self._Hidden

    @Hidden.setter
    def Hidden(self, Hidden):
        self._Hidden = Hidden

    @property
    def IsCoordinationNode(self):
        r"""是否充当协调节点的角色
        :rtype: bool
        """
        return self._IsCoordinationNode

    @IsCoordinationNode.setter
    def IsCoordinationNode(self, IsCoordinationNode):
        self._IsCoordinationNode = IsCoordinationNode

    @property
    def CVMStatus(self):
        r"""CVM运行状态
        :rtype: str
        """
        return self._CVMStatus

    @CVMStatus.setter
    def CVMStatus(self, CVMStatus):
        self._CVMStatus = CVMStatus

    @property
    def CVMDisasterRecoverGroupId(self):
        r"""cvm绑定的置放群组的id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CVMDisasterRecoverGroupId

    @CVMDisasterRecoverGroupId.setter
    def CVMDisasterRecoverGroupId(self, CVMDisasterRecoverGroupId):
        self._CVMDisasterRecoverGroupId = CVMDisasterRecoverGroupId

    @property
    def CVMDisasterRecoverGroupStatus(self):
        r"""cvm绑定置放群组的状态。2: 已绑定；1: 绑定中；0: 未开启
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CVMDisasterRecoverGroupStatus

    @CVMDisasterRecoverGroupStatus.setter
    def CVMDisasterRecoverGroupStatus(self, CVMDisasterRecoverGroupStatus):
        self._CVMDisasterRecoverGroupStatus = CVMDisasterRecoverGroupStatus


    def _deserialize(self, params):
        self._NodeId = params.get("NodeId")
        self._NodeIp = params.get("NodeIp")
        self._Visible = params.get("Visible")
        self._Break = params.get("Break")
        self._DiskSize = params.get("DiskSize")
        self._DiskUsage = params.get("DiskUsage")
        self._MemSize = params.get("MemSize")
        self._MemUsage = params.get("MemUsage")
        self._CpuNum = params.get("CpuNum")
        self._CpuUsage = params.get("CpuUsage")
        self._Zone = params.get("Zone")
        self._NodeRole = params.get("NodeRole")
        self._NodeHttpIp = params.get("NodeHttpIp")
        self._JvmMemUsage = params.get("JvmMemUsage")
        self._ShardNum = params.get("ShardNum")
        self._DiskIds = params.get("DiskIds")
        self._Hidden = params.get("Hidden")
        self._IsCoordinationNode = params.get("IsCoordinationNode")
        self._CVMStatus = params.get("CVMStatus")
        self._CVMDisasterRecoverGroupId = params.get("CVMDisasterRecoverGroupId")
        self._CVMDisasterRecoverGroupStatus = params.get("CVMDisasterRecoverGroupStatus")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Operation(AbstractModel):
    r"""ES集群操作详细信息

    """

    def __init__(self):
        r"""
        :param _Id: <p>操作唯一id</p>
        :type Id: int
        :param _StartTime: <p>操作开始时间</p>
        :type StartTime: str
        :param _Type: <p>操作类型</p>
        :type Type: str
        :param _Detail: <p>操作详情</p>
        :type Detail: :class:`tencentcloud.es.v20180416.models.OperationDetail`
        :param _Result: <p>操作结果</p>
        :type Result: str
        :param _Tasks: <p>流程任务信息</p>
        :type Tasks: list of TaskDetail
        :param _Progress: <p>操作进度</p>
        :type Progress: float
        :param _RollbackTag: <p>回滚标记， 0未回滚 ，1回滚中，2已回滚</p>
        :type RollbackTag: int
        :param _SubAccountUin: <p>操作者Uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SubAccountUin: str
        :param _AutoScaleTag: <p>自动扩容标识：0-非自动，1-自动</p>
        :type AutoScaleTag: int
        :param _SuspendedReason: <p>流程异常原因</p>
        :type SuspendedReason: str
        :param _GrayUpgrade: <p>灰度升级详情</p>
        :type GrayUpgrade: :class:`tencentcloud.es.v20180416.models.GrayUpgradeOperation`
        """
        self._Id = None
        self._StartTime = None
        self._Type = None
        self._Detail = None
        self._Result = None
        self._Tasks = None
        self._Progress = None
        self._RollbackTag = None
        self._SubAccountUin = None
        self._AutoScaleTag = None
        self._SuspendedReason = None
        self._GrayUpgrade = None

    @property
    def Id(self):
        r"""<p>操作唯一id</p>
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def StartTime(self):
        r"""<p>操作开始时间</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def Type(self):
        r"""<p>操作类型</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Detail(self):
        r"""<p>操作详情</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.OperationDetail`
        """
        return self._Detail

    @Detail.setter
    def Detail(self, Detail):
        self._Detail = Detail

    @property
    def Result(self):
        r"""<p>操作结果</p>
        :rtype: str
        """
        return self._Result

    @Result.setter
    def Result(self, Result):
        self._Result = Result

    @property
    def Tasks(self):
        r"""<p>流程任务信息</p>
        :rtype: list of TaskDetail
        """
        return self._Tasks

    @Tasks.setter
    def Tasks(self, Tasks):
        self._Tasks = Tasks

    @property
    def Progress(self):
        r"""<p>操作进度</p>
        :rtype: float
        """
        return self._Progress

    @Progress.setter
    def Progress(self, Progress):
        self._Progress = Progress

    @property
    def RollbackTag(self):
        r"""<p>回滚标记， 0未回滚 ，1回滚中，2已回滚</p>
        :rtype: int
        """
        return self._RollbackTag

    @RollbackTag.setter
    def RollbackTag(self, RollbackTag):
        self._RollbackTag = RollbackTag

    @property
    def SubAccountUin(self):
        r"""<p>操作者Uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubAccountUin

    @SubAccountUin.setter
    def SubAccountUin(self, SubAccountUin):
        self._SubAccountUin = SubAccountUin

    @property
    def AutoScaleTag(self):
        r"""<p>自动扩容标识：0-非自动，1-自动</p>
        :rtype: int
        """
        return self._AutoScaleTag

    @AutoScaleTag.setter
    def AutoScaleTag(self, AutoScaleTag):
        self._AutoScaleTag = AutoScaleTag

    @property
    def SuspendedReason(self):
        r"""<p>流程异常原因</p>
        :rtype: str
        """
        return self._SuspendedReason

    @SuspendedReason.setter
    def SuspendedReason(self, SuspendedReason):
        self._SuspendedReason = SuspendedReason

    @property
    def GrayUpgrade(self):
        r"""<p>灰度升级详情</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.GrayUpgradeOperation`
        """
        return self._GrayUpgrade

    @GrayUpgrade.setter
    def GrayUpgrade(self, GrayUpgrade):
        self._GrayUpgrade = GrayUpgrade


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._StartTime = params.get("StartTime")
        self._Type = params.get("Type")
        if params.get("Detail") is not None:
            self._Detail = OperationDetail()
            self._Detail._deserialize(params.get("Detail"))
        self._Result = params.get("Result")
        if params.get("Tasks") is not None:
            self._Tasks = []
            for item in params.get("Tasks"):
                obj = TaskDetail()
                obj._deserialize(item)
                self._Tasks.append(obj)
        self._Progress = params.get("Progress")
        self._RollbackTag = params.get("RollbackTag")
        self._SubAccountUin = params.get("SubAccountUin")
        self._AutoScaleTag = params.get("AutoScaleTag")
        self._SuspendedReason = params.get("SuspendedReason")
        if params.get("GrayUpgrade") is not None:
            self._GrayUpgrade = GrayUpgradeOperation()
            self._GrayUpgrade._deserialize(params.get("GrayUpgrade"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OperationDetail(AbstractModel):
    r"""操作详情

    """

    def __init__(self):
        r"""
        :param _OldInfo: 实例原始配置信息
        :type OldInfo: list of KeyValue
        :param _NewInfo: 实例更新后配置信息
        :type NewInfo: list of KeyValue
        """
        self._OldInfo = None
        self._NewInfo = None

    @property
    def OldInfo(self):
        r"""实例原始配置信息
        :rtype: list of KeyValue
        """
        return self._OldInfo

    @OldInfo.setter
    def OldInfo(self, OldInfo):
        self._OldInfo = OldInfo

    @property
    def NewInfo(self):
        r"""实例更新后配置信息
        :rtype: list of KeyValue
        """
        return self._NewInfo

    @NewInfo.setter
    def NewInfo(self, NewInfo):
        self._NewInfo = NewInfo


    def _deserialize(self, params):
        if params.get("OldInfo") is not None:
            self._OldInfo = []
            for item in params.get("OldInfo"):
                obj = KeyValue()
                obj._deserialize(item)
                self._OldInfo.append(obj)
        if params.get("NewInfo") is not None:
            self._NewInfo = []
            for item in params.get("NewInfo"):
                obj = KeyValue()
                obj._deserialize(item)
                self._NewInfo.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OperationDuration(AbstractModel):
    r"""集群可运维时间

    """

    def __init__(self):
        r"""
        :param _Periods: 维护周期，表示周一到周日，可取值[0, 6]
注意：此字段可能返回 null，表示取不到有效值。
        :type Periods: list of int non-negative
        :param _TimeStart: 维护开始时间
        :type TimeStart: str
        :param _TimeEnd: 维护结束时间
        :type TimeEnd: str
        :param _TimeZone: 时区，以UTC形式表示
        :type TimeZone: str
        """
        self._Periods = None
        self._TimeStart = None
        self._TimeEnd = None
        self._TimeZone = None

    @property
    def Periods(self):
        r"""维护周期，表示周一到周日，可取值[0, 6]
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of int non-negative
        """
        return self._Periods

    @Periods.setter
    def Periods(self, Periods):
        self._Periods = Periods

    @property
    def TimeStart(self):
        r"""维护开始时间
        :rtype: str
        """
        return self._TimeStart

    @TimeStart.setter
    def TimeStart(self, TimeStart):
        self._TimeStart = TimeStart

    @property
    def TimeEnd(self):
        r"""维护结束时间
        :rtype: str
        """
        return self._TimeEnd

    @TimeEnd.setter
    def TimeEnd(self, TimeEnd):
        self._TimeEnd = TimeEnd

    @property
    def TimeZone(self):
        r"""时区，以UTC形式表示
        :rtype: str
        """
        return self._TimeZone

    @TimeZone.setter
    def TimeZone(self, TimeZone):
        self._TimeZone = TimeZone


    def _deserialize(self, params):
        self._Periods = params.get("Periods")
        self._TimeStart = params.get("TimeStart")
        self._TimeEnd = params.get("TimeEnd")
        self._TimeZone = params.get("TimeZone")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OperationDurationUpdated(AbstractModel):
    r"""集群可运维时间

    """

    def __init__(self):
        r"""
        :param _Periods: 维护周期，表示周一到周日，可取值[0, 6]
        :type Periods: list of int non-negative
        :param _TimeStart: 维护开始时间
        :type TimeStart: str
        :param _TimeEnd: 维护结束时间
        :type TimeEnd: str
        :param _TimeZone: 时区，以UTC形式表示
        :type TimeZone: str
        :param _MoreInstances: ES集群ID数组
        :type MoreInstances: list of str
        """
        self._Periods = None
        self._TimeStart = None
        self._TimeEnd = None
        self._TimeZone = None
        self._MoreInstances = None

    @property
    def Periods(self):
        r"""维护周期，表示周一到周日，可取值[0, 6]
        :rtype: list of int non-negative
        """
        return self._Periods

    @Periods.setter
    def Periods(self, Periods):
        self._Periods = Periods

    @property
    def TimeStart(self):
        r"""维护开始时间
        :rtype: str
        """
        return self._TimeStart

    @TimeStart.setter
    def TimeStart(self, TimeStart):
        self._TimeStart = TimeStart

    @property
    def TimeEnd(self):
        r"""维护结束时间
        :rtype: str
        """
        return self._TimeEnd

    @TimeEnd.setter
    def TimeEnd(self, TimeEnd):
        self._TimeEnd = TimeEnd

    @property
    def TimeZone(self):
        r"""时区，以UTC形式表示
        :rtype: str
        """
        return self._TimeZone

    @TimeZone.setter
    def TimeZone(self, TimeZone):
        self._TimeZone = TimeZone

    @property
    def MoreInstances(self):
        r"""ES集群ID数组
        :rtype: list of str
        """
        return self._MoreInstances

    @MoreInstances.setter
    def MoreInstances(self, MoreInstances):
        self._MoreInstances = MoreInstances


    def _deserialize(self, params):
        self._Periods = params.get("Periods")
        self._TimeStart = params.get("TimeStart")
        self._TimeEnd = params.get("TimeEnd")
        self._TimeZone = params.get("TimeZone")
        self._MoreInstances = params.get("MoreInstances")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OptionalWebServiceInfo(AbstractModel):
    r"""可选web组件信息

    """

    def __init__(self):
        r"""
        :param _Type: 类型
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Status: 状态
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _PublicUrl: 公网url
注意：此字段可能返回 null，表示取不到有效值。
        :type PublicUrl: str
        :param _PrivateUrl: 内网url
注意：此字段可能返回 null，表示取不到有效值。
        :type PrivateUrl: str
        :param _PublicAccess: 公网访问权限
注意：此字段可能返回 null，表示取不到有效值。
        :type PublicAccess: str
        :param _PrivateAccess: 内网访问权限
注意：此字段可能返回 null，表示取不到有效值。
        :type PrivateAccess: str
        :param _Version: 版本号
注意：此字段可能返回 null，表示取不到有效值。
        :type Version: str
        :param _PrivateVip: web服务内网vip
注意：此字段可能返回 null，表示取不到有效值。
        :type PrivateVip: str
        :param _CustomPrivateUrl: 自定义cerebro内网url
注意：此字段可能返回 null，表示取不到有效值。
        :type CustomPrivateUrl: str
        """
        self._Type = None
        self._Status = None
        self._PublicUrl = None
        self._PrivateUrl = None
        self._PublicAccess = None
        self._PrivateAccess = None
        self._Version = None
        self._PrivateVip = None
        self._CustomPrivateUrl = None

    @property
    def Type(self):
        r"""类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Status(self):
        r"""状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def PublicUrl(self):
        r"""公网url
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PublicUrl

    @PublicUrl.setter
    def PublicUrl(self, PublicUrl):
        self._PublicUrl = PublicUrl

    @property
    def PrivateUrl(self):
        r"""内网url
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PrivateUrl

    @PrivateUrl.setter
    def PrivateUrl(self, PrivateUrl):
        self._PrivateUrl = PrivateUrl

    @property
    def PublicAccess(self):
        r"""公网访问权限
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PublicAccess

    @PublicAccess.setter
    def PublicAccess(self, PublicAccess):
        self._PublicAccess = PublicAccess

    @property
    def PrivateAccess(self):
        r"""内网访问权限
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PrivateAccess

    @PrivateAccess.setter
    def PrivateAccess(self, PrivateAccess):
        self._PrivateAccess = PrivateAccess

    @property
    def Version(self):
        r"""版本号
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def PrivateVip(self):
        r"""web服务内网vip
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PrivateVip

    @PrivateVip.setter
    def PrivateVip(self, PrivateVip):
        self._PrivateVip = PrivateVip

    @property
    def CustomPrivateUrl(self):
        r"""自定义cerebro内网url
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CustomPrivateUrl

    @CustomPrivateUrl.setter
    def CustomPrivateUrl(self, CustomPrivateUrl):
        self._CustomPrivateUrl = CustomPrivateUrl


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Status = params.get("Status")
        self._PublicUrl = params.get("PublicUrl")
        self._PrivateUrl = params.get("PrivateUrl")
        self._PublicAccess = params.get("PublicAccess")
        self._PrivateAccess = params.get("PrivateAccess")
        self._Version = params.get("Version")
        self._PrivateVip = params.get("PrivateVip")
        self._CustomPrivateUrl = params.get("CustomPrivateUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OtherConfig(AbstractModel):
    r"""updateInstance使用的额外的EsConfig和JvmHeapConfig

    """

    def __init__(self):
        r"""
        :param _EsConfig: es的yml额外配置
        :type EsConfig: str
        :param _JvmHeapConfig: es的jvm heap config
        :type JvmHeapConfig: str
        """
        self._EsConfig = None
        self._JvmHeapConfig = None

    @property
    def EsConfig(self):
        r"""es的yml额外配置
        :rtype: str
        """
        return self._EsConfig

    @EsConfig.setter
    def EsConfig(self, EsConfig):
        self._EsConfig = EsConfig

    @property
    def JvmHeapConfig(self):
        r"""es的jvm heap config
        :rtype: str
        """
        return self._JvmHeapConfig

    @JvmHeapConfig.setter
    def JvmHeapConfig(self, JvmHeapConfig):
        self._JvmHeapConfig = JvmHeapConfig


    def _deserialize(self, params):
        self._EsConfig = params.get("EsConfig")
        self._JvmHeapConfig = params.get("JvmHeapConfig")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OutboundPublicAcl(AbstractModel):
    r"""节点出站访问信息

    """

    def __init__(self):
        r"""
        :param _NodeType: 允许节点出站访问的节点类型
注意：此字段可能返回 null，表示取不到有效值。
        :type NodeType: str
        :param _WhiteHostList: 允许节点出站访问的白名单
注意：此字段可能返回 null，表示取不到有效值。
        :type WhiteHostList: list of str
        """
        self._NodeType = None
        self._WhiteHostList = None

    @property
    def NodeType(self):
        r"""允许节点出站访问的节点类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def WhiteHostList(self):
        r"""允许节点出站访问的白名单
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._WhiteHostList

    @WhiteHostList.setter
    def WhiteHostList(self, WhiteHostList):
        self._WhiteHostList = WhiteHostList


    def _deserialize(self, params):
        self._NodeType = params.get("NodeType")
        self._WhiteHostList = params.get("WhiteHostList")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PodLabel(AbstractModel):
    r"""Pod标签

    """

    def __init__(self):
        r"""
        :param _LabelKey: 标签键，支持大小写字母、数字、以及-_./，最多支持63个字符
        :type LabelKey: str
        :param _LabelValue: 标签值，支持大小写字母、数字、以及-_./，最多支持63个字符
        :type LabelValue: str
        """
        self._LabelKey = None
        self._LabelValue = None

    @property
    def LabelKey(self):
        r"""标签键，支持大小写字母、数字、以及-_./，最多支持63个字符
        :rtype: str
        """
        return self._LabelKey

    @LabelKey.setter
    def LabelKey(self, LabelKey):
        self._LabelKey = LabelKey

    @property
    def LabelValue(self):
        r"""标签值，支持大小写字母、数字、以及-_./，最多支持63个字符
        :rtype: str
        """
        return self._LabelValue

    @LabelValue.setter
    def LabelValue(self, LabelValue):
        self._LabelValue = LabelValue


    def _deserialize(self, params):
        self._LabelKey = params.get("LabelKey")
        self._LabelValue = params.get("LabelValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProcessDetail(AbstractModel):
    r"""任务进度详情

    """

    def __init__(self):
        r"""
        :param _Completed: <p>已完成数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Completed: int
        :param _Remain: <p>剩余数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Remain: int
        :param _Total: <p>总数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Total: int
        :param _TaskType: <p>任务类型：<br>60：重启型任务<br>70：分片迁移型任务<br>80：节点变配任务</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskType: int
        :param _EstimatedTimeRemaining: <p>预估剩余时间</p><p>单位：秒</p>
        :type EstimatedTimeRemaining: int
        """
        self._Completed = None
        self._Remain = None
        self._Total = None
        self._TaskType = None
        self._EstimatedTimeRemaining = None

    @property
    def Completed(self):
        r"""<p>已完成数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Completed

    @Completed.setter
    def Completed(self, Completed):
        self._Completed = Completed

    @property
    def Remain(self):
        r"""<p>剩余数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Remain

    @Remain.setter
    def Remain(self, Remain):
        self._Remain = Remain

    @property
    def Total(self):
        r"""<p>总数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def TaskType(self):
        r"""<p>任务类型：<br>60：重启型任务<br>70：分片迁移型任务<br>80：节点变配任务</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TaskType

    @TaskType.setter
    def TaskType(self, TaskType):
        self._TaskType = TaskType

    @property
    def EstimatedTimeRemaining(self):
        r"""<p>预估剩余时间</p><p>单位：秒</p>
        :rtype: int
        """
        return self._EstimatedTimeRemaining

    @EstimatedTimeRemaining.setter
    def EstimatedTimeRemaining(self, EstimatedTimeRemaining):
        self._EstimatedTimeRemaining = EstimatedTimeRemaining


    def _deserialize(self, params):
        self._Completed = params.get("Completed")
        self._Remain = params.get("Remain")
        self._Total = params.get("Total")
        self._TaskType = params.get("TaskType")
        self._EstimatedTimeRemaining = params.get("EstimatedTimeRemaining")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryIpTraceLogRequest(AbstractModel):
    r"""QueryIpTraceLog请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>ES集群ID</p>
        :type InstanceId: str
        :param _StartTime: <p>开始时间</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间</p>
        :type EndTime: str
        :param _Offset: <p>起始偏移量</p>
        :type Offset: int
        :param _Limit: <p>数据条数</p>
        :type Limit: int
        :param _RemoteIp: <p>访问IP</p>
        :type RemoteIp: list of str
        :param _TraceType: <p>Request/Response 请求/返回, 非必填</p>
        :type TraceType: list of str
        :param _NetType: <p>Public/Private 公网访问/内网访问, 非必填</p>
        :type NetType: list of str
        :param _ReqTypeOrRspStatus: <p>POST/GET/PUT/DELETE/HEAD/OPTIONS/PATCH/CONNECT/TRACE/CONNECT等, 非必填</p>
        :type ReqTypeOrRspStatus: list of str
        :param _SearchKey: <p>关键字模糊查询，支持Lucene Query String</p>
        :type SearchKey: str
        :param _Uri: <p>Uri搜索</p>
        :type Uri: str
        :param _NodeIp: <p>集群节点IP</p>
        :type NodeIp: list of str
        """
        self._InstanceId = None
        self._StartTime = None
        self._EndTime = None
        self._Offset = None
        self._Limit = None
        self._RemoteIp = None
        self._TraceType = None
        self._NetType = None
        self._ReqTypeOrRspStatus = None
        self._SearchKey = None
        self._Uri = None
        self._NodeIp = None

    @property
    def InstanceId(self):
        r"""<p>ES集群ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StartTime(self):
        r"""<p>开始时间</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Offset(self):
        r"""<p>起始偏移量</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>数据条数</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def RemoteIp(self):
        r"""<p>访问IP</p>
        :rtype: list of str
        """
        return self._RemoteIp

    @RemoteIp.setter
    def RemoteIp(self, RemoteIp):
        self._RemoteIp = RemoteIp

    @property
    def TraceType(self):
        r"""<p>Request/Response 请求/返回, 非必填</p>
        :rtype: list of str
        """
        return self._TraceType

    @TraceType.setter
    def TraceType(self, TraceType):
        self._TraceType = TraceType

    @property
    def NetType(self):
        r"""<p>Public/Private 公网访问/内网访问, 非必填</p>
        :rtype: list of str
        """
        return self._NetType

    @NetType.setter
    def NetType(self, NetType):
        self._NetType = NetType

    @property
    def ReqTypeOrRspStatus(self):
        r"""<p>POST/GET/PUT/DELETE/HEAD/OPTIONS/PATCH/CONNECT/TRACE/CONNECT等, 非必填</p>
        :rtype: list of str
        """
        return self._ReqTypeOrRspStatus

    @ReqTypeOrRspStatus.setter
    def ReqTypeOrRspStatus(self, ReqTypeOrRspStatus):
        self._ReqTypeOrRspStatus = ReqTypeOrRspStatus

    @property
    def SearchKey(self):
        r"""<p>关键字模糊查询，支持Lucene Query String</p>
        :rtype: str
        """
        return self._SearchKey

    @SearchKey.setter
    def SearchKey(self, SearchKey):
        self._SearchKey = SearchKey

    @property
    def Uri(self):
        r"""<p>Uri搜索</p>
        :rtype: str
        """
        return self._Uri

    @Uri.setter
    def Uri(self, Uri):
        self._Uri = Uri

    @property
    def NodeIp(self):
        r"""<p>集群节点IP</p>
        :rtype: list of str
        """
        return self._NodeIp

    @NodeIp.setter
    def NodeIp(self, NodeIp):
        self._NodeIp = NodeIp


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._RemoteIp = params.get("RemoteIp")
        self._TraceType = params.get("TraceType")
        self._NetType = params.get("NetType")
        self._ReqTypeOrRspStatus = params.get("ReqTypeOrRspStatus")
        self._SearchKey = params.get("SearchKey")
        self._Uri = params.get("Uri")
        self._NodeIp = params.get("NodeIp")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryIpTraceLogResponse(AbstractModel):
    r"""QueryIpTraceLog返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Total: <p>总数</p>
        :type Total: int
        :param _IpTraceLogList: <p>IP溯源日志列表</p>
        :type IpTraceLogList: list of IpTraceLogEntry
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Total = None
        self._IpTraceLogList = None
        self._RequestId = None

    @property
    def Total(self):
        r"""<p>总数</p>
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def IpTraceLogList(self):
        r"""<p>IP溯源日志列表</p>
        :rtype: list of IpTraceLogEntry
        """
        return self._IpTraceLogList

    @IpTraceLogList.setter
    def IpTraceLogList(self, IpTraceLogList):
        self._IpTraceLogList = IpTraceLogList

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
        self._Total = params.get("Total")
        if params.get("IpTraceLogList") is not None:
            self._IpTraceLogList = []
            for item in params.get("IpTraceLogList"):
                obj = IpTraceLogEntry()
                obj._deserialize(item)
                self._IpTraceLogList.append(obj)
        self._RequestId = params.get("RequestId")


class QueryZoneResourceForLogstashRequest(AbstractModel):
    r"""QueryZoneResourceForLogstash请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Zones: 要检查的可用区
        :type Zones: list of str
        :param _ChargeType: 计费类型<li>PREPAID：预付费，即包年包月</li><li>POSTPAID_BY_HOUR：按小时后付费</li>
        :type ChargeType: str
        """
        self._Zones = None
        self._ChargeType = None

    @property
    def Zones(self):
        r"""要检查的可用区
        :rtype: list of str
        """
        return self._Zones

    @Zones.setter
    def Zones(self, Zones):
        self._Zones = Zones

    @property
    def ChargeType(self):
        r"""计费类型<li>PREPAID：预付费，即包年包月</li><li>POSTPAID_BY_HOUR：按小时后付费</li>
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType


    def _deserialize(self, params):
        self._Zones = params.get("Zones")
        self._ChargeType = params.get("ChargeType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryZoneResourceForLogstashResponse(AbstractModel):
    r"""QueryZoneResourceForLogstash返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneResources: 可用区资源描述列表
        :type ZoneResources: list of LogstashZoneResource
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ZoneResources = None
        self._RequestId = None

    @property
    def ZoneResources(self):
        r"""可用区资源描述列表
        :rtype: list of LogstashZoneResource
        """
        return self._ZoneResources

    @ZoneResources.setter
    def ZoneResources(self, ZoneResources):
        self._ZoneResources = ZoneResources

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
        if params.get("ZoneResources") is not None:
            self._ZoneResources = []
            for item in params.get("ZoneResources"):
                obj = LogstashZoneResource()
                obj._deserialize(item)
                self._ZoneResources.append(obj)
        self._RequestId = params.get("RequestId")


class QueryZoneResourceRequest(AbstractModel):
    r"""QueryZoneResource请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Zones: 要检查的可用区
        :type Zones: list of str
        :param _OptType: 操作类型（create数据节点创建，masterCreate专用主节点创建，scaleUp数据节点纵向扩容，masterAdd添加专用主节点，masterScaleUp专用主节点纵向扩容）
        :type OptType: str
        :param _InstanceId: 实例ID(变配检查需要传递)
        :type InstanceId: str
        :param _DeployMode: 集群部署方式
<li>0, 单可用区部署</li>
<li>1, 多可用区部署</li>
        :type DeployMode: int
        :param _ChargeType: 计费类型<li>PREPAID：预付费，即包年包月</li><li>POSTPAID_BY_HOUR：按小时后付费</li>
        :type ChargeType: str
        :param _EsVersion: ES版本号如5.6.4，6.4.3，6.8.2，7.5.1
        :type EsVersion: str
        :param _CdcId: cdcId，使用cdc子网时传递
        :type CdcId: str
        """
        self._Zones = None
        self._OptType = None
        self._InstanceId = None
        self._DeployMode = None
        self._ChargeType = None
        self._EsVersion = None
        self._CdcId = None

    @property
    def Zones(self):
        r"""要检查的可用区
        :rtype: list of str
        """
        return self._Zones

    @Zones.setter
    def Zones(self, Zones):
        self._Zones = Zones

    @property
    def OptType(self):
        r"""操作类型（create数据节点创建，masterCreate专用主节点创建，scaleUp数据节点纵向扩容，masterAdd添加专用主节点，masterScaleUp专用主节点纵向扩容）
        :rtype: str
        """
        return self._OptType

    @OptType.setter
    def OptType(self, OptType):
        self._OptType = OptType

    @property
    def InstanceId(self):
        r"""实例ID(变配检查需要传递)
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def DeployMode(self):
        r"""集群部署方式
<li>0, 单可用区部署</li>
<li>1, 多可用区部署</li>
        :rtype: int
        """
        return self._DeployMode

    @DeployMode.setter
    def DeployMode(self, DeployMode):
        self._DeployMode = DeployMode

    @property
    def ChargeType(self):
        r"""计费类型<li>PREPAID：预付费，即包年包月</li><li>POSTPAID_BY_HOUR：按小时后付费</li>
        :rtype: str
        """
        return self._ChargeType

    @ChargeType.setter
    def ChargeType(self, ChargeType):
        self._ChargeType = ChargeType

    @property
    def EsVersion(self):
        r"""ES版本号如5.6.4，6.4.3，6.8.2，7.5.1
        :rtype: str
        """
        return self._EsVersion

    @EsVersion.setter
    def EsVersion(self, EsVersion):
        self._EsVersion = EsVersion

    @property
    def CdcId(self):
        r"""cdcId，使用cdc子网时传递
        :rtype: str
        """
        return self._CdcId

    @CdcId.setter
    def CdcId(self, CdcId):
        self._CdcId = CdcId


    def _deserialize(self, params):
        self._Zones = params.get("Zones")
        self._OptType = params.get("OptType")
        self._InstanceId = params.get("InstanceId")
        self._DeployMode = params.get("DeployMode")
        self._ChargeType = params.get("ChargeType")
        self._EsVersion = params.get("EsVersion")
        self._CdcId = params.get("CdcId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryZoneResourceResponse(AbstractModel):
    r"""QueryZoneResource返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneResources: 可用区资源描述列表
        :type ZoneResources: list of ZoneResource
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ZoneResources = None
        self._RequestId = None

    @property
    def ZoneResources(self):
        r"""可用区资源描述列表
        :rtype: list of ZoneResource
        """
        return self._ZoneResources

    @ZoneResources.setter
    def ZoneResources(self, ZoneResources):
        self._ZoneResources = ZoneResources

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
        if params.get("ZoneResources") is not None:
            self._ZoneResources = []
            for item in params.get("ZoneResources"):
                obj = ZoneResource()
                obj._deserialize(item)
                self._ZoneResources.append(obj)
        self._RequestId = params.get("RequestId")


class RegionsData(AbstractModel):
    r"""支持的地域名

    """

    def __init__(self):
        r"""
        :param _Region: 地域英文名
        :type Region: str
        :param _RegionName: 地域中文名
        :type RegionName: str
        """
        self._Region = None
        self._RegionName = None

    @property
    def Region(self):
        r"""地域英文名
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def RegionName(self):
        r"""地域中文名
        :rtype: str
        """
        return self._RegionName

    @RegionName.setter
    def RegionName(self, RegionName):
        self._RegionName = RegionName


    def _deserialize(self, params):
        self._Region = params.get("Region")
        self._RegionName = params.get("RegionName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RequestInstancesByGetRequest(AbstractModel):
    r"""RequestInstancesByGet请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>集群id</p>
        :type InstanceId: str
        :param _Uri: <p>请求路径</p>
        :type Uri: str
        :param _Caller: <p>调用方</p>
        :type Caller: str
        """
        self._InstanceId = None
        self._Uri = None
        self._Caller = None

    @property
    def InstanceId(self):
        r"""<p>集群id</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Uri(self):
        r"""<p>请求路径</p>
        :rtype: str
        """
        return self._Uri

    @Uri.setter
    def Uri(self, Uri):
        self._Uri = Uri

    @property
    def Caller(self):
        r"""<p>调用方</p>
        :rtype: str
        """
        return self._Caller

    @Caller.setter
    def Caller(self, Caller):
        self._Caller = Caller


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Uri = params.get("Uri")
        self._Caller = params.get("Caller")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RequestInstancesByGetResponse(AbstractModel):
    r"""RequestInstancesByGet返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Detail: <p>集群返回信息</p>
        :type Detail: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Detail = None
        self._RequestId = None

    @property
    def Detail(self):
        r"""<p>集群返回信息</p>
        :rtype: str
        """
        return self._Detail

    @Detail.setter
    def Detail(self, Detail):
        self._Detail = Detail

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
        self._Detail = params.get("Detail")
        self._RequestId = params.get("RequestId")


class RequestInstancesRequest(AbstractModel):
    r"""RequestInstances请求参数结构体

    """


class RequestInstancesResponse(AbstractModel):
    r"""RequestInstances返回参数结构体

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


class RestartInstanceRequest(AbstractModel):
    r"""RestartInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _ForceRestart: <p>是否强制重启<li>true：强制重启</li><li>false：不强制重启</li>默认false</p>
        :type ForceRestart: bool
        :param _RestartMode: <p>重启模式：0 滚动重启； 1 全量重启</p>
        :type RestartMode: int
        :param _UpgradeKernel: <p>重启时选择是否升级内核patch版本</p>
        :type UpgradeKernel: bool
        :param _EnableGrayUpgrade: <p>是否启用灰度升级功能</p>
        :type EnableGrayUpgrade: bool
        :param _AcceptUnhealthyRisk: <p>是否接受灰度流程导致集群不健康风险，如yellow状态</p>
        :type AcceptUnhealthyRisk: bool
        """
        self._InstanceId = None
        self._ForceRestart = None
        self._RestartMode = None
        self._UpgradeKernel = None
        self._EnableGrayUpgrade = None
        self._AcceptUnhealthyRisk = None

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
    def ForceRestart(self):
        r"""<p>是否强制重启<li>true：强制重启</li><li>false：不强制重启</li>默认false</p>
        :rtype: bool
        """
        return self._ForceRestart

    @ForceRestart.setter
    def ForceRestart(self, ForceRestart):
        self._ForceRestart = ForceRestart

    @property
    def RestartMode(self):
        r"""<p>重启模式：0 滚动重启； 1 全量重启</p>
        :rtype: int
        """
        return self._RestartMode

    @RestartMode.setter
    def RestartMode(self, RestartMode):
        self._RestartMode = RestartMode

    @property
    def UpgradeKernel(self):
        r"""<p>重启时选择是否升级内核patch版本</p>
        :rtype: bool
        """
        return self._UpgradeKernel

    @UpgradeKernel.setter
    def UpgradeKernel(self, UpgradeKernel):
        self._UpgradeKernel = UpgradeKernel

    @property
    def EnableGrayUpgrade(self):
        r"""<p>是否启用灰度升级功能</p>
        :rtype: bool
        """
        return self._EnableGrayUpgrade

    @EnableGrayUpgrade.setter
    def EnableGrayUpgrade(self, EnableGrayUpgrade):
        self._EnableGrayUpgrade = EnableGrayUpgrade

    @property
    def AcceptUnhealthyRisk(self):
        r"""<p>是否接受灰度流程导致集群不健康风险，如yellow状态</p>
        :rtype: bool
        """
        return self._AcceptUnhealthyRisk

    @AcceptUnhealthyRisk.setter
    def AcceptUnhealthyRisk(self, AcceptUnhealthyRisk):
        self._AcceptUnhealthyRisk = AcceptUnhealthyRisk


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._ForceRestart = params.get("ForceRestart")
        self._RestartMode = params.get("RestartMode")
        self._UpgradeKernel = params.get("UpgradeKernel")
        self._EnableGrayUpgrade = params.get("EnableGrayUpgrade")
        self._AcceptUnhealthyRisk = params.get("AcceptUnhealthyRisk")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RestartInstanceResponse(AbstractModel):
    r"""RestartInstance返回参数结构体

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


class RestartKibanaRequest(AbstractModel):
    r"""RestartKibana请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES实例ID
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""ES实例ID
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
        


class RestartKibanaResponse(AbstractModel):
    r"""RestartKibana返回参数结构体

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


class RestartLogstashInstanceRequest(AbstractModel):
    r"""RestartLogstashInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _Type: 重启类型，0全量重启，1滚动重启
        :type Type: int
        """
        self._InstanceId = None
        self._Type = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Type(self):
        r"""重启类型，0全量重启，1滚动重启
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RestartLogstashInstanceResponse(AbstractModel):
    r"""RestartLogstashInstance返回参数结构体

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


class RestartNodesRequest(AbstractModel):
    r"""RestartNodes请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 集群实例ID
        :type InstanceId: str
        :param _NodeNames: 节点名称列表
        :type NodeNames: list of str
        :param _ForceRestart: 是否强制重启
        :type ForceRestart: bool
        :param _RestartMode: 可选重启模式"in-place","blue-green"，分别表示重启，蓝绿重启；默认值为"in-place"
        :type RestartMode: str
        :param _IsOffline: 节点状态，在蓝绿模式中使用；离线节点蓝绿有风险
        :type IsOffline: bool
        :param _CvmDelayOnlineTime: cvm延迟上架时间
        :type CvmDelayOnlineTime: int
        :param _ShardAllocationConcurrents: 分片迁移并发数
        :type ShardAllocationConcurrents: int
        :param _ShardAllocationBytes: 分片迁移并发速度
        :type ShardAllocationBytes: int
        :param _EnableScheduleRecoverGroup: 是否开启置放群组异步任务
        :type EnableScheduleRecoverGroup: bool
        :param _EnableScheduleOperationDuration: 置放群组异步任务时间段
        :type EnableScheduleOperationDuration: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        :param _EventTypeIds: 事件id列表
        :type EventTypeIds: list of str
        """
        self._InstanceId = None
        self._NodeNames = None
        self._ForceRestart = None
        self._RestartMode = None
        self._IsOffline = None
        self._CvmDelayOnlineTime = None
        self._ShardAllocationConcurrents = None
        self._ShardAllocationBytes = None
        self._EnableScheduleRecoverGroup = None
        self._EnableScheduleOperationDuration = None
        self._EventTypeIds = None

    @property
    def InstanceId(self):
        r"""集群实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def NodeNames(self):
        r"""节点名称列表
        :rtype: list of str
        """
        return self._NodeNames

    @NodeNames.setter
    def NodeNames(self, NodeNames):
        self._NodeNames = NodeNames

    @property
    def ForceRestart(self):
        r"""是否强制重启
        :rtype: bool
        """
        return self._ForceRestart

    @ForceRestart.setter
    def ForceRestart(self, ForceRestart):
        self._ForceRestart = ForceRestart

    @property
    def RestartMode(self):
        r"""可选重启模式"in-place","blue-green"，分别表示重启，蓝绿重启；默认值为"in-place"
        :rtype: str
        """
        return self._RestartMode

    @RestartMode.setter
    def RestartMode(self, RestartMode):
        self._RestartMode = RestartMode

    @property
    def IsOffline(self):
        r"""节点状态，在蓝绿模式中使用；离线节点蓝绿有风险
        :rtype: bool
        """
        return self._IsOffline

    @IsOffline.setter
    def IsOffline(self, IsOffline):
        self._IsOffline = IsOffline

    @property
    def CvmDelayOnlineTime(self):
        r"""cvm延迟上架时间
        :rtype: int
        """
        return self._CvmDelayOnlineTime

    @CvmDelayOnlineTime.setter
    def CvmDelayOnlineTime(self, CvmDelayOnlineTime):
        self._CvmDelayOnlineTime = CvmDelayOnlineTime

    @property
    def ShardAllocationConcurrents(self):
        r"""分片迁移并发数
        :rtype: int
        """
        return self._ShardAllocationConcurrents

    @ShardAllocationConcurrents.setter
    def ShardAllocationConcurrents(self, ShardAllocationConcurrents):
        self._ShardAllocationConcurrents = ShardAllocationConcurrents

    @property
    def ShardAllocationBytes(self):
        r"""分片迁移并发速度
        :rtype: int
        """
        return self._ShardAllocationBytes

    @ShardAllocationBytes.setter
    def ShardAllocationBytes(self, ShardAllocationBytes):
        self._ShardAllocationBytes = ShardAllocationBytes

    @property
    def EnableScheduleRecoverGroup(self):
        r"""是否开启置放群组异步任务
        :rtype: bool
        """
        return self._EnableScheduleRecoverGroup

    @EnableScheduleRecoverGroup.setter
    def EnableScheduleRecoverGroup(self, EnableScheduleRecoverGroup):
        self._EnableScheduleRecoverGroup = EnableScheduleRecoverGroup

    @property
    def EnableScheduleOperationDuration(self):
        r"""置放群组异步任务时间段
        :rtype: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        """
        return self._EnableScheduleOperationDuration

    @EnableScheduleOperationDuration.setter
    def EnableScheduleOperationDuration(self, EnableScheduleOperationDuration):
        self._EnableScheduleOperationDuration = EnableScheduleOperationDuration

    @property
    def EventTypeIds(self):
        r"""事件id列表
        :rtype: list of str
        """
        return self._EventTypeIds

    @EventTypeIds.setter
    def EventTypeIds(self, EventTypeIds):
        self._EventTypeIds = EventTypeIds


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._NodeNames = params.get("NodeNames")
        self._ForceRestart = params.get("ForceRestart")
        self._RestartMode = params.get("RestartMode")
        self._IsOffline = params.get("IsOffline")
        self._CvmDelayOnlineTime = params.get("CvmDelayOnlineTime")
        self._ShardAllocationConcurrents = params.get("ShardAllocationConcurrents")
        self._ShardAllocationBytes = params.get("ShardAllocationBytes")
        self._EnableScheduleRecoverGroup = params.get("EnableScheduleRecoverGroup")
        if params.get("EnableScheduleOperationDuration") is not None:
            self._EnableScheduleOperationDuration = EnableScheduleOperationDuration()
            self._EnableScheduleOperationDuration._deserialize(params.get("EnableScheduleOperationDuration"))
        self._EventTypeIds = params.get("EventTypeIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RestartNodesResponse(AbstractModel):
    r"""RestartNodes返回参数结构体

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


class RestoreClusterSnapshotRequest(AbstractModel):
    r"""RestoreClusterSnapshot请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>集群实例Id，格式：es-xxxx</p>
        :type InstanceId: str
        :param _RepositoryName: <p>仓库名称</p>
        :type RepositoryName: str
        :param _SnapshotName: <p>集群快照名称</p>
        :type SnapshotName: str
        :param _TargetInstanceId: <p>目标集群实例Id，格式：es-xxxx，如果是恢复到本地，则和InstanceId一致</p>
        :type TargetInstanceId: str
        :param _Password: <p>elastic用户名对应的密码信息</p>
        :type Password: str
        :param _IndexSettings: <p>要在所有恢复的索引中添加或更改的设置的逗号分隔列表。使用此参数可以在恢复快照时覆盖索引设置。</p>
        :type IndexSettings: str
        :param _IncludeGlobalState: <p>不应从快照还原的以逗号分隔的索引设置列表。</p>
        :type IncludeGlobalState: list of str
        :param _Indices: <p>需要恢复的索引名称，非必填，为空则表示恢复所有</p><p>支持传多个索引名称</p>
        :type Indices: str
        :param _Partial: <p>如果为 false，则如果快照中包含的一个或多个索引没有所有主分片可用，则整个恢复操作将失败。默认为 false,</p><p>如果为 true，则允许恢复具有不可用分片的索引的部分快照。只有成功包含在快照中的分片才会被恢复。所有丢失的碎片将被重新创建为空</p>
        :type Partial: str
        :param _MaxRestorePerSec: <p>快照恢复速率（单位mb）</p>
        :type MaxRestorePerSec: str
        """
        self._InstanceId = None
        self._RepositoryName = None
        self._SnapshotName = None
        self._TargetInstanceId = None
        self._Password = None
        self._IndexSettings = None
        self._IncludeGlobalState = None
        self._Indices = None
        self._Partial = None
        self._MaxRestorePerSec = None

    @property
    def InstanceId(self):
        r"""<p>集群实例Id，格式：es-xxxx</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def RepositoryName(self):
        r"""<p>仓库名称</p>
        :rtype: str
        """
        return self._RepositoryName

    @RepositoryName.setter
    def RepositoryName(self, RepositoryName):
        self._RepositoryName = RepositoryName

    @property
    def SnapshotName(self):
        r"""<p>集群快照名称</p>
        :rtype: str
        """
        return self._SnapshotName

    @SnapshotName.setter
    def SnapshotName(self, SnapshotName):
        self._SnapshotName = SnapshotName

    @property
    def TargetInstanceId(self):
        r"""<p>目标集群实例Id，格式：es-xxxx，如果是恢复到本地，则和InstanceId一致</p>
        :rtype: str
        """
        return self._TargetInstanceId

    @TargetInstanceId.setter
    def TargetInstanceId(self, TargetInstanceId):
        self._TargetInstanceId = TargetInstanceId

    @property
    def Password(self):
        r"""<p>elastic用户名对应的密码信息</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def IndexSettings(self):
        r"""<p>要在所有恢复的索引中添加或更改的设置的逗号分隔列表。使用此参数可以在恢复快照时覆盖索引设置。</p>
        :rtype: str
        """
        return self._IndexSettings

    @IndexSettings.setter
    def IndexSettings(self, IndexSettings):
        self._IndexSettings = IndexSettings

    @property
    def IncludeGlobalState(self):
        r"""<p>不应从快照还原的以逗号分隔的索引设置列表。</p>
        :rtype: list of str
        """
        return self._IncludeGlobalState

    @IncludeGlobalState.setter
    def IncludeGlobalState(self, IncludeGlobalState):
        self._IncludeGlobalState = IncludeGlobalState

    @property
    def Indices(self):
        r"""<p>需要恢复的索引名称，非必填，为空则表示恢复所有</p><p>支持传多个索引名称</p>
        :rtype: str
        """
        return self._Indices

    @Indices.setter
    def Indices(self, Indices):
        self._Indices = Indices

    @property
    def Partial(self):
        r"""<p>如果为 false，则如果快照中包含的一个或多个索引没有所有主分片可用，则整个恢复操作将失败。默认为 false,</p><p>如果为 true，则允许恢复具有不可用分片的索引的部分快照。只有成功包含在快照中的分片才会被恢复。所有丢失的碎片将被重新创建为空</p>
        :rtype: str
        """
        return self._Partial

    @Partial.setter
    def Partial(self, Partial):
        self._Partial = Partial

    @property
    def MaxRestorePerSec(self):
        r"""<p>快照恢复速率（单位mb）</p>
        :rtype: str
        """
        return self._MaxRestorePerSec

    @MaxRestorePerSec.setter
    def MaxRestorePerSec(self, MaxRestorePerSec):
        self._MaxRestorePerSec = MaxRestorePerSec


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._RepositoryName = params.get("RepositoryName")
        self._SnapshotName = params.get("SnapshotName")
        self._TargetInstanceId = params.get("TargetInstanceId")
        self._Password = params.get("Password")
        self._IndexSettings = params.get("IndexSettings")
        self._IncludeGlobalState = params.get("IncludeGlobalState")
        self._Indices = params.get("Indices")
        self._Partial = params.get("Partial")
        self._MaxRestorePerSec = params.get("MaxRestorePerSec")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RestoreClusterSnapshotResponse(AbstractModel):
    r"""RestoreClusterSnapshot返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>集群实例id</p>
        :type InstanceId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""<p>集群实例id</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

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
        self._RequestId = params.get("RequestId")


class SaveAndDeployLogstashPipelineRequest(AbstractModel):
    r"""SaveAndDeployLogstashPipeline请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _Pipeline: 实例管道信息
        :type Pipeline: :class:`tencentcloud.es.v20180416.models.LogstashPipeline`
        :param _OpType: 操作类型<li>1：只保存</li><li>2：保存并部署</li>
        :type OpType: int
        """
        self._InstanceId = None
        self._Pipeline = None
        self._OpType = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Pipeline(self):
        r"""实例管道信息
        :rtype: :class:`tencentcloud.es.v20180416.models.LogstashPipeline`
        """
        return self._Pipeline

    @Pipeline.setter
    def Pipeline(self, Pipeline):
        self._Pipeline = Pipeline

    @property
    def OpType(self):
        r"""操作类型<li>1：只保存</li><li>2：保存并部署</li>
        :rtype: int
        """
        return self._OpType

    @OpType.setter
    def OpType(self, OpType):
        self._OpType = OpType


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        if params.get("Pipeline") is not None:
            self._Pipeline = LogstashPipeline()
            self._Pipeline._deserialize(params.get("Pipeline"))
        self._OpType = params.get("OpType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SaveAndDeployLogstashPipelineResponse(AbstractModel):
    r"""SaveAndDeployLogstashPipeline返回参数结构体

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


class SearchServerlessSpaceDataRequest(AbstractModel):
    r"""SearchServerlessSpaceData请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>space空间id</p>
        :type SpaceId: str
        :param _Uri: <p>请求url</p>
        :type Uri: str
        :param _Method: <p>method</p><p>枚举值：</p><ul><li>GET： get请求</li><li>POST： post请求</li><li>PUT： put请求</li></ul>
        :type Method: str
        :param _Body: <p>请求体</p>
        :type Body: str
        """
        self._SpaceId = None
        self._Uri = None
        self._Method = None
        self._Body = None

    @property
    def SpaceId(self):
        r"""<p>space空间id</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def Uri(self):
        r"""<p>请求url</p>
        :rtype: str
        """
        return self._Uri

    @Uri.setter
    def Uri(self, Uri):
        self._Uri = Uri

    @property
    def Method(self):
        r"""<p>method</p><p>枚举值：</p><ul><li>GET： get请求</li><li>POST： post请求</li><li>PUT： put请求</li></ul>
        :rtype: str
        """
        return self._Method

    @Method.setter
    def Method(self, Method):
        self._Method = Method

    @property
    def Body(self):
        r"""<p>请求体</p>
        :rtype: str
        """
        return self._Body

    @Body.setter
    def Body(self, Body):
        self._Body = Body


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._Uri = params.get("Uri")
        self._Method = params.get("Method")
        self._Body = params.get("Body")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SearchServerlessSpaceDataResponse(AbstractModel):
    r"""SearchServerlessSpaceData返回参数结构体

    """

    def __init__(self):
        r"""
        :param _HttpStatus: <p>请求状态</p>
        :type HttpStatus: int
        :param _Result: <p>返回结果</p>
        :type Result: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._HttpStatus = None
        self._Result = None
        self._RequestId = None

    @property
    def HttpStatus(self):
        r"""<p>请求状态</p>
        :rtype: int
        """
        return self._HttpStatus

    @HttpStatus.setter
    def HttpStatus(self, HttpStatus):
        self._HttpStatus = HttpStatus

    @property
    def Result(self):
        r"""<p>返回结果</p>
        :rtype: str
        """
        return self._Result

    @Result.setter
    def Result(self, Result):
        self._Result = Result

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
        self._HttpStatus = params.get("HttpStatus")
        self._Result = params.get("Result")
        self._RequestId = params.get("RequestId")


class ServerlessDi(AbstractModel):
    r"""创建serverless索引时创建数据接入

    """

    def __init__(self):
        r"""
        :param _DiSourceType: 数据链路采集源类型，如cvm_collector、tke_collector
        :type DiSourceType: str
        :param _DiSourceCvm: cvm数据源
        :type DiSourceCvm: :class:`tencentcloud.es.v20180416.models.DiSourceCvm`
        :param _DiSourceTke: tke数据源
        :type DiSourceTke: :class:`tencentcloud.es.v20180416.models.DiSourceTke`
        """
        self._DiSourceType = None
        self._DiSourceCvm = None
        self._DiSourceTke = None

    @property
    def DiSourceType(self):
        r"""数据链路采集源类型，如cvm_collector、tke_collector
        :rtype: str
        """
        return self._DiSourceType

    @DiSourceType.setter
    def DiSourceType(self, DiSourceType):
        self._DiSourceType = DiSourceType

    @property
    def DiSourceCvm(self):
        r"""cvm数据源
        :rtype: :class:`tencentcloud.es.v20180416.models.DiSourceCvm`
        """
        return self._DiSourceCvm

    @DiSourceCvm.setter
    def DiSourceCvm(self, DiSourceCvm):
        self._DiSourceCvm = DiSourceCvm

    @property
    def DiSourceTke(self):
        r"""tke数据源
        :rtype: :class:`tencentcloud.es.v20180416.models.DiSourceTke`
        """
        return self._DiSourceTke

    @DiSourceTke.setter
    def DiSourceTke(self, DiSourceTke):
        self._DiSourceTke = DiSourceTke


    def _deserialize(self, params):
        self._DiSourceType = params.get("DiSourceType")
        if params.get("DiSourceCvm") is not None:
            self._DiSourceCvm = DiSourceCvm()
            self._DiSourceCvm._deserialize(params.get("DiSourceCvm"))
        if params.get("DiSourceTke") is not None:
            self._DiSourceTke = DiSourceTke()
            self._DiSourceTke._deserialize(params.get("DiSourceTke"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ServerlessIndexMetaField(AbstractModel):
    r"""索引元数据字段

    """

    def __init__(self):
        r"""
        :param _AppId: 索引所属集群APP ID
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: int
        :param _IndexName: 索引名
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexName: str
        :param _IndexMetaJson: 索引元数据JSON
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexMetaJson: str
        :param _IndexDocs: 索引文档数
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexDocs: int
        :param _IndexStorage: 索引存储大小，单位Byte
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexStorage: int
        :param _IndexCreateTime: 索引创建时间
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexCreateTime: str
        :param _InstanceId: 索引实例ID
注意：此字段可能返回 null，表示取不到有效值。
        :type InstanceId: str
        :param _IndexOptionsField: 索引自治字段
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexOptionsField: :class:`tencentcloud.es.v20180416.models.ServerlessIndexOptionsField`
        :param _IndexSettingsField: 索引配置字段
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexSettingsField: :class:`tencentcloud.es.v20180416.models.ServerlessIndexSettingsField`
        :param _IndexNetworkField: 索引所属连接相关信息
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexNetworkField: :class:`tencentcloud.es.v20180416.models.ServerlessIndexNetworkField`
        :param _KibanaUrl: Kibana公网域名
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaUrl: str
        :param _KibanaPrivateUrl: Kibana内网域名
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaPrivateUrl: str
        :param _IndexAccessUrl: 索引内网访问地址
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexAccessUrl: str
        :param _Status: 状态
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _SpaceId: 索引空间ID
注意：此字段可能返回 null，表示取不到有效值。
        :type SpaceId: str
        :param _SpaceName: 索引空间名
注意：此字段可能返回 null，表示取不到有效值。
        :type SpaceName: str
        :param _StorageType: 存储类型
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageType: int
        :param _TagList: 标签信息
        :type TagList: list of TagInfo
        :param _IndexTraffic: 索引流量，单位byte
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexTraffic: float
        """
        self._AppId = None
        self._IndexName = None
        self._IndexMetaJson = None
        self._IndexDocs = None
        self._IndexStorage = None
        self._IndexCreateTime = None
        self._InstanceId = None
        self._IndexOptionsField = None
        self._IndexSettingsField = None
        self._IndexNetworkField = None
        self._KibanaUrl = None
        self._KibanaPrivateUrl = None
        self._IndexAccessUrl = None
        self._Status = None
        self._SpaceId = None
        self._SpaceName = None
        self._StorageType = None
        self._TagList = None
        self._IndexTraffic = None

    @property
    def AppId(self):
        r"""索引所属集群APP ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def IndexName(self):
        r"""索引名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def IndexMetaJson(self):
        r"""索引元数据JSON
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexMetaJson

    @IndexMetaJson.setter
    def IndexMetaJson(self, IndexMetaJson):
        self._IndexMetaJson = IndexMetaJson

    @property
    def IndexDocs(self):
        r"""索引文档数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IndexDocs

    @IndexDocs.setter
    def IndexDocs(self, IndexDocs):
        self._IndexDocs = IndexDocs

    @property
    def IndexStorage(self):
        r"""索引存储大小，单位Byte
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IndexStorage

    @IndexStorage.setter
    def IndexStorage(self, IndexStorage):
        self._IndexStorage = IndexStorage

    @property
    def IndexCreateTime(self):
        r"""索引创建时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexCreateTime

    @IndexCreateTime.setter
    def IndexCreateTime(self, IndexCreateTime):
        self._IndexCreateTime = IndexCreateTime

    @property
    def InstanceId(self):
        r"""索引实例ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def IndexOptionsField(self):
        r"""索引自治字段
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.ServerlessIndexOptionsField`
        """
        return self._IndexOptionsField

    @IndexOptionsField.setter
    def IndexOptionsField(self, IndexOptionsField):
        self._IndexOptionsField = IndexOptionsField

    @property
    def IndexSettingsField(self):
        r"""索引配置字段
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.ServerlessIndexSettingsField`
        """
        return self._IndexSettingsField

    @IndexSettingsField.setter
    def IndexSettingsField(self, IndexSettingsField):
        self._IndexSettingsField = IndexSettingsField

    @property
    def IndexNetworkField(self):
        r"""索引所属连接相关信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.ServerlessIndexNetworkField`
        """
        return self._IndexNetworkField

    @IndexNetworkField.setter
    def IndexNetworkField(self, IndexNetworkField):
        self._IndexNetworkField = IndexNetworkField

    @property
    def KibanaUrl(self):
        r"""Kibana公网域名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaUrl

    @KibanaUrl.setter
    def KibanaUrl(self, KibanaUrl):
        self._KibanaUrl = KibanaUrl

    @property
    def KibanaPrivateUrl(self):
        r"""Kibana内网域名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaPrivateUrl

    @KibanaPrivateUrl.setter
    def KibanaPrivateUrl(self, KibanaPrivateUrl):
        self._KibanaPrivateUrl = KibanaPrivateUrl

    @property
    def IndexAccessUrl(self):
        r"""索引内网访问地址
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexAccessUrl

    @IndexAccessUrl.setter
    def IndexAccessUrl(self, IndexAccessUrl):
        self._IndexAccessUrl = IndexAccessUrl

    @property
    def Status(self):
        r"""状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def SpaceId(self):
        r"""索引空间ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def SpaceName(self):
        r"""索引空间名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SpaceName

    @SpaceName.setter
    def SpaceName(self, SpaceName):
        self._SpaceName = SpaceName

    @property
    def StorageType(self):
        r"""存储类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def TagList(self):
        r"""标签信息
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList

    @property
    def IndexTraffic(self):
        r"""索引流量，单位byte
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._IndexTraffic

    @IndexTraffic.setter
    def IndexTraffic(self, IndexTraffic):
        self._IndexTraffic = IndexTraffic


    def _deserialize(self, params):
        self._AppId = params.get("AppId")
        self._IndexName = params.get("IndexName")
        self._IndexMetaJson = params.get("IndexMetaJson")
        self._IndexDocs = params.get("IndexDocs")
        self._IndexStorage = params.get("IndexStorage")
        self._IndexCreateTime = params.get("IndexCreateTime")
        self._InstanceId = params.get("InstanceId")
        if params.get("IndexOptionsField") is not None:
            self._IndexOptionsField = ServerlessIndexOptionsField()
            self._IndexOptionsField._deserialize(params.get("IndexOptionsField"))
        if params.get("IndexSettingsField") is not None:
            self._IndexSettingsField = ServerlessIndexSettingsField()
            self._IndexSettingsField._deserialize(params.get("IndexSettingsField"))
        if params.get("IndexNetworkField") is not None:
            self._IndexNetworkField = ServerlessIndexNetworkField()
            self._IndexNetworkField._deserialize(params.get("IndexNetworkField"))
        self._KibanaUrl = params.get("KibanaUrl")
        self._KibanaPrivateUrl = params.get("KibanaPrivateUrl")
        self._IndexAccessUrl = params.get("IndexAccessUrl")
        self._Status = params.get("Status")
        self._SpaceId = params.get("SpaceId")
        self._SpaceName = params.get("SpaceName")
        self._StorageType = params.get("StorageType")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        self._IndexTraffic = params.get("IndexTraffic")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ServerlessIndexNetworkField(AbstractModel):
    r"""Serverless实例，网络、索引、kibana等连接信息

    """

    def __init__(self):
        r"""
        :param _Region: 地域
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _Zone: 区域
注意：此字段可能返回 null，表示取不到有效值。
        :type Zone: str
        :param _VpcUid: vpc唯一ID
注意：此字段可能返回 null，表示取不到有效值。
        :type VpcUid: str
        :param _SubnetUid: 子网唯一ID
注意：此字段可能返回 null，表示取不到有效值。
        :type SubnetUid: str
        :param _Username: 用户名
注意：此字段可能返回 null，表示取不到有效值。
        :type Username: str
        :param _Password: 密码
注意：此字段可能返回 null，表示取不到有效值。
        :type Password: str
        """
        self._Region = None
        self._Zone = None
        self._VpcUid = None
        self._SubnetUid = None
        self._Username = None
        self._Password = None

    @property
    def Region(self):
        r"""地域
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Zone(self):
        r"""区域
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def VpcUid(self):
        r"""vpc唯一ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VpcUid

    @VpcUid.setter
    def VpcUid(self, VpcUid):
        self._VpcUid = VpcUid

    @property
    def SubnetUid(self):
        r"""子网唯一ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubnetUid

    @SubnetUid.setter
    def SubnetUid(self, SubnetUid):
        self._SubnetUid = SubnetUid

    @property
    def Username(self):
        r"""用户名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Password(self):
        r"""密码
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password


    def _deserialize(self, params):
        self._Region = params.get("Region")
        self._Zone = params.get("Zone")
        self._VpcUid = params.get("VpcUid")
        self._SubnetUid = params.get("SubnetUid")
        self._Username = params.get("Username")
        self._Password = params.get("Password")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ServerlessIndexOptionsField(AbstractModel):
    r"""索引自治字段

    """

    def __init__(self):
        r"""
        :param _ExpireMaxAge: 过期时间
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpireMaxAge: str
        :param _TimestampField: 时间分区字段
注意：此字段可能返回 null，表示取不到有效值。
        :type TimestampField: str
        :param _SinkCycleAge: 标准存储时长
注意：此字段可能返回 null，表示取不到有效值。
        :type SinkCycleAge: str
        :param _StandardStorageAge: 标准存储时长
注意：此字段可能返回 null，表示取不到有效值。
        :type StandardStorageAge: str
        """
        self._ExpireMaxAge = None
        self._TimestampField = None
        self._SinkCycleAge = None
        self._StandardStorageAge = None

    @property
    def ExpireMaxAge(self):
        r"""过期时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpireMaxAge

    @ExpireMaxAge.setter
    def ExpireMaxAge(self, ExpireMaxAge):
        self._ExpireMaxAge = ExpireMaxAge

    @property
    def TimestampField(self):
        r"""时间分区字段
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TimestampField

    @TimestampField.setter
    def TimestampField(self, TimestampField):
        self._TimestampField = TimestampField

    @property
    def SinkCycleAge(self):
        r"""标准存储时长
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SinkCycleAge

    @SinkCycleAge.setter
    def SinkCycleAge(self, SinkCycleAge):
        self._SinkCycleAge = SinkCycleAge

    @property
    def StandardStorageAge(self):
        r"""标准存储时长
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StandardStorageAge

    @StandardStorageAge.setter
    def StandardStorageAge(self, StandardStorageAge):
        self._StandardStorageAge = StandardStorageAge


    def _deserialize(self, params):
        self._ExpireMaxAge = params.get("ExpireMaxAge")
        self._TimestampField = params.get("TimestampField")
        self._SinkCycleAge = params.get("SinkCycleAge")
        self._StandardStorageAge = params.get("StandardStorageAge")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ServerlessIndexSettingsField(AbstractModel):
    r"""索引配置字段

    """

    def __init__(self):
        r"""
        :param _NumberOfShards: 索引主分片数
注意：此字段可能返回 null，表示取不到有效值。
        :type NumberOfShards: str
        :param _RefreshInterval: 索引刷新频率
注意：此字段可能返回 null，表示取不到有效值。
        :type RefreshInterval: str
        :param _CustomSetting: 自定义参数
        :type CustomSetting: str
        """
        self._NumberOfShards = None
        self._RefreshInterval = None
        self._CustomSetting = None

    @property
    def NumberOfShards(self):
        r"""索引主分片数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NumberOfShards

    @NumberOfShards.setter
    def NumberOfShards(self, NumberOfShards):
        self._NumberOfShards = NumberOfShards

    @property
    def RefreshInterval(self):
        r"""索引刷新频率
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RefreshInterval

    @RefreshInterval.setter
    def RefreshInterval(self, RefreshInterval):
        self._RefreshInterval = RefreshInterval

    @property
    def CustomSetting(self):
        r"""自定义参数
        :rtype: str
        """
        return self._CustomSetting

    @CustomSetting.setter
    def CustomSetting(self, CustomSetting):
        self._CustomSetting = CustomSetting


    def _deserialize(self, params):
        self._NumberOfShards = params.get("NumberOfShards")
        self._RefreshInterval = params.get("RefreshInterval")
        self._CustomSetting = params.get("CustomSetting")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ServerlessSpace(AbstractModel):
    r"""Serverless索引空间信息

    """

    def __init__(self):
        r"""
        :param _SpaceId: <p>Serverless索引空间ID</p>
        :type SpaceId: str
        :param _SpaceName: <p>Serverless索引空间名</p>
        :type SpaceName: str
        :param _Status: <p>Serverless索引空间状态</p><p>枚举值：</p><ul><li>0： 创建中</li><li>1： 正常</li><li>2： 流程中</li><li>-3： 已删除</li><li>-4： 隔离中</li></ul>
        :type Status: int
        :param _CreateTime: <p>创建日期</p>
        :type CreateTime: str
        :param _IndexCount: <p>空间内索引数量</p>
        :type IndexCount: int
        :param _KibanaUrl: <p>kibana公网uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaUrl: str
        :param _KibanaPrivateUrl: <p>kibana内网url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaPrivateUrl: str
        :param _IndexAccessUrl: <p>空间内网访问地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexAccessUrl: str
        :param _KibanaPublicAcl: <p>空间白名单</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaPublicAcl: :class:`tencentcloud.es.v20180416.models.EsAcl`
        :param _KibanaEmbedUrl: <p>空间检索分析域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaEmbedUrl: str
        :param _DiDataList: <p>数据联路</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DiDataList: :class:`tencentcloud.es.v20180416.models.DiData`
        :param _VpcInfo: <p>空间vpc信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VpcInfo: list of VpcInfo
        :param _Region: <p>地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _Zone: <p>可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Zone: str
        :param _EnableKibanaPublicAccess: <p>kibana公网开关，0关闭，1开启</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableKibanaPublicAccess: int
        :param _EnableKibanaPrivateAccess: <p>kibana内网开关，0关闭，1开启</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableKibanaPrivateAccess: int
        :param _AppId: <p>空间所属appid</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: int
        :param _KibanaLanguage: <p>//默认en， 可选zh-CN</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KibanaLanguage: str
        :param _ClusterType: <p>0</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterType: int
        :param _TagList: <p>空间标签信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TagList: list of TagInfo
        :param _EnableMcpAccess: <p>是否开启mcp服务</p>
        :type EnableMcpAccess: int
        :param _McpAccess: <p>mcp的访问地址</p>
        :type McpAccess: str
        """
        self._SpaceId = None
        self._SpaceName = None
        self._Status = None
        self._CreateTime = None
        self._IndexCount = None
        self._KibanaUrl = None
        self._KibanaPrivateUrl = None
        self._IndexAccessUrl = None
        self._KibanaPublicAcl = None
        self._KibanaEmbedUrl = None
        self._DiDataList = None
        self._VpcInfo = None
        self._Region = None
        self._Zone = None
        self._EnableKibanaPublicAccess = None
        self._EnableKibanaPrivateAccess = None
        self._AppId = None
        self._KibanaLanguage = None
        self._ClusterType = None
        self._TagList = None
        self._EnableMcpAccess = None
        self._McpAccess = None

    @property
    def SpaceId(self):
        r"""<p>Serverless索引空间ID</p>
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def SpaceName(self):
        r"""<p>Serverless索引空间名</p>
        :rtype: str
        """
        return self._SpaceName

    @SpaceName.setter
    def SpaceName(self, SpaceName):
        self._SpaceName = SpaceName

    @property
    def Status(self):
        r"""<p>Serverless索引空间状态</p><p>枚举值：</p><ul><li>0： 创建中</li><li>1： 正常</li><li>2： 流程中</li><li>-3： 已删除</li><li>-4： 隔离中</li></ul>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreateTime(self):
        r"""<p>创建日期</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def IndexCount(self):
        r"""<p>空间内索引数量</p>
        :rtype: int
        """
        return self._IndexCount

    @IndexCount.setter
    def IndexCount(self, IndexCount):
        self._IndexCount = IndexCount

    @property
    def KibanaUrl(self):
        r"""<p>kibana公网uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaUrl

    @KibanaUrl.setter
    def KibanaUrl(self, KibanaUrl):
        self._KibanaUrl = KibanaUrl

    @property
    def KibanaPrivateUrl(self):
        r"""<p>kibana内网url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaPrivateUrl

    @KibanaPrivateUrl.setter
    def KibanaPrivateUrl(self, KibanaPrivateUrl):
        self._KibanaPrivateUrl = KibanaPrivateUrl

    @property
    def IndexAccessUrl(self):
        r"""<p>空间内网访问地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexAccessUrl

    @IndexAccessUrl.setter
    def IndexAccessUrl(self, IndexAccessUrl):
        self._IndexAccessUrl = IndexAccessUrl

    @property
    def KibanaPublicAcl(self):
        r"""<p>空间白名单</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.EsAcl`
        """
        return self._KibanaPublicAcl

    @KibanaPublicAcl.setter
    def KibanaPublicAcl(self, KibanaPublicAcl):
        self._KibanaPublicAcl = KibanaPublicAcl

    @property
    def KibanaEmbedUrl(self):
        r"""<p>空间检索分析域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaEmbedUrl

    @KibanaEmbedUrl.setter
    def KibanaEmbedUrl(self, KibanaEmbedUrl):
        self._KibanaEmbedUrl = KibanaEmbedUrl

    @property
    def DiDataList(self):
        r"""<p>数据联路</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.DiData`
        """
        return self._DiDataList

    @DiDataList.setter
    def DiDataList(self, DiDataList):
        self._DiDataList = DiDataList

    @property
    def VpcInfo(self):
        r"""<p>空间vpc信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of VpcInfo
        """
        return self._VpcInfo

    @VpcInfo.setter
    def VpcInfo(self, VpcInfo):
        self._VpcInfo = VpcInfo

    @property
    def Region(self):
        r"""<p>地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Zone(self):
        r"""<p>可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def EnableKibanaPublicAccess(self):
        r"""<p>kibana公网开关，0关闭，1开启</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._EnableKibanaPublicAccess

    @EnableKibanaPublicAccess.setter
    def EnableKibanaPublicAccess(self, EnableKibanaPublicAccess):
        self._EnableKibanaPublicAccess = EnableKibanaPublicAccess

    @property
    def EnableKibanaPrivateAccess(self):
        r"""<p>kibana内网开关，0关闭，1开启</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._EnableKibanaPrivateAccess

    @EnableKibanaPrivateAccess.setter
    def EnableKibanaPrivateAccess(self, EnableKibanaPrivateAccess):
        self._EnableKibanaPrivateAccess = EnableKibanaPrivateAccess

    @property
    def AppId(self):
        r"""<p>空间所属appid</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def KibanaLanguage(self):
        r"""<p>//默认en， 可选zh-CN</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KibanaLanguage

    @KibanaLanguage.setter
    def KibanaLanguage(self, KibanaLanguage):
        self._KibanaLanguage = KibanaLanguage

    @property
    def ClusterType(self):
        r"""<p>0</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ClusterType

    @ClusterType.setter
    def ClusterType(self, ClusterType):
        self._ClusterType = ClusterType

    @property
    def TagList(self):
        r"""<p>空间标签信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of TagInfo
        """
        return self._TagList

    @TagList.setter
    def TagList(self, TagList):
        self._TagList = TagList

    @property
    def EnableMcpAccess(self):
        r"""<p>是否开启mcp服务</p>
        :rtype: int
        """
        return self._EnableMcpAccess

    @EnableMcpAccess.setter
    def EnableMcpAccess(self, EnableMcpAccess):
        self._EnableMcpAccess = EnableMcpAccess

    @property
    def McpAccess(self):
        r"""<p>mcp的访问地址</p>
        :rtype: str
        """
        return self._McpAccess

    @McpAccess.setter
    def McpAccess(self, McpAccess):
        self._McpAccess = McpAccess


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._SpaceName = params.get("SpaceName")
        self._Status = params.get("Status")
        self._CreateTime = params.get("CreateTime")
        self._IndexCount = params.get("IndexCount")
        self._KibanaUrl = params.get("KibanaUrl")
        self._KibanaPrivateUrl = params.get("KibanaPrivateUrl")
        self._IndexAccessUrl = params.get("IndexAccessUrl")
        if params.get("KibanaPublicAcl") is not None:
            self._KibanaPublicAcl = EsAcl()
            self._KibanaPublicAcl._deserialize(params.get("KibanaPublicAcl"))
        self._KibanaEmbedUrl = params.get("KibanaEmbedUrl")
        if params.get("DiDataList") is not None:
            self._DiDataList = DiData()
            self._DiDataList._deserialize(params.get("DiDataList"))
        if params.get("VpcInfo") is not None:
            self._VpcInfo = []
            for item in params.get("VpcInfo"):
                obj = VpcInfo()
                obj._deserialize(item)
                self._VpcInfo.append(obj)
        self._Region = params.get("Region")
        self._Zone = params.get("Zone")
        self._EnableKibanaPublicAccess = params.get("EnableKibanaPublicAccess")
        self._EnableKibanaPrivateAccess = params.get("EnableKibanaPrivateAccess")
        self._AppId = params.get("AppId")
        self._KibanaLanguage = params.get("KibanaLanguage")
        self._ClusterType = params.get("ClusterType")
        if params.get("TagList") is not None:
            self._TagList = []
            for item in params.get("TagList"):
                obj = TagInfo()
                obj._deserialize(item)
                self._TagList.append(obj)
        self._EnableMcpAccess = params.get("EnableMcpAccess")
        self._McpAccess = params.get("McpAccess")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ServerlessSpaceUser(AbstractModel):
    r"""ServerlessSpaceUser

    """

    def __init__(self):
        r"""
        :param _Username: 用户名
注意：此字段可能返回 null，表示取不到有效值。
        :type Username: str
        :param _Password: 用户密码
注意：此字段可能返回 null，表示取不到有效值。
        :type Password: str
        :param _CreateTime: 创建时间
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _Status: 用户状态
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _IndicesScope: 有权限的索引数组
注意：此字段可能返回 null，表示取不到有效值。
        :type IndicesScope: list of str
        :param _PrivilegeType: 权限类型
注意：此字段可能返回 null，表示取不到有效值。
        :type PrivilegeType: int
        """
        self._Username = None
        self._Password = None
        self._CreateTime = None
        self._Status = None
        self._IndicesScope = None
        self._PrivilegeType = None

    @property
    def Username(self):
        r"""用户名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Password(self):
        r"""用户密码
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def CreateTime(self):
        r"""创建时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Status(self):
        r"""用户状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def IndicesScope(self):
        r"""有权限的索引数组
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._IndicesScope

    @IndicesScope.setter
    def IndicesScope(self, IndicesScope):
        self._IndicesScope = IndicesScope

    @property
    def PrivilegeType(self):
        r"""权限类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._PrivilegeType

    @PrivilegeType.setter
    def PrivilegeType(self, PrivilegeType):
        self._PrivilegeType = PrivilegeType


    def _deserialize(self, params):
        self._Username = params.get("Username")
        self._Password = params.get("Password")
        self._CreateTime = params.get("CreateTime")
        self._Status = params.get("Status")
        self._IndicesScope = params.get("IndicesScope")
        self._PrivilegeType = params.get("PrivilegeType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SettingDetail(AbstractModel):
    r"""智能运维集群配置详情

    """

    def __init__(self):
        r"""
        :param _Key: 配置key
        :type Key: str
        :param _Value: 配置当前值
        :type Value: str
        :param _Advise: 配置处理建议
        :type Advise: str
        """
        self._Key = None
        self._Value = None
        self._Advise = None

    @property
    def Key(self):
        r"""配置key
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""配置当前值
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Advise(self):
        r"""配置处理建议
        :rtype: str
        """
        return self._Advise

    @Advise.setter
    def Advise(self, Advise):
        self._Advise = Advise


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._Advise = params.get("Advise")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Snapshots(AbstractModel):
    r"""集群快照数据结构

    """

    def __init__(self):
        r"""
        :param _SnapshotName: <p>快照名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SnapshotName: str
        :param _Uuid: <p>快照Uuid</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Uuid: str
        :param _Repository: <p>仓库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Repository: str
        :param _Version: <p>该快照所属集群的版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Version: str
        :param _Indices: <p>备份的索引列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Indices: list of str
        :param _DataStreams: <p>备份的datastream列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataStreams: list of str
        :param _State: <p>备份的状态</p><p>FAILED            备份失败</p><p>IN_PROGRESS 备份执行中</p><p>PARTIAL          备份部分成功，部分失败，备份失败的索引和原因会在Failures字段中展示</p><p>SUCCESS     备份成功</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type State: str
        :param _StartTime: <p>快照备份的开始时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StartTime: str
        :param _EndTime: <p>快照备份的结束时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EndTime: str
        :param _DurationInMillis: <p>快照备份的耗时时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DurationInMillis: int
        :param _TotalShards: <p>备份的总分片数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalShards: int
        :param _FailedShards: <p>备份失败的分片数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailedShards: int
        :param _SuccessfulShards: <p>备份成功的分片数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SuccessfulShards: int
        :param _Failures: <p>备份失败的索引分片和失败原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Failures: list of Failures
        :param _UserBackUp: <p>是否用户备份</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UserBackUp: str
        :param _EsRepositoryType: <p>0 腾讯云仓库; 1 客户仓库</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EsRepositoryType: int
        :param _PaasEsRepository: <p>托管快照仓库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PaasEsRepository: str
        :param _UserEsRepository: <p>客户快照仓库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UserEsRepository: str
        :param _StorageDuration: <p>快照存储周期 单位天，范围[0, INF), 如果没有设置则默认7天</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageDuration: int
        :param _AutoBackupInterval: <p>自动备份频率, 如果是0,则等效24</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AutoBackupInterval: int
        :param _CosRetention: <p>备份锁定 0 不锁定; 1 锁定</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CosRetention: int
        :param _RetainUntilDate: <p>锁定截止日期 2022-12-10T08:34:48.000Z</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RetainUntilDate: str
        :param _RetentionGraceTime: <p>锁定宽限期,单位天</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RetentionGraceTime: int
        :param _IsLocked: <p>是否已经备份锁定 0 不锁定; 1 锁定</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsLocked: int
        :param _RemoteCos: <p>跨地域备份 0 不跨地域; 1 跨地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RemoteCos: int
        :param _RemoteCosRegion: <p>跨地域备份地域名称 ap-guangzhou</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RemoteCosRegion: str
        :param _CosEncryption: <p>备份加密 0 不加密; 1 加密</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CosEncryption: int
        :param _KmsKey: <p>kms密钥</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type KmsKey: str
        :param _StrategyName: <p>策略名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StrategyName: str
        :param _MultiAz: <p>cos多AZ备份 0 单AZ; 1 多AZ</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MultiAz: int
        :param _MaxSnapshotPerSec: <p>每节点写入仓库的最大速度 max_snapshot_bytes_per_sec, 默认40m</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MaxSnapshotPerSec: str
        :param _InstanceId: <p>实例ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InstanceId: str
        """
        self._SnapshotName = None
        self._Uuid = None
        self._Repository = None
        self._Version = None
        self._Indices = None
        self._DataStreams = None
        self._State = None
        self._StartTime = None
        self._EndTime = None
        self._DurationInMillis = None
        self._TotalShards = None
        self._FailedShards = None
        self._SuccessfulShards = None
        self._Failures = None
        self._UserBackUp = None
        self._EsRepositoryType = None
        self._PaasEsRepository = None
        self._UserEsRepository = None
        self._StorageDuration = None
        self._AutoBackupInterval = None
        self._CosRetention = None
        self._RetainUntilDate = None
        self._RetentionGraceTime = None
        self._IsLocked = None
        self._RemoteCos = None
        self._RemoteCosRegion = None
        self._CosEncryption = None
        self._KmsKey = None
        self._StrategyName = None
        self._MultiAz = None
        self._MaxSnapshotPerSec = None
        self._InstanceId = None

    @property
    def SnapshotName(self):
        r"""<p>快照名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SnapshotName

    @SnapshotName.setter
    def SnapshotName(self, SnapshotName):
        self._SnapshotName = SnapshotName

    @property
    def Uuid(self):
        r"""<p>快照Uuid</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Uuid

    @Uuid.setter
    def Uuid(self, Uuid):
        self._Uuid = Uuid

    @property
    def Repository(self):
        r"""<p>仓库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Repository

    @Repository.setter
    def Repository(self, Repository):
        self._Repository = Repository

    @property
    def Version(self):
        r"""<p>该快照所属集群的版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def Indices(self):
        r"""<p>备份的索引列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Indices

    @Indices.setter
    def Indices(self, Indices):
        self._Indices = Indices

    @property
    def DataStreams(self):
        r"""<p>备份的datastream列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._DataStreams

    @DataStreams.setter
    def DataStreams(self, DataStreams):
        self._DataStreams = DataStreams

    @property
    def State(self):
        r"""<p>备份的状态</p><p>FAILED            备份失败</p><p>IN_PROGRESS 备份执行中</p><p>PARTIAL          备份部分成功，部分失败，备份失败的索引和原因会在Failures字段中展示</p><p>SUCCESS     备份成功</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def StartTime(self):
        r"""<p>快照备份的开始时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>快照备份的结束时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def DurationInMillis(self):
        r"""<p>快照备份的耗时时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DurationInMillis

    @DurationInMillis.setter
    def DurationInMillis(self, DurationInMillis):
        self._DurationInMillis = DurationInMillis

    @property
    def TotalShards(self):
        r"""<p>备份的总分片数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalShards

    @TotalShards.setter
    def TotalShards(self, TotalShards):
        self._TotalShards = TotalShards

    @property
    def FailedShards(self):
        r"""<p>备份失败的分片数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FailedShards

    @FailedShards.setter
    def FailedShards(self, FailedShards):
        self._FailedShards = FailedShards

    @property
    def SuccessfulShards(self):
        r"""<p>备份成功的分片数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SuccessfulShards

    @SuccessfulShards.setter
    def SuccessfulShards(self, SuccessfulShards):
        self._SuccessfulShards = SuccessfulShards

    @property
    def Failures(self):
        r"""<p>备份失败的索引分片和失败原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Failures
        """
        return self._Failures

    @Failures.setter
    def Failures(self, Failures):
        self._Failures = Failures

    @property
    def UserBackUp(self):
        r"""<p>是否用户备份</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UserBackUp

    @UserBackUp.setter
    def UserBackUp(self, UserBackUp):
        self._UserBackUp = UserBackUp

    @property
    def EsRepositoryType(self):
        r"""<p>0 腾讯云仓库; 1 客户仓库</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._EsRepositoryType

    @EsRepositoryType.setter
    def EsRepositoryType(self, EsRepositoryType):
        self._EsRepositoryType = EsRepositoryType

    @property
    def PaasEsRepository(self):
        r"""<p>托管快照仓库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PaasEsRepository

    @PaasEsRepository.setter
    def PaasEsRepository(self, PaasEsRepository):
        self._PaasEsRepository = PaasEsRepository

    @property
    def UserEsRepository(self):
        r"""<p>客户快照仓库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UserEsRepository

    @UserEsRepository.setter
    def UserEsRepository(self, UserEsRepository):
        self._UserEsRepository = UserEsRepository

    @property
    def StorageDuration(self):
        r"""<p>快照存储周期 单位天，范围[0, INF), 如果没有设置则默认7天</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._StorageDuration

    @StorageDuration.setter
    def StorageDuration(self, StorageDuration):
        self._StorageDuration = StorageDuration

    @property
    def AutoBackupInterval(self):
        r"""<p>自动备份频率, 如果是0,则等效24</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AutoBackupInterval

    @AutoBackupInterval.setter
    def AutoBackupInterval(self, AutoBackupInterval):
        self._AutoBackupInterval = AutoBackupInterval

    @property
    def CosRetention(self):
        r"""<p>备份锁定 0 不锁定; 1 锁定</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CosRetention

    @CosRetention.setter
    def CosRetention(self, CosRetention):
        self._CosRetention = CosRetention

    @property
    def RetainUntilDate(self):
        r"""<p>锁定截止日期 2022-12-10T08:34:48.000Z</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RetainUntilDate

    @RetainUntilDate.setter
    def RetainUntilDate(self, RetainUntilDate):
        self._RetainUntilDate = RetainUntilDate

    @property
    def RetentionGraceTime(self):
        r"""<p>锁定宽限期,单位天</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RetentionGraceTime

    @RetentionGraceTime.setter
    def RetentionGraceTime(self, RetentionGraceTime):
        self._RetentionGraceTime = RetentionGraceTime

    @property
    def IsLocked(self):
        r"""<p>是否已经备份锁定 0 不锁定; 1 锁定</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsLocked

    @IsLocked.setter
    def IsLocked(self, IsLocked):
        self._IsLocked = IsLocked

    @property
    def RemoteCos(self):
        r"""<p>跨地域备份 0 不跨地域; 1 跨地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RemoteCos

    @RemoteCos.setter
    def RemoteCos(self, RemoteCos):
        self._RemoteCos = RemoteCos

    @property
    def RemoteCosRegion(self):
        r"""<p>跨地域备份地域名称 ap-guangzhou</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RemoteCosRegion

    @RemoteCosRegion.setter
    def RemoteCosRegion(self, RemoteCosRegion):
        self._RemoteCosRegion = RemoteCosRegion

    @property
    def CosEncryption(self):
        r"""<p>备份加密 0 不加密; 1 加密</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CosEncryption

    @CosEncryption.setter
    def CosEncryption(self, CosEncryption):
        self._CosEncryption = CosEncryption

    @property
    def KmsKey(self):
        r"""<p>kms密钥</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._KmsKey

    @KmsKey.setter
    def KmsKey(self, KmsKey):
        self._KmsKey = KmsKey

    @property
    def StrategyName(self):
        r"""<p>策略名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StrategyName

    @StrategyName.setter
    def StrategyName(self, StrategyName):
        self._StrategyName = StrategyName

    @property
    def MultiAz(self):
        r"""<p>cos多AZ备份 0 单AZ; 1 多AZ</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MultiAz

    @MultiAz.setter
    def MultiAz(self, MultiAz):
        self._MultiAz = MultiAz

    @property
    def MaxSnapshotPerSec(self):
        r"""<p>每节点写入仓库的最大速度 max_snapshot_bytes_per_sec, 默认40m</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._MaxSnapshotPerSec

    @MaxSnapshotPerSec.setter
    def MaxSnapshotPerSec(self, MaxSnapshotPerSec):
        self._MaxSnapshotPerSec = MaxSnapshotPerSec

    @property
    def InstanceId(self):
        r"""<p>实例ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._SnapshotName = params.get("SnapshotName")
        self._Uuid = params.get("Uuid")
        self._Repository = params.get("Repository")
        self._Version = params.get("Version")
        self._Indices = params.get("Indices")
        self._DataStreams = params.get("DataStreams")
        self._State = params.get("State")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._DurationInMillis = params.get("DurationInMillis")
        self._TotalShards = params.get("TotalShards")
        self._FailedShards = params.get("FailedShards")
        self._SuccessfulShards = params.get("SuccessfulShards")
        if params.get("Failures") is not None:
            self._Failures = []
            for item in params.get("Failures"):
                obj = Failures()
                obj._deserialize(item)
                self._Failures.append(obj)
        self._UserBackUp = params.get("UserBackUp")
        self._EsRepositoryType = params.get("EsRepositoryType")
        self._PaasEsRepository = params.get("PaasEsRepository")
        self._UserEsRepository = params.get("UserEsRepository")
        self._StorageDuration = params.get("StorageDuration")
        self._AutoBackupInterval = params.get("AutoBackupInterval")
        self._CosRetention = params.get("CosRetention")
        self._RetainUntilDate = params.get("RetainUntilDate")
        self._RetentionGraceTime = params.get("RetentionGraceTime")
        self._IsLocked = params.get("IsLocked")
        self._RemoteCos = params.get("RemoteCos")
        self._RemoteCosRegion = params.get("RemoteCosRegion")
        self._CosEncryption = params.get("CosEncryption")
        self._KmsKey = params.get("KmsKey")
        self._StrategyName = params.get("StrategyName")
        self._MultiAz = params.get("MultiAz")
        self._MaxSnapshotPerSec = params.get("MaxSnapshotPerSec")
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StartLogstashPipelinesRequest(AbstractModel):
    r"""StartLogstashPipelines请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _PipelineIds: 管道ID列表
        :type PipelineIds: list of str
        """
        self._InstanceId = None
        self._PipelineIds = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def PipelineIds(self):
        r"""管道ID列表
        :rtype: list of str
        """
        return self._PipelineIds

    @PipelineIds.setter
    def PipelineIds(self, PipelineIds):
        self._PipelineIds = PipelineIds


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._PipelineIds = params.get("PipelineIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StartLogstashPipelinesResponse(AbstractModel):
    r"""StartLogstashPipelines返回参数结构体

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


class StopLogstashPipelinesRequest(AbstractModel):
    r"""StopLogstashPipelines请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _PipelineIds: 管道ID列表
        :type PipelineIds: list of str
        """
        self._InstanceId = None
        self._PipelineIds = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def PipelineIds(self):
        r"""管道ID列表
        :rtype: list of str
        """
        return self._PipelineIds

    @PipelineIds.setter
    def PipelineIds(self, PipelineIds):
        self._PipelineIds = PipelineIds


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._PipelineIds = params.get("PipelineIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StopLogstashPipelinesResponse(AbstractModel):
    r"""StopLogstashPipelines返回参数结构体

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


class SubTaskDetail(AbstractModel):
    r"""实例操作记录流程任务中的子任务信息（如升级检查任务中的各个检查项）

    """

    def __init__(self):
        r"""
        :param _Name: 子任务名
        :type Name: str
        :param _Result: 子任务结果
        :type Result: bool
        :param _ErrMsg: 子任务错误信息
        :type ErrMsg: str
        :param _Type: 子任务类型
        :type Type: str
        :param _Status: 子任务状态，0处理中 1成功 -1失败
        :type Status: int
        :param _FailedIndices: 升级检查失败的索引名
        :type FailedIndices: list of str
        :param _FinishTime: 子任务结束时间
        :type FinishTime: str
        :param _Level: 子任务等级，1警告 2失败
        :type Level: int
        """
        self._Name = None
        self._Result = None
        self._ErrMsg = None
        self._Type = None
        self._Status = None
        self._FailedIndices = None
        self._FinishTime = None
        self._Level = None

    @property
    def Name(self):
        r"""子任务名
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Result(self):
        r"""子任务结果
        :rtype: bool
        """
        return self._Result

    @Result.setter
    def Result(self, Result):
        self._Result = Result

    @property
    def ErrMsg(self):
        r"""子任务错误信息
        :rtype: str
        """
        return self._ErrMsg

    @ErrMsg.setter
    def ErrMsg(self, ErrMsg):
        self._ErrMsg = ErrMsg

    @property
    def Type(self):
        r"""子任务类型
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Status(self):
        r"""子任务状态，0处理中 1成功 -1失败
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailedIndices(self):
        r"""升级检查失败的索引名
        :rtype: list of str
        """
        return self._FailedIndices

    @FailedIndices.setter
    def FailedIndices(self, FailedIndices):
        self._FailedIndices = FailedIndices

    @property
    def FinishTime(self):
        r"""子任务结束时间
        :rtype: str
        """
        return self._FinishTime

    @FinishTime.setter
    def FinishTime(self, FinishTime):
        self._FinishTime = FinishTime

    @property
    def Level(self):
        r"""子任务等级，1警告 2失败
        :rtype: int
        """
        return self._Level

    @Level.setter
    def Level(self, Level):
        self._Level = Level


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Result = params.get("Result")
        self._ErrMsg = params.get("ErrMsg")
        self._Type = params.get("Type")
        self._Status = params.get("Status")
        self._FailedIndices = params.get("FailedIndices")
        self._FinishTime = params.get("FinishTime")
        self._Level = params.get("Level")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TagInfo(AbstractModel):
    r"""实例标签信息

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
        


class TaskDetail(AbstractModel):
    r"""实例操作记录中的流程任务信息

    """

    def __init__(self):
        r"""
        :param _Name: 任务名
        :type Name: str
        :param _Progress: 任务进度
        :type Progress: float
        :param _FinishTime: 任务完成时间
        :type FinishTime: str
        :param _SubTasks: 子任务
        :type SubTasks: list of SubTaskDetail
        :param _ElapsedTime: 任务花费时间
注意：此字段可能返回 null，表示取不到有效值。
        :type ElapsedTime: int
        :param _ProcessInfo: 任务进度详情
注意：此字段可能返回 null，表示取不到有效值。
        :type ProcessInfo: :class:`tencentcloud.es.v20180416.models.ProcessDetail`
        """
        self._Name = None
        self._Progress = None
        self._FinishTime = None
        self._SubTasks = None
        self._ElapsedTime = None
        self._ProcessInfo = None

    @property
    def Name(self):
        r"""任务名
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Progress(self):
        r"""任务进度
        :rtype: float
        """
        return self._Progress

    @Progress.setter
    def Progress(self, Progress):
        self._Progress = Progress

    @property
    def FinishTime(self):
        r"""任务完成时间
        :rtype: str
        """
        return self._FinishTime

    @FinishTime.setter
    def FinishTime(self, FinishTime):
        self._FinishTime = FinishTime

    @property
    def SubTasks(self):
        r"""子任务
        :rtype: list of SubTaskDetail
        """
        return self._SubTasks

    @SubTasks.setter
    def SubTasks(self, SubTasks):
        self._SubTasks = SubTasks

    @property
    def ElapsedTime(self):
        r"""任务花费时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ElapsedTime

    @ElapsedTime.setter
    def ElapsedTime(self, ElapsedTime):
        self._ElapsedTime = ElapsedTime

    @property
    def ProcessInfo(self):
        r"""任务进度详情
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.es.v20180416.models.ProcessDetail`
        """
        return self._ProcessInfo

    @ProcessInfo.setter
    def ProcessInfo(self, ProcessInfo):
        self._ProcessInfo = ProcessInfo


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Progress = params.get("Progress")
        self._FinishTime = params.get("FinishTime")
        if params.get("SubTasks") is not None:
            self._SubTasks = []
            for item in params.get("SubTasks"):
                obj = SubTaskDetail()
                obj._deserialize(item)
                self._SubTasks.append(obj)
        self._ElapsedTime = params.get("ElapsedTime")
        if params.get("ProcessInfo") is not None:
            self._ProcessInfo = ProcessDetail()
            self._ProcessInfo._deserialize(params.get("ProcessInfo"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDiagnoseSettingsRequest(AbstractModel):
    r"""UpdateDiagnoseSettings请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES实例ID
        :type InstanceId: str
        :param _Status: 0：开启智能运维；-1：关闭智能运维
        :type Status: int
        :param _CronTime: 智能运维每天定时巡检时间，时间格式为HH:00:00，例如15:00:00
        :type CronTime: str
        """
        self._InstanceId = None
        self._Status = None
        self._CronTime = None

    @property
    def InstanceId(self):
        r"""ES实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Status(self):
        r"""0：开启智能运维；-1：关闭智能运维
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CronTime(self):
        r"""智能运维每天定时巡检时间，时间格式为HH:00:00，例如15:00:00
        :rtype: str
        """
        return self._CronTime

    @CronTime.setter
    def CronTime(self, CronTime):
        self._CronTime = CronTime


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Status = params.get("Status")
        self._CronTime = params.get("CronTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDiagnoseSettingsResponse(AbstractModel):
    r"""UpdateDiagnoseSettings返回参数结构体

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


class UpdateDictionariesRequest(AbstractModel):
    r"""UpdateDictionaries请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES实例ID
        :type InstanceId: str
        :param _IkMainDicts: 安装时填IK分词主词典COS地址，删除时填词典名如test.dic
        :type IkMainDicts: list of str
        :param _IkStopwords: 安装时填IK分词停用词词典COS地址，删除时填词典名如test.dic
        :type IkStopwords: list of str
        :param _Synonym: 安装时填同义词词典COS地址，删除时填词典名如test.dic
        :type Synonym: list of str
        :param _QQDict: 安装时填QQ分词词典COS地址，删除时填词典名如test.dic
        :type QQDict: list of str
        :param _UpdateType: 0：安装；1：删除。默认值0
        :type UpdateType: int
        :param _ForceRestart: 是否强制重启集群。默认值false
        :type ForceRestart: bool
        """
        self._InstanceId = None
        self._IkMainDicts = None
        self._IkStopwords = None
        self._Synonym = None
        self._QQDict = None
        self._UpdateType = None
        self._ForceRestart = None

    @property
    def InstanceId(self):
        r"""ES实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def IkMainDicts(self):
        r"""安装时填IK分词主词典COS地址，删除时填词典名如test.dic
        :rtype: list of str
        """
        return self._IkMainDicts

    @IkMainDicts.setter
    def IkMainDicts(self, IkMainDicts):
        self._IkMainDicts = IkMainDicts

    @property
    def IkStopwords(self):
        r"""安装时填IK分词停用词词典COS地址，删除时填词典名如test.dic
        :rtype: list of str
        """
        return self._IkStopwords

    @IkStopwords.setter
    def IkStopwords(self, IkStopwords):
        self._IkStopwords = IkStopwords

    @property
    def Synonym(self):
        r"""安装时填同义词词典COS地址，删除时填词典名如test.dic
        :rtype: list of str
        """
        return self._Synonym

    @Synonym.setter
    def Synonym(self, Synonym):
        self._Synonym = Synonym

    @property
    def QQDict(self):
        r"""安装时填QQ分词词典COS地址，删除时填词典名如test.dic
        :rtype: list of str
        """
        return self._QQDict

    @QQDict.setter
    def QQDict(self, QQDict):
        self._QQDict = QQDict

    @property
    def UpdateType(self):
        r"""0：安装；1：删除。默认值0
        :rtype: int
        """
        return self._UpdateType

    @UpdateType.setter
    def UpdateType(self, UpdateType):
        self._UpdateType = UpdateType

    @property
    def ForceRestart(self):
        r"""是否强制重启集群。默认值false
        :rtype: bool
        """
        return self._ForceRestart

    @ForceRestart.setter
    def ForceRestart(self, ForceRestart):
        self._ForceRestart = ForceRestart


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._IkMainDicts = params.get("IkMainDicts")
        self._IkStopwords = params.get("IkStopwords")
        self._Synonym = params.get("Synonym")
        self._QQDict = params.get("QQDict")
        self._UpdateType = params.get("UpdateType")
        self._ForceRestart = params.get("ForceRestart")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDictionariesResponse(AbstractModel):
    r"""UpdateDictionaries返回参数结构体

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


class UpdateIndexRequest(AbstractModel):
    r"""UpdateIndex请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>ES集群ID</p>
        :type InstanceId: str
        :param _IndexType: <p>更新的索引类型。auto：自治索引；normal：普通索引</p>
        :type IndexType: str
        :param _IndexName: <p>更新的索引名</p>
        :type IndexName: str
        :param _UpdateMetaJson: <p>更新的索引元数据JSON，如mappings、settings</p>
        :type UpdateMetaJson: str
        :param _Username: <p>集群访问用户名</p>
        :type Username: str
        :param _Password: <p>集群访问密码</p>
        :type Password: str
        :param _RolloverBackingIndex: <p>是否滚动后备索引</p>
        :type RolloverBackingIndex: bool
        :param _MountIndex: <p>是否为取回完全卸载索引</p>
        :type MountIndex: bool
        :param _IndexUuid: <p>索引Uuid</p>
        :type IndexUuid: str
        :param _BackingIndexName: <p>后备索引名</p>
        :type BackingIndexName: str
        """
        self._InstanceId = None
        self._IndexType = None
        self._IndexName = None
        self._UpdateMetaJson = None
        self._Username = None
        self._Password = None
        self._RolloverBackingIndex = None
        self._MountIndex = None
        self._IndexUuid = None
        self._BackingIndexName = None

    @property
    def InstanceId(self):
        r"""<p>ES集群ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def IndexType(self):
        r"""<p>更新的索引类型。auto：自治索引；normal：普通索引</p>
        :rtype: str
        """
        return self._IndexType

    @IndexType.setter
    def IndexType(self, IndexType):
        self._IndexType = IndexType

    @property
    def IndexName(self):
        r"""<p>更新的索引名</p>
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def UpdateMetaJson(self):
        r"""<p>更新的索引元数据JSON，如mappings、settings</p>
        :rtype: str
        """
        return self._UpdateMetaJson

    @UpdateMetaJson.setter
    def UpdateMetaJson(self, UpdateMetaJson):
        self._UpdateMetaJson = UpdateMetaJson

    @property
    def Username(self):
        r"""<p>集群访问用户名</p>
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Password(self):
        r"""<p>集群访问密码</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def RolloverBackingIndex(self):
        r"""<p>是否滚动后备索引</p>
        :rtype: bool
        """
        return self._RolloverBackingIndex

    @RolloverBackingIndex.setter
    def RolloverBackingIndex(self, RolloverBackingIndex):
        self._RolloverBackingIndex = RolloverBackingIndex

    @property
    def MountIndex(self):
        r"""<p>是否为取回完全卸载索引</p>
        :rtype: bool
        """
        return self._MountIndex

    @MountIndex.setter
    def MountIndex(self, MountIndex):
        self._MountIndex = MountIndex

    @property
    def IndexUuid(self):
        r"""<p>索引Uuid</p>
        :rtype: str
        """
        return self._IndexUuid

    @IndexUuid.setter
    def IndexUuid(self, IndexUuid):
        self._IndexUuid = IndexUuid

    @property
    def BackingIndexName(self):
        r"""<p>后备索引名</p>
        :rtype: str
        """
        return self._BackingIndexName

    @BackingIndexName.setter
    def BackingIndexName(self, BackingIndexName):
        self._BackingIndexName = BackingIndexName


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._IndexType = params.get("IndexType")
        self._IndexName = params.get("IndexName")
        self._UpdateMetaJson = params.get("UpdateMetaJson")
        self._Username = params.get("Username")
        self._Password = params.get("Password")
        self._RolloverBackingIndex = params.get("RolloverBackingIndex")
        self._MountIndex = params.get("MountIndex")
        self._IndexUuid = params.get("IndexUuid")
        self._BackingIndexName = params.get("BackingIndexName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateIndexResponse(AbstractModel):
    r"""UpdateIndex返回参数结构体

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


class UpdateInstancePublicAccessRequest(AbstractModel):
    r"""UpdateInstancePublicAccess请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _InstanceName: 实例名称（1-50 个英文、汉字、数字、连接线-或下划线_）
        :type InstanceName: str
        :param _NodeNum: 已废弃请使用NodeInfoList
节点个数（2-50个）
        :type NodeNum: int
        :param _EsConfig: ES配置项（JSON格式字符串）
        :type EsConfig: str
        :param _Password: 默认用户elastic的密码（8到16位，至少包括两项（[a-z,A-Z],[0-9]和[-!@#$%&^*+=_:;,.?]的特殊符号）
        :type Password: str
        :param _EsAcl: 访问控制列表
        :type EsAcl: :class:`tencentcloud.es.v20180416.models.EsAcl`
        :param _DiskSize: 已废弃请使用NodeInfoList
磁盘大小（单位GB）
        :type DiskSize: int
        :param _NodeType: 已废弃请使用NodeInfoList
节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :type NodeType: str
        :param _MasterNodeNum: 已废弃请使用NodeInfoList
专用主节点个数（只支持3个或5个）
        :type MasterNodeNum: int
        :param _MasterNodeType: 已废弃请使用NodeInfoList
专用主节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :type MasterNodeType: str
        :param _MasterNodeDiskSize: 已废弃请使用NodeInfoList
专用主节点磁盘大小（单位GB系统默认配置为50GB,暂不支持自定义）
        :type MasterNodeDiskSize: int
        :param _ForceRestart: 更新配置时是否强制重启<li>true强制重启</li><li>false不强制重启</li>当前仅更新EsConfig时需要设置，默认值为false
        :type ForceRestart: bool
        :param _CosBackup: COS自动备份信息
        :type CosBackup: :class:`tencentcloud.es.v20180416.models.CosBackup`
        :param _NodeInfoList: 节点信息列表，可以只传递要更新的节点及其对应的规格信息。支持的操作包括<li>修改一种节点的个数</li><li>修改一种节点的节点规格及磁盘大小</li><li>增加一种节点类型（需要同时指定该节点的类型，个数，规格，磁盘等信息）</li>上述操作一次只能进行一种，且磁盘类型不支持修改
        :type NodeInfoList: list of NodeInfo
        :param _PublicAccess: 公网访问状态
        :type PublicAccess: str
        :param _EsPublicAcl: 公网访问控制列表
        :type EsPublicAcl: :class:`tencentcloud.es.v20180416.models.EsPublicAcl`
        :param _KibanaPublicAccess: Kibana公网访问状态
        :type KibanaPublicAccess: str
        :param _KibanaPrivateAccess: Kibana内网访问状态
        :type KibanaPrivateAccess: str
        :param _BasicSecurityType: ES 6.8及以上版本基础版开启或关闭用户认证
        :type BasicSecurityType: int
        :param _KibanaPrivatePort: Kibana内网端口
        :type KibanaPrivatePort: int
        :param _ScaleType: 0: 蓝绿变更方式扩容，集群不重启 （默认） 1: 磁盘解挂载扩容，集群滚动重启
        :type ScaleType: int
        :param _MultiZoneInfo: 多可用区部署
        :type MultiZoneInfo: list of ZoneDetail
        :param _SceneType: 场景化模板类型 -1：不启用 1：通用 2：日志 3：搜索
        :type SceneType: int
        :param _KibanaConfig: Kibana配置项（JSON格式字符串）
        :type KibanaConfig: str
        :param _WebNodeTypeInfo: 可视化节点配置
        :type WebNodeTypeInfo: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        :param _SwitchPrivateLink: 切换到新网络架构
        :type SwitchPrivateLink: str
        :param _EnableCerebro: 启用Cerebro
        :type EnableCerebro: bool
        :param _CerebroPublicAccess: Cerebro公网访问状态
        :type CerebroPublicAccess: str
        :param _CerebroPrivateAccess: Cerebro内网访问状态
        :type CerebroPrivateAccess: str
        :param _EsConfigSet: 新增或修改的配置组信息
        :type EsConfigSet: :class:`tencentcloud.es.v20180416.models.EsConfigSetInfo`
        :param _OperationDuration: 可维护时间段
        :type OperationDuration: :class:`tencentcloud.es.v20180416.models.OperationDurationUpdated`
        :param _KibanaAlteringPublicAccess: 是否开启Altering 外网告警输出
        :type KibanaAlteringPublicAccess: list of str
        """
        self._InstanceId = None
        self._InstanceName = None
        self._NodeNum = None
        self._EsConfig = None
        self._Password = None
        self._EsAcl = None
        self._DiskSize = None
        self._NodeType = None
        self._MasterNodeNum = None
        self._MasterNodeType = None
        self._MasterNodeDiskSize = None
        self._ForceRestart = None
        self._CosBackup = None
        self._NodeInfoList = None
        self._PublicAccess = None
        self._EsPublicAcl = None
        self._KibanaPublicAccess = None
        self._KibanaPrivateAccess = None
        self._BasicSecurityType = None
        self._KibanaPrivatePort = None
        self._ScaleType = None
        self._MultiZoneInfo = None
        self._SceneType = None
        self._KibanaConfig = None
        self._WebNodeTypeInfo = None
        self._SwitchPrivateLink = None
        self._EnableCerebro = None
        self._CerebroPublicAccess = None
        self._CerebroPrivateAccess = None
        self._EsConfigSet = None
        self._OperationDuration = None
        self._KibanaAlteringPublicAccess = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceName(self):
        r"""实例名称（1-50 个英文、汉字、数字、连接线-或下划线_）
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def NodeNum(self):
        r"""已废弃请使用NodeInfoList
节点个数（2-50个）
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def EsConfig(self):
        r"""ES配置项（JSON格式字符串）
        :rtype: str
        """
        return self._EsConfig

    @EsConfig.setter
    def EsConfig(self, EsConfig):
        self._EsConfig = EsConfig

    @property
    def Password(self):
        r"""默认用户elastic的密码（8到16位，至少包括两项（[a-z,A-Z],[0-9]和[-!@#$%&^*+=_:;,.?]的特殊符号）
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def EsAcl(self):
        r"""访问控制列表
        :rtype: :class:`tencentcloud.es.v20180416.models.EsAcl`
        """
        return self._EsAcl

    @EsAcl.setter
    def EsAcl(self, EsAcl):
        self._EsAcl = EsAcl

    @property
    def DiskSize(self):
        r"""已废弃请使用NodeInfoList
磁盘大小（单位GB）
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def NodeType(self):
        r"""已废弃请使用NodeInfoList
节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def MasterNodeNum(self):
        r"""已废弃请使用NodeInfoList
专用主节点个数（只支持3个或5个）
        :rtype: int
        """
        return self._MasterNodeNum

    @MasterNodeNum.setter
    def MasterNodeNum(self, MasterNodeNum):
        self._MasterNodeNum = MasterNodeNum

    @property
    def MasterNodeType(self):
        r"""已废弃请使用NodeInfoList
专用主节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li>
        :rtype: str
        """
        return self._MasterNodeType

    @MasterNodeType.setter
    def MasterNodeType(self, MasterNodeType):
        self._MasterNodeType = MasterNodeType

    @property
    def MasterNodeDiskSize(self):
        r"""已废弃请使用NodeInfoList
专用主节点磁盘大小（单位GB系统默认配置为50GB,暂不支持自定义）
        :rtype: int
        """
        return self._MasterNodeDiskSize

    @MasterNodeDiskSize.setter
    def MasterNodeDiskSize(self, MasterNodeDiskSize):
        self._MasterNodeDiskSize = MasterNodeDiskSize

    @property
    def ForceRestart(self):
        r"""更新配置时是否强制重启<li>true强制重启</li><li>false不强制重启</li>当前仅更新EsConfig时需要设置，默认值为false
        :rtype: bool
        """
        return self._ForceRestart

    @ForceRestart.setter
    def ForceRestart(self, ForceRestart):
        self._ForceRestart = ForceRestart

    @property
    def CosBackup(self):
        r"""COS自动备份信息
        :rtype: :class:`tencentcloud.es.v20180416.models.CosBackup`
        """
        return self._CosBackup

    @CosBackup.setter
    def CosBackup(self, CosBackup):
        self._CosBackup = CosBackup

    @property
    def NodeInfoList(self):
        r"""节点信息列表，可以只传递要更新的节点及其对应的规格信息。支持的操作包括<li>修改一种节点的个数</li><li>修改一种节点的节点规格及磁盘大小</li><li>增加一种节点类型（需要同时指定该节点的类型，个数，规格，磁盘等信息）</li>上述操作一次只能进行一种，且磁盘类型不支持修改
        :rtype: list of NodeInfo
        """
        return self._NodeInfoList

    @NodeInfoList.setter
    def NodeInfoList(self, NodeInfoList):
        self._NodeInfoList = NodeInfoList

    @property
    def PublicAccess(self):
        r"""公网访问状态
        :rtype: str
        """
        return self._PublicAccess

    @PublicAccess.setter
    def PublicAccess(self, PublicAccess):
        self._PublicAccess = PublicAccess

    @property
    def EsPublicAcl(self):
        r"""公网访问控制列表
        :rtype: :class:`tencentcloud.es.v20180416.models.EsPublicAcl`
        """
        return self._EsPublicAcl

    @EsPublicAcl.setter
    def EsPublicAcl(self, EsPublicAcl):
        self._EsPublicAcl = EsPublicAcl

    @property
    def KibanaPublicAccess(self):
        r"""Kibana公网访问状态
        :rtype: str
        """
        return self._KibanaPublicAccess

    @KibanaPublicAccess.setter
    def KibanaPublicAccess(self, KibanaPublicAccess):
        self._KibanaPublicAccess = KibanaPublicAccess

    @property
    def KibanaPrivateAccess(self):
        r"""Kibana内网访问状态
        :rtype: str
        """
        return self._KibanaPrivateAccess

    @KibanaPrivateAccess.setter
    def KibanaPrivateAccess(self, KibanaPrivateAccess):
        self._KibanaPrivateAccess = KibanaPrivateAccess

    @property
    def BasicSecurityType(self):
        r"""ES 6.8及以上版本基础版开启或关闭用户认证
        :rtype: int
        """
        return self._BasicSecurityType

    @BasicSecurityType.setter
    def BasicSecurityType(self, BasicSecurityType):
        self._BasicSecurityType = BasicSecurityType

    @property
    def KibanaPrivatePort(self):
        r"""Kibana内网端口
        :rtype: int
        """
        return self._KibanaPrivatePort

    @KibanaPrivatePort.setter
    def KibanaPrivatePort(self, KibanaPrivatePort):
        self._KibanaPrivatePort = KibanaPrivatePort

    @property
    def ScaleType(self):
        r"""0: 蓝绿变更方式扩容，集群不重启 （默认） 1: 磁盘解挂载扩容，集群滚动重启
        :rtype: int
        """
        return self._ScaleType

    @ScaleType.setter
    def ScaleType(self, ScaleType):
        self._ScaleType = ScaleType

    @property
    def MultiZoneInfo(self):
        r"""多可用区部署
        :rtype: list of ZoneDetail
        """
        return self._MultiZoneInfo

    @MultiZoneInfo.setter
    def MultiZoneInfo(self, MultiZoneInfo):
        self._MultiZoneInfo = MultiZoneInfo

    @property
    def SceneType(self):
        r"""场景化模板类型 -1：不启用 1：通用 2：日志 3：搜索
        :rtype: int
        """
        return self._SceneType

    @SceneType.setter
    def SceneType(self, SceneType):
        self._SceneType = SceneType

    @property
    def KibanaConfig(self):
        r"""Kibana配置项（JSON格式字符串）
        :rtype: str
        """
        return self._KibanaConfig

    @KibanaConfig.setter
    def KibanaConfig(self, KibanaConfig):
        self._KibanaConfig = KibanaConfig

    @property
    def WebNodeTypeInfo(self):
        r"""可视化节点配置
        :rtype: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        """
        return self._WebNodeTypeInfo

    @WebNodeTypeInfo.setter
    def WebNodeTypeInfo(self, WebNodeTypeInfo):
        self._WebNodeTypeInfo = WebNodeTypeInfo

    @property
    def SwitchPrivateLink(self):
        r"""切换到新网络架构
        :rtype: str
        """
        return self._SwitchPrivateLink

    @SwitchPrivateLink.setter
    def SwitchPrivateLink(self, SwitchPrivateLink):
        self._SwitchPrivateLink = SwitchPrivateLink

    @property
    def EnableCerebro(self):
        r"""启用Cerebro
        :rtype: bool
        """
        return self._EnableCerebro

    @EnableCerebro.setter
    def EnableCerebro(self, EnableCerebro):
        self._EnableCerebro = EnableCerebro

    @property
    def CerebroPublicAccess(self):
        r"""Cerebro公网访问状态
        :rtype: str
        """
        return self._CerebroPublicAccess

    @CerebroPublicAccess.setter
    def CerebroPublicAccess(self, CerebroPublicAccess):
        self._CerebroPublicAccess = CerebroPublicAccess

    @property
    def CerebroPrivateAccess(self):
        r"""Cerebro内网访问状态
        :rtype: str
        """
        return self._CerebroPrivateAccess

    @CerebroPrivateAccess.setter
    def CerebroPrivateAccess(self, CerebroPrivateAccess):
        self._CerebroPrivateAccess = CerebroPrivateAccess

    @property
    def EsConfigSet(self):
        r"""新增或修改的配置组信息
        :rtype: :class:`tencentcloud.es.v20180416.models.EsConfigSetInfo`
        """
        return self._EsConfigSet

    @EsConfigSet.setter
    def EsConfigSet(self, EsConfigSet):
        self._EsConfigSet = EsConfigSet

    @property
    def OperationDuration(self):
        r"""可维护时间段
        :rtype: :class:`tencentcloud.es.v20180416.models.OperationDurationUpdated`
        """
        return self._OperationDuration

    @OperationDuration.setter
    def OperationDuration(self, OperationDuration):
        self._OperationDuration = OperationDuration

    @property
    def KibanaAlteringPublicAccess(self):
        r"""是否开启Altering 外网告警输出
        :rtype: list of str
        """
        return self._KibanaAlteringPublicAccess

    @KibanaAlteringPublicAccess.setter
    def KibanaAlteringPublicAccess(self, KibanaAlteringPublicAccess):
        self._KibanaAlteringPublicAccess = KibanaAlteringPublicAccess


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._NodeNum = params.get("NodeNum")
        self._EsConfig = params.get("EsConfig")
        self._Password = params.get("Password")
        if params.get("EsAcl") is not None:
            self._EsAcl = EsAcl()
            self._EsAcl._deserialize(params.get("EsAcl"))
        self._DiskSize = params.get("DiskSize")
        self._NodeType = params.get("NodeType")
        self._MasterNodeNum = params.get("MasterNodeNum")
        self._MasterNodeType = params.get("MasterNodeType")
        self._MasterNodeDiskSize = params.get("MasterNodeDiskSize")
        self._ForceRestart = params.get("ForceRestart")
        if params.get("CosBackup") is not None:
            self._CosBackup = CosBackup()
            self._CosBackup._deserialize(params.get("CosBackup"))
        if params.get("NodeInfoList") is not None:
            self._NodeInfoList = []
            for item in params.get("NodeInfoList"):
                obj = NodeInfo()
                obj._deserialize(item)
                self._NodeInfoList.append(obj)
        self._PublicAccess = params.get("PublicAccess")
        if params.get("EsPublicAcl") is not None:
            self._EsPublicAcl = EsPublicAcl()
            self._EsPublicAcl._deserialize(params.get("EsPublicAcl"))
        self._KibanaPublicAccess = params.get("KibanaPublicAccess")
        self._KibanaPrivateAccess = params.get("KibanaPrivateAccess")
        self._BasicSecurityType = params.get("BasicSecurityType")
        self._KibanaPrivatePort = params.get("KibanaPrivatePort")
        self._ScaleType = params.get("ScaleType")
        if params.get("MultiZoneInfo") is not None:
            self._MultiZoneInfo = []
            for item in params.get("MultiZoneInfo"):
                obj = ZoneDetail()
                obj._deserialize(item)
                self._MultiZoneInfo.append(obj)
        self._SceneType = params.get("SceneType")
        self._KibanaConfig = params.get("KibanaConfig")
        if params.get("WebNodeTypeInfo") is not None:
            self._WebNodeTypeInfo = WebNodeTypeInfo()
            self._WebNodeTypeInfo._deserialize(params.get("WebNodeTypeInfo"))
        self._SwitchPrivateLink = params.get("SwitchPrivateLink")
        self._EnableCerebro = params.get("EnableCerebro")
        self._CerebroPublicAccess = params.get("CerebroPublicAccess")
        self._CerebroPrivateAccess = params.get("CerebroPrivateAccess")
        if params.get("EsConfigSet") is not None:
            self._EsConfigSet = EsConfigSetInfo()
            self._EsConfigSet._deserialize(params.get("EsConfigSet"))
        if params.get("OperationDuration") is not None:
            self._OperationDuration = OperationDurationUpdated()
            self._OperationDuration._deserialize(params.get("OperationDuration"))
        self._KibanaAlteringPublicAccess = params.get("KibanaAlteringPublicAccess")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateInstancePublicAccessResponse(AbstractModel):
    r"""UpdateInstancePublicAccess返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DealName: 订单号
注意：此字段可能返回 null，表示取不到有效值。
        :type DealName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DealName = None
        self._RequestId = None

    @property
    def DealName(self):
        r"""订单号
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DealName

    @DealName.setter
    def DealName(self, DealName):
        self._DealName = DealName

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
        self._DealName = params.get("DealName")
        self._RequestId = params.get("RequestId")


class UpdateInstanceRequest(AbstractModel):
    r"""UpdateInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _InstanceName: <p>实例名称（1-50 个英文、汉字、数字、连接线-或下划线_）</p>
        :type InstanceName: str
        :param _NodeNum: <p>已废弃请使用NodeInfoList<br>节点个数（2-50个）</p>
        :type NodeNum: int
        :param _EsConfig: <p>ES配置项（JSON格式字符串）</p>
        :type EsConfig: str
        :param _Password: <p>默认用户elastic的密码（8到16位，至少包括两项（[a-z,A-Z],[0-9]和[-!@#$%&amp;^*+=_:;,.?]的特殊符号）</p>
        :type Password: str
        :param _EsAcl: <p>可视化组件（Kibana、Cerebro）的公网访问策略</p>
        :type EsAcl: :class:`tencentcloud.es.v20180416.models.EsAcl`
        :param _DiskSize: <p>已废弃请使用NodeInfoList<br>磁盘大小（单位GB）</p>
        :type DiskSize: int
        :param _NodeType: <p>已废弃请使用NodeInfoList<br>节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :type NodeType: str
        :param _MasterNodeNum: <p>已废弃请使用NodeInfoList<br>专用主节点个数（只支持3个或5个）</p>
        :type MasterNodeNum: int
        :param _MasterNodeType: <p>已废弃请使用NodeInfoList<br>专用主节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :type MasterNodeType: str
        :param _MasterNodeDiskSize: <p>已废弃请使用NodeInfoList<br>专用主节点磁盘大小（单位GB系统默认配置为50GB,暂不支持自定义）</p>
        :type MasterNodeDiskSize: int
        :param _ForceRestart: <p>更新配置时是否强制重启<li>true强制重启</li><li>false不强制重启</li>当前仅更新EsConfig时需要设置，默认值为false</p>
        :type ForceRestart: bool
        :param _CosBackup: <p>COS自动备份信息</p>
        :type CosBackup: :class:`tencentcloud.es.v20180416.models.CosBackup`
        :param _NodeInfoList: <p>节点信息列表，可以只传递要更新的节点及其对应的规格信息。支持的操作包括<li>修改一种节点的个数</li><li>修改一种节点的节点规格及磁盘大小</li><li>增加一种节点类型（需要同时指定该节点的类型，个数，规格，磁盘等信息）</li>上述操作一次只能进行一种，且磁盘类型不支持修改</p>
        :type NodeInfoList: list of NodeInfo
        :param _PublicAccess: <p>ES集群公网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :type PublicAccess: str
        :param _EsPublicAcl: <p>公网访问控制列表</p>
        :type EsPublicAcl: :class:`tencentcloud.es.v20180416.models.EsPublicAcl`
        :param _KibanaPublicAccess: <p>Kibana公网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :type KibanaPublicAccess: str
        :param _KibanaPrivateAccess: <p>Kibana内网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :type KibanaPrivateAccess: str
        :param _BasicSecurityType: <p>ES 6.8及以上版本基础版开启或关闭用户认证</p>
        :type BasicSecurityType: int
        :param _KibanaPrivatePort: <p>Kibana内网端口</p>
        :type KibanaPrivatePort: int
        :param _ScaleType: <p>0: 蓝绿变更方式扩容，集群不重启 （默认） 1: 磁盘解挂载扩容，集群滚动重启</p>
        :type ScaleType: int
        :param _MultiZoneInfo: <p>多可用区部署</p>
        :type MultiZoneInfo: list of ZoneDetail
        :param _SceneType: <p>场景化模板类型 -1：不启用 1：通用 2：日志 3：搜索</p>
        :type SceneType: int
        :param _KibanaConfig: <p>Kibana配置项（JSON格式字符串）</p>
        :type KibanaConfig: str
        :param _WebNodeTypeInfo: <p>可视化节点配置</p>
        :type WebNodeTypeInfo: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        :param _SwitchPrivateLink: <p>切换到新网络架构</p>
        :type SwitchPrivateLink: str
        :param _EnableCerebro: <p>启用Cerebro</p>
        :type EnableCerebro: bool
        :param _CerebroPublicAccess: <p>Cerebro公网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :type CerebroPublicAccess: str
        :param _CerebroPrivateAccess: <p>Cerebro内网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :type CerebroPrivateAccess: str
        :param _EsConfigSet: <p>新增或修改的配置组信息</p>
        :type EsConfigSet: :class:`tencentcloud.es.v20180416.models.EsConfigSetInfo`
        :param _OperationDuration: <p>可维护时间段</p>
        :type OperationDuration: :class:`tencentcloud.es.v20180416.models.OperationDurationUpdated`
        :param _KibanaAlteringPublicAccess: <p>是否开启Alerting 外网告警输出：<br>OPEN 开启<br>CLOSE 关闭</p>
        :type KibanaAlteringPublicAccess: str
        :param _KibanaPrivateDomain: <p>kibana内网自定义域名</p>
        :type KibanaPrivateDomain: str
        :param _CerebroPrivateDomain: <p>cerebro内网自定义域名</p>
        :type CerebroPrivateDomain: str
        :param _Protocol: <p>变更为https集群，默认是http</p>
        :type Protocol: str
        :param _OutboundPublicAcls: <p>节点出站访问详细信息</p>
        :type OutboundPublicAcls: list of OutboundPublicAcl
        :param _OutboundPublicAccess: <p>节点出站访问操作<br>OPEN 开启<br>CLOSE 关闭</p>
        :type OutboundPublicAccess: str
        :param _CvmDelayOnlineTime: <p>cvm延迟上架参数</p>
        :type CvmDelayOnlineTime: int
        :param _ShardAllocationConcurrents: <p>分片迁移并发数</p>
        :type ShardAllocationConcurrents: int
        :param _ShardAllocationBytes: <p>分片迁移并发速度</p>
        :type ShardAllocationBytes: int
        :param _ReadWriteMode: <p>读写分离模式：-1-不开启，1-本地读写分离，2-远端读写分离</p>
        :type ReadWriteMode: int
        :param _EnableScheduleRecoverGroup: <p>是否开启置放群组异步任务</p>
        :type EnableScheduleRecoverGroup: bool
        :param _EnableScheduleOperationDuration: <p>置放群组异步任务可维护时间段</p>
        :type EnableScheduleOperationDuration: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        :param _EnableDestroyProtection: <p>开启集群保护：OPEN-开启，CLOSE-关闭</p>
        :type EnableDestroyProtection: str
        :param _AutoScaleDiskInfoList: <p>自动扩盘参数</p>
        :type AutoScaleDiskInfoList: list of AutoScaleDiskInfo
        :param _AutoScaleDiskDeleteNodeTypeList: <p>自动扩盘删除参数</p>
        :type AutoScaleDiskDeleteNodeTypeList: list of str
        :param _OtherConfig: <p>其他附加配置，jvm或者yml</p>
        :type OtherConfig: :class:`tencentcloud.es.v20180416.models.OtherConfig`
        :param _WaitGreen: <p>滚动升降配时是否等待集群恢复Green再滚动下一个节点</p>
        :type WaitGreen: str
        """
        self._InstanceId = None
        self._InstanceName = None
        self._NodeNum = None
        self._EsConfig = None
        self._Password = None
        self._EsAcl = None
        self._DiskSize = None
        self._NodeType = None
        self._MasterNodeNum = None
        self._MasterNodeType = None
        self._MasterNodeDiskSize = None
        self._ForceRestart = None
        self._CosBackup = None
        self._NodeInfoList = None
        self._PublicAccess = None
        self._EsPublicAcl = None
        self._KibanaPublicAccess = None
        self._KibanaPrivateAccess = None
        self._BasicSecurityType = None
        self._KibanaPrivatePort = None
        self._ScaleType = None
        self._MultiZoneInfo = None
        self._SceneType = None
        self._KibanaConfig = None
        self._WebNodeTypeInfo = None
        self._SwitchPrivateLink = None
        self._EnableCerebro = None
        self._CerebroPublicAccess = None
        self._CerebroPrivateAccess = None
        self._EsConfigSet = None
        self._OperationDuration = None
        self._KibanaAlteringPublicAccess = None
        self._KibanaPrivateDomain = None
        self._CerebroPrivateDomain = None
        self._Protocol = None
        self._OutboundPublicAcls = None
        self._OutboundPublicAccess = None
        self._CvmDelayOnlineTime = None
        self._ShardAllocationConcurrents = None
        self._ShardAllocationBytes = None
        self._ReadWriteMode = None
        self._EnableScheduleRecoverGroup = None
        self._EnableScheduleOperationDuration = None
        self._EnableDestroyProtection = None
        self._AutoScaleDiskInfoList = None
        self._AutoScaleDiskDeleteNodeTypeList = None
        self._OtherConfig = None
        self._WaitGreen = None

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
    def InstanceName(self):
        r"""<p>实例名称（1-50 个英文、汉字、数字、连接线-或下划线_）</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def NodeNum(self):
        r"""<p>已废弃请使用NodeInfoList<br>节点个数（2-50个）</p>
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def EsConfig(self):
        r"""<p>ES配置项（JSON格式字符串）</p>
        :rtype: str
        """
        return self._EsConfig

    @EsConfig.setter
    def EsConfig(self, EsConfig):
        self._EsConfig = EsConfig

    @property
    def Password(self):
        r"""<p>默认用户elastic的密码（8到16位，至少包括两项（[a-z,A-Z],[0-9]和[-!@#$%&amp;^*+=_:;,.?]的特殊符号）</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def EsAcl(self):
        r"""<p>可视化组件（Kibana、Cerebro）的公网访问策略</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.EsAcl`
        """
        return self._EsAcl

    @EsAcl.setter
    def EsAcl(self, EsAcl):
        self._EsAcl = EsAcl

    @property
    def DiskSize(self):
        r"""<p>已废弃请使用NodeInfoList<br>磁盘大小（单位GB）</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def NodeType(self):
        r"""<p>已废弃请使用NodeInfoList<br>节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def MasterNodeNum(self):
        r"""<p>已废弃请使用NodeInfoList<br>专用主节点个数（只支持3个或5个）</p>
        :rtype: int
        """
        return self._MasterNodeNum

    @MasterNodeNum.setter
    def MasterNodeNum(self, MasterNodeNum):
        self._MasterNodeNum = MasterNodeNum

    @property
    def MasterNodeType(self):
        r"""<p>已废弃请使用NodeInfoList<br>专用主节点规格<li>ES.S1.SMALL2：1核2G</li><li>ES.S1.MEDIUM4：2核4G</li><li>ES.S1.MEDIUM8：2核8G</li><li>ES.S1.LARGE16：4核16G</li><li>ES.S1.2XLARGE32：8核32G</li><li>ES.S1.4XLARGE32：16核32G</li><li>ES.S1.4XLARGE64：16核64G</li></p>
        :rtype: str
        """
        return self._MasterNodeType

    @MasterNodeType.setter
    def MasterNodeType(self, MasterNodeType):
        self._MasterNodeType = MasterNodeType

    @property
    def MasterNodeDiskSize(self):
        r"""<p>已废弃请使用NodeInfoList<br>专用主节点磁盘大小（单位GB系统默认配置为50GB,暂不支持自定义）</p>
        :rtype: int
        """
        return self._MasterNodeDiskSize

    @MasterNodeDiskSize.setter
    def MasterNodeDiskSize(self, MasterNodeDiskSize):
        self._MasterNodeDiskSize = MasterNodeDiskSize

    @property
    def ForceRestart(self):
        r"""<p>更新配置时是否强制重启<li>true强制重启</li><li>false不强制重启</li>当前仅更新EsConfig时需要设置，默认值为false</p>
        :rtype: bool
        """
        return self._ForceRestart

    @ForceRestart.setter
    def ForceRestart(self, ForceRestart):
        self._ForceRestart = ForceRestart

    @property
    def CosBackup(self):
        r"""<p>COS自动备份信息</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.CosBackup`
        """
        return self._CosBackup

    @CosBackup.setter
    def CosBackup(self, CosBackup):
        self._CosBackup = CosBackup

    @property
    def NodeInfoList(self):
        r"""<p>节点信息列表，可以只传递要更新的节点及其对应的规格信息。支持的操作包括<li>修改一种节点的个数</li><li>修改一种节点的节点规格及磁盘大小</li><li>增加一种节点类型（需要同时指定该节点的类型，个数，规格，磁盘等信息）</li>上述操作一次只能进行一种，且磁盘类型不支持修改</p>
        :rtype: list of NodeInfo
        """
        return self._NodeInfoList

    @NodeInfoList.setter
    def NodeInfoList(self, NodeInfoList):
        self._NodeInfoList = NodeInfoList

    @property
    def PublicAccess(self):
        r"""<p>ES集群公网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :rtype: str
        """
        return self._PublicAccess

    @PublicAccess.setter
    def PublicAccess(self, PublicAccess):
        self._PublicAccess = PublicAccess

    @property
    def EsPublicAcl(self):
        r"""<p>公网访问控制列表</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.EsPublicAcl`
        """
        return self._EsPublicAcl

    @EsPublicAcl.setter
    def EsPublicAcl(self, EsPublicAcl):
        self._EsPublicAcl = EsPublicAcl

    @property
    def KibanaPublicAccess(self):
        r"""<p>Kibana公网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :rtype: str
        """
        return self._KibanaPublicAccess

    @KibanaPublicAccess.setter
    def KibanaPublicAccess(self, KibanaPublicAccess):
        self._KibanaPublicAccess = KibanaPublicAccess

    @property
    def KibanaPrivateAccess(self):
        r"""<p>Kibana内网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :rtype: str
        """
        return self._KibanaPrivateAccess

    @KibanaPrivateAccess.setter
    def KibanaPrivateAccess(self, KibanaPrivateAccess):
        self._KibanaPrivateAccess = KibanaPrivateAccess

    @property
    def BasicSecurityType(self):
        r"""<p>ES 6.8及以上版本基础版开启或关闭用户认证</p>
        :rtype: int
        """
        return self._BasicSecurityType

    @BasicSecurityType.setter
    def BasicSecurityType(self, BasicSecurityType):
        self._BasicSecurityType = BasicSecurityType

    @property
    def KibanaPrivatePort(self):
        r"""<p>Kibana内网端口</p>
        :rtype: int
        """
        return self._KibanaPrivatePort

    @KibanaPrivatePort.setter
    def KibanaPrivatePort(self, KibanaPrivatePort):
        self._KibanaPrivatePort = KibanaPrivatePort

    @property
    def ScaleType(self):
        r"""<p>0: 蓝绿变更方式扩容，集群不重启 （默认） 1: 磁盘解挂载扩容，集群滚动重启</p>
        :rtype: int
        """
        return self._ScaleType

    @ScaleType.setter
    def ScaleType(self, ScaleType):
        self._ScaleType = ScaleType

    @property
    def MultiZoneInfo(self):
        r"""<p>多可用区部署</p>
        :rtype: list of ZoneDetail
        """
        return self._MultiZoneInfo

    @MultiZoneInfo.setter
    def MultiZoneInfo(self, MultiZoneInfo):
        self._MultiZoneInfo = MultiZoneInfo

    @property
    def SceneType(self):
        r"""<p>场景化模板类型 -1：不启用 1：通用 2：日志 3：搜索</p>
        :rtype: int
        """
        return self._SceneType

    @SceneType.setter
    def SceneType(self, SceneType):
        self._SceneType = SceneType

    @property
    def KibanaConfig(self):
        r"""<p>Kibana配置项（JSON格式字符串）</p>
        :rtype: str
        """
        return self._KibanaConfig

    @KibanaConfig.setter
    def KibanaConfig(self, KibanaConfig):
        self._KibanaConfig = KibanaConfig

    @property
    def WebNodeTypeInfo(self):
        r"""<p>可视化节点配置</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.WebNodeTypeInfo`
        """
        return self._WebNodeTypeInfo

    @WebNodeTypeInfo.setter
    def WebNodeTypeInfo(self, WebNodeTypeInfo):
        self._WebNodeTypeInfo = WebNodeTypeInfo

    @property
    def SwitchPrivateLink(self):
        r"""<p>切换到新网络架构</p>
        :rtype: str
        """
        return self._SwitchPrivateLink

    @SwitchPrivateLink.setter
    def SwitchPrivateLink(self, SwitchPrivateLink):
        self._SwitchPrivateLink = SwitchPrivateLink

    @property
    def EnableCerebro(self):
        r"""<p>启用Cerebro</p>
        :rtype: bool
        """
        return self._EnableCerebro

    @EnableCerebro.setter
    def EnableCerebro(self, EnableCerebro):
        self._EnableCerebro = EnableCerebro

    @property
    def CerebroPublicAccess(self):
        r"""<p>Cerebro公网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :rtype: str
        """
        return self._CerebroPublicAccess

    @CerebroPublicAccess.setter
    def CerebroPublicAccess(self, CerebroPublicAccess):
        self._CerebroPublicAccess = CerebroPublicAccess

    @property
    def CerebroPrivateAccess(self):
        r"""<p>Cerebro内网访问状态<br>OPEN 开启<br>CLOSE 关闭</p>
        :rtype: str
        """
        return self._CerebroPrivateAccess

    @CerebroPrivateAccess.setter
    def CerebroPrivateAccess(self, CerebroPrivateAccess):
        self._CerebroPrivateAccess = CerebroPrivateAccess

    @property
    def EsConfigSet(self):
        r"""<p>新增或修改的配置组信息</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.EsConfigSetInfo`
        """
        return self._EsConfigSet

    @EsConfigSet.setter
    def EsConfigSet(self, EsConfigSet):
        self._EsConfigSet = EsConfigSet

    @property
    def OperationDuration(self):
        r"""<p>可维护时间段</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.OperationDurationUpdated`
        """
        return self._OperationDuration

    @OperationDuration.setter
    def OperationDuration(self, OperationDuration):
        self._OperationDuration = OperationDuration

    @property
    def KibanaAlteringPublicAccess(self):
        r"""<p>是否开启Alerting 外网告警输出：<br>OPEN 开启<br>CLOSE 关闭</p>
        :rtype: str
        """
        return self._KibanaAlteringPublicAccess

    @KibanaAlteringPublicAccess.setter
    def KibanaAlteringPublicAccess(self, KibanaAlteringPublicAccess):
        self._KibanaAlteringPublicAccess = KibanaAlteringPublicAccess

    @property
    def KibanaPrivateDomain(self):
        r"""<p>kibana内网自定义域名</p>
        :rtype: str
        """
        return self._KibanaPrivateDomain

    @KibanaPrivateDomain.setter
    def KibanaPrivateDomain(self, KibanaPrivateDomain):
        self._KibanaPrivateDomain = KibanaPrivateDomain

    @property
    def CerebroPrivateDomain(self):
        r"""<p>cerebro内网自定义域名</p>
        :rtype: str
        """
        return self._CerebroPrivateDomain

    @CerebroPrivateDomain.setter
    def CerebroPrivateDomain(self, CerebroPrivateDomain):
        self._CerebroPrivateDomain = CerebroPrivateDomain

    @property
    def Protocol(self):
        r"""<p>变更为https集群，默认是http</p>
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def OutboundPublicAcls(self):
        r"""<p>节点出站访问详细信息</p>
        :rtype: list of OutboundPublicAcl
        """
        return self._OutboundPublicAcls

    @OutboundPublicAcls.setter
    def OutboundPublicAcls(self, OutboundPublicAcls):
        self._OutboundPublicAcls = OutboundPublicAcls

    @property
    def OutboundPublicAccess(self):
        r"""<p>节点出站访问操作<br>OPEN 开启<br>CLOSE 关闭</p>
        :rtype: str
        """
        return self._OutboundPublicAccess

    @OutboundPublicAccess.setter
    def OutboundPublicAccess(self, OutboundPublicAccess):
        self._OutboundPublicAccess = OutboundPublicAccess

    @property
    def CvmDelayOnlineTime(self):
        r"""<p>cvm延迟上架参数</p>
        :rtype: int
        """
        return self._CvmDelayOnlineTime

    @CvmDelayOnlineTime.setter
    def CvmDelayOnlineTime(self, CvmDelayOnlineTime):
        self._CvmDelayOnlineTime = CvmDelayOnlineTime

    @property
    def ShardAllocationConcurrents(self):
        r"""<p>分片迁移并发数</p>
        :rtype: int
        """
        return self._ShardAllocationConcurrents

    @ShardAllocationConcurrents.setter
    def ShardAllocationConcurrents(self, ShardAllocationConcurrents):
        self._ShardAllocationConcurrents = ShardAllocationConcurrents

    @property
    def ShardAllocationBytes(self):
        r"""<p>分片迁移并发速度</p>
        :rtype: int
        """
        return self._ShardAllocationBytes

    @ShardAllocationBytes.setter
    def ShardAllocationBytes(self, ShardAllocationBytes):
        self._ShardAllocationBytes = ShardAllocationBytes

    @property
    def ReadWriteMode(self):
        r"""<p>读写分离模式：-1-不开启，1-本地读写分离，2-远端读写分离</p>
        :rtype: int
        """
        return self._ReadWriteMode

    @ReadWriteMode.setter
    def ReadWriteMode(self, ReadWriteMode):
        self._ReadWriteMode = ReadWriteMode

    @property
    def EnableScheduleRecoverGroup(self):
        r"""<p>是否开启置放群组异步任务</p>
        :rtype: bool
        """
        return self._EnableScheduleRecoverGroup

    @EnableScheduleRecoverGroup.setter
    def EnableScheduleRecoverGroup(self, EnableScheduleRecoverGroup):
        self._EnableScheduleRecoverGroup = EnableScheduleRecoverGroup

    @property
    def EnableScheduleOperationDuration(self):
        r"""<p>置放群组异步任务可维护时间段</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        """
        return self._EnableScheduleOperationDuration

    @EnableScheduleOperationDuration.setter
    def EnableScheduleOperationDuration(self, EnableScheduleOperationDuration):
        self._EnableScheduleOperationDuration = EnableScheduleOperationDuration

    @property
    def EnableDestroyProtection(self):
        r"""<p>开启集群保护：OPEN-开启，CLOSE-关闭</p>
        :rtype: str
        """
        return self._EnableDestroyProtection

    @EnableDestroyProtection.setter
    def EnableDestroyProtection(self, EnableDestroyProtection):
        self._EnableDestroyProtection = EnableDestroyProtection

    @property
    def AutoScaleDiskInfoList(self):
        r"""<p>自动扩盘参数</p>
        :rtype: list of AutoScaleDiskInfo
        """
        return self._AutoScaleDiskInfoList

    @AutoScaleDiskInfoList.setter
    def AutoScaleDiskInfoList(self, AutoScaleDiskInfoList):
        self._AutoScaleDiskInfoList = AutoScaleDiskInfoList

    @property
    def AutoScaleDiskDeleteNodeTypeList(self):
        r"""<p>自动扩盘删除参数</p>
        :rtype: list of str
        """
        return self._AutoScaleDiskDeleteNodeTypeList

    @AutoScaleDiskDeleteNodeTypeList.setter
    def AutoScaleDiskDeleteNodeTypeList(self, AutoScaleDiskDeleteNodeTypeList):
        self._AutoScaleDiskDeleteNodeTypeList = AutoScaleDiskDeleteNodeTypeList

    @property
    def OtherConfig(self):
        r"""<p>其他附加配置，jvm或者yml</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.OtherConfig`
        """
        return self._OtherConfig

    @OtherConfig.setter
    def OtherConfig(self, OtherConfig):
        self._OtherConfig = OtherConfig

    @property
    def WaitGreen(self):
        r"""<p>滚动升降配时是否等待集群恢复Green再滚动下一个节点</p>
        :rtype: str
        """
        return self._WaitGreen

    @WaitGreen.setter
    def WaitGreen(self, WaitGreen):
        self._WaitGreen = WaitGreen


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._NodeNum = params.get("NodeNum")
        self._EsConfig = params.get("EsConfig")
        self._Password = params.get("Password")
        if params.get("EsAcl") is not None:
            self._EsAcl = EsAcl()
            self._EsAcl._deserialize(params.get("EsAcl"))
        self._DiskSize = params.get("DiskSize")
        self._NodeType = params.get("NodeType")
        self._MasterNodeNum = params.get("MasterNodeNum")
        self._MasterNodeType = params.get("MasterNodeType")
        self._MasterNodeDiskSize = params.get("MasterNodeDiskSize")
        self._ForceRestart = params.get("ForceRestart")
        if params.get("CosBackup") is not None:
            self._CosBackup = CosBackup()
            self._CosBackup._deserialize(params.get("CosBackup"))
        if params.get("NodeInfoList") is not None:
            self._NodeInfoList = []
            for item in params.get("NodeInfoList"):
                obj = NodeInfo()
                obj._deserialize(item)
                self._NodeInfoList.append(obj)
        self._PublicAccess = params.get("PublicAccess")
        if params.get("EsPublicAcl") is not None:
            self._EsPublicAcl = EsPublicAcl()
            self._EsPublicAcl._deserialize(params.get("EsPublicAcl"))
        self._KibanaPublicAccess = params.get("KibanaPublicAccess")
        self._KibanaPrivateAccess = params.get("KibanaPrivateAccess")
        self._BasicSecurityType = params.get("BasicSecurityType")
        self._KibanaPrivatePort = params.get("KibanaPrivatePort")
        self._ScaleType = params.get("ScaleType")
        if params.get("MultiZoneInfo") is not None:
            self._MultiZoneInfo = []
            for item in params.get("MultiZoneInfo"):
                obj = ZoneDetail()
                obj._deserialize(item)
                self._MultiZoneInfo.append(obj)
        self._SceneType = params.get("SceneType")
        self._KibanaConfig = params.get("KibanaConfig")
        if params.get("WebNodeTypeInfo") is not None:
            self._WebNodeTypeInfo = WebNodeTypeInfo()
            self._WebNodeTypeInfo._deserialize(params.get("WebNodeTypeInfo"))
        self._SwitchPrivateLink = params.get("SwitchPrivateLink")
        self._EnableCerebro = params.get("EnableCerebro")
        self._CerebroPublicAccess = params.get("CerebroPublicAccess")
        self._CerebroPrivateAccess = params.get("CerebroPrivateAccess")
        if params.get("EsConfigSet") is not None:
            self._EsConfigSet = EsConfigSetInfo()
            self._EsConfigSet._deserialize(params.get("EsConfigSet"))
        if params.get("OperationDuration") is not None:
            self._OperationDuration = OperationDurationUpdated()
            self._OperationDuration._deserialize(params.get("OperationDuration"))
        self._KibanaAlteringPublicAccess = params.get("KibanaAlteringPublicAccess")
        self._KibanaPrivateDomain = params.get("KibanaPrivateDomain")
        self._CerebroPrivateDomain = params.get("CerebroPrivateDomain")
        self._Protocol = params.get("Protocol")
        if params.get("OutboundPublicAcls") is not None:
            self._OutboundPublicAcls = []
            for item in params.get("OutboundPublicAcls"):
                obj = OutboundPublicAcl()
                obj._deserialize(item)
                self._OutboundPublicAcls.append(obj)
        self._OutboundPublicAccess = params.get("OutboundPublicAccess")
        self._CvmDelayOnlineTime = params.get("CvmDelayOnlineTime")
        self._ShardAllocationConcurrents = params.get("ShardAllocationConcurrents")
        self._ShardAllocationBytes = params.get("ShardAllocationBytes")
        self._ReadWriteMode = params.get("ReadWriteMode")
        self._EnableScheduleRecoverGroup = params.get("EnableScheduleRecoverGroup")
        if params.get("EnableScheduleOperationDuration") is not None:
            self._EnableScheduleOperationDuration = EnableScheduleOperationDuration()
            self._EnableScheduleOperationDuration._deserialize(params.get("EnableScheduleOperationDuration"))
        self._EnableDestroyProtection = params.get("EnableDestroyProtection")
        if params.get("AutoScaleDiskInfoList") is not None:
            self._AutoScaleDiskInfoList = []
            for item in params.get("AutoScaleDiskInfoList"):
                obj = AutoScaleDiskInfo()
                obj._deserialize(item)
                self._AutoScaleDiskInfoList.append(obj)
        self._AutoScaleDiskDeleteNodeTypeList = params.get("AutoScaleDiskDeleteNodeTypeList")
        if params.get("OtherConfig") is not None:
            self._OtherConfig = OtherConfig()
            self._OtherConfig._deserialize(params.get("OtherConfig"))
        self._WaitGreen = params.get("WaitGreen")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateInstanceResponse(AbstractModel):
    r"""UpdateInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DealName: <p>订单号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DealName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DealName = None
        self._RequestId = None

    @property
    def DealName(self):
        r"""<p>订单号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DealName

    @DealName.setter
    def DealName(self, DealName):
        self._DealName = DealName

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
        self._DealName = params.get("DealName")
        self._RequestId = params.get("RequestId")


class UpdateIpTraceStatusRequest(AbstractModel):
    r"""UpdateIpTraceStatus请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>集群ID。该字段为必填字段。</p>
        :type InstanceId: str
        :param _OpenIpTrace: <p>IP溯源配置开关。该字段为必填字段。</p>
        :type OpenIpTrace: bool
        :param _DurationTime: <p>IP溯源开启持续时间，单位：秒。该字段为必填字段。</p>
        :type DurationTime: int
        :param _IpTraceConfig: <p>IP溯源配置。该字段为必填字段。</p>
        :type IpTraceConfig: :class:`tencentcloud.es.v20180416.models.IpTraceConfig`
        :param _FilterKibanaIp: <p>是否过滤kibana节点IP。</p>
        :type FilterKibanaIp: bool
        """
        self._InstanceId = None
        self._OpenIpTrace = None
        self._DurationTime = None
        self._IpTraceConfig = None
        self._FilterKibanaIp = None

    @property
    def InstanceId(self):
        r"""<p>集群ID。该字段为必填字段。</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def OpenIpTrace(self):
        r"""<p>IP溯源配置开关。该字段为必填字段。</p>
        :rtype: bool
        """
        return self._OpenIpTrace

    @OpenIpTrace.setter
    def OpenIpTrace(self, OpenIpTrace):
        self._OpenIpTrace = OpenIpTrace

    @property
    def DurationTime(self):
        r"""<p>IP溯源开启持续时间，单位：秒。该字段为必填字段。</p>
        :rtype: int
        """
        return self._DurationTime

    @DurationTime.setter
    def DurationTime(self, DurationTime):
        self._DurationTime = DurationTime

    @property
    def IpTraceConfig(self):
        r"""<p>IP溯源配置。该字段为必填字段。</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.IpTraceConfig`
        """
        return self._IpTraceConfig

    @IpTraceConfig.setter
    def IpTraceConfig(self, IpTraceConfig):
        self._IpTraceConfig = IpTraceConfig

    @property
    def FilterKibanaIp(self):
        r"""<p>是否过滤kibana节点IP。</p>
        :rtype: bool
        """
        return self._FilterKibanaIp

    @FilterKibanaIp.setter
    def FilterKibanaIp(self, FilterKibanaIp):
        self._FilterKibanaIp = FilterKibanaIp


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._OpenIpTrace = params.get("OpenIpTrace")
        self._DurationTime = params.get("DurationTime")
        if params.get("IpTraceConfig") is not None:
            self._IpTraceConfig = IpTraceConfig()
            self._IpTraceConfig._deserialize(params.get("IpTraceConfig"))
        self._FilterKibanaIp = params.get("FilterKibanaIp")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateIpTraceStatusResponse(AbstractModel):
    r"""UpdateIpTraceStatus返回参数结构体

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


class UpdateJdkRequest(AbstractModel):
    r"""UpdateJdk请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: ES实例ID
        :type InstanceId: str
        :param _Jdk: Jdk类型，支持kona和oracle
        :type Jdk: str
        :param _Gc: Gc类型，支持g1和cms
        :type Gc: str
        :param _ForceRestart: 是否强制重启
        :type ForceRestart: bool
        """
        self._InstanceId = None
        self._Jdk = None
        self._Gc = None
        self._ForceRestart = None

    @property
    def InstanceId(self):
        r"""ES实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Jdk(self):
        r"""Jdk类型，支持kona和oracle
        :rtype: str
        """
        return self._Jdk

    @Jdk.setter
    def Jdk(self, Jdk):
        self._Jdk = Jdk

    @property
    def Gc(self):
        r"""Gc类型，支持g1和cms
        :rtype: str
        """
        return self._Gc

    @Gc.setter
    def Gc(self, Gc):
        self._Gc = Gc

    @property
    def ForceRestart(self):
        r"""是否强制重启
        :rtype: bool
        """
        return self._ForceRestart

    @ForceRestart.setter
    def ForceRestart(self, ForceRestart):
        self._ForceRestart = ForceRestart


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Jdk = params.get("Jdk")
        self._Gc = params.get("Gc")
        self._ForceRestart = params.get("ForceRestart")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateJdkResponse(AbstractModel):
    r"""UpdateJdk返回参数结构体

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


class UpdateLogstashInstanceRequest(AbstractModel):
    r"""UpdateLogstashInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _NodeNum: 实例节点数量
        :type NodeNum: int
        :param _YMLConfig: 实例YML配置
        :type YMLConfig: str
        :param _UserDnsIp: 客户自定义dns配置
        :type UserDnsIp: str
        :param _BindedES: 实例绑定的ES集群信息
        :type BindedES: :class:`tencentcloud.es.v20180416.models.LogstashBindedES`
        :param _InstanceName: 实例名称
        :type InstanceName: str
        :param _ExtendedFiles: 扩展文件列表
        :type ExtendedFiles: list of LogstashExtendedFile
        :param _NodeType: 实例规格
        :type NodeType: str
        :param _DiskSize: 节点磁盘容量
        :type DiskSize: int
        :param _OperationDuration: 可维护时间段
        :type OperationDuration: :class:`tencentcloud.es.v20180416.models.OperationDurationUpdated`
        :param _MultiZoneInfo: 多可用区部署
        :type MultiZoneInfo: list of ZoneDetail
        """
        self._InstanceId = None
        self._NodeNum = None
        self._YMLConfig = None
        self._UserDnsIp = None
        self._BindedES = None
        self._InstanceName = None
        self._ExtendedFiles = None
        self._NodeType = None
        self._DiskSize = None
        self._OperationDuration = None
        self._MultiZoneInfo = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def NodeNum(self):
        r"""实例节点数量
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def YMLConfig(self):
        r"""实例YML配置
        :rtype: str
        """
        return self._YMLConfig

    @YMLConfig.setter
    def YMLConfig(self, YMLConfig):
        self._YMLConfig = YMLConfig

    @property
    def UserDnsIp(self):
        r"""客户自定义dns配置
        :rtype: str
        """
        return self._UserDnsIp

    @UserDnsIp.setter
    def UserDnsIp(self, UserDnsIp):
        self._UserDnsIp = UserDnsIp

    @property
    def BindedES(self):
        r"""实例绑定的ES集群信息
        :rtype: :class:`tencentcloud.es.v20180416.models.LogstashBindedES`
        """
        return self._BindedES

    @BindedES.setter
    def BindedES(self, BindedES):
        self._BindedES = BindedES

    @property
    def InstanceName(self):
        r"""实例名称
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def ExtendedFiles(self):
        r"""扩展文件列表
        :rtype: list of LogstashExtendedFile
        """
        return self._ExtendedFiles

    @ExtendedFiles.setter
    def ExtendedFiles(self, ExtendedFiles):
        self._ExtendedFiles = ExtendedFiles

    @property
    def NodeType(self):
        r"""实例规格
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType

    @property
    def DiskSize(self):
        r"""节点磁盘容量
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def OperationDuration(self):
        r"""可维护时间段
        :rtype: :class:`tencentcloud.es.v20180416.models.OperationDurationUpdated`
        """
        return self._OperationDuration

    @OperationDuration.setter
    def OperationDuration(self, OperationDuration):
        self._OperationDuration = OperationDuration

    @property
    def MultiZoneInfo(self):
        r"""多可用区部署
        :rtype: list of ZoneDetail
        """
        return self._MultiZoneInfo

    @MultiZoneInfo.setter
    def MultiZoneInfo(self, MultiZoneInfo):
        self._MultiZoneInfo = MultiZoneInfo


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._NodeNum = params.get("NodeNum")
        self._YMLConfig = params.get("YMLConfig")
        self._UserDnsIp = params.get("UserDnsIp")
        if params.get("BindedES") is not None:
            self._BindedES = LogstashBindedES()
            self._BindedES._deserialize(params.get("BindedES"))
        self._InstanceName = params.get("InstanceName")
        if params.get("ExtendedFiles") is not None:
            self._ExtendedFiles = []
            for item in params.get("ExtendedFiles"):
                obj = LogstashExtendedFile()
                obj._deserialize(item)
                self._ExtendedFiles.append(obj)
        self._NodeType = params.get("NodeType")
        self._DiskSize = params.get("DiskSize")
        if params.get("OperationDuration") is not None:
            self._OperationDuration = OperationDurationUpdated()
            self._OperationDuration._deserialize(params.get("OperationDuration"))
        if params.get("MultiZoneInfo") is not None:
            self._MultiZoneInfo = []
            for item in params.get("MultiZoneInfo"):
                obj = ZoneDetail()
                obj._deserialize(item)
                self._MultiZoneInfo.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateLogstashInstanceResponse(AbstractModel):
    r"""UpdateLogstashInstance返回参数结构体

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


class UpdateLogstashPipelineDescRequest(AbstractModel):
    r"""UpdateLogstashPipelineDesc请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _PipelineId: 实例管道ID
        :type PipelineId: str
        :param _PipelineDesc: 管道描述信息
        :type PipelineDesc: str
        """
        self._InstanceId = None
        self._PipelineId = None
        self._PipelineDesc = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def PipelineId(self):
        r"""实例管道ID
        :rtype: str
        """
        return self._PipelineId

    @PipelineId.setter
    def PipelineId(self, PipelineId):
        self._PipelineId = PipelineId

    @property
    def PipelineDesc(self):
        r"""管道描述信息
        :rtype: str
        """
        return self._PipelineDesc

    @PipelineDesc.setter
    def PipelineDesc(self, PipelineDesc):
        self._PipelineDesc = PipelineDesc


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._PipelineId = params.get("PipelineId")
        self._PipelineDesc = params.get("PipelineDesc")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateLogstashPipelineDescResponse(AbstractModel):
    r"""UpdateLogstashPipelineDesc返回参数结构体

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


class UpdatePluginsRequest(AbstractModel):
    r"""UpdatePlugins请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _InstallPluginList: 需要安装的插件名列表
        :type InstallPluginList: list of str
        :param _RemovePluginList: 需要卸载的插件名列表
        :type RemovePluginList: list of str
        :param _ForceRestart: 是否强制重启，默认值false
        :type ForceRestart: bool
        :param _ForceUpdate: 是否重新安装，默认值false
        :type ForceUpdate: bool
        :param _PluginType: 0：系统插件
        :type PluginType: int
        """
        self._InstanceId = None
        self._InstallPluginList = None
        self._RemovePluginList = None
        self._ForceRestart = None
        self._ForceUpdate = None
        self._PluginType = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstallPluginList(self):
        r"""需要安装的插件名列表
        :rtype: list of str
        """
        return self._InstallPluginList

    @InstallPluginList.setter
    def InstallPluginList(self, InstallPluginList):
        self._InstallPluginList = InstallPluginList

    @property
    def RemovePluginList(self):
        r"""需要卸载的插件名列表
        :rtype: list of str
        """
        return self._RemovePluginList

    @RemovePluginList.setter
    def RemovePluginList(self, RemovePluginList):
        self._RemovePluginList = RemovePluginList

    @property
    def ForceRestart(self):
        r"""是否强制重启，默认值false
        :rtype: bool
        """
        return self._ForceRestart

    @ForceRestart.setter
    def ForceRestart(self, ForceRestart):
        self._ForceRestart = ForceRestart

    @property
    def ForceUpdate(self):
        r"""是否重新安装，默认值false
        :rtype: bool
        """
        return self._ForceUpdate

    @ForceUpdate.setter
    def ForceUpdate(self, ForceUpdate):
        self._ForceUpdate = ForceUpdate

    @property
    def PluginType(self):
        r"""0：系统插件
        :rtype: int
        """
        return self._PluginType

    @PluginType.setter
    def PluginType(self, PluginType):
        self._PluginType = PluginType


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._InstallPluginList = params.get("InstallPluginList")
        self._RemovePluginList = params.get("RemovePluginList")
        self._ForceRestart = params.get("ForceRestart")
        self._ForceUpdate = params.get("ForceUpdate")
        self._PluginType = params.get("PluginType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdatePluginsResponse(AbstractModel):
    r"""UpdatePlugins返回参数结构体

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


class UpdateRequestTargetNodeTypesRequest(AbstractModel):
    r"""UpdateRequestTargetNodeTypes请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _TargetNodeTypes: 接收请求的目标节点类型列表
        :type TargetNodeTypes: list of str
        """
        self._InstanceId = None
        self._TargetNodeTypes = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def TargetNodeTypes(self):
        r"""接收请求的目标节点类型列表
        :rtype: list of str
        """
        return self._TargetNodeTypes

    @TargetNodeTypes.setter
    def TargetNodeTypes(self, TargetNodeTypes):
        self._TargetNodeTypes = TargetNodeTypes


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._TargetNodeTypes = params.get("TargetNodeTypes")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRequestTargetNodeTypesResponse(AbstractModel):
    r"""UpdateRequestTargetNodeTypes返回参数结构体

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


class UpdateServerlessDiRequest(AbstractModel):
    r"""UpdateServerlessDi请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DiId: 数据接入id
        :type DiId: str
        :param _DiSourceCvm: 变更cvm数据源配置
        :type DiSourceCvm: :class:`tencentcloud.es.v20180416.models.DiSourceCvm`
        :param _DiSourceTke: 变更tke数据源配置
        :type DiSourceTke: :class:`tencentcloud.es.v20180416.models.DiSourceTke`
        :param _DiSinkServerless: 目的端serverless
        :type DiSinkServerless: :class:`tencentcloud.es.v20180416.models.DiSinkServerless`
        :param _ServerlessId: 目的端serverless索引id
        :type ServerlessId: str
        """
        self._DiId = None
        self._DiSourceCvm = None
        self._DiSourceTke = None
        self._DiSinkServerless = None
        self._ServerlessId = None

    @property
    def DiId(self):
        r"""数据接入id
        :rtype: str
        """
        return self._DiId

    @DiId.setter
    def DiId(self, DiId):
        self._DiId = DiId

    @property
    def DiSourceCvm(self):
        r"""变更cvm数据源配置
        :rtype: :class:`tencentcloud.es.v20180416.models.DiSourceCvm`
        """
        return self._DiSourceCvm

    @DiSourceCvm.setter
    def DiSourceCvm(self, DiSourceCvm):
        self._DiSourceCvm = DiSourceCvm

    @property
    def DiSourceTke(self):
        r"""变更tke数据源配置
        :rtype: :class:`tencentcloud.es.v20180416.models.DiSourceTke`
        """
        return self._DiSourceTke

    @DiSourceTke.setter
    def DiSourceTke(self, DiSourceTke):
        self._DiSourceTke = DiSourceTke

    @property
    def DiSinkServerless(self):
        r"""目的端serverless
        :rtype: :class:`tencentcloud.es.v20180416.models.DiSinkServerless`
        """
        return self._DiSinkServerless

    @DiSinkServerless.setter
    def DiSinkServerless(self, DiSinkServerless):
        self._DiSinkServerless = DiSinkServerless

    @property
    def ServerlessId(self):
        r"""目的端serverless索引id
        :rtype: str
        """
        return self._ServerlessId

    @ServerlessId.setter
    def ServerlessId(self, ServerlessId):
        self._ServerlessId = ServerlessId


    def _deserialize(self, params):
        self._DiId = params.get("DiId")
        if params.get("DiSourceCvm") is not None:
            self._DiSourceCvm = DiSourceCvm()
            self._DiSourceCvm._deserialize(params.get("DiSourceCvm"))
        if params.get("DiSourceTke") is not None:
            self._DiSourceTke = DiSourceTke()
            self._DiSourceTke._deserialize(params.get("DiSourceTke"))
        if params.get("DiSinkServerless") is not None:
            self._DiSinkServerless = DiSinkServerless()
            self._DiSinkServerless._deserialize(params.get("DiSinkServerless"))
        self._ServerlessId = params.get("ServerlessId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateServerlessDiResponse(AbstractModel):
    r"""UpdateServerlessDi返回参数结构体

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


class UpdateServerlessInstanceRequest(AbstractModel):
    r"""UpdateServerlessInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: Serveless实例ID
        :type InstanceId: str
        :param _UpdateMetaJson: 更新的索引元数据JSON，如mappings、settings
        :type UpdateMetaJson: str
        :param _Password: 实例访问密码
        :type Password: str
        :param _KibanaPrivateAccess: 开启kibana内网访问，如OPEN、CLOSE
        :type KibanaPrivateAccess: str
        :param _KibanaPublicAccess: 开启kibana外网访问，如OPEN、CLOSE
        :type KibanaPublicAccess: str
        :param _KibanaPublicAcl: 访问控制列表
        :type KibanaPublicAcl: :class:`tencentcloud.es.v20180416.models.KibanaPublicAcl`
        """
        self._InstanceId = None
        self._UpdateMetaJson = None
        self._Password = None
        self._KibanaPrivateAccess = None
        self._KibanaPublicAccess = None
        self._KibanaPublicAcl = None

    @property
    def InstanceId(self):
        r"""Serveless实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def UpdateMetaJson(self):
        r"""更新的索引元数据JSON，如mappings、settings
        :rtype: str
        """
        return self._UpdateMetaJson

    @UpdateMetaJson.setter
    def UpdateMetaJson(self, UpdateMetaJson):
        self._UpdateMetaJson = UpdateMetaJson

    @property
    def Password(self):
        r"""实例访问密码
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def KibanaPrivateAccess(self):
        r"""开启kibana内网访问，如OPEN、CLOSE
        :rtype: str
        """
        return self._KibanaPrivateAccess

    @KibanaPrivateAccess.setter
    def KibanaPrivateAccess(self, KibanaPrivateAccess):
        self._KibanaPrivateAccess = KibanaPrivateAccess

    @property
    def KibanaPublicAccess(self):
        r"""开启kibana外网访问，如OPEN、CLOSE
        :rtype: str
        """
        return self._KibanaPublicAccess

    @KibanaPublicAccess.setter
    def KibanaPublicAccess(self, KibanaPublicAccess):
        self._KibanaPublicAccess = KibanaPublicAccess

    @property
    def KibanaPublicAcl(self):
        r"""访问控制列表
        :rtype: :class:`tencentcloud.es.v20180416.models.KibanaPublicAcl`
        """
        return self._KibanaPublicAcl

    @KibanaPublicAcl.setter
    def KibanaPublicAcl(self, KibanaPublicAcl):
        self._KibanaPublicAcl = KibanaPublicAcl


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._UpdateMetaJson = params.get("UpdateMetaJson")
        self._Password = params.get("Password")
        self._KibanaPrivateAccess = params.get("KibanaPrivateAccess")
        self._KibanaPublicAccess = params.get("KibanaPublicAccess")
        if params.get("KibanaPublicAcl") is not None:
            self._KibanaPublicAcl = KibanaPublicAcl()
            self._KibanaPublicAcl._deserialize(params.get("KibanaPublicAcl"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateServerlessInstanceResponse(AbstractModel):
    r"""UpdateServerlessInstance返回参数结构体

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


class UpdateServerlessSpaceRequest(AbstractModel):
    r"""UpdateServerlessSpace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SpaceId: Serveless索引空间ID
        :type SpaceId: str
        :param _SpaceName: Serveless索引空间名
        :type SpaceName: str
        :param _KibanaPrivateAccess: kibana内网开关
        :type KibanaPrivateAccess: str
        :param _KibanaPublicAccess: kibana公网开关
        :type KibanaPublicAccess: str
        :param _KibanaPublicAcl: kibana公网白名单
        :type KibanaPublicAcl: :class:`tencentcloud.es.v20180416.models.EsAcl`
        """
        self._SpaceId = None
        self._SpaceName = None
        self._KibanaPrivateAccess = None
        self._KibanaPublicAccess = None
        self._KibanaPublicAcl = None

    @property
    def SpaceId(self):
        r"""Serveless索引空间ID
        :rtype: str
        """
        return self._SpaceId

    @SpaceId.setter
    def SpaceId(self, SpaceId):
        self._SpaceId = SpaceId

    @property
    def SpaceName(self):
        r"""Serveless索引空间名
        :rtype: str
        """
        return self._SpaceName

    @SpaceName.setter
    def SpaceName(self, SpaceName):
        self._SpaceName = SpaceName

    @property
    def KibanaPrivateAccess(self):
        r"""kibana内网开关
        :rtype: str
        """
        return self._KibanaPrivateAccess

    @KibanaPrivateAccess.setter
    def KibanaPrivateAccess(self, KibanaPrivateAccess):
        self._KibanaPrivateAccess = KibanaPrivateAccess

    @property
    def KibanaPublicAccess(self):
        r"""kibana公网开关
        :rtype: str
        """
        return self._KibanaPublicAccess

    @KibanaPublicAccess.setter
    def KibanaPublicAccess(self, KibanaPublicAccess):
        self._KibanaPublicAccess = KibanaPublicAccess

    @property
    def KibanaPublicAcl(self):
        r"""kibana公网白名单
        :rtype: :class:`tencentcloud.es.v20180416.models.EsAcl`
        """
        return self._KibanaPublicAcl

    @KibanaPublicAcl.setter
    def KibanaPublicAcl(self, KibanaPublicAcl):
        self._KibanaPublicAcl = KibanaPublicAcl


    def _deserialize(self, params):
        self._SpaceId = params.get("SpaceId")
        self._SpaceName = params.get("SpaceName")
        self._KibanaPrivateAccess = params.get("KibanaPrivateAccess")
        self._KibanaPublicAccess = params.get("KibanaPublicAccess")
        if params.get("KibanaPublicAcl") is not None:
            self._KibanaPublicAcl = EsAcl()
            self._KibanaPublicAcl._deserialize(params.get("KibanaPublicAcl"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateServerlessSpaceResponse(AbstractModel):
    r"""UpdateServerlessSpace返回参数结构体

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


class UpgradeInstanceRequest(AbstractModel):
    r"""UpgradeInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _EsVersion: <p>目标ES版本，支持：”6.4.3“, &quot;6.8.2&quot;，&quot;7.5.1&quot;, &quot;7.10.1&quot;, &quot;7.14.2&quot;</p>
        :type EsVersion: str
        :param _CheckOnly: <p>是否只做升级检查，默认值为false</p>
        :type CheckOnly: bool
        :param _LicenseType: <p>目标商业特性版本：<li>oss 开源版</li><li>basic 基础版</li>当前仅在5.6.4升级6.x版本时使用，默认值为basic</p>
        :type LicenseType: str
        :param _BasicSecurityType: <p>6.8（及以上版本）基础版是否开启xpack security认证<li>1：不开启</li><li>2：开启</li></p>
        :type BasicSecurityType: int
        :param _UpgradeMode: <p>升级方式：<li>scale 蓝绿变更</li><li>restart 滚动重启</li>默认值为scale</p>
        :type UpgradeMode: str
        :param _CosBackup: <p>升级版本前是否对集群进行备份，默认不备份</p>
        :type CosBackup: bool
        :param _SkipCheckForceRestart: <p>滚动模式时，是否跳过检查，进行强制重启。默认值为false</p>
        :type SkipCheckForceRestart: bool
        :param _CvmDelayOnlineTime: <p>cvm延迟上架参数</p>
        :type CvmDelayOnlineTime: int
        :param _ShardAllocationConcurrents: <p>分片迁移并发数</p>
        :type ShardAllocationConcurrents: int
        :param _ShardAllocationBytes: <p>分片迁移并发速度</p>
        :type ShardAllocationBytes: int
        :param _EnableScheduleRecoverGroup: <p>是否开启置放群组异步任务</p>
        :type EnableScheduleRecoverGroup: bool
        :param _EnableScheduleOperationDuration: <p>置放群组异步任务时间段</p>
        :type EnableScheduleOperationDuration: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        :param _EnableGrayUpgrade: <p>是否启用灰度升级功能</p>
        :type EnableGrayUpgrade: bool
        :param _AcceptUnhealthyRisk: <p>是否接受灰度流程导致集群不健康风险，如yellow状态</p>
        :type AcceptUnhealthyRisk: bool
        """
        self._InstanceId = None
        self._EsVersion = None
        self._CheckOnly = None
        self._LicenseType = None
        self._BasicSecurityType = None
        self._UpgradeMode = None
        self._CosBackup = None
        self._SkipCheckForceRestart = None
        self._CvmDelayOnlineTime = None
        self._ShardAllocationConcurrents = None
        self._ShardAllocationBytes = None
        self._EnableScheduleRecoverGroup = None
        self._EnableScheduleOperationDuration = None
        self._EnableGrayUpgrade = None
        self._AcceptUnhealthyRisk = None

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
    def EsVersion(self):
        r"""<p>目标ES版本，支持：”6.4.3“, &quot;6.8.2&quot;，&quot;7.5.1&quot;, &quot;7.10.1&quot;, &quot;7.14.2&quot;</p>
        :rtype: str
        """
        return self._EsVersion

    @EsVersion.setter
    def EsVersion(self, EsVersion):
        self._EsVersion = EsVersion

    @property
    def CheckOnly(self):
        r"""<p>是否只做升级检查，默认值为false</p>
        :rtype: bool
        """
        return self._CheckOnly

    @CheckOnly.setter
    def CheckOnly(self, CheckOnly):
        self._CheckOnly = CheckOnly

    @property
    def LicenseType(self):
        r"""<p>目标商业特性版本：<li>oss 开源版</li><li>basic 基础版</li>当前仅在5.6.4升级6.x版本时使用，默认值为basic</p>
        :rtype: str
        """
        return self._LicenseType

    @LicenseType.setter
    def LicenseType(self, LicenseType):
        self._LicenseType = LicenseType

    @property
    def BasicSecurityType(self):
        r"""<p>6.8（及以上版本）基础版是否开启xpack security认证<li>1：不开启</li><li>2：开启</li></p>
        :rtype: int
        """
        return self._BasicSecurityType

    @BasicSecurityType.setter
    def BasicSecurityType(self, BasicSecurityType):
        self._BasicSecurityType = BasicSecurityType

    @property
    def UpgradeMode(self):
        r"""<p>升级方式：<li>scale 蓝绿变更</li><li>restart 滚动重启</li>默认值为scale</p>
        :rtype: str
        """
        return self._UpgradeMode

    @UpgradeMode.setter
    def UpgradeMode(self, UpgradeMode):
        self._UpgradeMode = UpgradeMode

    @property
    def CosBackup(self):
        r"""<p>升级版本前是否对集群进行备份，默认不备份</p>
        :rtype: bool
        """
        return self._CosBackup

    @CosBackup.setter
    def CosBackup(self, CosBackup):
        self._CosBackup = CosBackup

    @property
    def SkipCheckForceRestart(self):
        r"""<p>滚动模式时，是否跳过检查，进行强制重启。默认值为false</p>
        :rtype: bool
        """
        return self._SkipCheckForceRestart

    @SkipCheckForceRestart.setter
    def SkipCheckForceRestart(self, SkipCheckForceRestart):
        self._SkipCheckForceRestart = SkipCheckForceRestart

    @property
    def CvmDelayOnlineTime(self):
        r"""<p>cvm延迟上架参数</p>
        :rtype: int
        """
        return self._CvmDelayOnlineTime

    @CvmDelayOnlineTime.setter
    def CvmDelayOnlineTime(self, CvmDelayOnlineTime):
        self._CvmDelayOnlineTime = CvmDelayOnlineTime

    @property
    def ShardAllocationConcurrents(self):
        r"""<p>分片迁移并发数</p>
        :rtype: int
        """
        return self._ShardAllocationConcurrents

    @ShardAllocationConcurrents.setter
    def ShardAllocationConcurrents(self, ShardAllocationConcurrents):
        self._ShardAllocationConcurrents = ShardAllocationConcurrents

    @property
    def ShardAllocationBytes(self):
        r"""<p>分片迁移并发速度</p>
        :rtype: int
        """
        return self._ShardAllocationBytes

    @ShardAllocationBytes.setter
    def ShardAllocationBytes(self, ShardAllocationBytes):
        self._ShardAllocationBytes = ShardAllocationBytes

    @property
    def EnableScheduleRecoverGroup(self):
        r"""<p>是否开启置放群组异步任务</p>
        :rtype: bool
        """
        return self._EnableScheduleRecoverGroup

    @EnableScheduleRecoverGroup.setter
    def EnableScheduleRecoverGroup(self, EnableScheduleRecoverGroup):
        self._EnableScheduleRecoverGroup = EnableScheduleRecoverGroup

    @property
    def EnableScheduleOperationDuration(self):
        r"""<p>置放群组异步任务时间段</p>
        :rtype: :class:`tencentcloud.es.v20180416.models.EnableScheduleOperationDuration`
        """
        return self._EnableScheduleOperationDuration

    @EnableScheduleOperationDuration.setter
    def EnableScheduleOperationDuration(self, EnableScheduleOperationDuration):
        self._EnableScheduleOperationDuration = EnableScheduleOperationDuration

    @property
    def EnableGrayUpgrade(self):
        r"""<p>是否启用灰度升级功能</p>
        :rtype: bool
        """
        return self._EnableGrayUpgrade

    @EnableGrayUpgrade.setter
    def EnableGrayUpgrade(self, EnableGrayUpgrade):
        self._EnableGrayUpgrade = EnableGrayUpgrade

    @property
    def AcceptUnhealthyRisk(self):
        r"""<p>是否接受灰度流程导致集群不健康风险，如yellow状态</p>
        :rtype: bool
        """
        return self._AcceptUnhealthyRisk

    @AcceptUnhealthyRisk.setter
    def AcceptUnhealthyRisk(self, AcceptUnhealthyRisk):
        self._AcceptUnhealthyRisk = AcceptUnhealthyRisk


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._EsVersion = params.get("EsVersion")
        self._CheckOnly = params.get("CheckOnly")
        self._LicenseType = params.get("LicenseType")
        self._BasicSecurityType = params.get("BasicSecurityType")
        self._UpgradeMode = params.get("UpgradeMode")
        self._CosBackup = params.get("CosBackup")
        self._SkipCheckForceRestart = params.get("SkipCheckForceRestart")
        self._CvmDelayOnlineTime = params.get("CvmDelayOnlineTime")
        self._ShardAllocationConcurrents = params.get("ShardAllocationConcurrents")
        self._ShardAllocationBytes = params.get("ShardAllocationBytes")
        self._EnableScheduleRecoverGroup = params.get("EnableScheduleRecoverGroup")
        if params.get("EnableScheduleOperationDuration") is not None:
            self._EnableScheduleOperationDuration = EnableScheduleOperationDuration()
            self._EnableScheduleOperationDuration._deserialize(params.get("EnableScheduleOperationDuration"))
        self._EnableGrayUpgrade = params.get("EnableGrayUpgrade")
        self._AcceptUnhealthyRisk = params.get("AcceptUnhealthyRisk")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpgradeInstanceResponse(AbstractModel):
    r"""UpgradeInstance返回参数结构体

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


class UpgradeLicenseRequest(AbstractModel):
    r"""UpgradeLicense请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _LicenseType: License类型<li>oss：开源版</li><li>basic：基础版</li><li>platinum：白金版</li>默认值platinum
        :type LicenseType: str
        :param _AutoVoucher: 是否自动使用代金券<li>0：不自动使用</li><li>1：自动使用</li>默认值0
        :type AutoVoucher: int
        :param _VoucherIds: 代金券ID列表（目前仅支持指定一张代金券）
        :type VoucherIds: list of str
        :param _BasicSecurityType: 6.8（及以上版本）基础版是否开启xpack security认证<li>1：不开启</li><li>2：开启</li><li>不传参时会默认维持原状，传参时需注意只能由不开启变为开启，无法由开启变为不开启</li>
        :type BasicSecurityType: int
        :param _ForceRestart: 是否强制重启<li>true强制重启</li><li>false不强制重启</li> 默认值false
        :type ForceRestart: bool
        """
        self._InstanceId = None
        self._LicenseType = None
        self._AutoVoucher = None
        self._VoucherIds = None
        self._BasicSecurityType = None
        self._ForceRestart = None

    @property
    def InstanceId(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def LicenseType(self):
        r"""License类型<li>oss：开源版</li><li>basic：基础版</li><li>platinum：白金版</li>默认值platinum
        :rtype: str
        """
        return self._LicenseType

    @LicenseType.setter
    def LicenseType(self, LicenseType):
        self._LicenseType = LicenseType

    @property
    def AutoVoucher(self):
        r"""是否自动使用代金券<li>0：不自动使用</li><li>1：自动使用</li>默认值0
        :rtype: int
        """
        return self._AutoVoucher

    @AutoVoucher.setter
    def AutoVoucher(self, AutoVoucher):
        self._AutoVoucher = AutoVoucher

    @property
    def VoucherIds(self):
        r"""代金券ID列表（目前仅支持指定一张代金券）
        :rtype: list of str
        """
        return self._VoucherIds

    @VoucherIds.setter
    def VoucherIds(self, VoucherIds):
        self._VoucherIds = VoucherIds

    @property
    def BasicSecurityType(self):
        r"""6.8（及以上版本）基础版是否开启xpack security认证<li>1：不开启</li><li>2：开启</li><li>不传参时会默认维持原状，传参时需注意只能由不开启变为开启，无法由开启变为不开启</li>
        :rtype: int
        """
        return self._BasicSecurityType

    @BasicSecurityType.setter
    def BasicSecurityType(self, BasicSecurityType):
        self._BasicSecurityType = BasicSecurityType

    @property
    def ForceRestart(self):
        r"""是否强制重启<li>true强制重启</li><li>false不强制重启</li> 默认值false
        :rtype: bool
        """
        return self._ForceRestart

    @ForceRestart.setter
    def ForceRestart(self, ForceRestart):
        self._ForceRestart = ForceRestart


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._LicenseType = params.get("LicenseType")
        self._AutoVoucher = params.get("AutoVoucher")
        self._VoucherIds = params.get("VoucherIds")
        self._BasicSecurityType = params.get("BasicSecurityType")
        self._ForceRestart = params.get("ForceRestart")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpgradeLicenseResponse(AbstractModel):
    r"""UpgradeLicense返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DealName: 订单号
注意：此字段可能返回 null，表示取不到有效值。
        :type DealName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DealName = None
        self._RequestId = None

    @property
    def DealName(self):
        r"""订单号
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DealName

    @DealName.setter
    def DealName(self, DealName):
        self._DealName = DealName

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
        self._DealName = params.get("DealName")
        self._RequestId = params.get("RequestId")


class VpcInfo(AbstractModel):
    r"""vpc信息

    """

    def __init__(self):
        r"""
        :param _VpcId: vpcId信息
注意：此字段可能返回 null，表示取不到有效值。
        :type VpcId: str
        :param _SubnetId: SubnetId信息
注意：此字段可能返回 null，表示取不到有效值。
        :type SubnetId: str
        :param _VpcUid: VpcUid信息
注意：此字段可能返回 null，表示取不到有效值。
        :type VpcUid: int
        :param _SubnetUid: SubnetUid 信息
注意：此字段可能返回 null，表示取不到有效值。
        :type SubnetUid: int
        :param _AvailableIpAddressCount: 可用ip数量
注意：此字段可能返回 null，表示取不到有效值。
        :type AvailableIpAddressCount: int
        """
        self._VpcId = None
        self._SubnetId = None
        self._VpcUid = None
        self._SubnetUid = None
        self._AvailableIpAddressCount = None

    @property
    def VpcId(self):
        r"""vpcId信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""SubnetId信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def VpcUid(self):
        r"""VpcUid信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._VpcUid

    @VpcUid.setter
    def VpcUid(self, VpcUid):
        self._VpcUid = VpcUid

    @property
    def SubnetUid(self):
        r"""SubnetUid 信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SubnetUid

    @SubnetUid.setter
    def SubnetUid(self, SubnetUid):
        self._SubnetUid = SubnetUid

    @property
    def AvailableIpAddressCount(self):
        r"""可用ip数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AvailableIpAddressCount

    @AvailableIpAddressCount.setter
    def AvailableIpAddressCount(self, AvailableIpAddressCount):
        self._AvailableIpAddressCount = AvailableIpAddressCount


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._VpcUid = params.get("VpcUid")
        self._SubnetUid = params.get("SubnetUid")
        self._AvailableIpAddressCount = params.get("AvailableIpAddressCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class WebNodeTypeInfo(AbstractModel):
    r"""可视化节点配置

    """

    def __init__(self):
        r"""
        :param _NodeNum: 可视化节点个数，固定为1
        :type NodeNum: int
        :param _NodeType: 可视化节点规格
        :type NodeType: str
        """
        self._NodeNum = None
        self._NodeType = None

    @property
    def NodeNum(self):
        r"""可视化节点个数，固定为1
        :rtype: int
        """
        return self._NodeNum

    @NodeNum.setter
    def NodeNum(self, NodeNum):
        self._NodeNum = NodeNum

    @property
    def NodeType(self):
        r"""可视化节点规格
        :rtype: str
        """
        return self._NodeType

    @NodeType.setter
    def NodeType(self, NodeType):
        self._NodeType = NodeType


    def _deserialize(self, params):
        self._NodeNum = params.get("NodeNum")
        self._NodeType = params.get("NodeType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ZoneDetail(AbstractModel):
    r"""多可用区部署时可用区的详细信息

    """

    def __init__(self):
        r"""
        :param _Zone: 可用区
        :type Zone: str
        :param _SubnetId: 子网ID
        :type SubnetId: str
        :param _Hidden: 是否为隐藏可用区
        :type Hidden: bool
        """
        self._Zone = None
        self._SubnetId = None
        self._Hidden = None

    @property
    def Zone(self):
        r"""可用区
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def SubnetId(self):
        r"""子网ID
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def Hidden(self):
        r"""是否为隐藏可用区
        :rtype: bool
        """
        return self._Hidden

    @Hidden.setter
    def Hidden(self, Hidden):
        self._Hidden = Hidden


    def _deserialize(self, params):
        self._Zone = params.get("Zone")
        self._SubnetId = params.get("SubnetId")
        self._Hidden = params.get("Hidden")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ZoneResource(AbstractModel):
    r"""可用区资源描述

    """

    def __init__(self):
        r"""
        :param _ZoneName: 可用区名称
        :type ZoneName: str
        :param _Available: 是否可售
        :type Available: bool
        :param _NodeTypeList: 节点规格资源列表
        :type NodeTypeList: list of NodeTypeResource
        :param _AvailNodeFamilies: 可用节点机型族列表
        :type AvailNodeFamilies: list of str
        """
        self._ZoneName = None
        self._Available = None
        self._NodeTypeList = None
        self._AvailNodeFamilies = None

    @property
    def ZoneName(self):
        r"""可用区名称
        :rtype: str
        """
        return self._ZoneName

    @ZoneName.setter
    def ZoneName(self, ZoneName):
        self._ZoneName = ZoneName

    @property
    def Available(self):
        r"""是否可售
        :rtype: bool
        """
        return self._Available

    @Available.setter
    def Available(self, Available):
        self._Available = Available

    @property
    def NodeTypeList(self):
        r"""节点规格资源列表
        :rtype: list of NodeTypeResource
        """
        return self._NodeTypeList

    @NodeTypeList.setter
    def NodeTypeList(self, NodeTypeList):
        self._NodeTypeList = NodeTypeList

    @property
    def AvailNodeFamilies(self):
        r"""可用节点机型族列表
        :rtype: list of str
        """
        return self._AvailNodeFamilies

    @AvailNodeFamilies.setter
    def AvailNodeFamilies(self, AvailNodeFamilies):
        self._AvailNodeFamilies = AvailNodeFamilies


    def _deserialize(self, params):
        self._ZoneName = params.get("ZoneName")
        self._Available = params.get("Available")
        if params.get("NodeTypeList") is not None:
            self._NodeTypeList = []
            for item in params.get("NodeTypeList"):
                obj = NodeTypeResource()
                obj._deserialize(item)
                self._NodeTypeList.append(obj)
        self._AvailNodeFamilies = params.get("AvailNodeFamilies")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        