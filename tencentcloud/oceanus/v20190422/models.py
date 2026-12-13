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


class CCN(AbstractModel):
    r"""云联网描述信息

    """

    def __init__(self):
        r"""
        :param _VpcId: <p>私有网络 ID</p>
        :type VpcId: str
        :param _SubnetId: <p>子网 ID</p>
        :type SubnetId: str
        :param _CcnId: <p>云联网 ID，如 ccn-rahigzjd</p>
        :type CcnId: str
        """
        self._VpcId = None
        self._SubnetId = None
        self._CcnId = None

    @property
    def VpcId(self):
        r"""<p>私有网络 ID</p>
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""<p>子网 ID</p>
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def CcnId(self):
        r"""<p>云联网 ID，如 ccn-rahigzjd</p>
        :rtype: str
        """
        return self._CcnId

    @CcnId.setter
    def CcnId(self, CcnId):
        self._CcnId = CcnId


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._CcnId = params.get("CcnId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CheckConnectorNameRequest(AbstractModel):
    r"""CheckConnectorName请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: 资源名
        :type Name: str
        """
        self._Name = None

    @property
    def Name(self):
        r"""资源名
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
        


class CheckConnectorNameResponse(AbstractModel):
    r"""CheckConnectorName返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Exists: 是否存在
        :type Exists: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Exists = None
        self._RequestId = None

    @property
    def Exists(self):
        r"""是否存在
        :rtype: bool
        """
        return self._Exists

    @Exists.setter
    def Exists(self, Exists):
        self._Exists = Exists

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Exists = params.get("Exists")
        self._RequestId = params.get("RequestId")


class CheckSavepointRequest(AbstractModel):
    r"""CheckSavepoint请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业 id</p>
        :type JobId: str
        :param _SerialId: <p>快照资源 id</p>
        :type SerialId: str
        :param _RecordType: <p>快照类型 1: savepoint；2: checkpoint；3: cancelWithSavepoint</p>
        :type RecordType: int
        :param _SavepointPath: <p>快照路径，目前只支持 cos 路径</p>
        :type SavepointPath: str
        :param _WorkSpaceId: <p>工作空间 id</p>
        :type WorkSpaceId: str
        """
        self._JobId = None
        self._SerialId = None
        self._RecordType = None
        self._SavepointPath = None
        self._WorkSpaceId = None

    @property
    def JobId(self):
        r"""<p>作业 id</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def SerialId(self):
        r"""<p>快照资源 id</p>
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def RecordType(self):
        r"""<p>快照类型 1: savepoint；2: checkpoint；3: cancelWithSavepoint</p>
        :rtype: int
        """
        return self._RecordType

    @RecordType.setter
    def RecordType(self, RecordType):
        self._RecordType = RecordType

    @property
    def SavepointPath(self):
        r"""<p>快照路径，目前只支持 cos 路径</p>
        :rtype: str
        """
        return self._SavepointPath

    @SavepointPath.setter
    def SavepointPath(self, SavepointPath):
        self._SavepointPath = SavepointPath

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 id</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._SerialId = params.get("SerialId")
        self._RecordType = params.get("RecordType")
        self._SavepointPath = params.get("SavepointPath")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CheckSavepointResponse(AbstractModel):
    r"""CheckSavepoint返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SerialId: <p>资源 id</p>
        :type SerialId: str
        :param _SavepointStatus: <p>1=可用，2=不可用</p>
        :type SavepointStatus: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SerialId = None
        self._SavepointStatus = None
        self._RequestId = None

    @property
    def SerialId(self):
        r"""<p>资源 id</p>
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def SavepointStatus(self):
        r"""<p>1=可用，2=不可用</p>
        :rtype: int
        """
        return self._SavepointStatus

    @SavepointStatus.setter
    def SavepointStatus(self, SavepointStatus):
        self._SavepointStatus = SavepointStatus

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SerialId = params.get("SerialId")
        self._SavepointStatus = params.get("SavepointStatus")
        self._RequestId = params.get("RequestId")


class ClazzLevel(AbstractModel):
    r"""{
    "Clazz": "c1", // java类全路径
    "Level": "WARN" // 日志级别  TRACE，DEBUG、INFO、WARN、ERROR
    }

    """

    def __init__(self):
        r"""
        :param _Clazz: java类全路径
注意：此字段可能返回 null，表示取不到有效值。
        :type Clazz: str
        :param _Level: 日志级别  TRACE，DEBUG、INFO、WARN、ERROR
注意：此字段可能返回 null，表示取不到有效值。
        :type Level: str
        """
        self._Clazz = None
        self._Level = None

    @property
    def Clazz(self):
        r"""java类全路径
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Clazz

    @Clazz.setter
    def Clazz(self, Clazz):
        self._Clazz = Clazz

    @property
    def Level(self):
        r"""日志级别  TRACE，DEBUG、INFO、WARN、ERROR
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Level

    @Level.setter
    def Level(self, Level):
        self._Level = Level


    def _deserialize(self, params):
        self._Clazz = params.get("Clazz")
        self._Level = params.get("Level")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Cluster(AbstractModel):
    r"""描述用户创建的集群信息

    """

    def __init__(self):
        r"""
        :param _ClusterId: <p>集群 ID</p>
        :type ClusterId: str
        :param _Name: <p>集群名称</p>
        :type Name: str
        :param _Region: <p>地域</p>
        :type Region: str
        :param _AppId: <p>用户 AppID</p>
        :type AppId: int
        :param _OwnerUin: <p>主账号 UIN</p>
        :type OwnerUin: str
        :param _CreatorUin: <p>创建者 UIN</p>
        :type CreatorUin: str
        :param _Status: <p>集群状态, 1 未初始化,3 初始化中，2 运行中</p>
        :type Status: int
        :param _Remark: <p>描述</p>
        :type Remark: str
        :param _CreateTime: <p>集群创建时间</p>
        :type CreateTime: str
        :param _UpdateTime: <p>最后一次操作集群的时间</p><p>默认值：-</p>
        :type UpdateTime: str
        :param _CuNum: <p>CU 数量</p>
        :type CuNum: int
        :param _CuMem: <p>CU 内存规格</p>
        :type CuMem: int
        :param _Zone: <p>可用区</p>
        :type Zone: str
        :param _StatusDesc: <p>状态描述</p>
        :type StatusDesc: str
        :param _CCNs: <p>网络</p>
        :type CCNs: list of CCN
        :param _NetEnvironmentType: <p>网络</p>
        :type NetEnvironmentType: int
        :param _FreeCuNum: <p>空闲 CU</p>
        :type FreeCuNum: int
        :param _Tags: <p>集群绑定的标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of Tag
        :param _IsolatedTime: <p>集群隔离时间; 没隔离时间，则为 -</p><p>默认值：-</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsolatedTime: str
        :param _ExpireTime: <p>集群过期时间; 没过期概念，则为 -</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpireTime: str
        :param _SecondsUntilExpiry: <p>距离过期还有多少秒; 没过期概念，则为 -</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SecondsUntilExpiry: str
        :param _AutoRenewFlag: <p>自动续费标记，0 表示默认状态 (用户未设置，即初始状态，用户开通了预付费不停服特权会进行自动续费)， 1 表示自动续费，2表示明确不自动续费(用户设置)</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AutoRenewFlag: int
        :param _DefaultCOSBucket: <p>集群的默认 COS 存储桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DefaultCOSBucket: str
        :param _CLSLogSet: <p>集群的CLS 日志集 LogSet</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CLSLogSet: str
        :param _CLSTopicId: <p>集群的CLS 日志主题 TopicId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CLSTopicId: str
        :param _CLSLogName: <p>集群的CLS 日志集  名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CLSLogName: str
        :param _CLSTopicName: <p>集群的CLS 日志主题  名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CLSTopicName: str
        :param _Version: <p>集群的版本信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Version: :class:`tencentcloud.oceanus.v20190422.models.ClusterVersion`
        :param _FreeCu: <p>细粒度资源下的空闲CU</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FreeCu: float
        :param _DefaultLogCollectConf: <p>集群的默认日志采集配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DefaultLogCollectConf: str
        :param _CustomizedDNSEnabled: <p>取值：0-没有设置，1-已设置，2-不允许设置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CustomizedDNSEnabled: int
        :param _Correlations: <p>空间信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Correlations: list of WorkSpaceClusterItem
        :param _RunningCu: <p>运行CU</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningCu: float
        :param _PayMode: <p>0 后付费,1 预付费</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PayMode: int
        :param _IsNeedManageNode: <p>前端区分 集群是否需要2CU逻辑 因为历史集群 变配不需要, default 1  新集群都需要</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsNeedManageNode: int
        :param _ClusterSessions: <p>session集群信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterSessions: list of ClusterSession
        :param _ArchGeneration: <p>V3版本 = 2</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ArchGeneration: int
        :param _ClusterType: <p>0:TKE, 1:EKS</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterType: int
        :param _Orders: <p>订单信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Orders: list of Order
        :param _SqlGateways: <p>Gateway信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SqlGateways: list of SqlGatewayItem
        :param _WebUIType: <p>0 公网访问 // 1 内网访问</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WebUIType: int
        :param _Type: <p>2 独享集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: int
        :param _SubEks: <p>子eks集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SubEks: :class:`tencentcloud.oceanus.v20190422.models.SubEks`
        :param _AgentSerialId: <p>上级集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentSerialId: str
        :param _ResourceType: <p>资源类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResourceType: int
        :param _BillingResourceMode: <p>集群类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BillingResourceMode: str
        :param _MemRatio: <p>Cu比例</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MemRatio: int
        :param _CrossTenantEniMode: <p>是否开启跨租户弹性网卡</p>
        :type CrossTenantEniMode: int
        :param _TotalCpu: <p>总的CPU</p>
        :type TotalCpu: float
        :param _TotalMem: <p>总的内存</p>
        :type TotalMem: float
        :param _RunningCpu: <p>运行的CPU</p>
        :type RunningCpu: float
        :param _RunningMem: <p>运行的内存</p>
        :type RunningMem: float
        :param _Setats: <p>setats集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Setats: :class:`tencentcloud.oceanus.v20190422.models.Setats`
        :param _Yarns: <p>[]</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Yarns: list of HadoopYarnItem
        :param _DeploymentMode: <p>0 单可用区 1多可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeploymentMode: int
        :param _SlaveZones: <p>备可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SlaveZones: list of SlaveZone
        :param _LogCOSBucket: <p>集群的日志cos存储</p>
        :type LogCOSBucket: str
        :param _CdcId: <p>Cdc集群Id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CdcId: str
        :param _ClusterProcessMsg: <p>集群进度</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterProcessMsg: str
        :param _MaxCuPerJob: <p>单作业最大可配置 CU 数</p>
        :type MaxCuPerJob: int
        :param _HiveMetastore: <p>元数据服务信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HiveMetastore: :class:`tencentcloud.oceanus.v20190422.models.HiveMetastoreInfo`
        :param _SecurityGroupIds: <p>安全组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SecurityGroupIds: list of str
        :param _NetEniType: <p>弹性网卡方案，0：POD弹性网卡，1：Node弹性网卡。</p><p>枚举值：</p><ul><li>0： POD弹性网卡</li><li>1： Node弹性网卡</li></ul>
        :type NetEniType: int
        :param _ClusterBuckets: <p>桶列表信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterBuckets: list of ClusterBucketInfo
        :param _IsolationPolicyVersion: <p>集群隔离时间，0为7天，1为15天</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsolationPolicyVersion: int
        """
        self._ClusterId = None
        self._Name = None
        self._Region = None
        self._AppId = None
        self._OwnerUin = None
        self._CreatorUin = None
        self._Status = None
        self._Remark = None
        self._CreateTime = None
        self._UpdateTime = None
        self._CuNum = None
        self._CuMem = None
        self._Zone = None
        self._StatusDesc = None
        self._CCNs = None
        self._NetEnvironmentType = None
        self._FreeCuNum = None
        self._Tags = None
        self._IsolatedTime = None
        self._ExpireTime = None
        self._SecondsUntilExpiry = None
        self._AutoRenewFlag = None
        self._DefaultCOSBucket = None
        self._CLSLogSet = None
        self._CLSTopicId = None
        self._CLSLogName = None
        self._CLSTopicName = None
        self._Version = None
        self._FreeCu = None
        self._DefaultLogCollectConf = None
        self._CustomizedDNSEnabled = None
        self._Correlations = None
        self._RunningCu = None
        self._PayMode = None
        self._IsNeedManageNode = None
        self._ClusterSessions = None
        self._ArchGeneration = None
        self._ClusterType = None
        self._Orders = None
        self._SqlGateways = None
        self._WebUIType = None
        self._Type = None
        self._SubEks = None
        self._AgentSerialId = None
        self._ResourceType = None
        self._BillingResourceMode = None
        self._MemRatio = None
        self._CrossTenantEniMode = None
        self._TotalCpu = None
        self._TotalMem = None
        self._RunningCpu = None
        self._RunningMem = None
        self._Setats = None
        self._Yarns = None
        self._DeploymentMode = None
        self._SlaveZones = None
        self._LogCOSBucket = None
        self._CdcId = None
        self._ClusterProcessMsg = None
        self._MaxCuPerJob = None
        self._HiveMetastore = None
        self._SecurityGroupIds = None
        self._NetEniType = None
        self._ClusterBuckets = None
        self._IsolationPolicyVersion = None

    @property
    def ClusterId(self):
        r"""<p>集群 ID</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def Name(self):
        r"""<p>集群名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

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
    def AppId(self):
        r"""<p>用户 AppID</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def OwnerUin(self):
        r"""<p>主账号 UIN</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def CreatorUin(self):
        r"""<p>创建者 UIN</p>
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def Status(self):
        r"""<p>集群状态, 1 未初始化,3 初始化中，2 运行中</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Remark(self):
        r"""<p>描述</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def CreateTime(self):
        r"""<p>集群创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>最后一次操作集群的时间</p><p>默认值：-</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def CuNum(self):
        r"""<p>CU 数量</p>
        :rtype: int
        """
        return self._CuNum

    @CuNum.setter
    def CuNum(self, CuNum):
        self._CuNum = CuNum

    @property
    def CuMem(self):
        r"""<p>CU 内存规格</p>
        :rtype: int
        """
        return self._CuMem

    @CuMem.setter
    def CuMem(self, CuMem):
        self._CuMem = CuMem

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
    def StatusDesc(self):
        r"""<p>状态描述</p>
        :rtype: str
        """
        return self._StatusDesc

    @StatusDesc.setter
    def StatusDesc(self, StatusDesc):
        self._StatusDesc = StatusDesc

    @property
    def CCNs(self):
        r"""<p>网络</p>
        :rtype: list of CCN
        """
        return self._CCNs

    @CCNs.setter
    def CCNs(self, CCNs):
        self._CCNs = CCNs

    @property
    def NetEnvironmentType(self):
        r"""<p>网络</p>
        :rtype: int
        """
        return self._NetEnvironmentType

    @NetEnvironmentType.setter
    def NetEnvironmentType(self, NetEnvironmentType):
        self._NetEnvironmentType = NetEnvironmentType

    @property
    def FreeCuNum(self):
        r"""<p>空闲 CU</p>
        :rtype: int
        """
        return self._FreeCuNum

    @FreeCuNum.setter
    def FreeCuNum(self, FreeCuNum):
        self._FreeCuNum = FreeCuNum

    @property
    def Tags(self):
        r"""<p>集群绑定的标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def IsolatedTime(self):
        r"""<p>集群隔离时间; 没隔离时间，则为 -</p><p>默认值：-</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IsolatedTime

    @IsolatedTime.setter
    def IsolatedTime(self, IsolatedTime):
        self._IsolatedTime = IsolatedTime

    @property
    def ExpireTime(self):
        r"""<p>集群过期时间; 没过期概念，则为 -</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def SecondsUntilExpiry(self):
        r"""<p>距离过期还有多少秒; 没过期概念，则为 -</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SecondsUntilExpiry

    @SecondsUntilExpiry.setter
    def SecondsUntilExpiry(self, SecondsUntilExpiry):
        self._SecondsUntilExpiry = SecondsUntilExpiry

    @property
    def AutoRenewFlag(self):
        r"""<p>自动续费标记，0 表示默认状态 (用户未设置，即初始状态，用户开通了预付费不停服特权会进行自动续费)， 1 表示自动续费，2表示明确不自动续费(用户设置)</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AutoRenewFlag

    @AutoRenewFlag.setter
    def AutoRenewFlag(self, AutoRenewFlag):
        self._AutoRenewFlag = AutoRenewFlag

    @property
    def DefaultCOSBucket(self):
        r"""<p>集群的默认 COS 存储桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DefaultCOSBucket

    @DefaultCOSBucket.setter
    def DefaultCOSBucket(self, DefaultCOSBucket):
        self._DefaultCOSBucket = DefaultCOSBucket

    @property
    def CLSLogSet(self):
        r"""<p>集群的CLS 日志集 LogSet</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CLSLogSet

    @CLSLogSet.setter
    def CLSLogSet(self, CLSLogSet):
        self._CLSLogSet = CLSLogSet

    @property
    def CLSTopicId(self):
        r"""<p>集群的CLS 日志主题 TopicId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CLSTopicId

    @CLSTopicId.setter
    def CLSTopicId(self, CLSTopicId):
        self._CLSTopicId = CLSTopicId

    @property
    def CLSLogName(self):
        r"""<p>集群的CLS 日志集  名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CLSLogName

    @CLSLogName.setter
    def CLSLogName(self, CLSLogName):
        self._CLSLogName = CLSLogName

    @property
    def CLSTopicName(self):
        r"""<p>集群的CLS 日志主题  名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CLSTopicName

    @CLSTopicName.setter
    def CLSTopicName(self, CLSTopicName):
        self._CLSTopicName = CLSTopicName

    @property
    def Version(self):
        r"""<p>集群的版本信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.ClusterVersion`
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def FreeCu(self):
        r"""<p>细粒度资源下的空闲CU</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._FreeCu

    @FreeCu.setter
    def FreeCu(self, FreeCu):
        self._FreeCu = FreeCu

    @property
    def DefaultLogCollectConf(self):
        r"""<p>集群的默认日志采集配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DefaultLogCollectConf

    @DefaultLogCollectConf.setter
    def DefaultLogCollectConf(self, DefaultLogCollectConf):
        self._DefaultLogCollectConf = DefaultLogCollectConf

    @property
    def CustomizedDNSEnabled(self):
        r"""<p>取值：0-没有设置，1-已设置，2-不允许设置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CustomizedDNSEnabled

    @CustomizedDNSEnabled.setter
    def CustomizedDNSEnabled(self, CustomizedDNSEnabled):
        self._CustomizedDNSEnabled = CustomizedDNSEnabled

    @property
    def Correlations(self):
        r"""<p>空间信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of WorkSpaceClusterItem
        """
        return self._Correlations

    @Correlations.setter
    def Correlations(self, Correlations):
        self._Correlations = Correlations

    @property
    def RunningCu(self):
        r"""<p>运行CU</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._RunningCu

    @RunningCu.setter
    def RunningCu(self, RunningCu):
        self._RunningCu = RunningCu

    @property
    def PayMode(self):
        r"""<p>0 后付费,1 预付费</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def IsNeedManageNode(self):
        r"""<p>前端区分 集群是否需要2CU逻辑 因为历史集群 变配不需要, default 1  新集群都需要</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsNeedManageNode

    @IsNeedManageNode.setter
    def IsNeedManageNode(self, IsNeedManageNode):
        self._IsNeedManageNode = IsNeedManageNode

    @property
    def ClusterSessions(self):
        r"""<p>session集群信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ClusterSession
        """
        return self._ClusterSessions

    @ClusterSessions.setter
    def ClusterSessions(self, ClusterSessions):
        self._ClusterSessions = ClusterSessions

    @property
    def ArchGeneration(self):
        r"""<p>V3版本 = 2</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ArchGeneration

    @ArchGeneration.setter
    def ArchGeneration(self, ArchGeneration):
        self._ArchGeneration = ArchGeneration

    @property
    def ClusterType(self):
        r"""<p>0:TKE, 1:EKS</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ClusterType

    @ClusterType.setter
    def ClusterType(self, ClusterType):
        self._ClusterType = ClusterType

    @property
    def Orders(self):
        r"""<p>订单信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Order
        """
        return self._Orders

    @Orders.setter
    def Orders(self, Orders):
        self._Orders = Orders

    @property
    def SqlGateways(self):
        r"""<p>Gateway信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SqlGatewayItem
        """
        return self._SqlGateways

    @SqlGateways.setter
    def SqlGateways(self, SqlGateways):
        self._SqlGateways = SqlGateways

    @property
    def WebUIType(self):
        r"""<p>0 公网访问 // 1 内网访问</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._WebUIType

    @WebUIType.setter
    def WebUIType(self, WebUIType):
        self._WebUIType = WebUIType

    @property
    def Type(self):
        r"""<p>2 独享集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def SubEks(self):
        r"""<p>子eks集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.SubEks`
        """
        return self._SubEks

    @SubEks.setter
    def SubEks(self, SubEks):
        self._SubEks = SubEks

    @property
    def AgentSerialId(self):
        r"""<p>上级集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentSerialId

    @AgentSerialId.setter
    def AgentSerialId(self, AgentSerialId):
        self._AgentSerialId = AgentSerialId

    @property
    def ResourceType(self):
        r"""<p>资源类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ResourceType

    @ResourceType.setter
    def ResourceType(self, ResourceType):
        self._ResourceType = ResourceType

    @property
    def BillingResourceMode(self):
        r"""<p>集群类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BillingResourceMode

    @BillingResourceMode.setter
    def BillingResourceMode(self, BillingResourceMode):
        self._BillingResourceMode = BillingResourceMode

    @property
    def MemRatio(self):
        r"""<p>Cu比例</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MemRatio

    @MemRatio.setter
    def MemRatio(self, MemRatio):
        self._MemRatio = MemRatio

    @property
    def CrossTenantEniMode(self):
        r"""<p>是否开启跨租户弹性网卡</p>
        :rtype: int
        """
        return self._CrossTenantEniMode

    @CrossTenantEniMode.setter
    def CrossTenantEniMode(self, CrossTenantEniMode):
        self._CrossTenantEniMode = CrossTenantEniMode

    @property
    def TotalCpu(self):
        r"""<p>总的CPU</p>
        :rtype: float
        """
        return self._TotalCpu

    @TotalCpu.setter
    def TotalCpu(self, TotalCpu):
        self._TotalCpu = TotalCpu

    @property
    def TotalMem(self):
        r"""<p>总的内存</p>
        :rtype: float
        """
        return self._TotalMem

    @TotalMem.setter
    def TotalMem(self, TotalMem):
        self._TotalMem = TotalMem

    @property
    def RunningCpu(self):
        r"""<p>运行的CPU</p>
        :rtype: float
        """
        return self._RunningCpu

    @RunningCpu.setter
    def RunningCpu(self, RunningCpu):
        self._RunningCpu = RunningCpu

    @property
    def RunningMem(self):
        r"""<p>运行的内存</p>
        :rtype: float
        """
        return self._RunningMem

    @RunningMem.setter
    def RunningMem(self, RunningMem):
        self._RunningMem = RunningMem

    @property
    def Setats(self):
        r"""<p>setats集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.Setats`
        """
        return self._Setats

    @Setats.setter
    def Setats(self, Setats):
        self._Setats = Setats

    @property
    def Yarns(self):
        r"""<p>[]</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of HadoopYarnItem
        """
        return self._Yarns

    @Yarns.setter
    def Yarns(self, Yarns):
        self._Yarns = Yarns

    @property
    def DeploymentMode(self):
        r"""<p>0 单可用区 1多可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DeploymentMode

    @DeploymentMode.setter
    def DeploymentMode(self, DeploymentMode):
        self._DeploymentMode = DeploymentMode

    @property
    def SlaveZones(self):
        r"""<p>备可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SlaveZone
        """
        return self._SlaveZones

    @SlaveZones.setter
    def SlaveZones(self, SlaveZones):
        self._SlaveZones = SlaveZones

    @property
    def LogCOSBucket(self):
        r"""<p>集群的日志cos存储</p>
        :rtype: str
        """
        return self._LogCOSBucket

    @LogCOSBucket.setter
    def LogCOSBucket(self, LogCOSBucket):
        self._LogCOSBucket = LogCOSBucket

    @property
    def CdcId(self):
        r"""<p>Cdc集群Id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CdcId

    @CdcId.setter
    def CdcId(self, CdcId):
        self._CdcId = CdcId

    @property
    def ClusterProcessMsg(self):
        r"""<p>集群进度</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterProcessMsg

    @ClusterProcessMsg.setter
    def ClusterProcessMsg(self, ClusterProcessMsg):
        self._ClusterProcessMsg = ClusterProcessMsg

    @property
    def MaxCuPerJob(self):
        r"""<p>单作业最大可配置 CU 数</p>
        :rtype: int
        """
        return self._MaxCuPerJob

    @MaxCuPerJob.setter
    def MaxCuPerJob(self, MaxCuPerJob):
        self._MaxCuPerJob = MaxCuPerJob

    @property
    def HiveMetastore(self):
        r"""<p>元数据服务信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.HiveMetastoreInfo`
        """
        return self._HiveMetastore

    @HiveMetastore.setter
    def HiveMetastore(self, HiveMetastore):
        self._HiveMetastore = HiveMetastore

    @property
    def SecurityGroupIds(self):
        r"""<p>安全组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._SecurityGroupIds

    @SecurityGroupIds.setter
    def SecurityGroupIds(self, SecurityGroupIds):
        self._SecurityGroupIds = SecurityGroupIds

    @property
    def NetEniType(self):
        r"""<p>弹性网卡方案，0：POD弹性网卡，1：Node弹性网卡。</p><p>枚举值：</p><ul><li>0： POD弹性网卡</li><li>1： Node弹性网卡</li></ul>
        :rtype: int
        """
        return self._NetEniType

    @NetEniType.setter
    def NetEniType(self, NetEniType):
        self._NetEniType = NetEniType

    @property
    def ClusterBuckets(self):
        r"""<p>桶列表信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ClusterBucketInfo
        """
        return self._ClusterBuckets

    @ClusterBuckets.setter
    def ClusterBuckets(self, ClusterBuckets):
        self._ClusterBuckets = ClusterBuckets

    @property
    def IsolationPolicyVersion(self):
        r"""<p>集群隔离时间，0为7天，1为15天</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsolationPolicyVersion

    @IsolationPolicyVersion.setter
    def IsolationPolicyVersion(self, IsolationPolicyVersion):
        self._IsolationPolicyVersion = IsolationPolicyVersion


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        self._Name = params.get("Name")
        self._Region = params.get("Region")
        self._AppId = params.get("AppId")
        self._OwnerUin = params.get("OwnerUin")
        self._CreatorUin = params.get("CreatorUin")
        self._Status = params.get("Status")
        self._Remark = params.get("Remark")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._CuNum = params.get("CuNum")
        self._CuMem = params.get("CuMem")
        self._Zone = params.get("Zone")
        self._StatusDesc = params.get("StatusDesc")
        if params.get("CCNs") is not None:
            self._CCNs = []
            for item in params.get("CCNs"):
                obj = CCN()
                obj._deserialize(item)
                self._CCNs.append(obj)
        self._NetEnvironmentType = params.get("NetEnvironmentType")
        self._FreeCuNum = params.get("FreeCuNum")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._IsolatedTime = params.get("IsolatedTime")
        self._ExpireTime = params.get("ExpireTime")
        self._SecondsUntilExpiry = params.get("SecondsUntilExpiry")
        self._AutoRenewFlag = params.get("AutoRenewFlag")
        self._DefaultCOSBucket = params.get("DefaultCOSBucket")
        self._CLSLogSet = params.get("CLSLogSet")
        self._CLSTopicId = params.get("CLSTopicId")
        self._CLSLogName = params.get("CLSLogName")
        self._CLSTopicName = params.get("CLSTopicName")
        if params.get("Version") is not None:
            self._Version = ClusterVersion()
            self._Version._deserialize(params.get("Version"))
        self._FreeCu = params.get("FreeCu")
        self._DefaultLogCollectConf = params.get("DefaultLogCollectConf")
        self._CustomizedDNSEnabled = params.get("CustomizedDNSEnabled")
        if params.get("Correlations") is not None:
            self._Correlations = []
            for item in params.get("Correlations"):
                obj = WorkSpaceClusterItem()
                obj._deserialize(item)
                self._Correlations.append(obj)
        self._RunningCu = params.get("RunningCu")
        self._PayMode = params.get("PayMode")
        self._IsNeedManageNode = params.get("IsNeedManageNode")
        if params.get("ClusterSessions") is not None:
            self._ClusterSessions = []
            for item in params.get("ClusterSessions"):
                obj = ClusterSession()
                obj._deserialize(item)
                self._ClusterSessions.append(obj)
        self._ArchGeneration = params.get("ArchGeneration")
        self._ClusterType = params.get("ClusterType")
        if params.get("Orders") is not None:
            self._Orders = []
            for item in params.get("Orders"):
                obj = Order()
                obj._deserialize(item)
                self._Orders.append(obj)
        if params.get("SqlGateways") is not None:
            self._SqlGateways = []
            for item in params.get("SqlGateways"):
                obj = SqlGatewayItem()
                obj._deserialize(item)
                self._SqlGateways.append(obj)
        self._WebUIType = params.get("WebUIType")
        self._Type = params.get("Type")
        if params.get("SubEks") is not None:
            self._SubEks = SubEks()
            self._SubEks._deserialize(params.get("SubEks"))
        self._AgentSerialId = params.get("AgentSerialId")
        self._ResourceType = params.get("ResourceType")
        self._BillingResourceMode = params.get("BillingResourceMode")
        self._MemRatio = params.get("MemRatio")
        self._CrossTenantEniMode = params.get("CrossTenantEniMode")
        self._TotalCpu = params.get("TotalCpu")
        self._TotalMem = params.get("TotalMem")
        self._RunningCpu = params.get("RunningCpu")
        self._RunningMem = params.get("RunningMem")
        if params.get("Setats") is not None:
            self._Setats = Setats()
            self._Setats._deserialize(params.get("Setats"))
        if params.get("Yarns") is not None:
            self._Yarns = []
            for item in params.get("Yarns"):
                obj = HadoopYarnItem()
                obj._deserialize(item)
                self._Yarns.append(obj)
        self._DeploymentMode = params.get("DeploymentMode")
        if params.get("SlaveZones") is not None:
            self._SlaveZones = []
            for item in params.get("SlaveZones"):
                obj = SlaveZone()
                obj._deserialize(item)
                self._SlaveZones.append(obj)
        self._LogCOSBucket = params.get("LogCOSBucket")
        self._CdcId = params.get("CdcId")
        self._ClusterProcessMsg = params.get("ClusterProcessMsg")
        self._MaxCuPerJob = params.get("MaxCuPerJob")
        if params.get("HiveMetastore") is not None:
            self._HiveMetastore = HiveMetastoreInfo()
            self._HiveMetastore._deserialize(params.get("HiveMetastore"))
        self._SecurityGroupIds = params.get("SecurityGroupIds")
        self._NetEniType = params.get("NetEniType")
        if params.get("ClusterBuckets") is not None:
            self._ClusterBuckets = []
            for item in params.get("ClusterBuckets"):
                obj = ClusterBucketInfo()
                obj._deserialize(item)
                self._ClusterBuckets.append(obj)
        self._IsolationPolicyVersion = params.get("IsolationPolicyVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ClusterBucketInfo(AbstractModel):
    r"""ClusterBucketInfo 结构

    """

    def __init__(self):
        r"""
        :param _SerialId: <p>桶唯一id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SerialId: str
        :param _ClusterId: <p>集群id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterId: int
        :param _Bucket: <p>桶名字</p>
        :type Bucket: str
        :param _BucketType: <p>桶类型</p><p>枚举值：</p><ul><li>0： 普通桶</li><li>1： 加速桶</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type BucketType: int
        :param _AuthMode: <p>鉴权类型</p><p>枚举值：</p><ul><li>0： 不鉴权</li><li>1： 鉴权</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type AuthMode: int
        :param _IsDefault: <p>是否默认属性</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsDefault: int
        :param _Status: <p>桶状态</p><p>枚举值：</p><ul><li>1： 正常</li><li>0： 禁用</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _JobCount: <p>作业数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobCount: int
        :param _Region: <p>地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _CreateTime: <p>创建时间</p><p>参数格式：yyyy-MM-dd HH:mm:ss</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间</p><p>参数格式：yyyy-MM-dd HH:mm:ss</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        """
        self._SerialId = None
        self._ClusterId = None
        self._Bucket = None
        self._BucketType = None
        self._AuthMode = None
        self._IsDefault = None
        self._Status = None
        self._JobCount = None
        self._Region = None
        self._CreateTime = None
        self._UpdateTime = None

    @property
    def SerialId(self):
        r"""<p>桶唯一id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def ClusterId(self):
        r"""<p>集群id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def Bucket(self):
        r"""<p>桶名字</p>
        :rtype: str
        """
        return self._Bucket

    @Bucket.setter
    def Bucket(self, Bucket):
        self._Bucket = Bucket

    @property
    def BucketType(self):
        r"""<p>桶类型</p><p>枚举值：</p><ul><li>0： 普通桶</li><li>1： 加速桶</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._BucketType

    @BucketType.setter
    def BucketType(self, BucketType):
        self._BucketType = BucketType

    @property
    def AuthMode(self):
        r"""<p>鉴权类型</p><p>枚举值：</p><ul><li>0： 不鉴权</li><li>1： 鉴权</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AuthMode

    @AuthMode.setter
    def AuthMode(self, AuthMode):
        self._AuthMode = AuthMode

    @property
    def IsDefault(self):
        r"""<p>是否默认属性</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsDefault

    @IsDefault.setter
    def IsDefault(self, IsDefault):
        self._IsDefault = IsDefault

    @property
    def Status(self):
        r"""<p>桶状态</p><p>枚举值：</p><ul><li>1： 正常</li><li>0： 禁用</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def JobCount(self):
        r"""<p>作业数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._JobCount

    @JobCount.setter
    def JobCount(self, JobCount):
        self._JobCount = JobCount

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
    def CreateTime(self):
        r"""<p>创建时间</p><p>参数格式：yyyy-MM-dd HH:mm:ss</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间</p><p>参数格式：yyyy-MM-dd HH:mm:ss</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime


    def _deserialize(self, params):
        self._SerialId = params.get("SerialId")
        self._ClusterId = params.get("ClusterId")
        self._Bucket = params.get("Bucket")
        self._BucketType = params.get("BucketType")
        self._AuthMode = params.get("AuthMode")
        self._IsDefault = params.get("IsDefault")
        self._Status = params.get("Status")
        self._JobCount = params.get("JobCount")
        self._Region = params.get("Region")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ClusterGroupSetItem(AbstractModel):
    r"""工作空间集群组信息

    """

    def __init__(self):
        r"""
        :param _ClusterId: clusterGroup 的 SerialId
        :type ClusterId: str
        :param _Name: 集群名称
        :type Name: str
        :param _Region: 地域
        :type Region: str
        :param _Zone: 区
        :type Zone: str
        :param _AppId: 账号 APPID
        :type AppId: int
        :param _OwnerUin: 主账号 UIN
        :type OwnerUin: str
        :param _CreatorUin: 创建账号 UIN
        :type CreatorUin: str
        :param _CuNum: CU 数量
        :type CuNum: int
        :param _CuMem: CU 内存规格
        :type CuMem: int
        :param _Status: 集群状态, 1 未初始化,，3 初始化中，2 运行中
        :type Status: int
        :param _StatusDesc: 状态描述
        :type StatusDesc: str
        :param _CreateTime: 集群创建时间
        :type CreateTime: str
        :param _UpdateTime: 最后一次操作集群的时间
        :type UpdateTime: str
        :param _Remark: 描述
        :type Remark: str
        :param _NetEnvironmentType: 网络
        :type NetEnvironmentType: int
        :param _FreeCuNum: 空闲 CU
        :type FreeCuNum: int
        :param _FreeCu: 细粒度资源下的空闲CU
        :type FreeCu: float
        :param _RunningCu: 运行中CU
        :type RunningCu: float
        :param _PayMode: 付费模式
        :type PayMode: int
        :param _SubEks: 弹性
注意：此字段可能返回 null，表示取不到有效值。
        :type SubEks: :class:`tencentcloud.oceanus.v20190422.models.SubEks`
        :param _BillingResourceMode: 默认 "" 包销模式 "exclusiveSale"
注意：此字段可能返回 null，表示取不到有效值。
        :type BillingResourceMode: str
        :param _TotalCpu: TotalCpu
        :type TotalCpu: float
        :param _TotalMem: TotalMem
        :type TotalMem: float
        :param _RunningCpu: RunningCpu
        :type RunningCpu: float
        :param _RunningMem: RunningMem
        :type RunningMem: float
        """
        self._ClusterId = None
        self._Name = None
        self._Region = None
        self._Zone = None
        self._AppId = None
        self._OwnerUin = None
        self._CreatorUin = None
        self._CuNum = None
        self._CuMem = None
        self._Status = None
        self._StatusDesc = None
        self._CreateTime = None
        self._UpdateTime = None
        self._Remark = None
        self._NetEnvironmentType = None
        self._FreeCuNum = None
        self._FreeCu = None
        self._RunningCu = None
        self._PayMode = None
        self._SubEks = None
        self._BillingResourceMode = None
        self._TotalCpu = None
        self._TotalMem = None
        self._RunningCpu = None
        self._RunningMem = None

    @property
    def ClusterId(self):
        r"""clusterGroup 的 SerialId
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def Name(self):
        r"""集群名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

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
        r"""区
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def AppId(self):
        r"""账号 APPID
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def OwnerUin(self):
        r"""主账号 UIN
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def CreatorUin(self):
        r"""创建账号 UIN
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def CuNum(self):
        r"""CU 数量
        :rtype: int
        """
        return self._CuNum

    @CuNum.setter
    def CuNum(self, CuNum):
        self._CuNum = CuNum

    @property
    def CuMem(self):
        r"""CU 内存规格
        :rtype: int
        """
        return self._CuMem

    @CuMem.setter
    def CuMem(self, CuMem):
        self._CuMem = CuMem

    @property
    def Status(self):
        r"""集群状态, 1 未初始化,，3 初始化中，2 运行中
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StatusDesc(self):
        r"""状态描述
        :rtype: str
        """
        return self._StatusDesc

    @StatusDesc.setter
    def StatusDesc(self, StatusDesc):
        self._StatusDesc = StatusDesc

    @property
    def CreateTime(self):
        r"""集群创建时间
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""最后一次操作集群的时间
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Remark(self):
        r"""描述
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def NetEnvironmentType(self):
        r"""网络
        :rtype: int
        """
        return self._NetEnvironmentType

    @NetEnvironmentType.setter
    def NetEnvironmentType(self, NetEnvironmentType):
        self._NetEnvironmentType = NetEnvironmentType

    @property
    def FreeCuNum(self):
        r"""空闲 CU
        :rtype: int
        """
        return self._FreeCuNum

    @FreeCuNum.setter
    def FreeCuNum(self, FreeCuNum):
        self._FreeCuNum = FreeCuNum

    @property
    def FreeCu(self):
        r"""细粒度资源下的空闲CU
        :rtype: float
        """
        return self._FreeCu

    @FreeCu.setter
    def FreeCu(self, FreeCu):
        self._FreeCu = FreeCu

    @property
    def RunningCu(self):
        r"""运行中CU
        :rtype: float
        """
        return self._RunningCu

    @RunningCu.setter
    def RunningCu(self, RunningCu):
        self._RunningCu = RunningCu

    @property
    def PayMode(self):
        r"""付费模式
        :rtype: int
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def SubEks(self):
        r"""弹性
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.SubEks`
        """
        return self._SubEks

    @SubEks.setter
    def SubEks(self, SubEks):
        self._SubEks = SubEks

    @property
    def BillingResourceMode(self):
        r"""默认 "" 包销模式 "exclusiveSale"
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BillingResourceMode

    @BillingResourceMode.setter
    def BillingResourceMode(self, BillingResourceMode):
        self._BillingResourceMode = BillingResourceMode

    @property
    def TotalCpu(self):
        r"""TotalCpu
        :rtype: float
        """
        return self._TotalCpu

    @TotalCpu.setter
    def TotalCpu(self, TotalCpu):
        self._TotalCpu = TotalCpu

    @property
    def TotalMem(self):
        r"""TotalMem
        :rtype: float
        """
        return self._TotalMem

    @TotalMem.setter
    def TotalMem(self, TotalMem):
        self._TotalMem = TotalMem

    @property
    def RunningCpu(self):
        r"""RunningCpu
        :rtype: float
        """
        return self._RunningCpu

    @RunningCpu.setter
    def RunningCpu(self, RunningCpu):
        self._RunningCpu = RunningCpu

    @property
    def RunningMem(self):
        r"""RunningMem
        :rtype: float
        """
        return self._RunningMem

    @RunningMem.setter
    def RunningMem(self, RunningMem):
        self._RunningMem = RunningMem


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        self._Name = params.get("Name")
        self._Region = params.get("Region")
        self._Zone = params.get("Zone")
        self._AppId = params.get("AppId")
        self._OwnerUin = params.get("OwnerUin")
        self._CreatorUin = params.get("CreatorUin")
        self._CuNum = params.get("CuNum")
        self._CuMem = params.get("CuMem")
        self._Status = params.get("Status")
        self._StatusDesc = params.get("StatusDesc")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._Remark = params.get("Remark")
        self._NetEnvironmentType = params.get("NetEnvironmentType")
        self._FreeCuNum = params.get("FreeCuNum")
        self._FreeCu = params.get("FreeCu")
        self._RunningCu = params.get("RunningCu")
        self._PayMode = params.get("PayMode")
        if params.get("SubEks") is not None:
            self._SubEks = SubEks()
            self._SubEks._deserialize(params.get("SubEks"))
        self._BillingResourceMode = params.get("BillingResourceMode")
        self._TotalCpu = params.get("TotalCpu")
        self._TotalMem = params.get("TotalMem")
        self._RunningCpu = params.get("RunningCpu")
        self._RunningMem = params.get("RunningMem")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ClusterSession(AbstractModel):
    r"""session集群信息

    """

    def __init__(self):
        r"""
        :param _ClusterGroupSerialId: <p>集群SerialId</p>
        :type ClusterGroupSerialId: str
        :param _AppId: <p>创建者appId</p>
        :type AppId: int
        :param _OwnerUin: <p>创建者主账号</p>
        :type OwnerUin: str
        :param _CreatorUin: <p>创建者账号</p>
        :type CreatorUin: str
        :param _Region: <p>区域</p>
        :type Region: str
        :param _Zone: <p>zone</p>
        :type Zone: str
        :param _Status: <p>Session集群状态</p>
        :type Status: int
        :param _CuNum: <p>Session集群消耗的cu数量</p>
        :type CuNum: float
        :param _FlinkVersion: <p>Session集群的Flink版本</p>
        :type FlinkVersion: str
        :param _WebUIUrl: <p>session集群FlinkUi地址</p>
        :type WebUIUrl: str
        :param _Properties: <p>session集群高级参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Properties: list of Property
        :param _ResourceRefs: <p>引用资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResourceRefs: list of SessionClusterRefItem
        :param _JobManagerCuSpec: <p>JobManager的规格</p>
        :type JobManagerCuSpec: float
        :param _TaskManagerCuSpec: <p>TaskManager的规格</p>
        :type TaskManagerCuSpec: float
        :param _TaskManagerNum: <p>TaskManager启动的数量</p>
        :type TaskManagerNum: int
        :param _CreateTime: <p>创建时间</p>
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间</p>
        :type UpdateTime: str
        :param _JobManagerCpu: <p>JobManagerCpu</p>
        :type JobManagerCpu: float
        :param _JobManagerMem: <p>JobManagerMem</p>
        :type JobManagerMem: float
        :param _TaskManagerCpu: <p>TaskManagerCpu</p>
        :type TaskManagerCpu: float
        :param _TaskManagerMem: <p>TaskManagerMem</p>
        :type TaskManagerMem: float
        :param _JdkVersion: <p>jdk版本</p>
        :type JdkVersion: str
        :param _Description: <p>描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _Name: <p>名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _SerialId: <p>session集群SerialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SerialId: str
        :param _ClusterGroupName: <p>集群名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterGroupName: str
        :param _TotalCpu: <p>cu</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCpu: float
        :param _TotalMem: <p>使用Mem</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalMem: float
        :param _WorkSpaceId: <p>空间Id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkSpaceId: str
        :param _WorkSpaceName: <p>空间名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkSpaceName: str
        :param _Tags: <p>标签列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of Tag
        :param _LogConfig: <p>采集日志配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LogConfig: str
        :param _UpdateUin: <p>更新用户</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateUin: str
        """
        self._ClusterGroupSerialId = None
        self._AppId = None
        self._OwnerUin = None
        self._CreatorUin = None
        self._Region = None
        self._Zone = None
        self._Status = None
        self._CuNum = None
        self._FlinkVersion = None
        self._WebUIUrl = None
        self._Properties = None
        self._ResourceRefs = None
        self._JobManagerCuSpec = None
        self._TaskManagerCuSpec = None
        self._TaskManagerNum = None
        self._CreateTime = None
        self._UpdateTime = None
        self._JobManagerCpu = None
        self._JobManagerMem = None
        self._TaskManagerCpu = None
        self._TaskManagerMem = None
        self._JdkVersion = None
        self._Description = None
        self._Name = None
        self._SerialId = None
        self._ClusterGroupName = None
        self._TotalCpu = None
        self._TotalMem = None
        self._WorkSpaceId = None
        self._WorkSpaceName = None
        self._Tags = None
        self._LogConfig = None
        self._UpdateUin = None

    @property
    def ClusterGroupSerialId(self):
        r"""<p>集群SerialId</p>
        :rtype: str
        """
        return self._ClusterGroupSerialId

    @ClusterGroupSerialId.setter
    def ClusterGroupSerialId(self, ClusterGroupSerialId):
        self._ClusterGroupSerialId = ClusterGroupSerialId

    @property
    def AppId(self):
        r"""<p>创建者appId</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def OwnerUin(self):
        r"""<p>创建者主账号</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def CreatorUin(self):
        r"""<p>创建者账号</p>
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def Region(self):
        r"""<p>区域</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Zone(self):
        r"""<p>zone</p>
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def Status(self):
        r"""<p>Session集群状态</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CuNum(self):
        r"""<p>Session集群消耗的cu数量</p>
        :rtype: float
        """
        return self._CuNum

    @CuNum.setter
    def CuNum(self, CuNum):
        self._CuNum = CuNum

    @property
    def FlinkVersion(self):
        r"""<p>Session集群的Flink版本</p>
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def WebUIUrl(self):
        r"""<p>session集群FlinkUi地址</p>
        :rtype: str
        """
        return self._WebUIUrl

    @WebUIUrl.setter
    def WebUIUrl(self, WebUIUrl):
        self._WebUIUrl = WebUIUrl

    @property
    def Properties(self):
        r"""<p>session集群高级参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Property
        """
        return self._Properties

    @Properties.setter
    def Properties(self, Properties):
        self._Properties = Properties

    @property
    def ResourceRefs(self):
        r"""<p>引用资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SessionClusterRefItem
        """
        return self._ResourceRefs

    @ResourceRefs.setter
    def ResourceRefs(self, ResourceRefs):
        self._ResourceRefs = ResourceRefs

    @property
    def JobManagerCuSpec(self):
        r"""<p>JobManager的规格</p>
        :rtype: float
        """
        return self._JobManagerCuSpec

    @JobManagerCuSpec.setter
    def JobManagerCuSpec(self, JobManagerCuSpec):
        self._JobManagerCuSpec = JobManagerCuSpec

    @property
    def TaskManagerCuSpec(self):
        r"""<p>TaskManager的规格</p>
        :rtype: float
        """
        return self._TaskManagerCuSpec

    @TaskManagerCuSpec.setter
    def TaskManagerCuSpec(self, TaskManagerCuSpec):
        self._TaskManagerCuSpec = TaskManagerCuSpec

    @property
    def TaskManagerNum(self):
        r"""<p>TaskManager启动的数量</p>
        :rtype: int
        """
        return self._TaskManagerNum

    @TaskManagerNum.setter
    def TaskManagerNum(self, TaskManagerNum):
        self._TaskManagerNum = TaskManagerNum

    @property
    def CreateTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def JobManagerCpu(self):
        r"""<p>JobManagerCpu</p>
        :rtype: float
        """
        return self._JobManagerCpu

    @JobManagerCpu.setter
    def JobManagerCpu(self, JobManagerCpu):
        self._JobManagerCpu = JobManagerCpu

    @property
    def JobManagerMem(self):
        r"""<p>JobManagerMem</p>
        :rtype: float
        """
        return self._JobManagerMem

    @JobManagerMem.setter
    def JobManagerMem(self, JobManagerMem):
        self._JobManagerMem = JobManagerMem

    @property
    def TaskManagerCpu(self):
        r"""<p>TaskManagerCpu</p>
        :rtype: float
        """
        return self._TaskManagerCpu

    @TaskManagerCpu.setter
    def TaskManagerCpu(self, TaskManagerCpu):
        self._TaskManagerCpu = TaskManagerCpu

    @property
    def TaskManagerMem(self):
        r"""<p>TaskManagerMem</p>
        :rtype: float
        """
        return self._TaskManagerMem

    @TaskManagerMem.setter
    def TaskManagerMem(self, TaskManagerMem):
        self._TaskManagerMem = TaskManagerMem

    @property
    def JdkVersion(self):
        r"""<p>jdk版本</p>
        :rtype: str
        """
        return self._JdkVersion

    @JdkVersion.setter
    def JdkVersion(self, JdkVersion):
        self._JdkVersion = JdkVersion

    @property
    def Description(self):
        r"""<p>描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Name(self):
        r"""<p>名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def SerialId(self):
        r"""<p>session集群SerialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def ClusterGroupName(self):
        r"""<p>集群名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterGroupName

    @ClusterGroupName.setter
    def ClusterGroupName(self, ClusterGroupName):
        self._ClusterGroupName = ClusterGroupName

    @property
    def TotalCpu(self):
        r"""<p>cu</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._TotalCpu

    @TotalCpu.setter
    def TotalCpu(self, TotalCpu):
        self._TotalCpu = TotalCpu

    @property
    def TotalMem(self):
        r"""<p>使用Mem</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._TotalMem

    @TotalMem.setter
    def TotalMem(self, TotalMem):
        self._TotalMem = TotalMem

    @property
    def WorkSpaceId(self):
        r"""<p>空间Id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def WorkSpaceName(self):
        r"""<p>空间名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WorkSpaceName

    @WorkSpaceName.setter
    def WorkSpaceName(self, WorkSpaceName):
        self._WorkSpaceName = WorkSpaceName

    @property
    def Tags(self):
        r"""<p>标签列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def LogConfig(self):
        r"""<p>采集日志配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LogConfig

    @LogConfig.setter
    def LogConfig(self, LogConfig):
        self._LogConfig = LogConfig

    @property
    def UpdateUin(self):
        r"""<p>更新用户</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateUin

    @UpdateUin.setter
    def UpdateUin(self, UpdateUin):
        self._UpdateUin = UpdateUin


    def _deserialize(self, params):
        self._ClusterGroupSerialId = params.get("ClusterGroupSerialId")
        self._AppId = params.get("AppId")
        self._OwnerUin = params.get("OwnerUin")
        self._CreatorUin = params.get("CreatorUin")
        self._Region = params.get("Region")
        self._Zone = params.get("Zone")
        self._Status = params.get("Status")
        self._CuNum = params.get("CuNum")
        self._FlinkVersion = params.get("FlinkVersion")
        self._WebUIUrl = params.get("WebUIUrl")
        if params.get("Properties") is not None:
            self._Properties = []
            for item in params.get("Properties"):
                obj = Property()
                obj._deserialize(item)
                self._Properties.append(obj)
        if params.get("ResourceRefs") is not None:
            self._ResourceRefs = []
            for item in params.get("ResourceRefs"):
                obj = SessionClusterRefItem()
                obj._deserialize(item)
                self._ResourceRefs.append(obj)
        self._JobManagerCuSpec = params.get("JobManagerCuSpec")
        self._TaskManagerCuSpec = params.get("TaskManagerCuSpec")
        self._TaskManagerNum = params.get("TaskManagerNum")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._JobManagerCpu = params.get("JobManagerCpu")
        self._JobManagerMem = params.get("JobManagerMem")
        self._TaskManagerCpu = params.get("TaskManagerCpu")
        self._TaskManagerMem = params.get("TaskManagerMem")
        self._JdkVersion = params.get("JdkVersion")
        self._Description = params.get("Description")
        self._Name = params.get("Name")
        self._SerialId = params.get("SerialId")
        self._ClusterGroupName = params.get("ClusterGroupName")
        self._TotalCpu = params.get("TotalCpu")
        self._TotalMem = params.get("TotalMem")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._WorkSpaceName = params.get("WorkSpaceName")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._LogConfig = params.get("LogConfig")
        self._UpdateUin = params.get("UpdateUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ClusterVersion(AbstractModel):
    r"""集群的版本相关信息

    """

    def __init__(self):
        r"""
        :param _Flink: 集群的Flink版本
注意：此字段可能返回 null，表示取不到有效值。
        :type Flink: str
        :param _SupportedFlink: 集群支持的Flink版本
注意：此字段可能返回 null，表示取不到有效值。
        :type SupportedFlink: list of str
        :param _JdkSupportVersion: jdk支持版本
        :type JdkSupportVersion: list of FlinkJdkVersion
        """
        self._Flink = None
        self._SupportedFlink = None
        self._JdkSupportVersion = None

    @property
    def Flink(self):
        r"""集群的Flink版本
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Flink

    @Flink.setter
    def Flink(self, Flink):
        self._Flink = Flink

    @property
    def SupportedFlink(self):
        r"""集群支持的Flink版本
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._SupportedFlink

    @SupportedFlink.setter
    def SupportedFlink(self, SupportedFlink):
        self._SupportedFlink = SupportedFlink

    @property
    def JdkSupportVersion(self):
        r"""jdk支持版本
        :rtype: list of FlinkJdkVersion
        """
        return self._JdkSupportVersion

    @JdkSupportVersion.setter
    def JdkSupportVersion(self, JdkSupportVersion):
        self._JdkSupportVersion = JdkSupportVersion


    def _deserialize(self, params):
        self._Flink = params.get("Flink")
        self._SupportedFlink = params.get("SupportedFlink")
        if params.get("JdkSupportVersion") is not None:
            self._JdkSupportVersion = []
            for item in params.get("JdkSupportVersion"):
                obj = FlinkJdkVersion()
                obj._deserialize(item)
                self._JdkSupportVersion.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Connectors(AbstractModel):
    r"""解析Connector

    """

    def __init__(self):
        r"""
        :param _ConnectionMethod: 连接方式
        :type ConnectionMethod: str
        :param _Connector: 连接器名称
        :type Connector: str
        :param _Existed: 是否已经被使用
        :type Existed: bool
        """
        self._ConnectionMethod = None
        self._Connector = None
        self._Existed = None

    @property
    def ConnectionMethod(self):
        r"""连接方式
        :rtype: str
        """
        return self._ConnectionMethod

    @ConnectionMethod.setter
    def ConnectionMethod(self, ConnectionMethod):
        self._ConnectionMethod = ConnectionMethod

    @property
    def Connector(self):
        r"""连接器名称
        :rtype: str
        """
        return self._Connector

    @Connector.setter
    def Connector(self, Connector):
        self._Connector = Connector

    @property
    def Existed(self):
        r"""是否已经被使用
        :rtype: bool
        """
        return self._Existed

    @Existed.setter
    def Existed(self, Existed):
        self._Existed = Existed


    def _deserialize(self, params):
        self._ConnectionMethod = params.get("ConnectionMethod")
        self._Connector = params.get("Connector")
        self._Existed = params.get("Existed")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CopyJobItem(AbstractModel):
    r"""复制作业单条明细

    """

    def __init__(self):
        r"""
        :param _SourceId: <p>需要复制的作业serial id</p>
        :type SourceId: str
        :param _TargetClusterId: <p>目标集群的cluster serial id</p>
        :type TargetClusterId: str
        :param _SourceName: <p>需要复制的作业名称</p>
        :type SourceName: str
        :param _TargetName: <p>新作业的名称</p>
        :type TargetName: str
        :param _TargetFolderId: <p>新作业的目录id</p>
        :type TargetFolderId: str
        :param _JobType: <p>作业类型</p><p>枚举值：</p><ul><li>1： sql作业</li><li>2： jar作业</li><li>4： python作业</li></ul>
        :type JobType: int
        """
        self._SourceId = None
        self._TargetClusterId = None
        self._SourceName = None
        self._TargetName = None
        self._TargetFolderId = None
        self._JobType = None

    @property
    def SourceId(self):
        r"""<p>需要复制的作业serial id</p>
        :rtype: str
        """
        return self._SourceId

    @SourceId.setter
    def SourceId(self, SourceId):
        self._SourceId = SourceId

    @property
    def TargetClusterId(self):
        r"""<p>目标集群的cluster serial id</p>
        :rtype: str
        """
        return self._TargetClusterId

    @TargetClusterId.setter
    def TargetClusterId(self, TargetClusterId):
        self._TargetClusterId = TargetClusterId

    @property
    def SourceName(self):
        r"""<p>需要复制的作业名称</p>
        :rtype: str
        """
        return self._SourceName

    @SourceName.setter
    def SourceName(self, SourceName):
        self._SourceName = SourceName

    @property
    def TargetName(self):
        r"""<p>新作业的名称</p>
        :rtype: str
        """
        return self._TargetName

    @TargetName.setter
    def TargetName(self, TargetName):
        self._TargetName = TargetName

    @property
    def TargetFolderId(self):
        r"""<p>新作业的目录id</p>
        :rtype: str
        """
        return self._TargetFolderId

    @TargetFolderId.setter
    def TargetFolderId(self, TargetFolderId):
        self._TargetFolderId = TargetFolderId

    @property
    def JobType(self):
        r"""<p>作业类型</p><p>枚举值：</p><ul><li>1： sql作业</li><li>2： jar作业</li><li>4： python作业</li></ul>
        :rtype: int
        """
        return self._JobType

    @JobType.setter
    def JobType(self, JobType):
        self._JobType = JobType


    def _deserialize(self, params):
        self._SourceId = params.get("SourceId")
        self._TargetClusterId = params.get("TargetClusterId")
        self._SourceName = params.get("SourceName")
        self._TargetName = params.get("TargetName")
        self._TargetFolderId = params.get("TargetFolderId")
        self._JobType = params.get("JobType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CopyJobResult(AbstractModel):
    r"""复制作业单条明细结果

    """

    def __init__(self):
        r"""
        :param _JobId: 原作业id
注意：此字段可能返回 null，表示取不到有效值。
        :type JobId: str
        :param _JobName: 原作业名称
注意：此字段可能返回 null，表示取不到有效值。
        :type JobName: str
        :param _TargetJobName: 新作业名称
注意：此字段可能返回 null，表示取不到有效值。
        :type TargetJobName: str
        :param _TargetJobId: 新作业id
注意：此字段可能返回 null，表示取不到有效值。
        :type TargetJobId: str
        :param _Message: 失败时候的信息
注意：此字段可能返回 null，表示取不到有效值。
        :type Message: str
        :param _Result: 0 成功  -1 失败
注意：此字段可能返回 null，表示取不到有效值。
        :type Result: int
        :param _ClusterName: 目标集群名称
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterName: str
        :param _ClusterId: 目标集群id
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterId: str
        :param _JobType: 作业类型
注意：此字段可能返回 null，表示取不到有效值。
        :type JobType: int
        """
        self._JobId = None
        self._JobName = None
        self._TargetJobName = None
        self._TargetJobId = None
        self._Message = None
        self._Result = None
        self._ClusterName = None
        self._ClusterId = None
        self._JobType = None

    @property
    def JobId(self):
        r"""原作业id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def JobName(self):
        r"""原作业名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._JobName

    @JobName.setter
    def JobName(self, JobName):
        self._JobName = JobName

    @property
    def TargetJobName(self):
        r"""新作业名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TargetJobName

    @TargetJobName.setter
    def TargetJobName(self, TargetJobName):
        self._TargetJobName = TargetJobName

    @property
    def TargetJobId(self):
        r"""新作业id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TargetJobId

    @TargetJobId.setter
    def TargetJobId(self, TargetJobId):
        self._TargetJobId = TargetJobId

    @property
    def Message(self):
        r"""失败时候的信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def Result(self):
        r"""0 成功  -1 失败
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Result

    @Result.setter
    def Result(self, Result):
        self._Result = Result

    @property
    def ClusterName(self):
        r"""目标集群名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def ClusterId(self):
        r"""目标集群id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def JobType(self):
        r"""作业类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._JobType

    @JobType.setter
    def JobType(self, JobType):
        self._JobType = JobType


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._JobName = params.get("JobName")
        self._TargetJobName = params.get("TargetJobName")
        self._TargetJobId = params.get("TargetJobId")
        self._Message = params.get("Message")
        self._Result = params.get("Result")
        self._ClusterName = params.get("ClusterName")
        self._ClusterId = params.get("ClusterId")
        self._JobType = params.get("JobType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CopyJobsRequest(AbstractModel):
    r"""CopyJobs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobItems: 复制明细列表
        :type JobItems: list of CopyJobItem
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        :param _TargetWorkspaceId: 目标工作空间 SerialId
        :type TargetWorkspaceId: str
        """
        self._JobItems = None
        self._WorkSpaceId = None
        self._TargetWorkspaceId = None

    @property
    def JobItems(self):
        r"""复制明细列表
        :rtype: list of CopyJobItem
        """
        return self._JobItems

    @JobItems.setter
    def JobItems(self, JobItems):
        self._JobItems = JobItems

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def TargetWorkspaceId(self):
        r"""目标工作空间 SerialId
        :rtype: str
        """
        return self._TargetWorkspaceId

    @TargetWorkspaceId.setter
    def TargetWorkspaceId(self, TargetWorkspaceId):
        self._TargetWorkspaceId = TargetWorkspaceId


    def _deserialize(self, params):
        if params.get("JobItems") is not None:
            self._JobItems = []
            for item in params.get("JobItems"):
                obj = CopyJobItem()
                obj._deserialize(item)
                self._JobItems.append(obj)
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._TargetWorkspaceId = params.get("TargetWorkspaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CopyJobsResponse(AbstractModel):
    r"""CopyJobs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SuccessCount: 成功条数
注意：此字段可能返回 null，表示取不到有效值。
        :type SuccessCount: int
        :param _FailCount: 失败条数
注意：此字段可能返回 null，表示取不到有效值。
        :type FailCount: int
        :param _CopyJobsResults: 结果列表
注意：此字段可能返回 null，表示取不到有效值。
        :type CopyJobsResults: list of CopyJobResult
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SuccessCount = None
        self._FailCount = None
        self._CopyJobsResults = None
        self._RequestId = None

    @property
    def SuccessCount(self):
        r"""成功条数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SuccessCount

    @SuccessCount.setter
    def SuccessCount(self, SuccessCount):
        self._SuccessCount = SuccessCount

    @property
    def FailCount(self):
        r"""失败条数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FailCount

    @FailCount.setter
    def FailCount(self, FailCount):
        self._FailCount = FailCount

    @property
    def CopyJobsResults(self):
        r"""结果列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CopyJobResult
        """
        return self._CopyJobsResults

    @CopyJobsResults.setter
    def CopyJobsResults(self, CopyJobsResults):
        self._CopyJobsResults = CopyJobsResults

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SuccessCount = params.get("SuccessCount")
        self._FailCount = params.get("FailCount")
        if params.get("CopyJobsResults") is not None:
            self._CopyJobsResults = []
            for item in params.get("CopyJobsResults"):
                obj = CopyJobResult()
                obj._deserialize(item)
                self._CopyJobsResults.append(obj)
        self._RequestId = params.get("RequestId")


class CreateConnectorRequest(AbstractModel):
    r"""CreateConnector请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源id
        :type ResourceId: str
        :param _WorkSpaceId: 空间
        :type WorkSpaceId: str
        :param _VersionId: 资源版本
        :type VersionId: int
        :param _Connector: 连接器名称
        :type Connector: str
        :param _ConnectionMethod: 连接方式
        :type ConnectionMethod: str
        """
        self._ResourceId = None
        self._WorkSpaceId = None
        self._VersionId = None
        self._Connector = None
        self._ConnectionMethod = None

    @property
    def ResourceId(self):
        r"""资源id
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def WorkSpaceId(self):
        r"""空间
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def VersionId(self):
        r"""资源版本
        :rtype: int
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Connector(self):
        r"""连接器名称
        :rtype: str
        """
        return self._Connector

    @Connector.setter
    def Connector(self, Connector):
        self._Connector = Connector

    @property
    def ConnectionMethod(self):
        r"""连接方式
        :rtype: str
        """
        return self._ConnectionMethod

    @ConnectionMethod.setter
    def ConnectionMethod(self, ConnectionMethod):
        self._ConnectionMethod = ConnectionMethod


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._VersionId = params.get("VersionId")
        self._Connector = params.get("Connector")
        self._ConnectionMethod = params.get("ConnectionMethod")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateConnectorResponse(AbstractModel):
    r"""CreateConnector返回参数结构体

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


class CreateFolderRequest(AbstractModel):
    r"""CreateFolder请求参数结构体

    """

    def __init__(self):
        r"""
        :param _FolderName: 新建文件夹名
        :type FolderName: str
        :param _ParentId: 新建文件夹的父目录ID（根目录为"root"）
        :type ParentId: str
        :param _FolderType: 文件夹类型，0是任务文件夹，1是依赖文件夹
        :type FolderType: int
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._FolderName = None
        self._ParentId = None
        self._FolderType = None
        self._WorkSpaceId = None

    @property
    def FolderName(self):
        r"""新建文件夹名
        :rtype: str
        """
        return self._FolderName

    @FolderName.setter
    def FolderName(self, FolderName):
        self._FolderName = FolderName

    @property
    def ParentId(self):
        r"""新建文件夹的父目录ID（根目录为"root"）
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId

    @property
    def FolderType(self):
        r"""文件夹类型，0是任务文件夹，1是依赖文件夹
        :rtype: int
        """
        return self._FolderType

    @FolderType.setter
    def FolderType(self, FolderType):
        self._FolderType = FolderType

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._FolderName = params.get("FolderName")
        self._ParentId = params.get("ParentId")
        self._FolderType = params.get("FolderType")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateFolderResponse(AbstractModel):
    r"""CreateFolder返回参数结构体

    """

    def __init__(self):
        r"""
        :param _FolderId: 新建文件夹的唯一ID
        :type FolderId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._FolderId = None
        self._RequestId = None

    @property
    def FolderId(self):
        r"""新建文件夹的唯一ID
        :rtype: str
        """
        return self._FolderId

    @FolderId.setter
    def FolderId(self, FolderId):
        self._FolderId = FolderId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._FolderId = params.get("FolderId")
        self._RequestId = params.get("RequestId")


class CreateJobConfigRequest(AbstractModel):
    r"""CreateJobConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业Id</p>
        :type JobId: str
        :param _EntrypointClass: <p>主类</p>
        :type EntrypointClass: str
        :param _ProgramArgs: <p>主类入参，需要区分下Sql作业配置，Jar作业配置，Python作业配置，具体参考下面的示例值</p>
        :type ProgramArgs: str
        :param _Remark: <p>备注</p>
        :type Remark: str
        :param _ResourceRefs: <p>资源引用数组</p>
        :type ResourceRefs: list of ResourceRef
        :param _DefaultParallelism: <p>作业默认并行度</p>
        :type DefaultParallelism: int
        :param _Properties: <p>系统参数</p>
        :type Properties: list of Property
        :param _AutoDelete: <p>1: 作业配置达到上限之后，自动删除可删除的最早版本</p>
        :type AutoDelete: int
        :param _COSBucket: <p>作业使用的 COS 存储桶名</p>
        :type COSBucket: str
        :param _LogCollect: <p>是否采集作业日志</p>
        :type LogCollect: bool
        :param _JobManagerSpec: <p>JobManager规格</p>
        :type JobManagerSpec: float
        :param _TaskManagerSpec: <p>TaskManager规格</p>
        :type TaskManagerSpec: float
        :param _ClsLogsetId: <p>CLS日志集ID</p>
        :type ClsLogsetId: str
        :param _ClsTopicId: <p>CLS日志主题ID</p>
        :type ClsTopicId: str
        :param _LogCollectType: <p>日志采集类型 2：CLS；3：COS</p>
        :type LogCollectType: int
        :param _PythonVersion: <p>pyflink作业运行时使用的python版本</p>
        :type PythonVersion: str
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _LogLevel: <p>日志级别</p>
        :type LogLevel: str
        :param _AutoRecover: <p>Oceanus 平台恢复作业开关 1:开启 -1: 关闭</p>
        :type AutoRecover: int
        :param _ClazzLevels: <p>类日志级别</p>
        :type ClazzLevels: list of ClazzLevel
        :param _ExpertModeOn: <p>是否打开专家模式</p>
        :type ExpertModeOn: bool
        :param _ExpertModeConfiguration: <p>专家模式的配置</p>
        :type ExpertModeConfiguration: :class:`tencentcloud.oceanus.v20190422.models.ExpertModeConfiguration`
        :param _TraceModeOn: <p>trace链路</p>
        :type TraceModeOn: bool
        :param _TraceModeConfiguration: <p>trace链路配置</p>
        :type TraceModeConfiguration: :class:`tencentcloud.oceanus.v20190422.models.TraceModeConfiguration`
        :param _CheckpointRetainedNum: <p>checkpoint保留个数</p>
        :type CheckpointRetainedNum: int
        :param _JobGraph: <p>算子拓扑图</p>
        :type JobGraph: :class:`tencentcloud.oceanus.v20190422.models.JobGraph`
        :param _EsServerlessIndex: <p>es索引名称</p>
        :type EsServerlessIndex: str
        :param _EsServerlessSpace: <p>es索引空间</p>
        :type EsServerlessSpace: str
        :param _FlinkVersion: <p>flink版本</p>
        :type FlinkVersion: str
        :param _JobManagerCpu: <p>JobManager cpu</p>
        :type JobManagerCpu: float
        :param _JobManagerMem: <p>JobManager 内存</p>
        :type JobManagerMem: float
        :param _JdkVersion: <p>jdk版本</p>
        :type JdkVersion: str
        :param _TaskManagerCpu: <p>TaskManager cpu</p>
        :type TaskManagerCpu: float
        :param _TaskManagerMem: <p>TaskManager 内存</p>
        :type TaskManagerMem: float
        :param _UseOldSystemConnector: <p>0=默认使用老的 1=使用新的</p>
        :type UseOldSystemConnector: int
        :param _ProgramArgsAfterGzip: <p>压缩参数</p>
        :type ProgramArgsAfterGzip: str
        :param _CheckpointTimeoutSecond: <p>checkpoint 超时时间</p><p>单位：秒</p>
        :type CheckpointTimeoutSecond: int
        :param _CheckpointIntervalSecond: <p>checkpoint 间隔时间</p><p>单位：秒</p>
        :type CheckpointIntervalSecond: int
        :param _VariableReplaceMode: <p>变量替换模式</p><p>枚举值：</p><ul><li>0： 表变量替换</li><li>1： SQL全局变量替换</li></ul><p>默认值：1</p>
        :type VariableReplaceMode: int
        :param _OperatorName: <p>user</p>
        :type OperatorName: str
        :param _ConfigScope: <p>配置更新范围 0=全量(默认) 1=仅开发 2=仅运维</p>
        :type ConfigScope: int
        :param _StateCOSBucket: <p>状态桶名字</p>
        :type StateCOSBucket: str
        :param _SessionClusterSerialId: <p>Session集群SerialId</p>
        :type SessionClusterSerialId: str
        :param _ScheduleInterval: <p>增量作业调度间隔(秒)</p>
        :type ScheduleInterval: int
        """
        self._JobId = None
        self._EntrypointClass = None
        self._ProgramArgs = None
        self._Remark = None
        self._ResourceRefs = None
        self._DefaultParallelism = None
        self._Properties = None
        self._AutoDelete = None
        self._COSBucket = None
        self._LogCollect = None
        self._JobManagerSpec = None
        self._TaskManagerSpec = None
        self._ClsLogsetId = None
        self._ClsTopicId = None
        self._LogCollectType = None
        self._PythonVersion = None
        self._WorkSpaceId = None
        self._LogLevel = None
        self._AutoRecover = None
        self._ClazzLevels = None
        self._ExpertModeOn = None
        self._ExpertModeConfiguration = None
        self._TraceModeOn = None
        self._TraceModeConfiguration = None
        self._CheckpointRetainedNum = None
        self._JobGraph = None
        self._EsServerlessIndex = None
        self._EsServerlessSpace = None
        self._FlinkVersion = None
        self._JobManagerCpu = None
        self._JobManagerMem = None
        self._JdkVersion = None
        self._TaskManagerCpu = None
        self._TaskManagerMem = None
        self._UseOldSystemConnector = None
        self._ProgramArgsAfterGzip = None
        self._CheckpointTimeoutSecond = None
        self._CheckpointIntervalSecond = None
        self._VariableReplaceMode = None
        self._OperatorName = None
        self._ConfigScope = None
        self._StateCOSBucket = None
        self._SessionClusterSerialId = None
        self._ScheduleInterval = None

    @property
    def JobId(self):
        r"""<p>作业Id</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def EntrypointClass(self):
        r"""<p>主类</p>
        :rtype: str
        """
        return self._EntrypointClass

    @EntrypointClass.setter
    def EntrypointClass(self, EntrypointClass):
        self._EntrypointClass = EntrypointClass

    @property
    def ProgramArgs(self):
        r"""<p>主类入参，需要区分下Sql作业配置，Jar作业配置，Python作业配置，具体参考下面的示例值</p>
        :rtype: str
        """
        return self._ProgramArgs

    @ProgramArgs.setter
    def ProgramArgs(self, ProgramArgs):
        self._ProgramArgs = ProgramArgs

    @property
    def Remark(self):
        r"""<p>备注</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def ResourceRefs(self):
        r"""<p>资源引用数组</p>
        :rtype: list of ResourceRef
        """
        return self._ResourceRefs

    @ResourceRefs.setter
    def ResourceRefs(self, ResourceRefs):
        self._ResourceRefs = ResourceRefs

    @property
    def DefaultParallelism(self):
        r"""<p>作业默认并行度</p>
        :rtype: int
        """
        return self._DefaultParallelism

    @DefaultParallelism.setter
    def DefaultParallelism(self, DefaultParallelism):
        self._DefaultParallelism = DefaultParallelism

    @property
    def Properties(self):
        r"""<p>系统参数</p>
        :rtype: list of Property
        """
        return self._Properties

    @Properties.setter
    def Properties(self, Properties):
        self._Properties = Properties

    @property
    def AutoDelete(self):
        r"""<p>1: 作业配置达到上限之后，自动删除可删除的最早版本</p>
        :rtype: int
        """
        return self._AutoDelete

    @AutoDelete.setter
    def AutoDelete(self, AutoDelete):
        self._AutoDelete = AutoDelete

    @property
    def COSBucket(self):
        r"""<p>作业使用的 COS 存储桶名</p>
        :rtype: str
        """
        return self._COSBucket

    @COSBucket.setter
    def COSBucket(self, COSBucket):
        self._COSBucket = COSBucket

    @property
    def LogCollect(self):
        r"""<p>是否采集作业日志</p>
        :rtype: bool
        """
        return self._LogCollect

    @LogCollect.setter
    def LogCollect(self, LogCollect):
        self._LogCollect = LogCollect

    @property
    def JobManagerSpec(self):
        r"""<p>JobManager规格</p>
        :rtype: float
        """
        return self._JobManagerSpec

    @JobManagerSpec.setter
    def JobManagerSpec(self, JobManagerSpec):
        self._JobManagerSpec = JobManagerSpec

    @property
    def TaskManagerSpec(self):
        r"""<p>TaskManager规格</p>
        :rtype: float
        """
        return self._TaskManagerSpec

    @TaskManagerSpec.setter
    def TaskManagerSpec(self, TaskManagerSpec):
        self._TaskManagerSpec = TaskManagerSpec

    @property
    def ClsLogsetId(self):
        r"""<p>CLS日志集ID</p>
        :rtype: str
        """
        return self._ClsLogsetId

    @ClsLogsetId.setter
    def ClsLogsetId(self, ClsLogsetId):
        self._ClsLogsetId = ClsLogsetId

    @property
    def ClsTopicId(self):
        r"""<p>CLS日志主题ID</p>
        :rtype: str
        """
        return self._ClsTopicId

    @ClsTopicId.setter
    def ClsTopicId(self, ClsTopicId):
        self._ClsTopicId = ClsTopicId

    @property
    def LogCollectType(self):
        r"""<p>日志采集类型 2：CLS；3：COS</p>
        :rtype: int
        """
        return self._LogCollectType

    @LogCollectType.setter
    def LogCollectType(self, LogCollectType):
        self._LogCollectType = LogCollectType

    @property
    def PythonVersion(self):
        r"""<p>pyflink作业运行时使用的python版本</p>
        :rtype: str
        """
        return self._PythonVersion

    @PythonVersion.setter
    def PythonVersion(self, PythonVersion):
        self._PythonVersion = PythonVersion

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def LogLevel(self):
        r"""<p>日志级别</p>
        :rtype: str
        """
        return self._LogLevel

    @LogLevel.setter
    def LogLevel(self, LogLevel):
        self._LogLevel = LogLevel

    @property
    def AutoRecover(self):
        r"""<p>Oceanus 平台恢复作业开关 1:开启 -1: 关闭</p>
        :rtype: int
        """
        return self._AutoRecover

    @AutoRecover.setter
    def AutoRecover(self, AutoRecover):
        self._AutoRecover = AutoRecover

    @property
    def ClazzLevels(self):
        r"""<p>类日志级别</p>
        :rtype: list of ClazzLevel
        """
        return self._ClazzLevels

    @ClazzLevels.setter
    def ClazzLevels(self, ClazzLevels):
        self._ClazzLevels = ClazzLevels

    @property
    def ExpertModeOn(self):
        r"""<p>是否打开专家模式</p>
        :rtype: bool
        """
        return self._ExpertModeOn

    @ExpertModeOn.setter
    def ExpertModeOn(self, ExpertModeOn):
        self._ExpertModeOn = ExpertModeOn

    @property
    def ExpertModeConfiguration(self):
        r"""<p>专家模式的配置</p>
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.ExpertModeConfiguration`
        """
        return self._ExpertModeConfiguration

    @ExpertModeConfiguration.setter
    def ExpertModeConfiguration(self, ExpertModeConfiguration):
        self._ExpertModeConfiguration = ExpertModeConfiguration

    @property
    def TraceModeOn(self):
        r"""<p>trace链路</p>
        :rtype: bool
        """
        return self._TraceModeOn

    @TraceModeOn.setter
    def TraceModeOn(self, TraceModeOn):
        self._TraceModeOn = TraceModeOn

    @property
    def TraceModeConfiguration(self):
        r"""<p>trace链路配置</p>
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.TraceModeConfiguration`
        """
        return self._TraceModeConfiguration

    @TraceModeConfiguration.setter
    def TraceModeConfiguration(self, TraceModeConfiguration):
        self._TraceModeConfiguration = TraceModeConfiguration

    @property
    def CheckpointRetainedNum(self):
        r"""<p>checkpoint保留个数</p>
        :rtype: int
        """
        return self._CheckpointRetainedNum

    @CheckpointRetainedNum.setter
    def CheckpointRetainedNum(self, CheckpointRetainedNum):
        self._CheckpointRetainedNum = CheckpointRetainedNum

    @property
    def JobGraph(self):
        r"""<p>算子拓扑图</p>
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.JobGraph`
        """
        return self._JobGraph

    @JobGraph.setter
    def JobGraph(self, JobGraph):
        self._JobGraph = JobGraph

    @property
    def EsServerlessIndex(self):
        r"""<p>es索引名称</p>
        :rtype: str
        """
        return self._EsServerlessIndex

    @EsServerlessIndex.setter
    def EsServerlessIndex(self, EsServerlessIndex):
        self._EsServerlessIndex = EsServerlessIndex

    @property
    def EsServerlessSpace(self):
        r"""<p>es索引空间</p>
        :rtype: str
        """
        return self._EsServerlessSpace

    @EsServerlessSpace.setter
    def EsServerlessSpace(self, EsServerlessSpace):
        self._EsServerlessSpace = EsServerlessSpace

    @property
    def FlinkVersion(self):
        r"""<p>flink版本</p>
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def JobManagerCpu(self):
        r"""<p>JobManager cpu</p>
        :rtype: float
        """
        return self._JobManagerCpu

    @JobManagerCpu.setter
    def JobManagerCpu(self, JobManagerCpu):
        self._JobManagerCpu = JobManagerCpu

    @property
    def JobManagerMem(self):
        r"""<p>JobManager 内存</p>
        :rtype: float
        """
        return self._JobManagerMem

    @JobManagerMem.setter
    def JobManagerMem(self, JobManagerMem):
        self._JobManagerMem = JobManagerMem

    @property
    def JdkVersion(self):
        r"""<p>jdk版本</p>
        :rtype: str
        """
        return self._JdkVersion

    @JdkVersion.setter
    def JdkVersion(self, JdkVersion):
        self._JdkVersion = JdkVersion

    @property
    def TaskManagerCpu(self):
        r"""<p>TaskManager cpu</p>
        :rtype: float
        """
        return self._TaskManagerCpu

    @TaskManagerCpu.setter
    def TaskManagerCpu(self, TaskManagerCpu):
        self._TaskManagerCpu = TaskManagerCpu

    @property
    def TaskManagerMem(self):
        r"""<p>TaskManager 内存</p>
        :rtype: float
        """
        return self._TaskManagerMem

    @TaskManagerMem.setter
    def TaskManagerMem(self, TaskManagerMem):
        self._TaskManagerMem = TaskManagerMem

    @property
    def UseOldSystemConnector(self):
        r"""<p>0=默认使用老的 1=使用新的</p>
        :rtype: int
        """
        return self._UseOldSystemConnector

    @UseOldSystemConnector.setter
    def UseOldSystemConnector(self, UseOldSystemConnector):
        self._UseOldSystemConnector = UseOldSystemConnector

    @property
    def ProgramArgsAfterGzip(self):
        r"""<p>压缩参数</p>
        :rtype: str
        """
        return self._ProgramArgsAfterGzip

    @ProgramArgsAfterGzip.setter
    def ProgramArgsAfterGzip(self, ProgramArgsAfterGzip):
        self._ProgramArgsAfterGzip = ProgramArgsAfterGzip

    @property
    def CheckpointTimeoutSecond(self):
        r"""<p>checkpoint 超时时间</p><p>单位：秒</p>
        :rtype: int
        """
        return self._CheckpointTimeoutSecond

    @CheckpointTimeoutSecond.setter
    def CheckpointTimeoutSecond(self, CheckpointTimeoutSecond):
        self._CheckpointTimeoutSecond = CheckpointTimeoutSecond

    @property
    def CheckpointIntervalSecond(self):
        r"""<p>checkpoint 间隔时间</p><p>单位：秒</p>
        :rtype: int
        """
        return self._CheckpointIntervalSecond

    @CheckpointIntervalSecond.setter
    def CheckpointIntervalSecond(self, CheckpointIntervalSecond):
        self._CheckpointIntervalSecond = CheckpointIntervalSecond

    @property
    def VariableReplaceMode(self):
        r"""<p>变量替换模式</p><p>枚举值：</p><ul><li>0： 表变量替换</li><li>1： SQL全局变量替换</li></ul><p>默认值：1</p>
        :rtype: int
        """
        return self._VariableReplaceMode

    @VariableReplaceMode.setter
    def VariableReplaceMode(self, VariableReplaceMode):
        self._VariableReplaceMode = VariableReplaceMode

    @property
    def OperatorName(self):
        r"""<p>user</p>
        :rtype: str
        """
        return self._OperatorName

    @OperatorName.setter
    def OperatorName(self, OperatorName):
        self._OperatorName = OperatorName

    @property
    def ConfigScope(self):
        r"""<p>配置更新范围 0=全量(默认) 1=仅开发 2=仅运维</p>
        :rtype: int
        """
        return self._ConfigScope

    @ConfigScope.setter
    def ConfigScope(self, ConfigScope):
        self._ConfigScope = ConfigScope

    @property
    def StateCOSBucket(self):
        r"""<p>状态桶名字</p>
        :rtype: str
        """
        return self._StateCOSBucket

    @StateCOSBucket.setter
    def StateCOSBucket(self, StateCOSBucket):
        self._StateCOSBucket = StateCOSBucket

    @property
    def SessionClusterSerialId(self):
        r"""<p>Session集群SerialId</p>
        :rtype: str
        """
        return self._SessionClusterSerialId

    @SessionClusterSerialId.setter
    def SessionClusterSerialId(self, SessionClusterSerialId):
        self._SessionClusterSerialId = SessionClusterSerialId

    @property
    def ScheduleInterval(self):
        r"""<p>增量作业调度间隔(秒)</p>
        :rtype: int
        """
        return self._ScheduleInterval

    @ScheduleInterval.setter
    def ScheduleInterval(self, ScheduleInterval):
        self._ScheduleInterval = ScheduleInterval


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._EntrypointClass = params.get("EntrypointClass")
        self._ProgramArgs = params.get("ProgramArgs")
        self._Remark = params.get("Remark")
        if params.get("ResourceRefs") is not None:
            self._ResourceRefs = []
            for item in params.get("ResourceRefs"):
                obj = ResourceRef()
                obj._deserialize(item)
                self._ResourceRefs.append(obj)
        self._DefaultParallelism = params.get("DefaultParallelism")
        if params.get("Properties") is not None:
            self._Properties = []
            for item in params.get("Properties"):
                obj = Property()
                obj._deserialize(item)
                self._Properties.append(obj)
        self._AutoDelete = params.get("AutoDelete")
        self._COSBucket = params.get("COSBucket")
        self._LogCollect = params.get("LogCollect")
        self._JobManagerSpec = params.get("JobManagerSpec")
        self._TaskManagerSpec = params.get("TaskManagerSpec")
        self._ClsLogsetId = params.get("ClsLogsetId")
        self._ClsTopicId = params.get("ClsTopicId")
        self._LogCollectType = params.get("LogCollectType")
        self._PythonVersion = params.get("PythonVersion")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._LogLevel = params.get("LogLevel")
        self._AutoRecover = params.get("AutoRecover")
        if params.get("ClazzLevels") is not None:
            self._ClazzLevels = []
            for item in params.get("ClazzLevels"):
                obj = ClazzLevel()
                obj._deserialize(item)
                self._ClazzLevels.append(obj)
        self._ExpertModeOn = params.get("ExpertModeOn")
        if params.get("ExpertModeConfiguration") is not None:
            self._ExpertModeConfiguration = ExpertModeConfiguration()
            self._ExpertModeConfiguration._deserialize(params.get("ExpertModeConfiguration"))
        self._TraceModeOn = params.get("TraceModeOn")
        if params.get("TraceModeConfiguration") is not None:
            self._TraceModeConfiguration = TraceModeConfiguration()
            self._TraceModeConfiguration._deserialize(params.get("TraceModeConfiguration"))
        self._CheckpointRetainedNum = params.get("CheckpointRetainedNum")
        if params.get("JobGraph") is not None:
            self._JobGraph = JobGraph()
            self._JobGraph._deserialize(params.get("JobGraph"))
        self._EsServerlessIndex = params.get("EsServerlessIndex")
        self._EsServerlessSpace = params.get("EsServerlessSpace")
        self._FlinkVersion = params.get("FlinkVersion")
        self._JobManagerCpu = params.get("JobManagerCpu")
        self._JobManagerMem = params.get("JobManagerMem")
        self._JdkVersion = params.get("JdkVersion")
        self._TaskManagerCpu = params.get("TaskManagerCpu")
        self._TaskManagerMem = params.get("TaskManagerMem")
        self._UseOldSystemConnector = params.get("UseOldSystemConnector")
        self._ProgramArgsAfterGzip = params.get("ProgramArgsAfterGzip")
        self._CheckpointTimeoutSecond = params.get("CheckpointTimeoutSecond")
        self._CheckpointIntervalSecond = params.get("CheckpointIntervalSecond")
        self._VariableReplaceMode = params.get("VariableReplaceMode")
        self._OperatorName = params.get("OperatorName")
        self._ConfigScope = params.get("ConfigScope")
        self._StateCOSBucket = params.get("StateCOSBucket")
        self._SessionClusterSerialId = params.get("SessionClusterSerialId")
        self._ScheduleInterval = params.get("ScheduleInterval")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateJobConfigResponse(AbstractModel):
    r"""CreateJobConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Version: <p>作业配置版本号</p>
        :type Version: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Version = None
        self._RequestId = None

    @property
    def Version(self):
        r"""<p>作业配置版本号</p>
        :rtype: int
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
        self._Version = params.get("Version")
        self._RequestId = params.get("RequestId")


class CreateJobRequest(AbstractModel):
    r"""CreateJob请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>作业名称，允许输入长度小于50个字符的中文、英文、数字、-（横线）、_（下划线）、.（点），且符号必须半角字符。注意作业名不能和现有作业同名</p>
        :type Name: str
        :param _JobType: <p>作业的类型，1 表示 SQL 作业，2 表示 JAR 作业</p>
        :type JobType: int
        :param _ClusterType: <p>集群的类型，1 表示共享集群，2 表示独享集群</p>
        :type ClusterType: int
        :param _ClusterId: <p>当 ClusterType=2 时，必选，用来指定该作业提交的独享集群 ID</p>
        :type ClusterId: str
        :param _CuMem: <p>设置每 CU 的内存规格，单位为 GB，支持 2、4、8、16（需申请开通白名单后使用）。默认为 4，即 1 CU 对应 4 GB 的运行内存</p>
        :type CuMem: int
        :param _Remark: <p>作业的备注信息，可以随意设置</p>
        :type Remark: str
        :param _FolderId: <p>作业名所属文件夹ID，根目录为&quot;root&quot;</p>
        :type FolderId: str
        :param _FlinkVersion: <p>作业运行的Flink版本</p>
        :type FlinkVersion: str
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _Tags: <p>作业标签</p>
        :type Tags: list of Tag
        :param _Description: <p>作业描述</p>
        :type Description: str
        :param _OpenJobDefaultAlarm: <p>开启默认告警</p>
        :type OpenJobDefaultAlarm: int
        :param _Uid: <p>用户Uid</p>
        :type Uid: int
        :param _JdkVersion: <p>jdk版本</p>
        :type JdkVersion: str
        :param _RunningMode: <p>运行模式</p><p>枚举值：</p><ul><li>0： 流</li><li>1： 批</li><li>2： 增量</li></ul>
        :type RunningMode: int
        :param _ScheduleEnabled: <p>增量作业开启调度</p>
        :type ScheduleEnabled: int
        """
        self._Name = None
        self._JobType = None
        self._ClusterType = None
        self._ClusterId = None
        self._CuMem = None
        self._Remark = None
        self._FolderId = None
        self._FlinkVersion = None
        self._WorkSpaceId = None
        self._Tags = None
        self._Description = None
        self._OpenJobDefaultAlarm = None
        self._Uid = None
        self._JdkVersion = None
        self._RunningMode = None
        self._ScheduleEnabled = None

    @property
    def Name(self):
        r"""<p>作业名称，允许输入长度小于50个字符的中文、英文、数字、-（横线）、_（下划线）、.（点），且符号必须半角字符。注意作业名不能和现有作业同名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def JobType(self):
        r"""<p>作业的类型，1 表示 SQL 作业，2 表示 JAR 作业</p>
        :rtype: int
        """
        return self._JobType

    @JobType.setter
    def JobType(self, JobType):
        self._JobType = JobType

    @property
    def ClusterType(self):
        r"""<p>集群的类型，1 表示共享集群，2 表示独享集群</p>
        :rtype: int
        """
        return self._ClusterType

    @ClusterType.setter
    def ClusterType(self, ClusterType):
        self._ClusterType = ClusterType

    @property
    def ClusterId(self):
        r"""<p>当 ClusterType=2 时，必选，用来指定该作业提交的独享集群 ID</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def CuMem(self):
        r"""<p>设置每 CU 的内存规格，单位为 GB，支持 2、4、8、16（需申请开通白名单后使用）。默认为 4，即 1 CU 对应 4 GB 的运行内存</p>
        :rtype: int
        """
        return self._CuMem

    @CuMem.setter
    def CuMem(self, CuMem):
        self._CuMem = CuMem

    @property
    def Remark(self):
        r"""<p>作业的备注信息，可以随意设置</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def FolderId(self):
        r"""<p>作业名所属文件夹ID，根目录为&quot;root&quot;</p>
        :rtype: str
        """
        return self._FolderId

    @FolderId.setter
    def FolderId(self, FolderId):
        self._FolderId = FolderId

    @property
    def FlinkVersion(self):
        r"""<p>作业运行的Flink版本</p>
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def Tags(self):
        r"""<p>作业标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Description(self):
        r"""<p>作业描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def OpenJobDefaultAlarm(self):
        r"""<p>开启默认告警</p>
        :rtype: int
        """
        return self._OpenJobDefaultAlarm

    @OpenJobDefaultAlarm.setter
    def OpenJobDefaultAlarm(self, OpenJobDefaultAlarm):
        self._OpenJobDefaultAlarm = OpenJobDefaultAlarm

    @property
    def Uid(self):
        r"""<p>用户Uid</p>
        :rtype: int
        """
        return self._Uid

    @Uid.setter
    def Uid(self, Uid):
        self._Uid = Uid

    @property
    def JdkVersion(self):
        r"""<p>jdk版本</p>
        :rtype: str
        """
        return self._JdkVersion

    @JdkVersion.setter
    def JdkVersion(self, JdkVersion):
        self._JdkVersion = JdkVersion

    @property
    def RunningMode(self):
        r"""<p>运行模式</p><p>枚举值：</p><ul><li>0： 流</li><li>1： 批</li><li>2： 增量</li></ul>
        :rtype: int
        """
        return self._RunningMode

    @RunningMode.setter
    def RunningMode(self, RunningMode):
        self._RunningMode = RunningMode

    @property
    def ScheduleEnabled(self):
        r"""<p>增量作业开启调度</p>
        :rtype: int
        """
        return self._ScheduleEnabled

    @ScheduleEnabled.setter
    def ScheduleEnabled(self, ScheduleEnabled):
        self._ScheduleEnabled = ScheduleEnabled


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._JobType = params.get("JobType")
        self._ClusterType = params.get("ClusterType")
        self._ClusterId = params.get("ClusterId")
        self._CuMem = params.get("CuMem")
        self._Remark = params.get("Remark")
        self._FolderId = params.get("FolderId")
        self._FlinkVersion = params.get("FlinkVersion")
        self._WorkSpaceId = params.get("WorkSpaceId")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._Description = params.get("Description")
        self._OpenJobDefaultAlarm = params.get("OpenJobDefaultAlarm")
        self._Uid = params.get("Uid")
        self._JdkVersion = params.get("JdkVersion")
        self._RunningMode = params.get("RunningMode")
        self._ScheduleEnabled = params.get("ScheduleEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateJobResponse(AbstractModel):
    r"""CreateJob返回参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业Id</p>
        :type JobId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._JobId = None
        self._RequestId = None

    @property
    def JobId(self):
        r"""<p>作业Id</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._RequestId = params.get("RequestId")


class CreateMetaDatabaseRequest(AbstractModel):
    r"""CreateMetaDatabase请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CatalogId: 无
        :type CatalogId: int
        :param _DatabaseName: 库名
        :type DatabaseName: str
        :param _Comment: 备注
        :type Comment: str
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._CatalogId = None
        self._DatabaseName = None
        self._Comment = None
        self._WorkSpaceId = None

    @property
    def CatalogId(self):
        r"""无
        :rtype: int
        """
        return self._CatalogId

    @CatalogId.setter
    def CatalogId(self, CatalogId):
        self._CatalogId = CatalogId

    @property
    def DatabaseName(self):
        r"""库名
        :rtype: str
        """
        return self._DatabaseName

    @DatabaseName.setter
    def DatabaseName(self, DatabaseName):
        self._DatabaseName = DatabaseName

    @property
    def Comment(self):
        r"""备注
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._CatalogId = params.get("CatalogId")
        self._DatabaseName = params.get("DatabaseName")
        self._Comment = params.get("Comment")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateMetaDatabaseResponse(AbstractModel):
    r"""CreateMetaDatabase返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DatabaseId: 无
        :type DatabaseId: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DatabaseId = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""无
        :rtype: int
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._RequestId = params.get("RequestId")


class CreateMetaTableRequest(AbstractModel):
    r"""CreateMetaTable请求参数结构体

    """

    def __init__(self):
        r"""
        :param _CatalogId: <p>Catalog Id</p>
        :type CatalogId: int
        :param _DatabaseId: <p>库Id</p>
        :type DatabaseId: int
        :param _SqlCode: <p>建表语句</p><p>参数格式：需要base64加密</p>
        :type SqlCode: str
        :param _Comment: <p>备注</p>
        :type Comment: str
        :param _ClusterId: <p>集群id</p>
        :type ClusterId: str
        :param _ResourceRefs: <p>引用资源</p>
        :type ResourceRefs: list of ResourceRef
        :param _FlinkVersion: <p>Flink版本</p>
        :type FlinkVersion: str
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _AsyncTaskId: <p>异步id</p>
        :type AsyncTaskId: str
        """
        self._CatalogId = None
        self._DatabaseId = None
        self._SqlCode = None
        self._Comment = None
        self._ClusterId = None
        self._ResourceRefs = None
        self._FlinkVersion = None
        self._WorkSpaceId = None
        self._AsyncTaskId = None

    @property
    def CatalogId(self):
        r"""<p>Catalog Id</p>
        :rtype: int
        """
        return self._CatalogId

    @CatalogId.setter
    def CatalogId(self, CatalogId):
        self._CatalogId = CatalogId

    @property
    def DatabaseId(self):
        r"""<p>库Id</p>
        :rtype: int
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def SqlCode(self):
        r"""<p>建表语句</p><p>参数格式：需要base64加密</p>
        :rtype: str
        """
        return self._SqlCode

    @SqlCode.setter
    def SqlCode(self, SqlCode):
        self._SqlCode = SqlCode

    @property
    def Comment(self):
        r"""<p>备注</p>
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment

    @property
    def ClusterId(self):
        r"""<p>集群id</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def ResourceRefs(self):
        r"""<p>引用资源</p>
        :rtype: list of ResourceRef
        """
        return self._ResourceRefs

    @ResourceRefs.setter
    def ResourceRefs(self, ResourceRefs):
        self._ResourceRefs = ResourceRefs

    @property
    def FlinkVersion(self):
        r"""<p>Flink版本</p>
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def AsyncTaskId(self):
        r"""<p>异步id</p>
        :rtype: str
        """
        return self._AsyncTaskId

    @AsyncTaskId.setter
    def AsyncTaskId(self, AsyncTaskId):
        self._AsyncTaskId = AsyncTaskId


    def _deserialize(self, params):
        self._CatalogId = params.get("CatalogId")
        self._DatabaseId = params.get("DatabaseId")
        self._SqlCode = params.get("SqlCode")
        self._Comment = params.get("Comment")
        self._ClusterId = params.get("ClusterId")
        if params.get("ResourceRefs") is not None:
            self._ResourceRefs = []
            for item in params.get("ResourceRefs"):
                obj = ResourceRef()
                obj._deserialize(item)
                self._ResourceRefs.append(obj)
        self._FlinkVersion = params.get("FlinkVersion")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._AsyncTaskId = params.get("AsyncTaskId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateMetaTableResponse(AbstractModel):
    r"""CreateMetaTable返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TableId: <p>表Id</p>
        :type TableId: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TableId = None
        self._RequestId = None

    @property
    def TableId(self):
        r"""<p>表Id</p>
        :rtype: int
        """
        return self._TableId

    @TableId.setter
    def TableId(self, TableId):
        self._TableId = TableId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TableId = params.get("TableId")
        self._RequestId = params.get("RequestId")


class CreateOceanusClusterRequest(AbstractModel):
    r"""CreateOceanusCluster请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterName: <p>集群名称</p><p>入参限制：支持1-50个英文、汉字、数字、连接线-或下划线_</p>
        :type ClusterName: str
        :param _RegionId: <p>地域Id，可通过地域管理系统<a href="https://cloud.tencent.com/document/api/1596/77930"> DescribeRegions</a>查询Product参数设置 oceanus</p>
        :type RegionId: int
        :param _ZoneId: <p>可用区Id，可通过地域管理系统<a href="https://cloud.tencent.com/document/api/1596/77929"> DescribeZones</a>查询<br>Product参数设置 oceanus</p>
        :type ZoneId: int
        :param _LoginPassword: <p>FlinkUI访问密码</p><p>用户名与密码将用于登录查看作业的 Flink UI 界面，集群用户名:admin</p>
        :type LoginPassword: str
        :param _VpcDescriptions: <p>流计算通过 VPC 和弹性网卡来访问同地域中的其他云产品资源，并需要占用一定的子网 IP 数量，请确保所选子网的可用 IP 数量充足 如现有网络不符合您的要求，请前往 VPC 控制台<a href="https://console.cloud.tencent.com/vpc/vpc?rid=undefined">新建私有网络</a> 或 <a href="https://console.cloud.tencent.com/vpc/subnet?rid=undefined">新建子网</a></p>
        :type VpcDescriptions: list of VPCDescription
        :param _DefaultCOSBucket: <p>流计算使用对象存储 COS 来保存作业的 checkpoint、jar 包、或投递日志等，如本地域无可用存储桶，请前往<a href="https://console.cloud.tencent.com/cos5">对象存储控制台</a>新建 为了保证您的正常使用，对应COS的生命周期配置请参考<a href="https://cloud.tencent.com/document/product/436/33417?from=console_document_search">文档</a></p>
        :type DefaultCOSBucket: str
        :param _CU: <p>集群CU数， 12 CU 是流计算的最小计算资源和计费单位，1CU 包含1个 CPU 和 4GB 内存。 当CU数大于等于 48 时，减免管理节点费用。</p>
        :type CU: int
        :param _Remark: <p>集群描述</p><p>入参限制：支持1-50个英文、汉字、数字、连接线-或下划线_</p>
        :type Remark: str
        :param _Period: <p>购买时长，以月为单位</p><p>取值范围：[1, 48]</p>
        :type Period: int
        :param _InstanceChargeType: <p>集群计费类型</p><p>枚举值：</p><ul><li>PREPAID： 包年包月</li><li>POSTPAID_BY_SECOND： 按量计费</li></ul><p>默认值：POSTPAID_BY_SECOND</p>
        :type InstanceChargeType: str
        :param _ClusterType: <p>集群类型</p><p>枚举值：</p><ul><li>MULTI_AZ_CLUSTER： 多可用区集群</li></ul>
        :type ClusterType: str
        :param _RenewFlag: <p>自动续费标识</p><p>枚举值：</p><ul><li>NOTIFY_AND_MANUAL_RENEW： 通知并手动续费</li><li>NOTIFY_AND_AUTO_RENEW： 通知并自动续费</li><li>DISABLE_NOTIFY_AND_MANUAL_RENEW： 不通知并不自动续费</li></ul><p>默认值：NOTIFY_AND_MANUAL_RENEW</p><p>InstanceChargeType设置PREPAID时，对应包年包月集群，需要设置自动续费标识，按量计费集群不需要设置</p>
        :type RenewFlag: str
        :param _FlinkWebUINetworkAccessType: <p>Flink UI访问类型设置</p><p>枚举值：</p><ul><li>NetworkAccess_INTERNAL： 内网访问</li><li>NetworkAccess_EXTERNAL： 公网访问</li></ul><p>默认值：NetworkAccess_EXTERNAL</p>
        :type FlinkWebUINetworkAccessType: str
        :param _SlaveVpcDescriptions: <p>多可用区VPC</p>
        :type SlaveVpcDescriptions: list of SlaveVpcDescriptions
        :param _CUMemory: <p>核心内存比值，只支持 [0，2，4，8]</p>
        :type CUMemory: int
        """
        self._ClusterName = None
        self._RegionId = None
        self._ZoneId = None
        self._LoginPassword = None
        self._VpcDescriptions = None
        self._DefaultCOSBucket = None
        self._CU = None
        self._Remark = None
        self._Period = None
        self._InstanceChargeType = None
        self._ClusterType = None
        self._RenewFlag = None
        self._FlinkWebUINetworkAccessType = None
        self._SlaveVpcDescriptions = None
        self._CUMemory = None

    @property
    def ClusterName(self):
        r"""<p>集群名称</p><p>入参限制：支持1-50个英文、汉字、数字、连接线-或下划线_</p>
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def RegionId(self):
        r"""<p>地域Id，可通过地域管理系统<a href="https://cloud.tencent.com/document/api/1596/77930"> DescribeRegions</a>查询Product参数设置 oceanus</p>
        :rtype: int
        """
        return self._RegionId

    @RegionId.setter
    def RegionId(self, RegionId):
        self._RegionId = RegionId

    @property
    def ZoneId(self):
        r"""<p>可用区Id，可通过地域管理系统<a href="https://cloud.tencent.com/document/api/1596/77929"> DescribeZones</a>查询<br>Product参数设置 oceanus</p>
        :rtype: int
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def LoginPassword(self):
        r"""<p>FlinkUI访问密码</p><p>用户名与密码将用于登录查看作业的 Flink UI 界面，集群用户名:admin</p>
        :rtype: str
        """
        return self._LoginPassword

    @LoginPassword.setter
    def LoginPassword(self, LoginPassword):
        self._LoginPassword = LoginPassword

    @property
    def VpcDescriptions(self):
        r"""<p>流计算通过 VPC 和弹性网卡来访问同地域中的其他云产品资源，并需要占用一定的子网 IP 数量，请确保所选子网的可用 IP 数量充足 如现有网络不符合您的要求，请前往 VPC 控制台<a href="https://console.cloud.tencent.com/vpc/vpc?rid=undefined">新建私有网络</a> 或 <a href="https://console.cloud.tencent.com/vpc/subnet?rid=undefined">新建子网</a></p>
        :rtype: list of VPCDescription
        """
        return self._VpcDescriptions

    @VpcDescriptions.setter
    def VpcDescriptions(self, VpcDescriptions):
        self._VpcDescriptions = VpcDescriptions

    @property
    def DefaultCOSBucket(self):
        r"""<p>流计算使用对象存储 COS 来保存作业的 checkpoint、jar 包、或投递日志等，如本地域无可用存储桶，请前往<a href="https://console.cloud.tencent.com/cos5">对象存储控制台</a>新建 为了保证您的正常使用，对应COS的生命周期配置请参考<a href="https://cloud.tencent.com/document/product/436/33417?from=console_document_search">文档</a></p>
        :rtype: str
        """
        return self._DefaultCOSBucket

    @DefaultCOSBucket.setter
    def DefaultCOSBucket(self, DefaultCOSBucket):
        self._DefaultCOSBucket = DefaultCOSBucket

    @property
    def CU(self):
        r"""<p>集群CU数， 12 CU 是流计算的最小计算资源和计费单位，1CU 包含1个 CPU 和 4GB 内存。 当CU数大于等于 48 时，减免管理节点费用。</p>
        :rtype: int
        """
        return self._CU

    @CU.setter
    def CU(self, CU):
        self._CU = CU

    @property
    def Remark(self):
        r"""<p>集群描述</p><p>入参限制：支持1-50个英文、汉字、数字、连接线-或下划线_</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Period(self):
        r"""<p>购买时长，以月为单位</p><p>取值范围：[1, 48]</p>
        :rtype: int
        """
        return self._Period

    @Period.setter
    def Period(self, Period):
        self._Period = Period

    @property
    def InstanceChargeType(self):
        r"""<p>集群计费类型</p><p>枚举值：</p><ul><li>PREPAID： 包年包月</li><li>POSTPAID_BY_SECOND： 按量计费</li></ul><p>默认值：POSTPAID_BY_SECOND</p>
        :rtype: str
        """
        return self._InstanceChargeType

    @InstanceChargeType.setter
    def InstanceChargeType(self, InstanceChargeType):
        self._InstanceChargeType = InstanceChargeType

    @property
    def ClusterType(self):
        r"""<p>集群类型</p><p>枚举值：</p><ul><li>MULTI_AZ_CLUSTER： 多可用区集群</li></ul>
        :rtype: str
        """
        return self._ClusterType

    @ClusterType.setter
    def ClusterType(self, ClusterType):
        self._ClusterType = ClusterType

    @property
    def RenewFlag(self):
        r"""<p>自动续费标识</p><p>枚举值：</p><ul><li>NOTIFY_AND_MANUAL_RENEW： 通知并手动续费</li><li>NOTIFY_AND_AUTO_RENEW： 通知并自动续费</li><li>DISABLE_NOTIFY_AND_MANUAL_RENEW： 不通知并不自动续费</li></ul><p>默认值：NOTIFY_AND_MANUAL_RENEW</p><p>InstanceChargeType设置PREPAID时，对应包年包月集群，需要设置自动续费标识，按量计费集群不需要设置</p>
        :rtype: str
        """
        return self._RenewFlag

    @RenewFlag.setter
    def RenewFlag(self, RenewFlag):
        self._RenewFlag = RenewFlag

    @property
    def FlinkWebUINetworkAccessType(self):
        r"""<p>Flink UI访问类型设置</p><p>枚举值：</p><ul><li>NetworkAccess_INTERNAL： 内网访问</li><li>NetworkAccess_EXTERNAL： 公网访问</li></ul><p>默认值：NetworkAccess_EXTERNAL</p>
        :rtype: str
        """
        return self._FlinkWebUINetworkAccessType

    @FlinkWebUINetworkAccessType.setter
    def FlinkWebUINetworkAccessType(self, FlinkWebUINetworkAccessType):
        self._FlinkWebUINetworkAccessType = FlinkWebUINetworkAccessType

    @property
    def SlaveVpcDescriptions(self):
        r"""<p>多可用区VPC</p>
        :rtype: list of SlaveVpcDescriptions
        """
        return self._SlaveVpcDescriptions

    @SlaveVpcDescriptions.setter
    def SlaveVpcDescriptions(self, SlaveVpcDescriptions):
        self._SlaveVpcDescriptions = SlaveVpcDescriptions

    @property
    def CUMemory(self):
        r"""<p>核心内存比值，只支持 [0，2，4，8]</p>
        :rtype: int
        """
        return self._CUMemory

    @CUMemory.setter
    def CUMemory(self, CUMemory):
        self._CUMemory = CUMemory


    def _deserialize(self, params):
        self._ClusterName = params.get("ClusterName")
        self._RegionId = params.get("RegionId")
        self._ZoneId = params.get("ZoneId")
        self._LoginPassword = params.get("LoginPassword")
        if params.get("VpcDescriptions") is not None:
            self._VpcDescriptions = []
            for item in params.get("VpcDescriptions"):
                obj = VPCDescription()
                obj._deserialize(item)
                self._VpcDescriptions.append(obj)
        self._DefaultCOSBucket = params.get("DefaultCOSBucket")
        self._CU = params.get("CU")
        self._Remark = params.get("Remark")
        self._Period = params.get("Period")
        self._InstanceChargeType = params.get("InstanceChargeType")
        self._ClusterType = params.get("ClusterType")
        self._RenewFlag = params.get("RenewFlag")
        self._FlinkWebUINetworkAccessType = params.get("FlinkWebUINetworkAccessType")
        if params.get("SlaveVpcDescriptions") is not None:
            self._SlaveVpcDescriptions = []
            for item in params.get("SlaveVpcDescriptions"):
                obj = SlaveVpcDescriptions()
                obj._deserialize(item)
                self._SlaveVpcDescriptions.append(obj)
        self._CUMemory = params.get("CUMemory")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateOceanusClusterResponse(AbstractModel):
    r"""CreateOceanusCluster返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterId: <p>创建的集群ID</p><p>参数格式：cluster-xxx</p>
        :type ClusterId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ClusterId = None
        self._RequestId = None

    @property
    def ClusterId(self):
        r"""<p>创建的集群ID</p><p>参数格式：cluster-xxx</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        self._RequestId = params.get("RequestId")


class CreateResourceConfigRequest(AbstractModel):
    r"""CreateResourceConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceId: <p>资源ID</p>
        :type ResourceId: str
        :param _ResourceLoc: <p>位置信息</p>
        :type ResourceLoc: :class:`tencentcloud.oceanus.v20190422.models.ResourceLoc`
        :param _Remark: <p>资源描述信息</p>
        :type Remark: str
        :param _AutoDelete: <p>1： 资源版本达到上限，自动删除最早可删除的版本</p>
        :type AutoDelete: int
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        """
        self._ResourceId = None
        self._ResourceLoc = None
        self._Remark = None
        self._AutoDelete = None
        self._WorkSpaceId = None

    @property
    def ResourceId(self):
        r"""<p>资源ID</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def ResourceLoc(self):
        r"""<p>位置信息</p>
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.ResourceLoc`
        """
        return self._ResourceLoc

    @ResourceLoc.setter
    def ResourceLoc(self, ResourceLoc):
        self._ResourceLoc = ResourceLoc

    @property
    def Remark(self):
        r"""<p>资源描述信息</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def AutoDelete(self):
        r"""<p>1： 资源版本达到上限，自动删除最早可删除的版本</p>
        :rtype: int
        """
        return self._AutoDelete

    @AutoDelete.setter
    def AutoDelete(self, AutoDelete):
        self._AutoDelete = AutoDelete

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        if params.get("ResourceLoc") is not None:
            self._ResourceLoc = ResourceLoc()
            self._ResourceLoc._deserialize(params.get("ResourceLoc"))
        self._Remark = params.get("Remark")
        self._AutoDelete = params.get("AutoDelete")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateResourceConfigResponse(AbstractModel):
    r"""CreateResourceConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Version: <p>资源版本ID</p>
        :type Version: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Version = None
        self._RequestId = None

    @property
    def Version(self):
        r"""<p>资源版本ID</p>
        :rtype: int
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
        self._Version = params.get("Version")
        self._RequestId = params.get("RequestId")


class CreateResourceRequest(AbstractModel):
    r"""CreateResource请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceLoc: <p>资源位置</p>
        :type ResourceLoc: :class:`tencentcloud.oceanus.v20190422.models.ResourceLoc`
        :param _ResourceType: <p>资源类型。目前只支持 JAR，取值为 1</p>
        :type ResourceType: int
        :param _Remark: <p>资源描述</p>
        :type Remark: str
        :param _Name: <p>资源名称</p>
        :type Name: str
        :param _ResourceConfigRemark: <p>资源版本描述</p>
        :type ResourceConfigRemark: str
        :param _FolderId: <p>目录ID</p>
        :type FolderId: str
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        """
        self._ResourceLoc = None
        self._ResourceType = None
        self._Remark = None
        self._Name = None
        self._ResourceConfigRemark = None
        self._FolderId = None
        self._WorkSpaceId = None

    @property
    def ResourceLoc(self):
        r"""<p>资源位置</p>
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.ResourceLoc`
        """
        return self._ResourceLoc

    @ResourceLoc.setter
    def ResourceLoc(self, ResourceLoc):
        self._ResourceLoc = ResourceLoc

    @property
    def ResourceType(self):
        r"""<p>资源类型。目前只支持 JAR，取值为 1</p>
        :rtype: int
        """
        return self._ResourceType

    @ResourceType.setter
    def ResourceType(self, ResourceType):
        self._ResourceType = ResourceType

    @property
    def Remark(self):
        r"""<p>资源描述</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Name(self):
        r"""<p>资源名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ResourceConfigRemark(self):
        r"""<p>资源版本描述</p>
        :rtype: str
        """
        return self._ResourceConfigRemark

    @ResourceConfigRemark.setter
    def ResourceConfigRemark(self, ResourceConfigRemark):
        self._ResourceConfigRemark = ResourceConfigRemark

    @property
    def FolderId(self):
        r"""<p>目录ID</p>
        :rtype: str
        """
        return self._FolderId

    @FolderId.setter
    def FolderId(self, FolderId):
        self._FolderId = FolderId

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        if params.get("ResourceLoc") is not None:
            self._ResourceLoc = ResourceLoc()
            self._ResourceLoc._deserialize(params.get("ResourceLoc"))
        self._ResourceType = params.get("ResourceType")
        self._Remark = params.get("Remark")
        self._Name = params.get("Name")
        self._ResourceConfigRemark = params.get("ResourceConfigRemark")
        self._FolderId = params.get("FolderId")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateResourceResponse(AbstractModel):
    r"""CreateResource返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceId: <p>资源ID</p>
        :type ResourceId: str
        :param _Version: <p>资源版本</p>
        :type Version: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ResourceId = None
        self._Version = None
        self._RequestId = None

    @property
    def ResourceId(self):
        r"""<p>资源ID</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Version(self):
        r"""<p>资源版本</p>
        :rtype: int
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
        self._ResourceId = params.get("ResourceId")
        self._Version = params.get("Version")
        self._RequestId = params.get("RequestId")


class CreateVariableRequest(AbstractModel):
    r"""CreateVariable请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>变量名</p>
        :type Name: str
        :param _Value: <p>变量值</p>
        :type Value: str
        :param _Type: <p>变量类型  1：显式   2：隐藏</p>
        :type Type: int
        :param _Remark: <p>描述信息</p>
        :type Remark: str
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _ValueType: <p>变量值类型</p><p>枚举值：</p><ul><li>0： 自定义变量</li><li>1： 凭据值</li></ul>
        :type ValueType: int
        :param _SecretRegion: <p>凭据所在地域</p>
        :type SecretRegion: str
        :param _SecretName: <p>凭据名称</p>
        :type SecretName: str
        :param _SecretVersionId: <p>凭据版本</p>
        :type SecretVersionId: str
        :param _SecretValueMd5: <p>凭据值md5</p>
        :type SecretValueMd5: str
        """
        self._Name = None
        self._Value = None
        self._Type = None
        self._Remark = None
        self._WorkSpaceId = None
        self._ValueType = None
        self._SecretRegion = None
        self._SecretName = None
        self._SecretVersionId = None
        self._SecretValueMd5 = None

    @property
    def Name(self):
        r"""<p>变量名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Value(self):
        r"""<p>变量值</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Type(self):
        r"""<p>变量类型  1：显式   2：隐藏</p>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Remark(self):
        r"""<p>描述信息</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def ValueType(self):
        r"""<p>变量值类型</p><p>枚举值：</p><ul><li>0： 自定义变量</li><li>1： 凭据值</li></ul>
        :rtype: int
        """
        return self._ValueType

    @ValueType.setter
    def ValueType(self, ValueType):
        self._ValueType = ValueType

    @property
    def SecretRegion(self):
        r"""<p>凭据所在地域</p>
        :rtype: str
        """
        return self._SecretRegion

    @SecretRegion.setter
    def SecretRegion(self, SecretRegion):
        self._SecretRegion = SecretRegion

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
    def SecretVersionId(self):
        r"""<p>凭据版本</p>
        :rtype: str
        """
        return self._SecretVersionId

    @SecretVersionId.setter
    def SecretVersionId(self, SecretVersionId):
        self._SecretVersionId = SecretVersionId

    @property
    def SecretValueMd5(self):
        r"""<p>凭据值md5</p>
        :rtype: str
        """
        return self._SecretValueMd5

    @SecretValueMd5.setter
    def SecretValueMd5(self, SecretValueMd5):
        self._SecretValueMd5 = SecretValueMd5


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Value = params.get("Value")
        self._Type = params.get("Type")
        self._Remark = params.get("Remark")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._ValueType = params.get("ValueType")
        self._SecretRegion = params.get("SecretRegion")
        self._SecretName = params.get("SecretName")
        self._SecretVersionId = params.get("SecretVersionId")
        self._SecretValueMd5 = params.get("SecretValueMd5")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateVariableResponse(AbstractModel):
    r"""CreateVariable返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VariableId: <p>变量Id</p>
        :type VariableId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VariableId = None
        self._RequestId = None

    @property
    def VariableId(self):
        r"""<p>变量Id</p>
        :rtype: str
        """
        return self._VariableId

    @VariableId.setter
    def VariableId(self, VariableId):
        self._VariableId = VariableId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._VariableId = params.get("VariableId")
        self._RequestId = params.get("RequestId")


class CreateWorkSpaceRequest(AbstractModel):
    r"""CreateWorkSpace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _WorkSpaceName: <p>工作空间名称</p>
        :type WorkSpaceName: str
        :param _Description: <p>项目空间备注</p>
        :type Description: str
        :param _Tags: <p>空间标签</p>
        :type Tags: list of Tag
        """
        self._WorkSpaceName = None
        self._Description = None
        self._Tags = None

    @property
    def WorkSpaceName(self):
        r"""<p>工作空间名称</p>
        :rtype: str
        """
        return self._WorkSpaceName

    @WorkSpaceName.setter
    def WorkSpaceName(self, WorkSpaceName):
        self._WorkSpaceName = WorkSpaceName

    @property
    def Description(self):
        r"""<p>项目空间备注</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Tags(self):
        r"""<p>空间标签</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._WorkSpaceName = params.get("WorkSpaceName")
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
        


class CreateWorkSpaceResponse(AbstractModel):
    r"""CreateWorkSpace返回参数结构体

    """

    def __init__(self):
        r"""
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._WorkSpaceId = None
        self._RequestId = None

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._RequestId = params.get("RequestId")


class DeleteFoldersRequest(AbstractModel):
    r"""DeleteFolders请求参数结构体

    """

    def __init__(self):
        r"""
        :param _FolderIds: 需删除的文件夹唯一ID
        :type FolderIds: list of str
        :param _FolderType: 文件夹类型，0是任务文件夹，1是依赖文件夹
        :type FolderType: int
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._FolderIds = None
        self._FolderType = None
        self._WorkSpaceId = None

    @property
    def FolderIds(self):
        r"""需删除的文件夹唯一ID
        :rtype: list of str
        """
        return self._FolderIds

    @FolderIds.setter
    def FolderIds(self, FolderIds):
        self._FolderIds = FolderIds

    @property
    def FolderType(self):
        r"""文件夹类型，0是任务文件夹，1是依赖文件夹
        :rtype: int
        """
        return self._FolderType

    @FolderType.setter
    def FolderType(self, FolderType):
        self._FolderType = FolderType

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._FolderIds = params.get("FolderIds")
        self._FolderType = params.get("FolderType")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteFoldersResponse(AbstractModel):
    r"""DeleteFolders返回参数结构体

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


class DeleteJobConfigsRequest(AbstractModel):
    r"""DeleteJobConfigs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业ID</p>
        :type JobId: str
        :param _JobConfigVersions: <p>作业配置版本数组</p>
        :type JobConfigVersions: list of int
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _ConfigScope: <p>配置更新范围 0=全量(默认) 1=仅开发 2=仅运维</p><p>取值范围：[0, 2]</p>
        :type ConfigScope: int
        """
        self._JobId = None
        self._JobConfigVersions = None
        self._WorkSpaceId = None
        self._ConfigScope = None

    @property
    def JobId(self):
        r"""<p>作业ID</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def JobConfigVersions(self):
        r"""<p>作业配置版本数组</p>
        :rtype: list of int
        """
        return self._JobConfigVersions

    @JobConfigVersions.setter
    def JobConfigVersions(self, JobConfigVersions):
        self._JobConfigVersions = JobConfigVersions

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def ConfigScope(self):
        r"""<p>配置更新范围 0=全量(默认) 1=仅开发 2=仅运维</p><p>取值范围：[0, 2]</p>
        :rtype: int
        """
        return self._ConfigScope

    @ConfigScope.setter
    def ConfigScope(self, ConfigScope):
        self._ConfigScope = ConfigScope


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._JobConfigVersions = params.get("JobConfigVersions")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._ConfigScope = params.get("ConfigScope")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteJobConfigsResponse(AbstractModel):
    r"""DeleteJobConfigs返回参数结构体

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


class DeleteJobsRequest(AbstractModel):
    r"""DeleteJobs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobIds: 作业Id列表
        :type JobIds: list of str
        :param _WorkSpaceId: 工作空间Id
        :type WorkSpaceId: str
        :param _JobNames: 作业名称列表
        :type JobNames: list of str
        """
        self._JobIds = None
        self._WorkSpaceId = None
        self._JobNames = None

    @property
    def JobIds(self):
        r"""作业Id列表
        :rtype: list of str
        """
        return self._JobIds

    @JobIds.setter
    def JobIds(self, JobIds):
        self._JobIds = JobIds

    @property
    def WorkSpaceId(self):
        r"""工作空间Id
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def JobNames(self):
        r"""作业名称列表
        :rtype: list of str
        """
        return self._JobNames

    @JobNames.setter
    def JobNames(self, JobNames):
        self._JobNames = JobNames


    def _deserialize(self, params):
        self._JobIds = params.get("JobIds")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._JobNames = params.get("JobNames")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteJobsResponse(AbstractModel):
    r"""DeleteJobs返回参数结构体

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


class DeleteOceanusClusterRequest(AbstractModel):
    r"""DeleteOceanusCluster请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterId: <p>集群ID</p><p>参数格式：cluster-xxxx</p>
        :type ClusterId: str
        """
        self._ClusterId = None

    @property
    def ClusterId(self):
        r"""<p>集群ID</p><p>参数格式：cluster-xxxx</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteOceanusClusterResponse(AbstractModel):
    r"""DeleteOceanusCluster返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskExecResult: <p>参数值success代表操作执行成功</p>
        :type TaskExecResult: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskExecResult = None
        self._RequestId = None

    @property
    def TaskExecResult(self):
        r"""<p>参数值success代表操作执行成功</p>
        :rtype: str
        """
        return self._TaskExecResult

    @TaskExecResult.setter
    def TaskExecResult(self, TaskExecResult):
        self._TaskExecResult = TaskExecResult

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TaskExecResult = params.get("TaskExecResult")
        self._RequestId = params.get("RequestId")


class DeleteResourceConfigsRequest(AbstractModel):
    r"""DeleteResourceConfigs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceId: <p>资源ID</p>
        :type ResourceId: str
        :param _ResourceConfigVersions: <p>资源版本数组</p>
        :type ResourceConfigVersions: list of int
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        """
        self._ResourceId = None
        self._ResourceConfigVersions = None
        self._WorkSpaceId = None

    @property
    def ResourceId(self):
        r"""<p>资源ID</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def ResourceConfigVersions(self):
        r"""<p>资源版本数组</p>
        :rtype: list of int
        """
        return self._ResourceConfigVersions

    @ResourceConfigVersions.setter
    def ResourceConfigVersions(self, ResourceConfigVersions):
        self._ResourceConfigVersions = ResourceConfigVersions

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._ResourceConfigVersions = params.get("ResourceConfigVersions")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteResourceConfigsResponse(AbstractModel):
    r"""DeleteResourceConfigs返回参数结构体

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


class DeleteResourcesRequest(AbstractModel):
    r"""DeleteResources请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceIds: 待删除资源ID列表
        :type ResourceIds: list of str
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._ResourceIds = None
        self._WorkSpaceId = None

    @property
    def ResourceIds(self):
        r"""待删除资源ID列表
        :rtype: list of str
        """
        return self._ResourceIds

    @ResourceIds.setter
    def ResourceIds(self, ResourceIds):
        self._ResourceIds = ResourceIds

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._ResourceIds = params.get("ResourceIds")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteResourcesResponse(AbstractModel):
    r"""DeleteResources返回参数结构体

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


class DeleteTableConfigRequest(AbstractModel):
    r"""DeleteTableConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业ID</p>
        :type JobId: str
        :param _DebugId: <p>调试作业ID</p>
        :type DebugId: int
        :param _TableName: <p>表名</p>
        :type TableName: str
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        """
        self._JobId = None
        self._DebugId = None
        self._TableName = None
        self._WorkSpaceId = None

    @property
    def JobId(self):
        r"""<p>作业ID</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def DebugId(self):
        r"""<p>调试作业ID</p>
        :rtype: int
        """
        return self._DebugId

    @DebugId.setter
    def DebugId(self, DebugId):
        self._DebugId = DebugId

    @property
    def TableName(self):
        r"""<p>表名</p>
        :rtype: str
        """
        return self._TableName

    @TableName.setter
    def TableName(self, TableName):
        self._TableName = TableName

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._DebugId = params.get("DebugId")
        self._TableName = params.get("TableName")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteTableConfigResponse(AbstractModel):
    r"""DeleteTableConfig返回参数结构体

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


class DeleteWorkSpaceRequest(AbstractModel):
    r"""DeleteWorkSpace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._WorkSpaceId = None

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteWorkSpaceResponse(AbstractModel):
    r"""DeleteWorkSpace返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Delete: 是否删除
        :type Delete: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Delete = None
        self._RequestId = None

    @property
    def Delete(self):
        r"""是否删除
        :rtype: bool
        """
        return self._Delete

    @Delete.setter
    def Delete(self, Delete):
        self._Delete = Delete

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Delete = params.get("Delete")
        self._RequestId = params.get("RequestId")


class DeletedTag(AbstractModel):
    r"""需要删除的Tag数据结构

    """

    def __init__(self):
        r"""
        :param _TagKey: <p>tag key名字</p>
        :type TagKey: str
        """
        self._TagKey = None

    @property
    def TagKey(self):
        r"""<p>tag key名字</p>
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey


    def _deserialize(self, params):
        self._TagKey = params.get("TagKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeClustersRequest(AbstractModel):
    r"""DescribeClusters请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterIds: <p>按照一个或者多个集群 ID 查询，每次请求的集群上限为 100</p>
        :type ClusterIds: list of str
        :param _Offset: <p>偏移量，默认 0</p>
        :type Offset: int
        :param _Limit: <p>请求的集群数量，默认 20，最大值 100</p>
        :type Limit: int
        :param _OrderType: <p>集群信息结果排序规则，1 按时间降序，2 按照时间升序，3  按照状态排序</p>
        :type OrderType: int
        :param _Filters: <p>过滤规则</p><ul><li>Name<br>  按照集群的名字进行模糊查询。例如：测试<br>  类型： String<br>  必选： 否</li></ul>
        :type Filters: list of Filter
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        """
        self._ClusterIds = None
        self._Offset = None
        self._Limit = None
        self._OrderType = None
        self._Filters = None
        self._WorkSpaceId = None

    @property
    def ClusterIds(self):
        r"""<p>按照一个或者多个集群 ID 查询，每次请求的集群上限为 100</p>
        :rtype: list of str
        """
        return self._ClusterIds

    @ClusterIds.setter
    def ClusterIds(self, ClusterIds):
        self._ClusterIds = ClusterIds

    @property
    def Offset(self):
        r"""<p>偏移量，默认 0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>请求的集群数量，默认 20，最大值 100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderType(self):
        r"""<p>集群信息结果排序规则，1 按时间降序，2 按照时间升序，3  按照状态排序</p>
        :rtype: int
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def Filters(self):
        r"""<p>过滤规则</p><ul><li>Name<br>  按照集群的名字进行模糊查询。例如：测试<br>  类型： String<br>  必选： 否</li></ul>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._ClusterIds = params.get("ClusterIds")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderType = params.get("OrderType")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeClustersResponse(AbstractModel):
    r"""DescribeClusters返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>集群总数</p>
        :type TotalCount: int
        :param _ClusterSet: <p>集群列表</p>
        :type ClusterSet: list of Cluster
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._ClusterSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>集群总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ClusterSet(self):
        r"""<p>集群列表</p>
        :rtype: list of Cluster
        """
        return self._ClusterSet

    @ClusterSet.setter
    def ClusterSet(self, ClusterSet):
        self._ClusterSet = ClusterSet

    @property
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
        if params.get("ClusterSet") is not None:
            self._ClusterSet = []
            for item in params.get("ClusterSet"):
                obj = Cluster()
                obj._deserialize(item)
                self._ClusterSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeFolderRequest(AbstractModel):
    r"""DescribeFolder请求参数结构体

    """

    def __init__(self):
        r"""
        :param _FolderId: folder id
        :type FolderId: str
        :param _WorkSpaceId: workspace id
        :type WorkSpaceId: str
        :param _FolderType: 1:资源文件夹
其他:作业文件夹
        :type FolderType: int
        """
        self._FolderId = None
        self._WorkSpaceId = None
        self._FolderType = None

    @property
    def FolderId(self):
        r"""folder id
        :rtype: str
        """
        return self._FolderId

    @FolderId.setter
    def FolderId(self, FolderId):
        self._FolderId = FolderId

    @property
    def WorkSpaceId(self):
        r"""workspace id
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def FolderType(self):
        r"""1:资源文件夹
其他:作业文件夹
        :rtype: int
        """
        return self._FolderType

    @FolderType.setter
    def FolderType(self, FolderType):
        self._FolderType = FolderType


    def _deserialize(self, params):
        self._FolderId = params.get("FolderId")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._FolderType = params.get("FolderType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeFolderResponse(AbstractModel):
    r"""DescribeFolder返回参数结构体

    """

    def __init__(self):
        r"""
        :param _FolderId: folder id
        :type FolderId: str
        :param _FolderName: folder name
        :type FolderName: str
        :param _ParentId: 父文件夹id
        :type ParentId: str
        :param _FolderType: 文件夹类型
        :type FolderType: int
        :param _WorkSpaceId: workspace id
        :type WorkSpaceId: str
        :param _SubFolderInfo: 子文件夹信息
注意：此字段可能返回 null，表示取不到有效值。
        :type SubFolderInfo: list of SubFolderInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._FolderId = None
        self._FolderName = None
        self._ParentId = None
        self._FolderType = None
        self._WorkSpaceId = None
        self._SubFolderInfo = None
        self._RequestId = None

    @property
    def FolderId(self):
        r"""folder id
        :rtype: str
        """
        return self._FolderId

    @FolderId.setter
    def FolderId(self, FolderId):
        self._FolderId = FolderId

    @property
    def FolderName(self):
        r"""folder name
        :rtype: str
        """
        return self._FolderName

    @FolderName.setter
    def FolderName(self, FolderName):
        self._FolderName = FolderName

    @property
    def ParentId(self):
        r"""父文件夹id
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId

    @property
    def FolderType(self):
        r"""文件夹类型
        :rtype: int
        """
        return self._FolderType

    @FolderType.setter
    def FolderType(self, FolderType):
        self._FolderType = FolderType

    @property
    def WorkSpaceId(self):
        r"""workspace id
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def SubFolderInfo(self):
        r"""子文件夹信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SubFolderInfo
        """
        return self._SubFolderInfo

    @SubFolderInfo.setter
    def SubFolderInfo(self, SubFolderInfo):
        self._SubFolderInfo = SubFolderInfo

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._FolderId = params.get("FolderId")
        self._FolderName = params.get("FolderName")
        self._ParentId = params.get("ParentId")
        self._FolderType = params.get("FolderType")
        self._WorkSpaceId = params.get("WorkSpaceId")
        if params.get("SubFolderInfo") is not None:
            self._SubFolderInfo = []
            for item in params.get("SubFolderInfo"):
                obj = SubFolderInfo()
                obj._deserialize(item)
                self._SubFolderInfo.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeJobConfigsRequest(AbstractModel):
    r"""DescribeJobConfigs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: 作业Id
        :type JobId: str
        :param _JobConfigVersions: 作业配置版本
        :type JobConfigVersions: list of int non-negative
        :param _Offset: 偏移量，默认0
        :type Offset: int
        :param _Limit: 分页大小，默认20，最大100
        :type Limit: int
        :param _Filters: 过滤条件
        :type Filters: list of Filter
        :param _OnlyDraft: true 表示只展示草稿
        :type OnlyDraft: bool
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._JobId = None
        self._JobConfigVersions = None
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._OnlyDraft = None
        self._WorkSpaceId = None

    @property
    def JobId(self):
        r"""作业Id
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def JobConfigVersions(self):
        r"""作业配置版本
        :rtype: list of int non-negative
        """
        return self._JobConfigVersions

    @JobConfigVersions.setter
    def JobConfigVersions(self, JobConfigVersions):
        self._JobConfigVersions = JobConfigVersions

    @property
    def Offset(self):
        r"""偏移量，默认0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""分页大小，默认20，最大100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""过滤条件
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def OnlyDraft(self):
        r"""true 表示只展示草稿
        :rtype: bool
        """
        return self._OnlyDraft

    @OnlyDraft.setter
    def OnlyDraft(self, OnlyDraft):
        self._OnlyDraft = OnlyDraft

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._JobConfigVersions = params.get("JobConfigVersions")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._OnlyDraft = params.get("OnlyDraft")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeJobConfigsResponse(AbstractModel):
    r"""DescribeJobConfigs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 总的配置版本数量
        :type TotalCount: int
        :param _JobConfigSet: 作业配置列表
        :type JobConfigSet: list of JobConfig
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._JobConfigSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""总的配置版本数量
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def JobConfigSet(self):
        r"""作业配置列表
        :rtype: list of JobConfig
        """
        return self._JobConfigSet

    @JobConfigSet.setter
    def JobConfigSet(self, JobConfigSet):
        self._JobConfigSet = JobConfigSet

    @property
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
        if params.get("JobConfigSet") is not None:
            self._JobConfigSet = []
            for item in params.get("JobConfigSet"):
                obj = JobConfig()
                obj._deserialize(item)
                self._JobConfigSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeJobDetailRequest(AbstractModel):
    r"""DescribeJobDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Path: <p>flink rest api 路径</p>
        :type Path: str
        :param _JobSerialId: <p>作业id</p>
        :type JobSerialId: str
        :param _Method: <p>请求rest api 方法</p>
        :type Method: str
        :param _JobInstanceSerialId: <p>作业实例id</p>
        :type JobInstanceSerialId: str
        """
        self._Path = None
        self._JobSerialId = None
        self._Method = None
        self._JobInstanceSerialId = None

    @property
    def Path(self):
        r"""<p>flink rest api 路径</p>
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path

    @property
    def JobSerialId(self):
        r"""<p>作业id</p>
        :rtype: str
        """
        return self._JobSerialId

    @JobSerialId.setter
    def JobSerialId(self, JobSerialId):
        self._JobSerialId = JobSerialId

    @property
    def Method(self):
        r"""<p>请求rest api 方法</p>
        :rtype: str
        """
        return self._Method

    @Method.setter
    def Method(self, Method):
        self._Method = Method

    @property
    def JobInstanceSerialId(self):
        r"""<p>作业实例id</p>
        :rtype: str
        """
        return self._JobInstanceSerialId

    @JobInstanceSerialId.setter
    def JobInstanceSerialId(self, JobInstanceSerialId):
        self._JobInstanceSerialId = JobInstanceSerialId


    def _deserialize(self, params):
        self._Path = params.get("Path")
        self._JobSerialId = params.get("JobSerialId")
        self._Method = params.get("Method")
        self._JobInstanceSerialId = params.get("JobInstanceSerialId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeJobDetailResponse(AbstractModel):
    r"""DescribeJobDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>flink rest api 响应</p>
        :type Data: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>flink rest api 响应</p>
        :rtype: str
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Data = params.get("Data")
        self._RequestId = params.get("RequestId")


class DescribeJobEventsRequest(AbstractModel):
    r"""DescribeJobEvents请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业的 ID</p>
        :type JobId: str
        :param _StartTimestamp: <p>筛选条件：起始 Unix 时间戳（秒）</p>
        :type StartTimestamp: int
        :param _EndTimestamp: <p>筛选条件：结束 Unix 时间戳（秒）</p>
        :type EndTimestamp: int
        :param _Types: <p>事件类型。如果不传则返回所有类型的数据</p>
        :type Types: list of str
        :param _RunningOrderIds: <p>运行实例 ID 数组</p>
        :type RunningOrderIds: list of int non-negative
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _Limit: <p>返回条数</p>
        :type Limit: int
        :param _Offset: <p>起始偏移个数</p>
        :type Offset: int
        """
        self._JobId = None
        self._StartTimestamp = None
        self._EndTimestamp = None
        self._Types = None
        self._RunningOrderIds = None
        self._WorkSpaceId = None
        self._Limit = None
        self._Offset = None

    @property
    def JobId(self):
        r"""<p>作业的 ID</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def StartTimestamp(self):
        r"""<p>筛选条件：起始 Unix 时间戳（秒）</p>
        :rtype: int
        """
        return self._StartTimestamp

    @StartTimestamp.setter
    def StartTimestamp(self, StartTimestamp):
        self._StartTimestamp = StartTimestamp

    @property
    def EndTimestamp(self):
        r"""<p>筛选条件：结束 Unix 时间戳（秒）</p>
        :rtype: int
        """
        return self._EndTimestamp

    @EndTimestamp.setter
    def EndTimestamp(self, EndTimestamp):
        self._EndTimestamp = EndTimestamp

    @property
    def Types(self):
        r"""<p>事件类型。如果不传则返回所有类型的数据</p>
        :rtype: list of str
        """
        return self._Types

    @Types.setter
    def Types(self, Types):
        self._Types = Types

    @property
    def RunningOrderIds(self):
        r"""<p>运行实例 ID 数组</p>
        :rtype: list of int non-negative
        """
        return self._RunningOrderIds

    @RunningOrderIds.setter
    def RunningOrderIds(self, RunningOrderIds):
        self._RunningOrderIds = RunningOrderIds

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def Limit(self):
        r"""<p>返回条数</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>起始偏移个数</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._StartTimestamp = params.get("StartTimestamp")
        self._EndTimestamp = params.get("EndTimestamp")
        self._Types = params.get("Types")
        self._RunningOrderIds = params.get("RunningOrderIds")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeJobEventsResponse(AbstractModel):
    r"""DescribeJobEvents返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Events: <p>该作业指定范围内的事件列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Events: list of JobEvent
        :param _RunningOrderIds: <p>该作业指定范围内运行实例 ID 数组，仅当入参没有传入 RunningOrderIds 参数时才会返回。倒序输出</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningOrderIds: list of int non-negative
        :param _TotalCount: <p>事件的总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _Versions: <p>实例对应的版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Versions: list of int non-negative
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Events = None
        self._RunningOrderIds = None
        self._TotalCount = None
        self._Versions = None
        self._RequestId = None

    @property
    def Events(self):
        r"""<p>该作业指定范围内的事件列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of JobEvent
        """
        return self._Events

    @Events.setter
    def Events(self, Events):
        self._Events = Events

    @property
    def RunningOrderIds(self):
        r"""<p>该作业指定范围内运行实例 ID 数组，仅当入参没有传入 RunningOrderIds 参数时才会返回。倒序输出</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of int non-negative
        """
        return self._RunningOrderIds

    @RunningOrderIds.setter
    def RunningOrderIds(self, RunningOrderIds):
        self._RunningOrderIds = RunningOrderIds

    @property
    def TotalCount(self):
        r"""<p>事件的总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Versions(self):
        r"""<p>实例对应的版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of int non-negative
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
        if params.get("Events") is not None:
            self._Events = []
            for item in params.get("Events"):
                obj = JobEvent()
                obj._deserialize(item)
                self._Events.append(obj)
        self._RunningOrderIds = params.get("RunningOrderIds")
        self._TotalCount = params.get("TotalCount")
        self._Versions = params.get("Versions")
        self._RequestId = params.get("RequestId")


class DescribeJobRuntimeInfoRequest(AbstractModel):
    r"""DescribeJobRuntimeInfo请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业ID</p>
        :type JobId: str
        :param _WorkSpaceId: <p>工作空间ID</p>
        :type WorkSpaceId: str
        :param _IncludeInfo: <p>作业运行信息 key</p>
        :type IncludeInfo: list of str
        :param _JobInstanceSerialId: <p>实例id</p>
        :type JobInstanceSerialId: str
        """
        self._JobId = None
        self._WorkSpaceId = None
        self._IncludeInfo = None
        self._JobInstanceSerialId = None

    @property
    def JobId(self):
        r"""<p>作业ID</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间ID</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def IncludeInfo(self):
        r"""<p>作业运行信息 key</p>
        :rtype: list of str
        """
        return self._IncludeInfo

    @IncludeInfo.setter
    def IncludeInfo(self, IncludeInfo):
        self._IncludeInfo = IncludeInfo

    @property
    def JobInstanceSerialId(self):
        r"""<p>实例id</p>
        :rtype: str
        """
        return self._JobInstanceSerialId

    @JobInstanceSerialId.setter
    def JobInstanceSerialId(self, JobInstanceSerialId):
        self._JobInstanceSerialId = JobInstanceSerialId


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._IncludeInfo = params.get("IncludeInfo")
        self._JobInstanceSerialId = params.get("JobInstanceSerialId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeJobRuntimeInfoResponse(AbstractModel):
    r"""DescribeJobRuntimeInfo返回参数结构体

    """

    def __init__(self):
        r"""
        :param _JobRuntimeInfo: <p>作业运行时信息</p>
        :type JobRuntimeInfo: list of JobRuntimeInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._JobRuntimeInfo = None
        self._RequestId = None

    @property
    def JobRuntimeInfo(self):
        r"""<p>作业运行时信息</p>
        :rtype: list of JobRuntimeInfo
        """
        return self._JobRuntimeInfo

    @JobRuntimeInfo.setter
    def JobRuntimeInfo(self, JobRuntimeInfo):
        self._JobRuntimeInfo = JobRuntimeInfo

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("JobRuntimeInfo") is not None:
            self._JobRuntimeInfo = []
            for item in params.get("JobRuntimeInfo"):
                obj = JobRuntimeInfo()
                obj._deserialize(item)
                self._JobRuntimeInfo.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeJobSavepointRequest(AbstractModel):
    r"""DescribeJobSavepoint请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业 SerialId</p>
        :type JobId: str
        :param _Limit: <p>分页参数，单页总数</p>
        :type Limit: int
        :param _Offset: <p>分页参数，偏移量</p>
        :type Offset: int
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _RecordTypes: <p>2 是checkpoint<br>1 是触发savepoint<br>3 停止触发的savepoint</p>
        :type RecordTypes: list of int
        :param _JobInstanceSerialId: <p>实例id</p>
        :type JobInstanceSerialId: str
        """
        self._JobId = None
        self._Limit = None
        self._Offset = None
        self._WorkSpaceId = None
        self._RecordTypes = None
        self._JobInstanceSerialId = None

    @property
    def JobId(self):
        r"""<p>作业 SerialId</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def Limit(self):
        r"""<p>分页参数，单页总数</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>分页参数，偏移量</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def RecordTypes(self):
        r"""<p>2 是checkpoint<br>1 是触发savepoint<br>3 停止触发的savepoint</p>
        :rtype: list of int
        """
        return self._RecordTypes

    @RecordTypes.setter
    def RecordTypes(self, RecordTypes):
        self._RecordTypes = RecordTypes

    @property
    def JobInstanceSerialId(self):
        r"""<p>实例id</p>
        :rtype: str
        """
        return self._JobInstanceSerialId

    @JobInstanceSerialId.setter
    def JobInstanceSerialId(self, JobInstanceSerialId):
        self._JobInstanceSerialId = JobInstanceSerialId


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._RecordTypes = params.get("RecordTypes")
        self._JobInstanceSerialId = params.get("JobInstanceSerialId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeJobSavepointResponse(AbstractModel):
    r"""DescribeJobSavepoint返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalNumber: <p>快照列表总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalNumber: int
        :param _Savepoint: <p>快照列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Savepoint: list of Savepoint
        :param _RunningSavepoint: <p>进行中的快照列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningSavepoint: list of Savepoint
        :param _RunningTotalNumber: <p>进行中的快照列表总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningTotalNumber: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalNumber = None
        self._Savepoint = None
        self._RunningSavepoint = None
        self._RunningTotalNumber = None
        self._RequestId = None

    @property
    def TotalNumber(self):
        r"""<p>快照列表总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalNumber

    @TotalNumber.setter
    def TotalNumber(self, TotalNumber):
        self._TotalNumber = TotalNumber

    @property
    def Savepoint(self):
        r"""<p>快照列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Savepoint
        """
        return self._Savepoint

    @Savepoint.setter
    def Savepoint(self, Savepoint):
        self._Savepoint = Savepoint

    @property
    def RunningSavepoint(self):
        r"""<p>进行中的快照列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Savepoint
        """
        return self._RunningSavepoint

    @RunningSavepoint.setter
    def RunningSavepoint(self, RunningSavepoint):
        self._RunningSavepoint = RunningSavepoint

    @property
    def RunningTotalNumber(self):
        r"""<p>进行中的快照列表总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RunningTotalNumber

    @RunningTotalNumber.setter
    def RunningTotalNumber(self, RunningTotalNumber):
        self._RunningTotalNumber = RunningTotalNumber

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalNumber = params.get("TotalNumber")
        if params.get("Savepoint") is not None:
            self._Savepoint = []
            for item in params.get("Savepoint"):
                obj = Savepoint()
                obj._deserialize(item)
                self._Savepoint.append(obj)
        if params.get("RunningSavepoint") is not None:
            self._RunningSavepoint = []
            for item in params.get("RunningSavepoint"):
                obj = Savepoint()
                obj._deserialize(item)
                self._RunningSavepoint.append(obj)
        self._RunningTotalNumber = params.get("RunningTotalNumber")
        self._RequestId = params.get("RequestId")


class DescribeJobSubmissionLogRequest(AbstractModel):
    r"""DescribeJobSubmissionLog请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业ID，例如：cql-6v1jkxrn</p>
        :type JobId: str
        :param _StartTime: <p>起始时间，unix时间戳，毫秒级，例如：1611754219108</p>
        :type StartTime: int
        :param _EndTime: <p>结束时间，unix时间戳，毫秒级，例如：1611754219108</p>
        :type EndTime: int
        :param _RunningOrderId: <p>作业运行的实例ID, 例如：1,2,3。默认为0，表示未选中任何实例，搜索该时间段内最近的一个实例的日志</p>
        :type RunningOrderId: int
        :param _Keyword: <p>日志搜索的关键词，默认为空</p>
        :type Keyword: str
        :param _Cursor: <p>日志搜索的游标，可透传上次返回的值，默认为空</p>
        :type Cursor: str
        :param _OrderType: <p>时间戳排序规则，asc - 升序，desc - 降序。默认为升序</p>
        :type OrderType: str
        :param _Limit: <p>搜索的日志条数上限值，最大为100</p>
        :type Limit: int
        :param _Offset: <p>分页偏移</p>
        :type Offset: int
        :param _Filters: <p>过滤</p>
        :type Filters: list of Filter
        """
        self._JobId = None
        self._StartTime = None
        self._EndTime = None
        self._RunningOrderId = None
        self._Keyword = None
        self._Cursor = None
        self._OrderType = None
        self._Limit = None
        self._Offset = None
        self._Filters = None

    @property
    def JobId(self):
        r"""<p>作业ID，例如：cql-6v1jkxrn</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def StartTime(self):
        r"""<p>起始时间，unix时间戳，毫秒级，例如：1611754219108</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间，unix时间戳，毫秒级，例如：1611754219108</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def RunningOrderId(self):
        r"""<p>作业运行的实例ID, 例如：1,2,3。默认为0，表示未选中任何实例，搜索该时间段内最近的一个实例的日志</p>
        :rtype: int
        """
        return self._RunningOrderId

    @RunningOrderId.setter
    def RunningOrderId(self, RunningOrderId):
        self._RunningOrderId = RunningOrderId

    @property
    def Keyword(self):
        r"""<p>日志搜索的关键词，默认为空</p>
        :rtype: str
        """
        return self._Keyword

    @Keyword.setter
    def Keyword(self, Keyword):
        self._Keyword = Keyword

    @property
    def Cursor(self):
        r"""<p>日志搜索的游标，可透传上次返回的值，默认为空</p>
        :rtype: str
        """
        return self._Cursor

    @Cursor.setter
    def Cursor(self, Cursor):
        self._Cursor = Cursor

    @property
    def OrderType(self):
        r"""<p>时间戳排序规则，asc - 升序，desc - 降序。默认为升序</p>
        :rtype: str
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def Limit(self):
        r"""<p>搜索的日志条数上限值，最大为100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>分页偏移</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Filters(self):
        r"""<p>过滤</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._RunningOrderId = params.get("RunningOrderId")
        self._Keyword = params.get("Keyword")
        self._Cursor = params.get("Cursor")
        self._OrderType = params.get("OrderType")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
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
        


class DescribeJobSubmissionLogResponse(AbstractModel):
    r"""DescribeJobSubmissionLog返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Cursor: <p>日志搜索的游标，需要搜索更多时透传这个值</p>
        :type Cursor: str
        :param _ListOver: <p>是否返回了所有的日志记录</p>
        :type ListOver: bool
        :param _JobRequestId: <p>作业启动的requestId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobRequestId: str
        :param _JobInstanceList: <p>该时间段内符合关键字的所有的作业实例列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobInstanceList: list of JobInstanceForSubmissionLog
        :param _LogList: <p>废弃，请使用LogContentList</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LogList: list of str
        :param _LogContentList: <p>日志列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LogContentList: list of LogContent
        :param _Offset: <p>分页偏移</p>
        :type Offset: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Cursor = None
        self._ListOver = None
        self._JobRequestId = None
        self._JobInstanceList = None
        self._LogList = None
        self._LogContentList = None
        self._Offset = None
        self._RequestId = None

    @property
    def Cursor(self):
        r"""<p>日志搜索的游标，需要搜索更多时透传这个值</p>
        :rtype: str
        """
        return self._Cursor

    @Cursor.setter
    def Cursor(self, Cursor):
        self._Cursor = Cursor

    @property
    def ListOver(self):
        r"""<p>是否返回了所有的日志记录</p>
        :rtype: bool
        """
        return self._ListOver

    @ListOver.setter
    def ListOver(self, ListOver):
        self._ListOver = ListOver

    @property
    def JobRequestId(self):
        r"""<p>作业启动的requestId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._JobRequestId

    @JobRequestId.setter
    def JobRequestId(self, JobRequestId):
        self._JobRequestId = JobRequestId

    @property
    def JobInstanceList(self):
        r"""<p>该时间段内符合关键字的所有的作业实例列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of JobInstanceForSubmissionLog
        """
        return self._JobInstanceList

    @JobInstanceList.setter
    def JobInstanceList(self, JobInstanceList):
        self._JobInstanceList = JobInstanceList

    @property
    def LogList(self):
        r"""<p>废弃，请使用LogContentList</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._LogList

    @LogList.setter
    def LogList(self, LogList):
        self._LogList = LogList

    @property
    def LogContentList(self):
        r"""<p>日志列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of LogContent
        """
        return self._LogContentList

    @LogContentList.setter
    def LogContentList(self, LogContentList):
        self._LogContentList = LogContentList

    @property
    def Offset(self):
        r"""<p>分页偏移</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Cursor = params.get("Cursor")
        self._ListOver = params.get("ListOver")
        self._JobRequestId = params.get("JobRequestId")
        if params.get("JobInstanceList") is not None:
            self._JobInstanceList = []
            for item in params.get("JobInstanceList"):
                obj = JobInstanceForSubmissionLog()
                obj._deserialize(item)
                self._JobInstanceList.append(obj)
        self._LogList = params.get("LogList")
        if params.get("LogContentList") is not None:
            self._LogContentList = []
            for item in params.get("LogContentList"):
                obj = LogContent()
                obj._deserialize(item)
                self._LogContentList.append(obj)
        self._Offset = params.get("Offset")
        self._RequestId = params.get("RequestId")


class DescribeJobsRequest(AbstractModel):
    r"""DescribeJobs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobIds: <p>按照一个或者多个作业ID查询。作业ID形如：cql-11112222，每次请求的作业上限为100。参数不支持同时指定JobIds和Filters。</p>
        :type JobIds: list of str
        :param _Filters: <p>过滤条件，支持的 Filter.Name 为：作业名 Name、作业状态 Status、所属集群 ClusterId、作业id JobId、集群名称 ClusterName。 每次请求的 Filters 个数的上限为 5，Filter.Values 的个数上限为 5。参数不支持同时指定 JobIds 和 Filters。</p>
        :type Filters: list of Filter
        :param _Offset: <p>偏移量，默认为0</p>
        :type Offset: int
        :param _Limit: <p>分页大小，默认为20，最大值为100</p>
        :type Limit: int
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _ExtraResult: <p>查询额外的作业信息,例如 JobEventInfo</p>
        :type ExtraResult: list of str
        :param _ConnectorOptions: <p>查询引用connector</p>
        :type ConnectorOptions: str
        """
        self._JobIds = None
        self._Filters = None
        self._Offset = None
        self._Limit = None
        self._WorkSpaceId = None
        self._ExtraResult = None
        self._ConnectorOptions = None

    @property
    def JobIds(self):
        r"""<p>按照一个或者多个作业ID查询。作业ID形如：cql-11112222，每次请求的作业上限为100。参数不支持同时指定JobIds和Filters。</p>
        :rtype: list of str
        """
        return self._JobIds

    @JobIds.setter
    def JobIds(self, JobIds):
        self._JobIds = JobIds

    @property
    def Filters(self):
        r"""<p>过滤条件，支持的 Filter.Name 为：作业名 Name、作业状态 Status、所属集群 ClusterId、作业id JobId、集群名称 ClusterName。 每次请求的 Filters 个数的上限为 5，Filter.Values 的个数上限为 5。参数不支持同时指定 JobIds 和 Filters。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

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
        r"""<p>分页大小，默认为20，最大值为100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def ExtraResult(self):
        r"""<p>查询额外的作业信息,例如 JobEventInfo</p>
        :rtype: list of str
        """
        return self._ExtraResult

    @ExtraResult.setter
    def ExtraResult(self, ExtraResult):
        self._ExtraResult = ExtraResult

    @property
    def ConnectorOptions(self):
        r"""<p>查询引用connector</p>
        :rtype: str
        """
        return self._ConnectorOptions

    @ConnectorOptions.setter
    def ConnectorOptions(self, ConnectorOptions):
        self._ConnectorOptions = ConnectorOptions


    def _deserialize(self, params):
        self._JobIds = params.get("JobIds")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._ExtraResult = params.get("ExtraResult")
        self._ConnectorOptions = params.get("ConnectorOptions")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeJobsResponse(AbstractModel):
    r"""DescribeJobs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>作业总数</p>
        :type TotalCount: int
        :param _JobSet: <p>作业列表</p>
        :type JobSet: list of JobV1
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._JobSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>作业总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def JobSet(self):
        r"""<p>作业列表</p>
        :rtype: list of JobV1
        """
        return self._JobSet

    @JobSet.setter
    def JobSet(self, JobSet):
        self._JobSet = JobSet

    @property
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
        if params.get("JobSet") is not None:
            self._JobSet = []
            for item in params.get("JobSet"):
                obj = JobV1()
                obj._deserialize(item)
                self._JobSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeResourceConfigsRequest(AbstractModel):
    r"""DescribeResourceConfigs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源ID
        :type ResourceId: str
        :param _Offset: 偏移量，仅当设置 Limit 时该参数有效
        :type Offset: int
        :param _Limit: 返回值大小，不填则返回全量数据
        :type Limit: int
        :param _ResourceConfigVersions: 资源配置Versions集合
        :type ResourceConfigVersions: list of int
        :param _JobConfigVersion: 作业配置版本
        :type JobConfigVersion: int
        :param _JobId: 作业ID
        :type JobId: str
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._ResourceId = None
        self._Offset = None
        self._Limit = None
        self._ResourceConfigVersions = None
        self._JobConfigVersion = None
        self._JobId = None
        self._WorkSpaceId = None

    @property
    def ResourceId(self):
        r"""资源ID
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Offset(self):
        r"""偏移量，仅当设置 Limit 时该参数有效
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""返回值大小，不填则返回全量数据
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def ResourceConfigVersions(self):
        r"""资源配置Versions集合
        :rtype: list of int
        """
        return self._ResourceConfigVersions

    @ResourceConfigVersions.setter
    def ResourceConfigVersions(self, ResourceConfigVersions):
        self._ResourceConfigVersions = ResourceConfigVersions

    @property
    def JobConfigVersion(self):
        r"""作业配置版本
        :rtype: int
        """
        return self._JobConfigVersion

    @JobConfigVersion.setter
    def JobConfigVersion(self, JobConfigVersion):
        self._JobConfigVersion = JobConfigVersion

    @property
    def JobId(self):
        r"""作业ID
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._ResourceConfigVersions = params.get("ResourceConfigVersions")
        self._JobConfigVersion = params.get("JobConfigVersion")
        self._JobId = params.get("JobId")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeResourceConfigsResponse(AbstractModel):
    r"""DescribeResourceConfigs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceConfigSet: 资源配置描述数组
        :type ResourceConfigSet: list of ResourceConfigItem
        :param _TotalCount: 资源配置数量
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ResourceConfigSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ResourceConfigSet(self):
        r"""资源配置描述数组
        :rtype: list of ResourceConfigItem
        """
        return self._ResourceConfigSet

    @ResourceConfigSet.setter
    def ResourceConfigSet(self, ResourceConfigSet):
        self._ResourceConfigSet = ResourceConfigSet

    @property
    def TotalCount(self):
        r"""资源配置数量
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
        if params.get("ResourceConfigSet") is not None:
            self._ResourceConfigSet = []
            for item in params.get("ResourceConfigSet"):
                obj = ResourceConfigItem()
                obj._deserialize(item)
                self._ResourceConfigSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeResourceRelatedJobsRequest(AbstractModel):
    r"""DescribeResourceRelatedJobs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源ID
        :type ResourceId: str
        :param _DESCByJobConfigCreateTime: 默认0;   1： 按照作业版本创建时间降序
        :type DESCByJobConfigCreateTime: int
        :param _Offset: 偏移量，默认为0
        :type Offset: int
        :param _Limit: 分页大小，默认为20，最大值为100
        :type Limit: int
        :param _ResourceConfigVersion: 资源版本号
        :type ResourceConfigVersion: int
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._ResourceId = None
        self._DESCByJobConfigCreateTime = None
        self._Offset = None
        self._Limit = None
        self._ResourceConfigVersion = None
        self._WorkSpaceId = None

    @property
    def ResourceId(self):
        r"""资源ID
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def DESCByJobConfigCreateTime(self):
        r"""默认0;   1： 按照作业版本创建时间降序
        :rtype: int
        """
        return self._DESCByJobConfigCreateTime

    @DESCByJobConfigCreateTime.setter
    def DESCByJobConfigCreateTime(self, DESCByJobConfigCreateTime):
        self._DESCByJobConfigCreateTime = DESCByJobConfigCreateTime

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
        r"""分页大小，默认为20，最大值为100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def ResourceConfigVersion(self):
        r"""资源版本号
        :rtype: int
        """
        return self._ResourceConfigVersion

    @ResourceConfigVersion.setter
    def ResourceConfigVersion(self, ResourceConfigVersion):
        self._ResourceConfigVersion = ResourceConfigVersion

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._DESCByJobConfigCreateTime = params.get("DESCByJobConfigCreateTime")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._ResourceConfigVersion = params.get("ResourceConfigVersion")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeResourceRelatedJobsResponse(AbstractModel):
    r"""DescribeResourceRelatedJobs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 总数
        :type TotalCount: int
        :param _RefJobInfos: 关联作业信息
        :type RefJobInfos: list of ResourceRefJobInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._RefJobInfos = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RefJobInfos(self):
        r"""关联作业信息
        :rtype: list of ResourceRefJobInfo
        """
        return self._RefJobInfos

    @RefJobInfos.setter
    def RefJobInfos(self, RefJobInfos):
        self._RefJobInfos = RefJobInfos

    @property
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
        if params.get("RefJobInfos") is not None:
            self._RefJobInfos = []
            for item in params.get("RefJobInfos"):
                obj = ResourceRefJobInfo()
                obj._deserialize(item)
                self._RefJobInfos.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeResourcesRequest(AbstractModel):
    r"""DescribeResources请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceIds: 需要查询的资源ID数组，数量不超过100个。如果填写了该参数则忽略Filters参数。
        :type ResourceIds: list of str
        :param _Offset: 偏移量，仅当设置 Limit 参数时有效
        :type Offset: int
        :param _Limit: 条数限制。如果不填，默认返回 20 条
        :type Limit: int
        :param _Filters: <li><strong>ResourceName</strong></li>
<p style="padding-left: 30px;">按照资源名字过滤，支持模糊过滤。传入的过滤名字不超过5个</p><p style="padding-left: 30px;">类型: String</p><p style="padding-left: 30px;">必选: 否</p>
        :type Filters: list of Filter
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        :param _SystemResource: 资源类型，0=用户，1系统connector，2=用户自定义connector
        :type SystemResource: int
        """
        self._ResourceIds = None
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._WorkSpaceId = None
        self._SystemResource = None

    @property
    def ResourceIds(self):
        r"""需要查询的资源ID数组，数量不超过100个。如果填写了该参数则忽略Filters参数。
        :rtype: list of str
        """
        return self._ResourceIds

    @ResourceIds.setter
    def ResourceIds(self, ResourceIds):
        self._ResourceIds = ResourceIds

    @property
    def Offset(self):
        r"""偏移量，仅当设置 Limit 参数时有效
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""条数限制。如果不填，默认返回 20 条
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<li><strong>ResourceName</strong></li>
<p style="padding-left: 30px;">按照资源名字过滤，支持模糊过滤。传入的过滤名字不超过5个</p><p style="padding-left: 30px;">类型: String</p><p style="padding-left: 30px;">必选: 否</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def SystemResource(self):
        r"""资源类型，0=用户，1系统connector，2=用户自定义connector
        :rtype: int
        """
        return self._SystemResource

    @SystemResource.setter
    def SystemResource(self, SystemResource):
        self._SystemResource = SystemResource


    def _deserialize(self, params):
        self._ResourceIds = params.get("ResourceIds")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._SystemResource = params.get("SystemResource")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeResourcesResponse(AbstractModel):
    r"""DescribeResources返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceSet: 资源详细信息集合
        :type ResourceSet: list of ResourceItem
        :param _TotalCount: 总数量
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ResourceSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ResourceSet(self):
        r"""资源详细信息集合
        :rtype: list of ResourceItem
        """
        return self._ResourceSet

    @ResourceSet.setter
    def ResourceSet(self, ResourceSet):
        self._ResourceSet = ResourceSet

    @property
    def TotalCount(self):
        r"""总数量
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
        if params.get("ResourceSet") is not None:
            self._ResourceSet = []
            for item in params.get("ResourceSet"):
                obj = ResourceItem()
                obj._deserialize(item)
                self._ResourceSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeSystemResourcesRequest(AbstractModel):
    r"""DescribeSystemResources请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceIds: 需要查询的资源ID数组
        :type ResourceIds: list of str
        :param _Offset: 偏移量，仅当设置 Limit 参数时有效
        :type Offset: int
        :param _Limit: 条数限制，默认返回 20 条
        :type Limit: int
        :param _Filters: 查询资源配置列表， 如果不填写，返回该 ResourceIds.N 下所有作业配置列表
        :type Filters: list of Filter
        :param _ClusterId: 集群ID
        :type ClusterId: str
        :param _FlinkVersion: 查询对应Flink版本的内置connector
        :type FlinkVersion: str
        :param _WorkSpaceId: 空间
        :type WorkSpaceId: str
        """
        self._ResourceIds = None
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._ClusterId = None
        self._FlinkVersion = None
        self._WorkSpaceId = None

    @property
    def ResourceIds(self):
        r"""需要查询的资源ID数组
        :rtype: list of str
        """
        return self._ResourceIds

    @ResourceIds.setter
    def ResourceIds(self, ResourceIds):
        self._ResourceIds = ResourceIds

    @property
    def Offset(self):
        r"""偏移量，仅当设置 Limit 参数时有效
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""条数限制，默认返回 20 条
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""查询资源配置列表， 如果不填写，返回该 ResourceIds.N 下所有作业配置列表
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def ClusterId(self):
        r"""集群ID
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def FlinkVersion(self):
        r"""查询对应Flink版本的内置connector
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def WorkSpaceId(self):
        r"""空间
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._ResourceIds = params.get("ResourceIds")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._ClusterId = params.get("ClusterId")
        self._FlinkVersion = params.get("FlinkVersion")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSystemResourcesResponse(AbstractModel):
    r"""DescribeSystemResources返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceSet: 资源详细信息集合
        :type ResourceSet: list of SystemResourceItem
        :param _TotalCount: 总数量
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ResourceSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ResourceSet(self):
        r"""资源详细信息集合
        :rtype: list of SystemResourceItem
        """
        return self._ResourceSet

    @ResourceSet.setter
    def ResourceSet(self, ResourceSet):
        self._ResourceSet = ResourceSet

    @property
    def TotalCount(self):
        r"""总数量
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
        if params.get("ResourceSet") is not None:
            self._ResourceSet = []
            for item in params.get("ResourceSet"):
                obj = SystemResourceItem()
                obj._deserialize(item)
                self._ResourceSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeTreeJobsRequest(AbstractModel):
    r"""DescribeTreeJobs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Filters: <p>筛选条件字段，使用了筛选字段后不支持分页，最多返回2000条记录</p>
        :type Filters: list of Filter
        :param _WorkSpaceId: <p>工作空间 Serialid</p>
        :type WorkSpaceId: str
        :param _FlatMode: <p>返回形式</p><p>枚举值：</p><ul><li>0： 树形结构</li><li>1： 平铺结构</li></ul>
        :type FlatMode: int
        """
        self._Filters = None
        self._WorkSpaceId = None
        self._FlatMode = None

    @property
    def Filters(self):
        r"""<p>筛选条件字段，使用了筛选字段后不支持分页，最多返回2000条记录</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 Serialid</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def FlatMode(self):
        r"""<p>返回形式</p><p>枚举值：</p><ul><li>0： 树形结构</li><li>1： 平铺结构</li></ul>
        :rtype: int
        """
        return self._FlatMode

    @FlatMode.setter
    def FlatMode(self, FlatMode):
        self._FlatMode = FlatMode


    def _deserialize(self, params):
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._FlatMode = params.get("FlatMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTreeJobsResponse(AbstractModel):
    r"""DescribeTreeJobs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ParentId: <p>父节点ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ParentId: str
        :param _Id: <p>当前文件夹ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: str
        :param _Name: <p>当前文件夹名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _JobSet: <p>当前文件夹下的作业列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobSet: list of TreeJobSets
        :param _Children: <p>迭代子目录</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Children: list of DescribeTreeJobsRsp
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ParentId = None
        self._Id = None
        self._Name = None
        self._JobSet = None
        self._Children = None
        self._RequestId = None

    @property
    def ParentId(self):
        r"""<p>父节点ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId

    @property
    def Id(self):
        r"""<p>当前文件夹ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Name(self):
        r"""<p>当前文件夹名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def JobSet(self):
        r"""<p>当前文件夹下的作业列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of TreeJobSets
        """
        return self._JobSet

    @JobSet.setter
    def JobSet(self, JobSet):
        self._JobSet = JobSet

    @property
    def Children(self):
        r"""<p>迭代子目录</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DescribeTreeJobsRsp
        """
        return self._Children

    @Children.setter
    def Children(self, Children):
        self._Children = Children

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ParentId = params.get("ParentId")
        self._Id = params.get("Id")
        self._Name = params.get("Name")
        if params.get("JobSet") is not None:
            self._JobSet = []
            for item in params.get("JobSet"):
                obj = TreeJobSets()
                obj._deserialize(item)
                self._JobSet.append(obj)
        if params.get("Children") is not None:
            self._Children = []
            for item in params.get("Children"):
                obj = DescribeTreeJobsRsp()
                obj._deserialize(item)
                self._Children.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeTreeJobsRsp(AbstractModel):
    r"""自定义树结构遍历子节点

    """

    def __init__(self):
        r"""
        :param _ParentId: 父节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :type ParentId: str
        :param _Id: 当前文件夹ID
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: str
        :param _Name: 当前文件夹名
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _JobSet: 当前文件夹下的作业集合
注意：此字段可能返回 null，表示取不到有效值。
        :type JobSet: list of TreeJobSets
        :param _Children: 迭代子目录
注意：此字段可能返回 null，表示取不到有效值。
        :type Children: list of DescribeTreeJobsRsp
        :param _RequestId: 请求ID
注意：此字段可能返回 null，表示取不到有效值。
        :type RequestId: str
        :param _PageAttach: attach-000
注意：此字段可能返回 null，表示取不到有效值。
        :type PageAttach: str
        :param _HasMore: bool
注意：此字段可能返回 null，表示取不到有效值。
        :type HasMore: bool
        """
        self._ParentId = None
        self._Id = None
        self._Name = None
        self._JobSet = None
        self._Children = None
        self._RequestId = None
        self._PageAttach = None
        self._HasMore = None

    @property
    def ParentId(self):
        r"""父节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId

    @property
    def Id(self):
        r"""当前文件夹ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Name(self):
        r"""当前文件夹名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def JobSet(self):
        r"""当前文件夹下的作业集合
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of TreeJobSets
        """
        return self._JobSet

    @JobSet.setter
    def JobSet(self, JobSet):
        self._JobSet = JobSet

    @property
    def Children(self):
        r"""迭代子目录
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DescribeTreeJobsRsp
        """
        return self._Children

    @Children.setter
    def Children(self, Children):
        self._Children = Children

    @property
    def RequestId(self):
        r"""请求ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId

    @property
    def PageAttach(self):
        r"""attach-000
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PageAttach

    @PageAttach.setter
    def PageAttach(self, PageAttach):
        self._PageAttach = PageAttach

    @property
    def HasMore(self):
        r"""bool
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._HasMore

    @HasMore.setter
    def HasMore(self, HasMore):
        self._HasMore = HasMore


    def _deserialize(self, params):
        self._ParentId = params.get("ParentId")
        self._Id = params.get("Id")
        self._Name = params.get("Name")
        if params.get("JobSet") is not None:
            self._JobSet = []
            for item in params.get("JobSet"):
                obj = TreeJobSets()
                obj._deserialize(item)
                self._JobSet.append(obj)
        if params.get("Children") is not None:
            self._Children = []
            for item in params.get("Children"):
                obj = DescribeTreeJobsRsp()
                obj._deserialize(item)
                self._Children.append(obj)
        self._RequestId = params.get("RequestId")
        self._PageAttach = params.get("PageAttach")
        self._HasMore = params.get("HasMore")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTreeResourcesRequest(AbstractModel):
    r"""DescribeTreeResources请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Filters: 筛选条件字段
        :type Filters: list of Filter
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        :param _Offset: 分页游标
        :type Offset: int
        :param _Limit: 单页显示数
        :type Limit: int
        """
        self._Filters = None
        self._WorkSpaceId = None
        self._Offset = None
        self._Limit = None

    @property
    def Filters(self):
        r"""筛选条件字段
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def Offset(self):
        r"""分页游标
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""单页显示数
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
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTreeResourcesResponse(AbstractModel):
    r"""DescribeTreeResources返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ParentId: 父节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :type ParentId: str
        :param _Id: 文件夹ID
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: str
        :param _Name: 文件夹名
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Items: 文件列表
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of TreeResourceItem
        :param _Children: 子目录列表
注意：此字段可能返回 null，表示取不到有效值。
        :type Children: list of DescribeTreeResourcesRsp
        :param _TotalCount: 资源总数
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ParentId = None
        self._Id = None
        self._Name = None
        self._Items = None
        self._Children = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ParentId(self):
        r"""父节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId

    @property
    def Id(self):
        r"""文件夹ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Name(self):
        r"""文件夹名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Items(self):
        r"""文件列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of TreeResourceItem
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

    @property
    def Children(self):
        r"""子目录列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DescribeTreeResourcesRsp
        """
        return self._Children

    @Children.setter
    def Children(self, Children):
        self._Children = Children

    @property
    def TotalCount(self):
        r"""资源总数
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
        self._ParentId = params.get("ParentId")
        self._Id = params.get("Id")
        self._Name = params.get("Name")
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = TreeResourceItem()
                obj._deserialize(item)
                self._Items.append(obj)
        if params.get("Children") is not None:
            self._Children = []
            for item in params.get("Children"):
                obj = DescribeTreeResourcesRsp()
                obj._deserialize(item)
                self._Children.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeTreeResourcesRsp(AbstractModel):
    r"""树状结构资源列表对象

    """

    def __init__(self):
        r"""
        :param _ParentId: 父节点ID
        :type ParentId: str
        :param _Id: 文件夹ID
        :type Id: str
        :param _Name: 文件夹名称
        :type Name: str
        :param _Items: 文件夹下资源数字
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of TreeResourceItem
        :param _Children: 子节点
注意：此字段可能返回 null，表示取不到有效值。
        :type Children: list of DescribeTreeResourcesRsp
        :param _TotalCount: 资源总数
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        """
        self._ParentId = None
        self._Id = None
        self._Name = None
        self._Items = None
        self._Children = None
        self._TotalCount = None

    @property
    def ParentId(self):
        r"""父节点ID
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId

    @property
    def Id(self):
        r"""文件夹ID
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Name(self):
        r"""文件夹名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Items(self):
        r"""文件夹下资源数字
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of TreeResourceItem
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

    @property
    def Children(self):
        r"""子节点
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DescribeTreeResourcesRsp
        """
        return self._Children

    @Children.setter
    def Children(self, Children):
        self._Children = Children

    @property
    def TotalCount(self):
        r"""资源总数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount


    def _deserialize(self, params):
        self._ParentId = params.get("ParentId")
        self._Id = params.get("Id")
        self._Name = params.get("Name")
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = TreeResourceItem()
                obj._deserialize(item)
                self._Items.append(obj)
        if params.get("Children") is not None:
            self._Children = []
            for item in params.get("Children"):
                obj = DescribeTreeResourcesRsp()
                obj._deserialize(item)
                self._Children.append(obj)
        self._TotalCount = params.get("TotalCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVariablesRequest(AbstractModel):
    r"""DescribeVariables请求参数结构体

    """

    def __init__(self):
        r"""
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._WorkSpaceId = None

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVariablesResponse(AbstractModel):
    r"""DescribeVariables返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VariableSet: ["x","y"]
        :type VariableSet: list of VariableItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VariableSet = None
        self._RequestId = None

    @property
    def VariableSet(self):
        r"""["x","y"]
        :rtype: list of VariableItem
        """
        return self._VariableSet

    @VariableSet.setter
    def VariableSet(self, VariableSet):
        self._VariableSet = VariableSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("VariableSet") is not None:
            self._VariableSet = []
            for item in params.get("VariableSet"):
                obj = VariableItem()
                obj._deserialize(item)
                self._VariableSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeWorkSpaceUsersRequest(AbstractModel):
    r"""DescribeWorkSpaceUsers请求参数结构体

    """

    def __init__(self):
        r"""
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        :param _AuthSubAccountUin: 子用户
        :type AuthSubAccountUin: str
        """
        self._WorkSpaceId = None
        self._AuthSubAccountUin = None

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def AuthSubAccountUin(self):
        r"""子用户
        :rtype: str
        """
        return self._AuthSubAccountUin

    @AuthSubAccountUin.setter
    def AuthSubAccountUin(self, AuthSubAccountUin):
        self._AuthSubAccountUin = AuthSubAccountUin


    def _deserialize(self, params):
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._AuthSubAccountUin = params.get("AuthSubAccountUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeWorkSpaceUsersResponse(AbstractModel):
    r"""DescribeWorkSpaceUsers返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RoleAuths: 空间用户列表
        :type RoleAuths: list of RoleAuth
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RoleAuths = None
        self._RequestId = None

    @property
    def RoleAuths(self):
        r"""空间用户列表
        :rtype: list of RoleAuth
        """
        return self._RoleAuths

    @RoleAuths.setter
    def RoleAuths(self, RoleAuths):
        self._RoleAuths = RoleAuths

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("RoleAuths") is not None:
            self._RoleAuths = []
            for item in params.get("RoleAuths"):
                obj = RoleAuth()
                obj._deserialize(item)
                self._RoleAuths.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeWorkSpacesRequest(AbstractModel):
    r"""DescribeWorkSpaces请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: 偏移量，默认 0
        :type Offset: int
        :param _OrderType: 1 按照创建时间降序排序(默认) 2.按照创建时间升序排序，3. 按照状态降序排序 4. 按照状态升序排序 默认为0
        :type OrderType: int
        :param _Limit: 请求的集群数量，默认 20
        :type Limit: int
        :param _Filters: 过滤规则
        :type Filters: list of Filter
        """
        self._Offset = None
        self._OrderType = None
        self._Limit = None
        self._Filters = None

    @property
    def Offset(self):
        r"""偏移量，默认 0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def OrderType(self):
        r"""1 按照创建时间降序排序(默认) 2.按照创建时间升序排序，3. 按照状态降序排序 4. 按照状态升序排序 默认为0
        :rtype: int
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def Limit(self):
        r"""请求的集群数量，默认 20
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""过滤规则
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._OrderType = params.get("OrderType")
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
        


class DescribeWorkSpacesResponse(AbstractModel):
    r"""DescribeWorkSpaces返回参数结构体

    """

    def __init__(self):
        r"""
        :param _WorkSpaceSetItem: 空间详情列表
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkSpaceSetItem: list of WorkSpaceSetItem
        :param _TotalCount: 空间总数
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._WorkSpaceSetItem = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def WorkSpaceSetItem(self):
        r"""空间详情列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of WorkSpaceSetItem
        """
        return self._WorkSpaceSetItem

    @WorkSpaceSetItem.setter
    def WorkSpaceSetItem(self, WorkSpaceSetItem):
        self._WorkSpaceSetItem = WorkSpaceSetItem

    @property
    def TotalCount(self):
        r"""空间总数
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
        if params.get("WorkSpaceSetItem") is not None:
            self._WorkSpaceSetItem = []
            for item in params.get("WorkSpaceSetItem"):
                obj = WorkSpaceSetItem()
                obj._deserialize(item)
                self._WorkSpaceSetItem.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class ExpertModeConfiguration(AbstractModel):
    r"""作业配置 -- 专家模式的详细配置

    """

    def __init__(self):
        r"""
        :param _JobGraph: Job graph
注意：此字段可能返回 null，表示取不到有效值。
        :type JobGraph: :class:`tencentcloud.oceanus.v20190422.models.JobGraph`
        :param _NodeConfig: Node configuration
注意：此字段可能返回 null，表示取不到有效值。
        :type NodeConfig: list of NodeConfig
        :param _SlotSharingGroups: Slot sharing groups
注意：此字段可能返回 null，表示取不到有效值。
        :type SlotSharingGroups: list of SlotSharingGroup
        """
        self._JobGraph = None
        self._NodeConfig = None
        self._SlotSharingGroups = None

    @property
    def JobGraph(self):
        r"""Job graph
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.JobGraph`
        """
        return self._JobGraph

    @JobGraph.setter
    def JobGraph(self, JobGraph):
        self._JobGraph = JobGraph

    @property
    def NodeConfig(self):
        r"""Node configuration
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of NodeConfig
        """
        return self._NodeConfig

    @NodeConfig.setter
    def NodeConfig(self, NodeConfig):
        self._NodeConfig = NodeConfig

    @property
    def SlotSharingGroups(self):
        r"""Slot sharing groups
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SlotSharingGroup
        """
        return self._SlotSharingGroups

    @SlotSharingGroups.setter
    def SlotSharingGroups(self, SlotSharingGroups):
        self._SlotSharingGroups = SlotSharingGroups


    def _deserialize(self, params):
        if params.get("JobGraph") is not None:
            self._JobGraph = JobGraph()
            self._JobGraph._deserialize(params.get("JobGraph"))
        if params.get("NodeConfig") is not None:
            self._NodeConfig = []
            for item in params.get("NodeConfig"):
                obj = NodeConfig()
                obj._deserialize(item)
                self._NodeConfig.append(obj)
        if params.get("SlotSharingGroups") is not None:
            self._SlotSharingGroups = []
            for item in params.get("SlotSharingGroups"):
                obj = SlotSharingGroup()
                obj._deserialize(item)
                self._SlotSharingGroups.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class FetchSqlGatewayStatementResultRequest(AbstractModel):
    r"""FetchSqlGatewayStatementResult请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterId: <p>集群ID</p>
        :type ClusterId: str
        :param _SessionId: <p>Sql Gateway会话ID</p>
        :type SessionId: str
        :param _OperationHandleId: <p>sql的查询id</p>
        :type OperationHandleId: str
        :param _ResultUri: <p>下一条结果的获取url，首次获取执行结果时可以为空，当获取下一批查询结果时需要传递</p>
        :type ResultUri: str
        :param _FlinkVersion: <p>flink version</p>
        :type FlinkVersion: str
        """
        self._ClusterId = None
        self._SessionId = None
        self._OperationHandleId = None
        self._ResultUri = None
        self._FlinkVersion = None

    @property
    def ClusterId(self):
        r"""<p>集群ID</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def SessionId(self):
        r"""<p>Sql Gateway会话ID</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def OperationHandleId(self):
        r"""<p>sql的查询id</p>
        :rtype: str
        """
        return self._OperationHandleId

    @OperationHandleId.setter
    def OperationHandleId(self, OperationHandleId):
        self._OperationHandleId = OperationHandleId

    @property
    def ResultUri(self):
        r"""<p>下一条结果的获取url，首次获取执行结果时可以为空，当获取下一批查询结果时需要传递</p>
        :rtype: str
        """
        return self._ResultUri

    @ResultUri.setter
    def ResultUri(self, ResultUri):
        self._ResultUri = ResultUri

    @property
    def FlinkVersion(self):
        r"""<p>flink version</p>
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        self._SessionId = params.get("SessionId")
        self._OperationHandleId = params.get("OperationHandleId")
        self._ResultUri = params.get("ResultUri")
        self._FlinkVersion = params.get("FlinkVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class FetchSqlGatewayStatementResultResponse(AbstractModel):
    r"""FetchSqlGatewayStatementResult返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ErrorMessage: <p>错误信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorMessage: list of str
        :param _ResultType: <p>返回类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResultType: str
        :param _IsQueryResult: <p>是否DQL结果</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsQueryResult: bool
        :param _ResultKind: <p>结果类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResultKind: str
        :param _Results: <p>结果</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Results: :class:`tencentcloud.oceanus.v20190422.models.StatementResult`
        :param _NextResultUri: <p>下一次请求的uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NextResultUri: str
        :param _JobID: <p>jobId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobID: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ErrorMessage = None
        self._ResultType = None
        self._IsQueryResult = None
        self._ResultKind = None
        self._Results = None
        self._NextResultUri = None
        self._JobID = None
        self._RequestId = None

    @property
    def ErrorMessage(self):
        r"""<p>错误信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._ErrorMessage

    @ErrorMessage.setter
    def ErrorMessage(self, ErrorMessage):
        self._ErrorMessage = ErrorMessage

    @property
    def ResultType(self):
        r"""<p>返回类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ResultType

    @ResultType.setter
    def ResultType(self, ResultType):
        self._ResultType = ResultType

    @property
    def IsQueryResult(self):
        r"""<p>是否DQL结果</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._IsQueryResult

    @IsQueryResult.setter
    def IsQueryResult(self, IsQueryResult):
        self._IsQueryResult = IsQueryResult

    @property
    def ResultKind(self):
        r"""<p>结果类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ResultKind

    @ResultKind.setter
    def ResultKind(self, ResultKind):
        self._ResultKind = ResultKind

    @property
    def Results(self):
        r"""<p>结果</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.StatementResult`
        """
        return self._Results

    @Results.setter
    def Results(self, Results):
        self._Results = Results

    @property
    def NextResultUri(self):
        r"""<p>下一次请求的uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NextResultUri

    @NextResultUri.setter
    def NextResultUri(self, NextResultUri):
        self._NextResultUri = NextResultUri

    @property
    def JobID(self):
        r"""<p>jobId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._JobID

    @JobID.setter
    def JobID(self, JobID):
        self._JobID = JobID

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ErrorMessage = params.get("ErrorMessage")
        self._ResultType = params.get("ResultType")
        self._IsQueryResult = params.get("IsQueryResult")
        self._ResultKind = params.get("ResultKind")
        if params.get("Results") is not None:
            self._Results = StatementResult()
            self._Results._deserialize(params.get("Results"))
        self._NextResultUri = params.get("NextResultUri")
        self._JobID = params.get("JobID")
        self._RequestId = params.get("RequestId")


class Filter(AbstractModel):
    r"""查询作业列表时的过滤器

    """

    def __init__(self):
        r"""
        :param _Name: 要过滤的字段
        :type Name: str
        :param _Values: 字段的过滤值
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""要过滤的字段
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
        


class FlinkJdkVersion(AbstractModel):
    r"""flink jdk版本

    """

    def __init__(self):
        r"""
        :param _FlinkVersion: flink版本
        :type FlinkVersion: str
        :param _JdkVersions: jdk版本
        :type JdkVersions: list of str
        """
        self._FlinkVersion = None
        self._JdkVersions = None

    @property
    def FlinkVersion(self):
        r"""flink版本
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def JdkVersions(self):
        r"""jdk版本
        :rtype: list of str
        """
        return self._JdkVersions

    @JdkVersions.setter
    def JdkVersions(self, JdkVersions):
        self._JdkVersions = JdkVersions


    def _deserialize(self, params):
        self._FlinkVersion = params.get("FlinkVersion")
        self._JdkVersions = params.get("JdkVersions")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GatewayRefItem(AbstractModel):
    r"""Gateway引用资源信息

    """

    def __init__(self):
        r"""
        :param _WorkspaceId: 空间唯一标识
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkspaceId: str
        :param _ResourceId: 资源唯一标识
注意：此字段可能返回 null，表示取不到有效值。
        :type ResourceId: str
        :param _Version: 版本号
注意：此字段可能返回 null，表示取不到有效值。
        :type Version: int
        :param _Type: 引用类型，0:用户资源
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: int
        """
        self._WorkspaceId = None
        self._ResourceId = None
        self._Version = None
        self._Type = None

    @property
    def WorkspaceId(self):
        r"""空间唯一标识
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WorkspaceId

    @WorkspaceId.setter
    def WorkspaceId(self, WorkspaceId):
        self._WorkspaceId = WorkspaceId

    @property
    def ResourceId(self):
        r"""资源唯一标识
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Version(self):
        r"""版本号
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def Type(self):
        r"""引用类型，0:用户资源
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._WorkspaceId = params.get("WorkspaceId")
        self._ResourceId = params.get("ResourceId")
        self._Version = params.get("Version")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetMetaTableRequest(AbstractModel):
    r"""GetMetaTable请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Catalog: 目录名
        :type Catalog: str
        :param _Database: 库名
        :type Database: str
        :param _Table: 表名
        :type Table: str
        :param _WorkSpaceId: 空间唯一标识
        :type WorkSpaceId: str
        """
        self._Catalog = None
        self._Database = None
        self._Table = None
        self._WorkSpaceId = None

    @property
    def Catalog(self):
        r"""目录名
        :rtype: str
        """
        return self._Catalog

    @Catalog.setter
    def Catalog(self, Catalog):
        self._Catalog = Catalog

    @property
    def Database(self):
        r"""库名
        :rtype: str
        """
        return self._Database

    @Database.setter
    def Database(self, Database):
        self._Database = Database

    @property
    def Table(self):
        r"""表名
        :rtype: str
        """
        return self._Table

    @Table.setter
    def Table(self, Table):
        self._Table = Table

    @property
    def WorkSpaceId(self):
        r"""空间唯一标识
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._Catalog = params.get("Catalog")
        self._Database = params.get("Database")
        self._Table = params.get("Table")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GetMetaTableResponse(AbstractModel):
    r"""GetMetaTable返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SerialId: 元数据表唯一标识
        :type SerialId: str
        :param _Catalog: 目录名
        :type Catalog: str
        :param _Database: 库名
        :type Database: str
        :param _Table: 表名
        :type Table: str
        :param _DDL: 建表语句,使用 Base64 编码。
例如
Q1JFQVRFIFRBQkxFIGRhdGFnZW5fc291cmNlX3RhYmxlICggCiAgICBpZCBJTlQsIAogICAgbmFtZSBTVFJJTkcgCikgV0lUSCAoCidjb25uZWN0b3InPSdkYXRhZ2VuJywKJ3Jvd3MtcGVyLXNlY29uZCcgPSAnMScKKTs=
        :type DDL: str
        :param _CreateTime: 创建时间
        :type CreateTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SerialId = None
        self._Catalog = None
        self._Database = None
        self._Table = None
        self._DDL = None
        self._CreateTime = None
        self._RequestId = None

    @property
    def SerialId(self):
        r"""元数据表唯一标识
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def Catalog(self):
        r"""目录名
        :rtype: str
        """
        return self._Catalog

    @Catalog.setter
    def Catalog(self, Catalog):
        self._Catalog = Catalog

    @property
    def Database(self):
        r"""库名
        :rtype: str
        """
        return self._Database

    @Database.setter
    def Database(self, Database):
        self._Database = Database

    @property
    def Table(self):
        r"""表名
        :rtype: str
        """
        return self._Table

    @Table.setter
    def Table(self, Table):
        self._Table = Table

    @property
    def DDL(self):
        r"""建表语句,使用 Base64 编码。
例如
Q1JFQVRFIFRBQkxFIGRhdGFnZW5fc291cmNlX3RhYmxlICggCiAgICBpZCBJTlQsIAogICAgbmFtZSBTVFJJTkcgCikgV0lUSCAoCidjb25uZWN0b3InPSdkYXRhZ2VuJywKJ3Jvd3MtcGVyLXNlY29uZCcgPSAnMScKKTs=
        :rtype: str
        """
        return self._DDL

    @DDL.setter
    def DDL(self, DDL):
        self._DDL = DDL

    @property
    def CreateTime(self):
        r"""创建时间
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SerialId = params.get("SerialId")
        self._Catalog = params.get("Catalog")
        self._Database = params.get("Database")
        self._Table = params.get("Table")
        self._DDL = params.get("DDL")
        self._CreateTime = params.get("CreateTime")
        self._RequestId = params.get("RequestId")


class HadoopYarnItem(AbstractModel):
    r"""hadoopYarn资源信息

    """

    def __init__(self):
        r"""
        :param _ClusterGroupSerialId: <p>ClusterGroupSerialId</p>
        :type ClusterGroupSerialId: str
        :param _Status: <p>状态</p><p>枚举值：</p><ul><li>1： 停止</li><li>2： 开启中</li><li>3： 启动</li><li>4： 开启失败</li><li>5： 停止中</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _Cpu: <p>cpu</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Cpu: float
        :param _Mem: <p>mem</p>
        :type Mem: float
        :param _CreateTime: <p>创建时间</p>
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间</p>
        :type UpdateTime: str
        :param _Config: <p>配置文件内容</p>
        :type Config: str
        :param _CreatorUin: <p>CreatorUin</p>
        :type CreatorUin: str
        """
        self._ClusterGroupSerialId = None
        self._Status = None
        self._Cpu = None
        self._Mem = None
        self._CreateTime = None
        self._UpdateTime = None
        self._Config = None
        self._CreatorUin = None

    @property
    def ClusterGroupSerialId(self):
        r"""<p>ClusterGroupSerialId</p>
        :rtype: str
        """
        return self._ClusterGroupSerialId

    @ClusterGroupSerialId.setter
    def ClusterGroupSerialId(self, ClusterGroupSerialId):
        self._ClusterGroupSerialId = ClusterGroupSerialId

    @property
    def Status(self):
        r"""<p>状态</p><p>枚举值：</p><ul><li>1： 停止</li><li>2： 开启中</li><li>3： 启动</li><li>4： 开启失败</li><li>5： 停止中</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Cpu(self):
        r"""<p>cpu</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Mem(self):
        r"""<p>mem</p>
        :rtype: float
        """
        return self._Mem

    @Mem.setter
    def Mem(self, Mem):
        self._Mem = Mem

    @property
    def CreateTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Config(self):
        r"""<p>配置文件内容</p>
        :rtype: str
        """
        return self._Config

    @Config.setter
    def Config(self, Config):
        self._Config = Config

    @property
    def CreatorUin(self):
        r"""<p>CreatorUin</p>
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin


    def _deserialize(self, params):
        self._ClusterGroupSerialId = params.get("ClusterGroupSerialId")
        self._Status = params.get("Status")
        self._Cpu = params.get("Cpu")
        self._Mem = params.get("Mem")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._Config = params.get("Config")
        self._CreatorUin = params.get("CreatorUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class HiveMetastoreInfo(AbstractModel):
    r"""HiveMetastoreInfo

    """

    def __init__(self):
        r"""
        :param _HiveMetastoreSerialId: <p>hms serialId</p>
        :type HiveMetastoreSerialId: str
        :param _ClusterGroupSerialId: <p>集群SerialId</p>
        :type ClusterGroupSerialId: str
        :param _Status: <p>状态枚举</p><p>枚举值：</p><ul><li>3： 运行中</li><li>1： 初始化中</li><li>2： 部署中</li><li>-2： 已删除</li></ul>
        :type Status: int
        :param _Cpu: <p>使用核数</p><p>单位：cu</p>
        :type Cpu: int
        :param _MemGB: <p>使用内存资源</p><p>单位：GB</p>
        :type MemGB: int
        :param _Replica: <p>副本数</p>
        :type Replica: int
        :param _HiveUri: <p>hms 访问uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HiveUri: str
        :param _HiveNamespace: <p>命名空间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HiveNamespace: str
        :param _CreateTime: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        :param _HiveMetastoreWarehouseDir: <p>Warehouse地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HiveMetastoreWarehouseDir: str
        :param _Config: <p>高级参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Config: list of Property
        """
        self._HiveMetastoreSerialId = None
        self._ClusterGroupSerialId = None
        self._Status = None
        self._Cpu = None
        self._MemGB = None
        self._Replica = None
        self._HiveUri = None
        self._HiveNamespace = None
        self._CreateTime = None
        self._UpdateTime = None
        self._HiveMetastoreWarehouseDir = None
        self._Config = None

    @property
    def HiveMetastoreSerialId(self):
        r"""<p>hms serialId</p>
        :rtype: str
        """
        return self._HiveMetastoreSerialId

    @HiveMetastoreSerialId.setter
    def HiveMetastoreSerialId(self, HiveMetastoreSerialId):
        self._HiveMetastoreSerialId = HiveMetastoreSerialId

    @property
    def ClusterGroupSerialId(self):
        r"""<p>集群SerialId</p>
        :rtype: str
        """
        return self._ClusterGroupSerialId

    @ClusterGroupSerialId.setter
    def ClusterGroupSerialId(self, ClusterGroupSerialId):
        self._ClusterGroupSerialId = ClusterGroupSerialId

    @property
    def Status(self):
        r"""<p>状态枚举</p><p>枚举值：</p><ul><li>3： 运行中</li><li>1： 初始化中</li><li>2： 部署中</li><li>-2： 已删除</li></ul>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Cpu(self):
        r"""<p>使用核数</p><p>单位：cu</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def MemGB(self):
        r"""<p>使用内存资源</p><p>单位：GB</p>
        :rtype: int
        """
        return self._MemGB

    @MemGB.setter
    def MemGB(self, MemGB):
        self._MemGB = MemGB

    @property
    def Replica(self):
        r"""<p>副本数</p>
        :rtype: int
        """
        return self._Replica

    @Replica.setter
    def Replica(self, Replica):
        self._Replica = Replica

    @property
    def HiveUri(self):
        r"""<p>hms 访问uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._HiveUri

    @HiveUri.setter
    def HiveUri(self, HiveUri):
        self._HiveUri = HiveUri

    @property
    def HiveNamespace(self):
        r"""<p>命名空间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._HiveNamespace

    @HiveNamespace.setter
    def HiveNamespace(self, HiveNamespace):
        self._HiveNamespace = HiveNamespace

    @property
    def CreateTime(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def HiveMetastoreWarehouseDir(self):
        r"""<p>Warehouse地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._HiveMetastoreWarehouseDir

    @HiveMetastoreWarehouseDir.setter
    def HiveMetastoreWarehouseDir(self, HiveMetastoreWarehouseDir):
        self._HiveMetastoreWarehouseDir = HiveMetastoreWarehouseDir

    @property
    def Config(self):
        r"""<p>高级参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Property
        """
        return self._Config

    @Config.setter
    def Config(self, Config):
        self._Config = Config


    def _deserialize(self, params):
        self._HiveMetastoreSerialId = params.get("HiveMetastoreSerialId")
        self._ClusterGroupSerialId = params.get("ClusterGroupSerialId")
        self._Status = params.get("Status")
        self._Cpu = params.get("Cpu")
        self._MemGB = params.get("MemGB")
        self._Replica = params.get("Replica")
        self._HiveUri = params.get("HiveUri")
        self._HiveNamespace = params.get("HiveNamespace")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._HiveMetastoreWarehouseDir = params.get("HiveMetastoreWarehouseDir")
        if params.get("Config") is not None:
            self._Config = []
            for item in params.get("Config"):
                obj = Property()
                obj._deserialize(item)
                self._Config.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobConfig(AbstractModel):
    r"""作业配置详情

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业Id</p>
        :type JobId: str
        :param _EntrypointClass: <p>主类</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EntrypointClass: str
        :param _ProgramArgs: <p>主类入参</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProgramArgs: str
        :param _Remark: <p>备注</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Remark: str
        :param _CreateTime: <p>作业配置创建时间</p>
        :type CreateTime: str
        :param _Version: <p>作业配置的版本号</p>
        :type Version: int
        :param _DefaultParallelism: <p>作业默认并行度</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DefaultParallelism: int
        :param _Properties: <p>系统参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Properties: list of Property
        :param _ResourceRefDetails: <p>引用资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResourceRefDetails: list of ResourceRefDetail
        :param _CreatorUin: <p>创建者uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorUin: str
        :param _UpdateTime: <p>作业配置上次启动时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        :param _COSBucket: <p>作业绑定的存储桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type COSBucket: str
        :param _LogCollect: <p>是否启用日志收集，0-未启用，1-采集到cls，4-采集到cos，5-采集到es</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LogCollect: int
        :param _MaxParallelism: <p>作业的最大并行度</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MaxParallelism: int
        :param _JobManagerSpec: <p>JobManager规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobManagerSpec: float
        :param _TaskManagerSpec: <p>TaskManager规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskManagerSpec: float
        :param _ClsLogsetId: <p>CLS日志集ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClsLogsetId: str
        :param _ClsTopicId: <p>CLS日志主题ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClsTopicId: str
        :param _PythonVersion: <p>pyflink作业运行的python版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PythonVersion: str
        :param _AutoRecover: <p>Oceanus 平台恢复作业开关 1:开启 -1: 关闭</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AutoRecover: int
        :param _LogLevel: <p>日志级别</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LogLevel: str
        :param _ClazzLevels: <p>类日志级别</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClazzLevels: list of ClazzLevel
        :param _ExpertModeOn: <p>是否开启专家模式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpertModeOn: bool
        :param _ExpertModeConfiguration: <p>专家模式的配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpertModeConfiguration: :class:`tencentcloud.oceanus.v20190422.models.ExpertModeConfiguration`
        :param _TraceModeOn: <p>trace链路</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TraceModeOn: bool
        :param _TraceModeConfiguration: <p>trace链路配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TraceModeConfiguration: :class:`tencentcloud.oceanus.v20190422.models.TraceModeConfiguration`
        :param _CheckpointRetainedNum: <p>checkpoint保留个数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CheckpointRetainedNum: int
        :param _JobGraph: <p>算子拓扑图</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobGraph: :class:`tencentcloud.oceanus.v20190422.models.JobGraph`
        :param _EsServerlessIndex: <p>es索引</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EsServerlessIndex: str
        :param _EsServerlessSpace: <p>es空间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EsServerlessSpace: str
        :param _IndexName: <p>es索引中文</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IndexName: str
        :param _WorkspaceName: <p>es空间中文</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkspaceName: str
        :param _FlinkVersion: <p>flink 版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FlinkVersion: str
        :param _JdkVersion: <p>jdk版本</p>
        :type JdkVersion: str
        :param _JobManagerCpu: <p>jm使用cpu数目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobManagerCpu: float
        :param _JobManagerMem: <p>jm使用内存数目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobManagerMem: float
        :param _TaskManagerCpu: <p>tm使用cpu数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskManagerCpu: float
        :param _TaskManagerMem: <p>tm使用mem数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskManagerMem: float
        :param _JobConfigItem: <p>运行中配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobConfigItem: :class:`tencentcloud.oceanus.v20190422.models.JobConfig`
        :param _CheckpointTimeoutSecond: <p>checkpoint 超时时间</p><p>单位：秒</p>
        :type CheckpointTimeoutSecond: int
        :param _CheckpointIntervalSecond: <p>checkpoint 间隔时间</p><p>单位：秒</p>
        :type CheckpointIntervalSecond: int
        :param _VariableReplaceMode: <p>变量替换模式</p><p>枚举值：</p><ul><li>0： 表变量替换</li><li>1： 全局SQL变量替换</li></ul><p>默认值：0</p>
        :type VariableReplaceMode: int
        :param _StateCOSBucket: <p>快照桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StateCOSBucket: str
        :param _LogCOSBucket: <p>日志桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LogCOSBucket: str
        :param _IsLocked: <p>是否支持滚动删除，0，手动删除，1，自动滚动删除</p>
        :type IsLocked: int
        """
        self._JobId = None
        self._EntrypointClass = None
        self._ProgramArgs = None
        self._Remark = None
        self._CreateTime = None
        self._Version = None
        self._DefaultParallelism = None
        self._Properties = None
        self._ResourceRefDetails = None
        self._CreatorUin = None
        self._UpdateTime = None
        self._COSBucket = None
        self._LogCollect = None
        self._MaxParallelism = None
        self._JobManagerSpec = None
        self._TaskManagerSpec = None
        self._ClsLogsetId = None
        self._ClsTopicId = None
        self._PythonVersion = None
        self._AutoRecover = None
        self._LogLevel = None
        self._ClazzLevels = None
        self._ExpertModeOn = None
        self._ExpertModeConfiguration = None
        self._TraceModeOn = None
        self._TraceModeConfiguration = None
        self._CheckpointRetainedNum = None
        self._JobGraph = None
        self._EsServerlessIndex = None
        self._EsServerlessSpace = None
        self._IndexName = None
        self._WorkspaceName = None
        self._FlinkVersion = None
        self._JdkVersion = None
        self._JobManagerCpu = None
        self._JobManagerMem = None
        self._TaskManagerCpu = None
        self._TaskManagerMem = None
        self._JobConfigItem = None
        self._CheckpointTimeoutSecond = None
        self._CheckpointIntervalSecond = None
        self._VariableReplaceMode = None
        self._StateCOSBucket = None
        self._LogCOSBucket = None
        self._IsLocked = None

    @property
    def JobId(self):
        r"""<p>作业Id</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def EntrypointClass(self):
        r"""<p>主类</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EntrypointClass

    @EntrypointClass.setter
    def EntrypointClass(self, EntrypointClass):
        self._EntrypointClass = EntrypointClass

    @property
    def ProgramArgs(self):
        r"""<p>主类入参</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProgramArgs

    @ProgramArgs.setter
    def ProgramArgs(self, ProgramArgs):
        self._ProgramArgs = ProgramArgs

    @property
    def Remark(self):
        r"""<p>备注</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def CreateTime(self):
        r"""<p>作业配置创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Version(self):
        r"""<p>作业配置的版本号</p>
        :rtype: int
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def DefaultParallelism(self):
        r"""<p>作业默认并行度</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DefaultParallelism

    @DefaultParallelism.setter
    def DefaultParallelism(self, DefaultParallelism):
        self._DefaultParallelism = DefaultParallelism

    @property
    def Properties(self):
        r"""<p>系统参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Property
        """
        return self._Properties

    @Properties.setter
    def Properties(self, Properties):
        self._Properties = Properties

    @property
    def ResourceRefDetails(self):
        r"""<p>引用资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ResourceRefDetail
        """
        return self._ResourceRefDetails

    @ResourceRefDetails.setter
    def ResourceRefDetails(self, ResourceRefDetails):
        self._ResourceRefDetails = ResourceRefDetails

    @property
    def CreatorUin(self):
        r"""<p>创建者uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def UpdateTime(self):
        r"""<p>作业配置上次启动时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def COSBucket(self):
        r"""<p>作业绑定的存储桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._COSBucket

    @COSBucket.setter
    def COSBucket(self, COSBucket):
        self._COSBucket = COSBucket

    @property
    def LogCollect(self):
        r"""<p>是否启用日志收集，0-未启用，1-采集到cls，4-采集到cos，5-采集到es</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._LogCollect

    @LogCollect.setter
    def LogCollect(self, LogCollect):
        self._LogCollect = LogCollect

    @property
    def MaxParallelism(self):
        r"""<p>作业的最大并行度</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MaxParallelism

    @MaxParallelism.setter
    def MaxParallelism(self, MaxParallelism):
        self._MaxParallelism = MaxParallelism

    @property
    def JobManagerSpec(self):
        r"""<p>JobManager规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._JobManagerSpec

    @JobManagerSpec.setter
    def JobManagerSpec(self, JobManagerSpec):
        self._JobManagerSpec = JobManagerSpec

    @property
    def TaskManagerSpec(self):
        r"""<p>TaskManager规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._TaskManagerSpec

    @TaskManagerSpec.setter
    def TaskManagerSpec(self, TaskManagerSpec):
        self._TaskManagerSpec = TaskManagerSpec

    @property
    def ClsLogsetId(self):
        r"""<p>CLS日志集ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClsLogsetId

    @ClsLogsetId.setter
    def ClsLogsetId(self, ClsLogsetId):
        self._ClsLogsetId = ClsLogsetId

    @property
    def ClsTopicId(self):
        r"""<p>CLS日志主题ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClsTopicId

    @ClsTopicId.setter
    def ClsTopicId(self, ClsTopicId):
        self._ClsTopicId = ClsTopicId

    @property
    def PythonVersion(self):
        r"""<p>pyflink作业运行的python版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PythonVersion

    @PythonVersion.setter
    def PythonVersion(self, PythonVersion):
        self._PythonVersion = PythonVersion

    @property
    def AutoRecover(self):
        r"""<p>Oceanus 平台恢复作业开关 1:开启 -1: 关闭</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AutoRecover

    @AutoRecover.setter
    def AutoRecover(self, AutoRecover):
        self._AutoRecover = AutoRecover

    @property
    def LogLevel(self):
        r"""<p>日志级别</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LogLevel

    @LogLevel.setter
    def LogLevel(self, LogLevel):
        self._LogLevel = LogLevel

    @property
    def ClazzLevels(self):
        r"""<p>类日志级别</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ClazzLevel
        """
        return self._ClazzLevels

    @ClazzLevels.setter
    def ClazzLevels(self, ClazzLevels):
        self._ClazzLevels = ClazzLevels

    @property
    def ExpertModeOn(self):
        r"""<p>是否开启专家模式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._ExpertModeOn

    @ExpertModeOn.setter
    def ExpertModeOn(self, ExpertModeOn):
        self._ExpertModeOn = ExpertModeOn

    @property
    def ExpertModeConfiguration(self):
        r"""<p>专家模式的配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.ExpertModeConfiguration`
        """
        return self._ExpertModeConfiguration

    @ExpertModeConfiguration.setter
    def ExpertModeConfiguration(self, ExpertModeConfiguration):
        self._ExpertModeConfiguration = ExpertModeConfiguration

    @property
    def TraceModeOn(self):
        r"""<p>trace链路</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._TraceModeOn

    @TraceModeOn.setter
    def TraceModeOn(self, TraceModeOn):
        self._TraceModeOn = TraceModeOn

    @property
    def TraceModeConfiguration(self):
        r"""<p>trace链路配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.TraceModeConfiguration`
        """
        return self._TraceModeConfiguration

    @TraceModeConfiguration.setter
    def TraceModeConfiguration(self, TraceModeConfiguration):
        self._TraceModeConfiguration = TraceModeConfiguration

    @property
    def CheckpointRetainedNum(self):
        r"""<p>checkpoint保留个数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CheckpointRetainedNum

    @CheckpointRetainedNum.setter
    def CheckpointRetainedNum(self, CheckpointRetainedNum):
        self._CheckpointRetainedNum = CheckpointRetainedNum

    @property
    def JobGraph(self):
        r"""<p>算子拓扑图</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.JobGraph`
        """
        return self._JobGraph

    @JobGraph.setter
    def JobGraph(self, JobGraph):
        self._JobGraph = JobGraph

    @property
    def EsServerlessIndex(self):
        r"""<p>es索引</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EsServerlessIndex

    @EsServerlessIndex.setter
    def EsServerlessIndex(self, EsServerlessIndex):
        self._EsServerlessIndex = EsServerlessIndex

    @property
    def EsServerlessSpace(self):
        r"""<p>es空间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EsServerlessSpace

    @EsServerlessSpace.setter
    def EsServerlessSpace(self, EsServerlessSpace):
        self._EsServerlessSpace = EsServerlessSpace

    @property
    def IndexName(self):
        r"""<p>es索引中文</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IndexName

    @IndexName.setter
    def IndexName(self, IndexName):
        self._IndexName = IndexName

    @property
    def WorkspaceName(self):
        r"""<p>es空间中文</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WorkspaceName

    @WorkspaceName.setter
    def WorkspaceName(self, WorkspaceName):
        self._WorkspaceName = WorkspaceName

    @property
    def FlinkVersion(self):
        r"""<p>flink 版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def JdkVersion(self):
        r"""<p>jdk版本</p>
        :rtype: str
        """
        return self._JdkVersion

    @JdkVersion.setter
    def JdkVersion(self, JdkVersion):
        self._JdkVersion = JdkVersion

    @property
    def JobManagerCpu(self):
        r"""<p>jm使用cpu数目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._JobManagerCpu

    @JobManagerCpu.setter
    def JobManagerCpu(self, JobManagerCpu):
        self._JobManagerCpu = JobManagerCpu

    @property
    def JobManagerMem(self):
        r"""<p>jm使用内存数目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._JobManagerMem

    @JobManagerMem.setter
    def JobManagerMem(self, JobManagerMem):
        self._JobManagerMem = JobManagerMem

    @property
    def TaskManagerCpu(self):
        r"""<p>tm使用cpu数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._TaskManagerCpu

    @TaskManagerCpu.setter
    def TaskManagerCpu(self, TaskManagerCpu):
        self._TaskManagerCpu = TaskManagerCpu

    @property
    def TaskManagerMem(self):
        r"""<p>tm使用mem数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._TaskManagerMem

    @TaskManagerMem.setter
    def TaskManagerMem(self, TaskManagerMem):
        self._TaskManagerMem = TaskManagerMem

    @property
    def JobConfigItem(self):
        r"""<p>运行中配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.JobConfig`
        """
        return self._JobConfigItem

    @JobConfigItem.setter
    def JobConfigItem(self, JobConfigItem):
        self._JobConfigItem = JobConfigItem

    @property
    def CheckpointTimeoutSecond(self):
        r"""<p>checkpoint 超时时间</p><p>单位：秒</p>
        :rtype: int
        """
        return self._CheckpointTimeoutSecond

    @CheckpointTimeoutSecond.setter
    def CheckpointTimeoutSecond(self, CheckpointTimeoutSecond):
        self._CheckpointTimeoutSecond = CheckpointTimeoutSecond

    @property
    def CheckpointIntervalSecond(self):
        r"""<p>checkpoint 间隔时间</p><p>单位：秒</p>
        :rtype: int
        """
        return self._CheckpointIntervalSecond

    @CheckpointIntervalSecond.setter
    def CheckpointIntervalSecond(self, CheckpointIntervalSecond):
        self._CheckpointIntervalSecond = CheckpointIntervalSecond

    @property
    def VariableReplaceMode(self):
        r"""<p>变量替换模式</p><p>枚举值：</p><ul><li>0： 表变量替换</li><li>1： 全局SQL变量替换</li></ul><p>默认值：0</p>
        :rtype: int
        """
        return self._VariableReplaceMode

    @VariableReplaceMode.setter
    def VariableReplaceMode(self, VariableReplaceMode):
        self._VariableReplaceMode = VariableReplaceMode

    @property
    def StateCOSBucket(self):
        r"""<p>快照桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StateCOSBucket

    @StateCOSBucket.setter
    def StateCOSBucket(self, StateCOSBucket):
        self._StateCOSBucket = StateCOSBucket

    @property
    def LogCOSBucket(self):
        r"""<p>日志桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LogCOSBucket

    @LogCOSBucket.setter
    def LogCOSBucket(self, LogCOSBucket):
        self._LogCOSBucket = LogCOSBucket

    @property
    def IsLocked(self):
        r"""<p>是否支持滚动删除，0，手动删除，1，自动滚动删除</p>
        :rtype: int
        """
        return self._IsLocked

    @IsLocked.setter
    def IsLocked(self, IsLocked):
        self._IsLocked = IsLocked


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._EntrypointClass = params.get("EntrypointClass")
        self._ProgramArgs = params.get("ProgramArgs")
        self._Remark = params.get("Remark")
        self._CreateTime = params.get("CreateTime")
        self._Version = params.get("Version")
        self._DefaultParallelism = params.get("DefaultParallelism")
        if params.get("Properties") is not None:
            self._Properties = []
            for item in params.get("Properties"):
                obj = Property()
                obj._deserialize(item)
                self._Properties.append(obj)
        if params.get("ResourceRefDetails") is not None:
            self._ResourceRefDetails = []
            for item in params.get("ResourceRefDetails"):
                obj = ResourceRefDetail()
                obj._deserialize(item)
                self._ResourceRefDetails.append(obj)
        self._CreatorUin = params.get("CreatorUin")
        self._UpdateTime = params.get("UpdateTime")
        self._COSBucket = params.get("COSBucket")
        self._LogCollect = params.get("LogCollect")
        self._MaxParallelism = params.get("MaxParallelism")
        self._JobManagerSpec = params.get("JobManagerSpec")
        self._TaskManagerSpec = params.get("TaskManagerSpec")
        self._ClsLogsetId = params.get("ClsLogsetId")
        self._ClsTopicId = params.get("ClsTopicId")
        self._PythonVersion = params.get("PythonVersion")
        self._AutoRecover = params.get("AutoRecover")
        self._LogLevel = params.get("LogLevel")
        if params.get("ClazzLevels") is not None:
            self._ClazzLevels = []
            for item in params.get("ClazzLevels"):
                obj = ClazzLevel()
                obj._deserialize(item)
                self._ClazzLevels.append(obj)
        self._ExpertModeOn = params.get("ExpertModeOn")
        if params.get("ExpertModeConfiguration") is not None:
            self._ExpertModeConfiguration = ExpertModeConfiguration()
            self._ExpertModeConfiguration._deserialize(params.get("ExpertModeConfiguration"))
        self._TraceModeOn = params.get("TraceModeOn")
        if params.get("TraceModeConfiguration") is not None:
            self._TraceModeConfiguration = TraceModeConfiguration()
            self._TraceModeConfiguration._deserialize(params.get("TraceModeConfiguration"))
        self._CheckpointRetainedNum = params.get("CheckpointRetainedNum")
        if params.get("JobGraph") is not None:
            self._JobGraph = JobGraph()
            self._JobGraph._deserialize(params.get("JobGraph"))
        self._EsServerlessIndex = params.get("EsServerlessIndex")
        self._EsServerlessSpace = params.get("EsServerlessSpace")
        self._IndexName = params.get("IndexName")
        self._WorkspaceName = params.get("WorkspaceName")
        self._FlinkVersion = params.get("FlinkVersion")
        self._JdkVersion = params.get("JdkVersion")
        self._JobManagerCpu = params.get("JobManagerCpu")
        self._JobManagerMem = params.get("JobManagerMem")
        self._TaskManagerCpu = params.get("TaskManagerCpu")
        self._TaskManagerMem = params.get("TaskManagerMem")
        if params.get("JobConfigItem") is not None:
            self._JobConfigItem = JobConfig()
            self._JobConfigItem._deserialize(params.get("JobConfigItem"))
        self._CheckpointTimeoutSecond = params.get("CheckpointTimeoutSecond")
        self._CheckpointIntervalSecond = params.get("CheckpointIntervalSecond")
        self._VariableReplaceMode = params.get("VariableReplaceMode")
        self._StateCOSBucket = params.get("StateCOSBucket")
        self._LogCOSBucket = params.get("LogCOSBucket")
        self._IsLocked = params.get("IsLocked")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobEvent(AbstractModel):
    r"""描述作业发生的一个事件

    """

    def __init__(self):
        r"""
        :param _Type: <p>内部定义的事件类型</p>
        :type Type: str
        :param _Description: <p>事件类型的说明文字</p>
        :type Description: str
        :param _Timestamp: <p>事件发生的 Unix 时间戳（秒）</p>
        :type Timestamp: int
        :param _RunningOrderId: <p>事件发生时的运行 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningOrderId: int
        :param _Message: <p>事件的一些可选说明</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Message: str
        :param _SolutionLink: <p>异常事件的排查手册链接</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SolutionLink: str
        :param _CauseAnalysis: <p>异常事件原因分析</p>
        :type CauseAnalysis: str
        :param _Solution: <p>异常事件处理的参考方案</p>
        :type Solution: str
        """
        self._Type = None
        self._Description = None
        self._Timestamp = None
        self._RunningOrderId = None
        self._Message = None
        self._SolutionLink = None
        self._CauseAnalysis = None
        self._Solution = None

    @property
    def Type(self):
        r"""<p>内部定义的事件类型</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Description(self):
        r"""<p>事件类型的说明文字</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Timestamp(self):
        r"""<p>事件发生的 Unix 时间戳（秒）</p>
        :rtype: int
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp

    @property
    def RunningOrderId(self):
        r"""<p>事件发生时的运行 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RunningOrderId

    @RunningOrderId.setter
    def RunningOrderId(self, RunningOrderId):
        self._RunningOrderId = RunningOrderId

    @property
    def Message(self):
        r"""<p>事件的一些可选说明</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def SolutionLink(self):
        r"""<p>异常事件的排查手册链接</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SolutionLink

    @SolutionLink.setter
    def SolutionLink(self, SolutionLink):
        self._SolutionLink = SolutionLink

    @property
    def CauseAnalysis(self):
        r"""<p>异常事件原因分析</p>
        :rtype: str
        """
        return self._CauseAnalysis

    @CauseAnalysis.setter
    def CauseAnalysis(self, CauseAnalysis):
        self._CauseAnalysis = CauseAnalysis

    @property
    def Solution(self):
        r"""<p>异常事件处理的参考方案</p>
        :rtype: str
        """
        return self._Solution

    @Solution.setter
    def Solution(self, Solution):
        self._Solution = Solution


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Description = params.get("Description")
        self._Timestamp = params.get("Timestamp")
        self._RunningOrderId = params.get("RunningOrderId")
        self._Message = params.get("Message")
        self._SolutionLink = params.get("SolutionLink")
        self._CauseAnalysis = params.get("CauseAnalysis")
        self._Solution = params.get("Solution")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobEventInfo(AbstractModel):
    r"""事件信息

    """

    def __init__(self):
        r"""
        :param _ErrorEventTotal: 异常事件总数
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorEventTotal: int
        """
        self._ErrorEventTotal = None

    @property
    def ErrorEventTotal(self):
        r"""异常事件总数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ErrorEventTotal

    @ErrorEventTotal.setter
    def ErrorEventTotal(self, ErrorEventTotal):
        self._ErrorEventTotal = ErrorEventTotal


    def _deserialize(self, params):
        self._ErrorEventTotal = params.get("ErrorEventTotal")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobGraph(AbstractModel):
    r"""作业运行图

    """

    def __init__(self):
        r"""
        :param _Nodes: 运行图的点集合
注意：此字段可能返回 null，表示取不到有效值。
        :type Nodes: list of JobGraphNode
        :param _Edges: 运行图的边集合
注意：此字段可能返回 null，表示取不到有效值。
        :type Edges: list of JobGraphEdge
        """
        self._Nodes = None
        self._Edges = None

    @property
    def Nodes(self):
        r"""运行图的点集合
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of JobGraphNode
        """
        return self._Nodes

    @Nodes.setter
    def Nodes(self, Nodes):
        self._Nodes = Nodes

    @property
    def Edges(self):
        r"""运行图的边集合
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of JobGraphEdge
        """
        return self._Edges

    @Edges.setter
    def Edges(self, Edges):
        self._Edges = Edges


    def _deserialize(self, params):
        if params.get("Nodes") is not None:
            self._Nodes = []
            for item in params.get("Nodes"):
                obj = JobGraphNode()
                obj._deserialize(item)
                self._Nodes.append(obj)
        if params.get("Edges") is not None:
            self._Edges = []
            for item in params.get("Edges"):
                obj = JobGraphEdge()
                obj._deserialize(item)
                self._Edges.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobGraphEdge(AbstractModel):
    r"""Flink Job 运行图的边信息

    """

    def __init__(self):
        r"""
        :param _Source: 边的起始节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :type Source: int
        :param _Target: 边的目标节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :type Target: int
        """
        self._Source = None
        self._Target = None

    @property
    def Source(self):
        r"""边的起始节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Target(self):
        r"""边的目标节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Target

    @Target.setter
    def Target(self, Target):
        self._Target = Target


    def _deserialize(self, params):
        self._Source = params.get("Source")
        self._Target = params.get("Target")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobGraphNode(AbstractModel):
    r"""Flink Job 运行图的点信息

    """

    def __init__(self):
        r"""
        :param _Id: 节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: int
        :param _Description: 节点描述
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _Name: 节点名称
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Parallelism: 节点并行度
注意：此字段可能返回 null，表示取不到有效值。
        :type Parallelism: int
        """
        self._Id = None
        self._Description = None
        self._Name = None
        self._Parallelism = None

    @property
    def Id(self):
        r"""节点ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Description(self):
        r"""节点描述
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Name(self):
        r"""节点名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Parallelism(self):
        r"""节点并行度
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Parallelism

    @Parallelism.setter
    def Parallelism(self, Parallelism):
        self._Parallelism = Parallelism


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Description = params.get("Description")
        self._Name = params.get("Name")
        self._Parallelism = params.get("Parallelism")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobInstanceForSubmissionLog(AbstractModel):
    r"""搜索启动日志时返回的作业实例

    """

    def __init__(self):
        r"""
        :param _RunningOrderId: 实例的Id, 按照启动的时间顺序，从1开始
        :type RunningOrderId: int
        :param _JobInstanceStartTime: 作业实例的启动时间
        :type JobInstanceStartTime: str
        :param _StartingMillis: 作业实例启动的时间（毫秒）
        :type StartingMillis: int
        """
        self._RunningOrderId = None
        self._JobInstanceStartTime = None
        self._StartingMillis = None

    @property
    def RunningOrderId(self):
        r"""实例的Id, 按照启动的时间顺序，从1开始
        :rtype: int
        """
        return self._RunningOrderId

    @RunningOrderId.setter
    def RunningOrderId(self, RunningOrderId):
        self._RunningOrderId = RunningOrderId

    @property
    def JobInstanceStartTime(self):
        r"""作业实例的启动时间
        :rtype: str
        """
        return self._JobInstanceStartTime

    @JobInstanceStartTime.setter
    def JobInstanceStartTime(self, JobInstanceStartTime):
        self._JobInstanceStartTime = JobInstanceStartTime

    @property
    def StartingMillis(self):
        r"""作业实例启动的时间（毫秒）
        :rtype: int
        """
        return self._StartingMillis

    @StartingMillis.setter
    def StartingMillis(self, StartingMillis):
        self._StartingMillis = StartingMillis


    def _deserialize(self, params):
        self._RunningOrderId = params.get("RunningOrderId")
        self._JobInstanceStartTime = params.get("JobInstanceStartTime")
        self._StartingMillis = params.get("StartingMillis")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobRunningOrder(AbstractModel):
    r"""本次启动的每个作业及其新建实例的编号

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业id</p>
        :type JobId: str
        :param _RunningOrderId: <p>作业启动的实例序号</p>
        :type RunningOrderId: int
        """
        self._JobId = None
        self._RunningOrderId = None

    @property
    def JobId(self):
        r"""<p>作业id</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def RunningOrderId(self):
        r"""<p>作业启动的实例序号</p>
        :rtype: int
        """
        return self._RunningOrderId

    @RunningOrderId.setter
    def RunningOrderId(self, RunningOrderId):
        self._RunningOrderId = RunningOrderId


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._RunningOrderId = params.get("RunningOrderId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class JobRuntimeInfo(AbstractModel):
    r"""作业运行时信息

    """

    def __init__(self):
        r"""
        :param _Key: 运行信息的key，目前支持：TaskManagers：taskmanager pod 列表； StreamGraph：作业对应的 StreamGraph；SubTasks：作业的 subtask 列表
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: 运行信息
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""运行信息的key，目前支持：TaskManagers：taskmanager pod 列表； StreamGraph：作业对应的 StreamGraph；SubTasks：作业的 subtask 列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""运行信息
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
        


class JobV1(AbstractModel):
    r"""Job详细信息

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobId: str
        :param _Region: <p>地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _Zone: <p>可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Zone: str
        :param _AppId: <p>用户AppId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: int
        :param _OwnerUin: <p>用户UIN</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OwnerUin: str
        :param _CreatorUin: <p>创建者UIN</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorUin: str
        :param _Name: <p>作业名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _JobType: <p>作业类型，1：sql作业，2：Jar作业</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobType: int
        :param _Status: <p>作业状态，1：未初始化，2：未发布，3：操作中，4：运行中，5：停止，6：暂停，-1：故障</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _CreateTime: <p>作业创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _StartTime: <p>作业启动时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StartTime: str
        :param _StopTime: <p>作业停止时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StopTime: str
        :param _UpdateTime: <p>作业更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        :param _TotalRunMillis: <p>作业累计运行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalRunMillis: int
        :param _Remark: <p>备注信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Remark: str
        :param _LastOpResult: <p>操作错误提示信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LastOpResult: str
        :param _ClusterName: <p>集群名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterName: str
        :param _LatestJobConfigVersion: <p>最新配置版本号，包括已经删除的版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LatestJobConfigVersion: int
        :param _LatestValidJobConfigVersion: <p>最新的版本号，不包括已经删除的版本号</p>
        :type LatestValidJobConfigVersion: int
        :param _PublishedJobConfigVersion: <p>已发布的配置版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PublishedJobConfigVersion: int
        :param _RunningCuNum: <p>运行的CU数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningCuNum: int
        :param _CuMem: <p>作业内存规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CuMem: int
        :param _StatusDesc: <p>作业状态描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StatusDesc: str
        :param _CurrentRunMillis: <p>运行状态时表示单次运行时间</p><p>单位：毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CurrentRunMillis: int
        :param _ClusterId: <p>作业所在的集群ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterId: str
        :param _WebUIUrl: <p>作业管理WEB UI 入口</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WebUIUrl: str
        :param _SchedulerType: <p>作业所在集群类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SchedulerType: int
        :param _ClusterStatus: <p>作业所在集群状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterStatus: int
        :param _RunningCu: <p>细粒度下的运行的CU数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningCu: float
        :param _FlinkVersion: <p>作业运行的 Flink 版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FlinkVersion: str
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkSpaceId: str
        :param _WorkSpaceName: <p>工作空间名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkSpaceName: str
        :param _Tags: <p>作业标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of Tag
        :param _EventInfo: <p>作业异常事件信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EventInfo: :class:`tencentcloud.oceanus.v20190422.models.JobEventInfo`
        :param _Description: <p>描述信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _ScalingType: <p>0:代表没开启调优任务，1:开启智能调优，2:代表定时调优</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ScalingType: int
        :param _RunningCpu: <p>使用CPU数目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningCpu: float
        :param _RunningMem: <p>使用内存数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningMem: float
        :param _OpenJobDefaultAlarm: <p>是否开了默认告警</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OpenJobDefaultAlarm: int
        :param _ProgressDesc: <p>操作中描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProgressDesc: str
        :param _ContinueAlarm: <p>停止持续告警</p>
        :type ContinueAlarm: int
        :param _RestartCount: <p>作业重启次数</p>
        :type RestartCount: int
        :param _ExpectJobDefaultAlarmStatus: <p>期望是开启默认告警</p>
        :type ExpectJobDefaultAlarmStatus: int
        :param _JdkVersion: <p>jdk版本</p>
        :type JdkVersion: str
        :param _StateCOSBucket: <p>状态桶名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StateCOSBucket: str
        :param _NewStateCOSBucket: <p>新的状态桶名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NewStateCOSBucket: str
        :param _StateCOSBucketType: <p>同类型</p><p>枚举值：</p><ul><li>0： 普通桶</li><li>1： 加速桶</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type StateCOSBucketType: int
        :param _NewStateCOSBucketType: <p>新的桶类型</p><p>枚举值：</p><ul><li>0： 普通桶</li><li>1： 加速桶</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type NewStateCOSBucketType: int
        :param _HealthScore: <p>健康分数</p>
        :type HealthScore: int
        :param _LastDiagnoseTime: <p>最新诊断时间</p><p>参数格式：RFC3339</p>
        :type LastDiagnoseTime: str
        :param _ManagerUin: <p>负责人Uin</p>
        :type ManagerUin: str
        :param _StartupPoint: <p>启动位点</p>
        :type StartupPoint: str
        :param _IsEvent: <p>是否有事件</p>
        :type IsEvent: bool
        :param _IsAlarm: <p>是否告警</p>
        :type IsAlarm: bool
        :param _SessionName: <p>Session名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionName: str
        :param _SessionClusterSerialId: <p>Session集群SerialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionClusterSerialId: str
        :param _RunningMode: <p>运行模式</p><p>枚举值：</p><ul><li>0： 流</li><li>1： 批</li><li>2： 增量</li></ul>
        :type RunningMode: int
        :param _RecentStatuses: <p>最近运行状态数组</p>
        :type RecentStatuses: list of int
        :param _JobInstanceCount: <p>作业实例数</p>
        :type JobInstanceCount: int
        :param _ScheduleInterval: <p>增量作业调度间隔(秒)</p>
        :type ScheduleInterval: int
        :param _NextRunTime: <p>增量作业下次触发时间</p>
        :type NextRunTime: str
        :param _ScheduleEnabled: <p>开启调度</p>
        :type ScheduleEnabled: int
        :param _RecentInstances: <p>最近运行实例</p>
        :type RecentInstances: list of RecentInstance
        :param _SessionClusterStatus: <p>session集群状态</p><p>枚举值：</p><ul><li>3： 运行中</li><li>1： 停止</li><li>2： 开启中</li><li>4： 开启失败</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionClusterStatus: int
        """
        self._JobId = None
        self._Region = None
        self._Zone = None
        self._AppId = None
        self._OwnerUin = None
        self._CreatorUin = None
        self._Name = None
        self._JobType = None
        self._Status = None
        self._CreateTime = None
        self._StartTime = None
        self._StopTime = None
        self._UpdateTime = None
        self._TotalRunMillis = None
        self._Remark = None
        self._LastOpResult = None
        self._ClusterName = None
        self._LatestJobConfigVersion = None
        self._LatestValidJobConfigVersion = None
        self._PublishedJobConfigVersion = None
        self._RunningCuNum = None
        self._CuMem = None
        self._StatusDesc = None
        self._CurrentRunMillis = None
        self._ClusterId = None
        self._WebUIUrl = None
        self._SchedulerType = None
        self._ClusterStatus = None
        self._RunningCu = None
        self._FlinkVersion = None
        self._WorkSpaceId = None
        self._WorkSpaceName = None
        self._Tags = None
        self._EventInfo = None
        self._Description = None
        self._ScalingType = None
        self._RunningCpu = None
        self._RunningMem = None
        self._OpenJobDefaultAlarm = None
        self._ProgressDesc = None
        self._ContinueAlarm = None
        self._RestartCount = None
        self._ExpectJobDefaultAlarmStatus = None
        self._JdkVersion = None
        self._StateCOSBucket = None
        self._NewStateCOSBucket = None
        self._StateCOSBucketType = None
        self._NewStateCOSBucketType = None
        self._HealthScore = None
        self._LastDiagnoseTime = None
        self._ManagerUin = None
        self._StartupPoint = None
        self._IsEvent = None
        self._IsAlarm = None
        self._SessionName = None
        self._SessionClusterSerialId = None
        self._RunningMode = None
        self._RecentStatuses = None
        self._JobInstanceCount = None
        self._ScheduleInterval = None
        self._NextRunTime = None
        self._ScheduleEnabled = None
        self._RecentInstances = None
        self._SessionClusterStatus = None

    @property
    def JobId(self):
        r"""<p>作业ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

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
    def AppId(self):
        r"""<p>用户AppId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def OwnerUin(self):
        r"""<p>用户UIN</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def CreatorUin(self):
        r"""<p>创建者UIN</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def Name(self):
        r"""<p>作业名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def JobType(self):
        r"""<p>作业类型，1：sql作业，2：Jar作业</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._JobType

    @JobType.setter
    def JobType(self, JobType):
        self._JobType = JobType

    @property
    def Status(self):
        r"""<p>作业状态，1：未初始化，2：未发布，3：操作中，4：运行中，5：停止，6：暂停，-1：故障</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreateTime(self):
        r"""<p>作业创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def StartTime(self):
        r"""<p>作业启动时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def StopTime(self):
        r"""<p>作业停止时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StopTime

    @StopTime.setter
    def StopTime(self, StopTime):
        self._StopTime = StopTime

    @property
    def UpdateTime(self):
        r"""<p>作业更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def TotalRunMillis(self):
        r"""<p>作业累计运行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalRunMillis

    @TotalRunMillis.setter
    def TotalRunMillis(self, TotalRunMillis):
        self._TotalRunMillis = TotalRunMillis

    @property
    def Remark(self):
        r"""<p>备注信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def LastOpResult(self):
        r"""<p>操作错误提示信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LastOpResult

    @LastOpResult.setter
    def LastOpResult(self, LastOpResult):
        self._LastOpResult = LastOpResult

    @property
    def ClusterName(self):
        r"""<p>集群名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def LatestJobConfigVersion(self):
        r"""<p>最新配置版本号，包括已经删除的版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._LatestJobConfigVersion

    @LatestJobConfigVersion.setter
    def LatestJobConfigVersion(self, LatestJobConfigVersion):
        self._LatestJobConfigVersion = LatestJobConfigVersion

    @property
    def LatestValidJobConfigVersion(self):
        r"""<p>最新的版本号，不包括已经删除的版本号</p>
        :rtype: int
        """
        return self._LatestValidJobConfigVersion

    @LatestValidJobConfigVersion.setter
    def LatestValidJobConfigVersion(self, LatestValidJobConfigVersion):
        self._LatestValidJobConfigVersion = LatestValidJobConfigVersion

    @property
    def PublishedJobConfigVersion(self):
        r"""<p>已发布的配置版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._PublishedJobConfigVersion

    @PublishedJobConfigVersion.setter
    def PublishedJobConfigVersion(self, PublishedJobConfigVersion):
        self._PublishedJobConfigVersion = PublishedJobConfigVersion

    @property
    def RunningCuNum(self):
        r"""<p>运行的CU数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RunningCuNum

    @RunningCuNum.setter
    def RunningCuNum(self, RunningCuNum):
        self._RunningCuNum = RunningCuNum

    @property
    def CuMem(self):
        r"""<p>作业内存规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CuMem

    @CuMem.setter
    def CuMem(self, CuMem):
        self._CuMem = CuMem

    @property
    def StatusDesc(self):
        r"""<p>作业状态描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StatusDesc

    @StatusDesc.setter
    def StatusDesc(self, StatusDesc):
        self._StatusDesc = StatusDesc

    @property
    def CurrentRunMillis(self):
        r"""<p>运行状态时表示单次运行时间</p><p>单位：毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CurrentRunMillis

    @CurrentRunMillis.setter
    def CurrentRunMillis(self, CurrentRunMillis):
        self._CurrentRunMillis = CurrentRunMillis

    @property
    def ClusterId(self):
        r"""<p>作业所在的集群ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def WebUIUrl(self):
        r"""<p>作业管理WEB UI 入口</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WebUIUrl

    @WebUIUrl.setter
    def WebUIUrl(self, WebUIUrl):
        self._WebUIUrl = WebUIUrl

    @property
    def SchedulerType(self):
        r"""<p>作业所在集群类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SchedulerType

    @SchedulerType.setter
    def SchedulerType(self, SchedulerType):
        self._SchedulerType = SchedulerType

    @property
    def ClusterStatus(self):
        r"""<p>作业所在集群状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ClusterStatus

    @ClusterStatus.setter
    def ClusterStatus(self, ClusterStatus):
        self._ClusterStatus = ClusterStatus

    @property
    def RunningCu(self):
        r"""<p>细粒度下的运行的CU数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._RunningCu

    @RunningCu.setter
    def RunningCu(self, RunningCu):
        self._RunningCu = RunningCu

    @property
    def FlinkVersion(self):
        r"""<p>作业运行的 Flink 版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def WorkSpaceName(self):
        r"""<p>工作空间名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WorkSpaceName

    @WorkSpaceName.setter
    def WorkSpaceName(self, WorkSpaceName):
        self._WorkSpaceName = WorkSpaceName

    @property
    def Tags(self):
        r"""<p>作业标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def EventInfo(self):
        r"""<p>作业异常事件信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.JobEventInfo`
        """
        return self._EventInfo

    @EventInfo.setter
    def EventInfo(self, EventInfo):
        self._EventInfo = EventInfo

    @property
    def Description(self):
        r"""<p>描述信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def ScalingType(self):
        r"""<p>0:代表没开启调优任务，1:开启智能调优，2:代表定时调优</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ScalingType

    @ScalingType.setter
    def ScalingType(self, ScalingType):
        self._ScalingType = ScalingType

    @property
    def RunningCpu(self):
        r"""<p>使用CPU数目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._RunningCpu

    @RunningCpu.setter
    def RunningCpu(self, RunningCpu):
        self._RunningCpu = RunningCpu

    @property
    def RunningMem(self):
        r"""<p>使用内存数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._RunningMem

    @RunningMem.setter
    def RunningMem(self, RunningMem):
        self._RunningMem = RunningMem

    @property
    def OpenJobDefaultAlarm(self):
        r"""<p>是否开了默认告警</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._OpenJobDefaultAlarm

    @OpenJobDefaultAlarm.setter
    def OpenJobDefaultAlarm(self, OpenJobDefaultAlarm):
        self._OpenJobDefaultAlarm = OpenJobDefaultAlarm

    @property
    def ProgressDesc(self):
        r"""<p>操作中描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProgressDesc

    @ProgressDesc.setter
    def ProgressDesc(self, ProgressDesc):
        self._ProgressDesc = ProgressDesc

    @property
    def ContinueAlarm(self):
        r"""<p>停止持续告警</p>
        :rtype: int
        """
        return self._ContinueAlarm

    @ContinueAlarm.setter
    def ContinueAlarm(self, ContinueAlarm):
        self._ContinueAlarm = ContinueAlarm

    @property
    def RestartCount(self):
        r"""<p>作业重启次数</p>
        :rtype: int
        """
        return self._RestartCount

    @RestartCount.setter
    def RestartCount(self, RestartCount):
        self._RestartCount = RestartCount

    @property
    def ExpectJobDefaultAlarmStatus(self):
        r"""<p>期望是开启默认告警</p>
        :rtype: int
        """
        return self._ExpectJobDefaultAlarmStatus

    @ExpectJobDefaultAlarmStatus.setter
    def ExpectJobDefaultAlarmStatus(self, ExpectJobDefaultAlarmStatus):
        self._ExpectJobDefaultAlarmStatus = ExpectJobDefaultAlarmStatus

    @property
    def JdkVersion(self):
        r"""<p>jdk版本</p>
        :rtype: str
        """
        return self._JdkVersion

    @JdkVersion.setter
    def JdkVersion(self, JdkVersion):
        self._JdkVersion = JdkVersion

    @property
    def StateCOSBucket(self):
        r"""<p>状态桶名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StateCOSBucket

    @StateCOSBucket.setter
    def StateCOSBucket(self, StateCOSBucket):
        self._StateCOSBucket = StateCOSBucket

    @property
    def NewStateCOSBucket(self):
        r"""<p>新的状态桶名字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NewStateCOSBucket

    @NewStateCOSBucket.setter
    def NewStateCOSBucket(self, NewStateCOSBucket):
        self._NewStateCOSBucket = NewStateCOSBucket

    @property
    def StateCOSBucketType(self):
        r"""<p>同类型</p><p>枚举值：</p><ul><li>0： 普通桶</li><li>1： 加速桶</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._StateCOSBucketType

    @StateCOSBucketType.setter
    def StateCOSBucketType(self, StateCOSBucketType):
        self._StateCOSBucketType = StateCOSBucketType

    @property
    def NewStateCOSBucketType(self):
        r"""<p>新的桶类型</p><p>枚举值：</p><ul><li>0： 普通桶</li><li>1： 加速桶</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._NewStateCOSBucketType

    @NewStateCOSBucketType.setter
    def NewStateCOSBucketType(self, NewStateCOSBucketType):
        self._NewStateCOSBucketType = NewStateCOSBucketType

    @property
    def HealthScore(self):
        r"""<p>健康分数</p>
        :rtype: int
        """
        return self._HealthScore

    @HealthScore.setter
    def HealthScore(self, HealthScore):
        self._HealthScore = HealthScore

    @property
    def LastDiagnoseTime(self):
        r"""<p>最新诊断时间</p><p>参数格式：RFC3339</p>
        :rtype: str
        """
        return self._LastDiagnoseTime

    @LastDiagnoseTime.setter
    def LastDiagnoseTime(self, LastDiagnoseTime):
        self._LastDiagnoseTime = LastDiagnoseTime

    @property
    def ManagerUin(self):
        r"""<p>负责人Uin</p>
        :rtype: str
        """
        return self._ManagerUin

    @ManagerUin.setter
    def ManagerUin(self, ManagerUin):
        self._ManagerUin = ManagerUin

    @property
    def StartupPoint(self):
        r"""<p>启动位点</p>
        :rtype: str
        """
        return self._StartupPoint

    @StartupPoint.setter
    def StartupPoint(self, StartupPoint):
        self._StartupPoint = StartupPoint

    @property
    def IsEvent(self):
        r"""<p>是否有事件</p>
        :rtype: bool
        """
        return self._IsEvent

    @IsEvent.setter
    def IsEvent(self, IsEvent):
        self._IsEvent = IsEvent

    @property
    def IsAlarm(self):
        r"""<p>是否告警</p>
        :rtype: bool
        """
        return self._IsAlarm

    @IsAlarm.setter
    def IsAlarm(self, IsAlarm):
        self._IsAlarm = IsAlarm

    @property
    def SessionName(self):
        r"""<p>Session名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SessionName

    @SessionName.setter
    def SessionName(self, SessionName):
        self._SessionName = SessionName

    @property
    def SessionClusterSerialId(self):
        r"""<p>Session集群SerialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SessionClusterSerialId

    @SessionClusterSerialId.setter
    def SessionClusterSerialId(self, SessionClusterSerialId):
        self._SessionClusterSerialId = SessionClusterSerialId

    @property
    def RunningMode(self):
        r"""<p>运行模式</p><p>枚举值：</p><ul><li>0： 流</li><li>1： 批</li><li>2： 增量</li></ul>
        :rtype: int
        """
        return self._RunningMode

    @RunningMode.setter
    def RunningMode(self, RunningMode):
        self._RunningMode = RunningMode

    @property
    def RecentStatuses(self):
        r"""<p>最近运行状态数组</p>
        :rtype: list of int
        """
        return self._RecentStatuses

    @RecentStatuses.setter
    def RecentStatuses(self, RecentStatuses):
        self._RecentStatuses = RecentStatuses

    @property
    def JobInstanceCount(self):
        r"""<p>作业实例数</p>
        :rtype: int
        """
        return self._JobInstanceCount

    @JobInstanceCount.setter
    def JobInstanceCount(self, JobInstanceCount):
        self._JobInstanceCount = JobInstanceCount

    @property
    def ScheduleInterval(self):
        r"""<p>增量作业调度间隔(秒)</p>
        :rtype: int
        """
        return self._ScheduleInterval

    @ScheduleInterval.setter
    def ScheduleInterval(self, ScheduleInterval):
        self._ScheduleInterval = ScheduleInterval

    @property
    def NextRunTime(self):
        r"""<p>增量作业下次触发时间</p>
        :rtype: str
        """
        return self._NextRunTime

    @NextRunTime.setter
    def NextRunTime(self, NextRunTime):
        self._NextRunTime = NextRunTime

    @property
    def ScheduleEnabled(self):
        r"""<p>开启调度</p>
        :rtype: int
        """
        return self._ScheduleEnabled

    @ScheduleEnabled.setter
    def ScheduleEnabled(self, ScheduleEnabled):
        self._ScheduleEnabled = ScheduleEnabled

    @property
    def RecentInstances(self):
        r"""<p>最近运行实例</p>
        :rtype: list of RecentInstance
        """
        return self._RecentInstances

    @RecentInstances.setter
    def RecentInstances(self, RecentInstances):
        self._RecentInstances = RecentInstances

    @property
    def SessionClusterStatus(self):
        r"""<p>session集群状态</p><p>枚举值：</p><ul><li>3： 运行中</li><li>1： 停止</li><li>2： 开启中</li><li>4： 开启失败</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SessionClusterStatus

    @SessionClusterStatus.setter
    def SessionClusterStatus(self, SessionClusterStatus):
        self._SessionClusterStatus = SessionClusterStatus


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._Region = params.get("Region")
        self._Zone = params.get("Zone")
        self._AppId = params.get("AppId")
        self._OwnerUin = params.get("OwnerUin")
        self._CreatorUin = params.get("CreatorUin")
        self._Name = params.get("Name")
        self._JobType = params.get("JobType")
        self._Status = params.get("Status")
        self._CreateTime = params.get("CreateTime")
        self._StartTime = params.get("StartTime")
        self._StopTime = params.get("StopTime")
        self._UpdateTime = params.get("UpdateTime")
        self._TotalRunMillis = params.get("TotalRunMillis")
        self._Remark = params.get("Remark")
        self._LastOpResult = params.get("LastOpResult")
        self._ClusterName = params.get("ClusterName")
        self._LatestJobConfigVersion = params.get("LatestJobConfigVersion")
        self._LatestValidJobConfigVersion = params.get("LatestValidJobConfigVersion")
        self._PublishedJobConfigVersion = params.get("PublishedJobConfigVersion")
        self._RunningCuNum = params.get("RunningCuNum")
        self._CuMem = params.get("CuMem")
        self._StatusDesc = params.get("StatusDesc")
        self._CurrentRunMillis = params.get("CurrentRunMillis")
        self._ClusterId = params.get("ClusterId")
        self._WebUIUrl = params.get("WebUIUrl")
        self._SchedulerType = params.get("SchedulerType")
        self._ClusterStatus = params.get("ClusterStatus")
        self._RunningCu = params.get("RunningCu")
        self._FlinkVersion = params.get("FlinkVersion")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._WorkSpaceName = params.get("WorkSpaceName")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        if params.get("EventInfo") is not None:
            self._EventInfo = JobEventInfo()
            self._EventInfo._deserialize(params.get("EventInfo"))
        self._Description = params.get("Description")
        self._ScalingType = params.get("ScalingType")
        self._RunningCpu = params.get("RunningCpu")
        self._RunningMem = params.get("RunningMem")
        self._OpenJobDefaultAlarm = params.get("OpenJobDefaultAlarm")
        self._ProgressDesc = params.get("ProgressDesc")
        self._ContinueAlarm = params.get("ContinueAlarm")
        self._RestartCount = params.get("RestartCount")
        self._ExpectJobDefaultAlarmStatus = params.get("ExpectJobDefaultAlarmStatus")
        self._JdkVersion = params.get("JdkVersion")
        self._StateCOSBucket = params.get("StateCOSBucket")
        self._NewStateCOSBucket = params.get("NewStateCOSBucket")
        self._StateCOSBucketType = params.get("StateCOSBucketType")
        self._NewStateCOSBucketType = params.get("NewStateCOSBucketType")
        self._HealthScore = params.get("HealthScore")
        self._LastDiagnoseTime = params.get("LastDiagnoseTime")
        self._ManagerUin = params.get("ManagerUin")
        self._StartupPoint = params.get("StartupPoint")
        self._IsEvent = params.get("IsEvent")
        self._IsAlarm = params.get("IsAlarm")
        self._SessionName = params.get("SessionName")
        self._SessionClusterSerialId = params.get("SessionClusterSerialId")
        self._RunningMode = params.get("RunningMode")
        self._RecentStatuses = params.get("RecentStatuses")
        self._JobInstanceCount = params.get("JobInstanceCount")
        self._ScheduleInterval = params.get("ScheduleInterval")
        self._NextRunTime = params.get("NextRunTime")
        self._ScheduleEnabled = params.get("ScheduleEnabled")
        if params.get("RecentInstances") is not None:
            self._RecentInstances = []
            for item in params.get("RecentInstances"):
                obj = RecentInstance()
                obj._deserialize(item)
                self._RecentInstances.append(obj)
        self._SessionClusterStatus = params.get("SessionClusterStatus")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogContent(AbstractModel):
    r"""日志查询的每行日志信息

    """

    def __init__(self):
        r"""
        :param _Log: 日志内容
注意：此字段可能返回 null，表示取不到有效值。
        :type Log: str
        :param _Time: 毫秒级时间戳
注意：此字段可能返回 null，表示取不到有效值。
        :type Time: int
        :param _PkgId: 日志组Id
注意：此字段可能返回 null，表示取不到有效值。
        :type PkgId: str
        :param _PkgLogId: 日志Id，在日志组范围里唯一
        :type PkgLogId: int
        :param _ContainerName: 日志所属的容器名
注意：此字段可能返回 null，表示取不到有效值。
        :type ContainerName: str
        """
        self._Log = None
        self._Time = None
        self._PkgId = None
        self._PkgLogId = None
        self._ContainerName = None

    @property
    def Log(self):
        r"""日志内容
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Log

    @Log.setter
    def Log(self, Log):
        self._Log = Log

    @property
    def Time(self):
        r"""毫秒级时间戳
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Time

    @Time.setter
    def Time(self, Time):
        self._Time = Time

    @property
    def PkgId(self):
        r"""日志组Id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PkgId

    @PkgId.setter
    def PkgId(self, PkgId):
        self._PkgId = PkgId

    @property
    def PkgLogId(self):
        r"""日志Id，在日志组范围里唯一
        :rtype: int
        """
        return self._PkgLogId

    @PkgLogId.setter
    def PkgLogId(self, PkgLogId):
        self._PkgLogId = PkgLogId

    @property
    def ContainerName(self):
        r"""日志所属的容器名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ContainerName

    @ContainerName.setter
    def ContainerName(self, ContainerName):
        self._ContainerName = ContainerName


    def _deserialize(self, params):
        self._Log = params.get("Log")
        self._Time = params.get("Time")
        self._PkgId = params.get("PkgId")
        self._PkgLogId = params.get("PkgLogId")
        self._ContainerName = params.get("ContainerName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LogicalType(AbstractModel):
    r"""SqlGateway返回LogicalType类型

    """

    def __init__(self):
        r"""
        :param _Type: <p>类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _NullAble: <p>是否允许为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NullAble: bool
        :param _Length: <p>长度</p><p>单位：字符数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Length: int
        """
        self._Type = None
        self._NullAble = None
        self._Length = None

    @property
    def Type(self):
        r"""<p>类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def NullAble(self):
        r"""<p>是否允许为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._NullAble

    @NullAble.setter
    def NullAble(self, NullAble):
        self._NullAble = NullAble

    @property
    def Length(self):
        r"""<p>长度</p><p>单位：字符数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Length

    @Length.setter
    def Length(self, Length):
        self._Length = Length


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._NullAble = params.get("NullAble")
        self._Length = params.get("Length")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyConnectorRequest(AbstractModel):
    r"""ModifyConnector请求参数结构体

    """

    def __init__(self):
        r"""
        :param _WorkSpaceId: 空间
        :type WorkSpaceId: str
        :param _ConnectorResourceId: connector ID
        :type ConnectorResourceId: str
        :param _ResourceId: 资源id
        :type ResourceId: str
        :param _VersionId: 资源版本
        :type VersionId: int
        :param _Connector: 连接器名称
        :type Connector: str
        :param _ConnectionMethod: 连接方式
        :type ConnectionMethod: str
        """
        self._WorkSpaceId = None
        self._ConnectorResourceId = None
        self._ResourceId = None
        self._VersionId = None
        self._Connector = None
        self._ConnectionMethod = None

    @property
    def WorkSpaceId(self):
        r"""空间
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def ConnectorResourceId(self):
        r"""connector ID
        :rtype: str
        """
        return self._ConnectorResourceId

    @ConnectorResourceId.setter
    def ConnectorResourceId(self, ConnectorResourceId):
        self._ConnectorResourceId = ConnectorResourceId

    @property
    def ResourceId(self):
        r"""资源id
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def VersionId(self):
        r"""资源版本
        :rtype: int
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Connector(self):
        r"""连接器名称
        :rtype: str
        """
        return self._Connector

    @Connector.setter
    def Connector(self, Connector):
        self._Connector = Connector

    @property
    def ConnectionMethod(self):
        r"""连接方式
        :rtype: str
        """
        return self._ConnectionMethod

    @ConnectionMethod.setter
    def ConnectionMethod(self, ConnectionMethod):
        self._ConnectionMethod = ConnectionMethod


    def _deserialize(self, params):
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._ConnectorResourceId = params.get("ConnectorResourceId")
        self._ResourceId = params.get("ResourceId")
        self._VersionId = params.get("VersionId")
        self._Connector = params.get("Connector")
        self._ConnectionMethod = params.get("ConnectionMethod")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyConnectorResponse(AbstractModel):
    r"""ModifyConnector返回参数结构体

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


class ModifyFolderRequest(AbstractModel):
    r"""ModifyFolder请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SourceFolderId: 只有移动文件夹的场景必填，如果是批量移动作业的场景，非必填。
        :type SourceFolderId: str
        :param _TargetFolderId: 如需拖拽文件夹，需传入目标文件夹ID
        :type TargetFolderId: str
        :param _FolderName: 如需修改文件夹名，需传入FolderName字段
        :type FolderName: str
        :param _FolderType: 文件夹类型，0是任务文件夹，1是依赖文件夹
        :type FolderType: int
        :param _SourceJobIds: 批量移动的作业serial id 列表
        :type SourceJobIds: list of str
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._SourceFolderId = None
        self._TargetFolderId = None
        self._FolderName = None
        self._FolderType = None
        self._SourceJobIds = None
        self._WorkSpaceId = None

    @property
    def SourceFolderId(self):
        r"""只有移动文件夹的场景必填，如果是批量移动作业的场景，非必填。
        :rtype: str
        """
        return self._SourceFolderId

    @SourceFolderId.setter
    def SourceFolderId(self, SourceFolderId):
        self._SourceFolderId = SourceFolderId

    @property
    def TargetFolderId(self):
        r"""如需拖拽文件夹，需传入目标文件夹ID
        :rtype: str
        """
        return self._TargetFolderId

    @TargetFolderId.setter
    def TargetFolderId(self, TargetFolderId):
        self._TargetFolderId = TargetFolderId

    @property
    def FolderName(self):
        r"""如需修改文件夹名，需传入FolderName字段
        :rtype: str
        """
        return self._FolderName

    @FolderName.setter
    def FolderName(self, FolderName):
        self._FolderName = FolderName

    @property
    def FolderType(self):
        r"""文件夹类型，0是任务文件夹，1是依赖文件夹
        :rtype: int
        """
        return self._FolderType

    @FolderType.setter
    def FolderType(self, FolderType):
        self._FolderType = FolderType

    @property
    def SourceJobIds(self):
        r"""批量移动的作业serial id 列表
        :rtype: list of str
        """
        return self._SourceJobIds

    @SourceJobIds.setter
    def SourceJobIds(self, SourceJobIds):
        self._SourceJobIds = SourceJobIds

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._SourceFolderId = params.get("SourceFolderId")
        self._TargetFolderId = params.get("TargetFolderId")
        self._FolderName = params.get("FolderName")
        self._FolderType = params.get("FolderType")
        self._SourceJobIds = params.get("SourceJobIds")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyFolderResponse(AbstractModel):
    r"""ModifyFolder返回参数结构体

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


class ModifyJobRequest(AbstractModel):
    r"""ModifyJob请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业Id</p>
        :type JobId: str
        :param _Name: <p>作业名称，支持长度小于50的中文/英文/数字/”-”/”_”/”.”，不能重名</p>
        :type Name: str
        :param _Remark: <p>描述</p>
        :type Remark: str
        :param _TargetFolderId: <p>拖拽文件需传入此参数</p>
        :type TargetFolderId: str
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _Description: <p>作业描述</p>
        :type Description: str
        :param _ContinueAlarm: <p>停止持续告警</p>
        :type ContinueAlarm: int
        :param _ScheduleEnabled: <p>增量作业调度开关</p>
        :type ScheduleEnabled: int
        """
        self._JobId = None
        self._Name = None
        self._Remark = None
        self._TargetFolderId = None
        self._WorkSpaceId = None
        self._Description = None
        self._ContinueAlarm = None
        self._ScheduleEnabled = None

    @property
    def JobId(self):
        r"""<p>作业Id</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def Name(self):
        r"""<p>作业名称，支持长度小于50的中文/英文/数字/”-”/”_”/”.”，不能重名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Remark(self):
        r"""<p>描述</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def TargetFolderId(self):
        r"""<p>拖拽文件需传入此参数</p>
        :rtype: str
        """
        return self._TargetFolderId

    @TargetFolderId.setter
    def TargetFolderId(self, TargetFolderId):
        self._TargetFolderId = TargetFolderId

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def Description(self):
        r"""<p>作业描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def ContinueAlarm(self):
        r"""<p>停止持续告警</p>
        :rtype: int
        """
        return self._ContinueAlarm

    @ContinueAlarm.setter
    def ContinueAlarm(self, ContinueAlarm):
        self._ContinueAlarm = ContinueAlarm

    @property
    def ScheduleEnabled(self):
        r"""<p>增量作业调度开关</p>
        :rtype: int
        """
        return self._ScheduleEnabled

    @ScheduleEnabled.setter
    def ScheduleEnabled(self, ScheduleEnabled):
        self._ScheduleEnabled = ScheduleEnabled


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._Name = params.get("Name")
        self._Remark = params.get("Remark")
        self._TargetFolderId = params.get("TargetFolderId")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._Description = params.get("Description")
        self._ContinueAlarm = params.get("ContinueAlarm")
        self._ScheduleEnabled = params.get("ScheduleEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyJobResponse(AbstractModel):
    r"""ModifyJob返回参数结构体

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


class ModifyMetaTableRequest(AbstractModel):
    r"""ModifyMetaTable请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterId: <p>集群唯一id</p>
        :type ClusterId: str
        :param _TableId: <p>元数据表唯一id</p>
        :type TableId: str
        :param _SqlCode: <p>SQL</p><p>参数格式：base64加密</p>
        :type SqlCode: str
        :param _FlinkVersion: <p>Flink版本</p>
        :type FlinkVersion: str
        :param _WorkSpaceId: <p>空间唯一id</p>
        :type WorkSpaceId: str
        :param _Remark: <p>备注</p>
        :type Remark: str
        """
        self._ClusterId = None
        self._TableId = None
        self._SqlCode = None
        self._FlinkVersion = None
        self._WorkSpaceId = None
        self._Remark = None

    @property
    def ClusterId(self):
        r"""<p>集群唯一id</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def TableId(self):
        r"""<p>元数据表唯一id</p>
        :rtype: str
        """
        return self._TableId

    @TableId.setter
    def TableId(self, TableId):
        self._TableId = TableId

    @property
    def SqlCode(self):
        r"""<p>SQL</p><p>参数格式：base64加密</p>
        :rtype: str
        """
        return self._SqlCode

    @SqlCode.setter
    def SqlCode(self, SqlCode):
        self._SqlCode = SqlCode

    @property
    def FlinkVersion(self):
        r"""<p>Flink版本</p>
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def WorkSpaceId(self):
        r"""<p>空间唯一id</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def Remark(self):
        r"""<p>备注</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        self._TableId = params.get("TableId")
        self._SqlCode = params.get("SqlCode")
        self._FlinkVersion = params.get("FlinkVersion")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._Remark = params.get("Remark")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyMetaTableResponse(AbstractModel):
    r"""ModifyMetaTable返回参数结构体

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


class ModifyWorkSpaceRequest(AbstractModel):
    r"""ModifyWorkSpace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _WorkSpaceName: <p>待修改的工作空间名称</p>
        :type WorkSpaceName: str
        :param _Description: <p>待修改的工作空间备注</p>
        :type Description: str
        :param _ReplaceTags: <p>可替换标签</p>
        :type ReplaceTags: list of Tag
        :param _DeleteTags: <p>需删除标签</p>
        :type DeleteTags: list of DeletedTag
        """
        self._WorkSpaceId = None
        self._WorkSpaceName = None
        self._Description = None
        self._ReplaceTags = None
        self._DeleteTags = None

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def WorkSpaceName(self):
        r"""<p>待修改的工作空间名称</p>
        :rtype: str
        """
        return self._WorkSpaceName

    @WorkSpaceName.setter
    def WorkSpaceName(self, WorkSpaceName):
        self._WorkSpaceName = WorkSpaceName

    @property
    def Description(self):
        r"""<p>待修改的工作空间备注</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def ReplaceTags(self):
        r"""<p>可替换标签</p>
        :rtype: list of Tag
        """
        return self._ReplaceTags

    @ReplaceTags.setter
    def ReplaceTags(self, ReplaceTags):
        self._ReplaceTags = ReplaceTags

    @property
    def DeleteTags(self):
        r"""<p>需删除标签</p>
        :rtype: list of DeletedTag
        """
        return self._DeleteTags

    @DeleteTags.setter
    def DeleteTags(self, DeleteTags):
        self._DeleteTags = DeleteTags


    def _deserialize(self, params):
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._WorkSpaceName = params.get("WorkSpaceName")
        self._Description = params.get("Description")
        if params.get("ReplaceTags") is not None:
            self._ReplaceTags = []
            for item in params.get("ReplaceTags"):
                obj = Tag()
                obj._deserialize(item)
                self._ReplaceTags.append(obj)
        if params.get("DeleteTags") is not None:
            self._DeleteTags = []
            for item in params.get("DeleteTags"):
                obj = DeletedTag()
                obj._deserialize(item)
                self._DeleteTags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyWorkSpaceResponse(AbstractModel):
    r"""ModifyWorkSpace返回参数结构体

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


class NodeConfig(AbstractModel):
    r"""专家模式  计算节点的配置信息

    """

    def __init__(self):
        r"""
        :param _Id: Node ID
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: int
        :param _Parallelism: Node parallelism
注意：此字段可能返回 null，表示取不到有效值。
        :type Parallelism: int
        :param _SlotSharingGroup: Slot sharing group
注意：此字段可能返回 null，表示取不到有效值。
        :type SlotSharingGroup: str
        :param _Configuration: Configuration properties
注意：此字段可能返回 null，表示取不到有效值。
        :type Configuration: list of Property
        :param _StateTTL: 节点的状态ttl配置, 多个用 ; 分割
注意：此字段可能返回 null，表示取不到有效值。
        :type StateTTL: str
        """
        self._Id = None
        self._Parallelism = None
        self._SlotSharingGroup = None
        self._Configuration = None
        self._StateTTL = None

    @property
    def Id(self):
        r"""Node ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Parallelism(self):
        r"""Node parallelism
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Parallelism

    @Parallelism.setter
    def Parallelism(self, Parallelism):
        self._Parallelism = Parallelism

    @property
    def SlotSharingGroup(self):
        r"""Slot sharing group
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SlotSharingGroup

    @SlotSharingGroup.setter
    def SlotSharingGroup(self, SlotSharingGroup):
        self._SlotSharingGroup = SlotSharingGroup

    @property
    def Configuration(self):
        r"""Configuration properties
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Property
        """
        return self._Configuration

    @Configuration.setter
    def Configuration(self, Configuration):
        self._Configuration = Configuration

    @property
    def StateTTL(self):
        r"""节点的状态ttl配置, 多个用 ; 分割
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StateTTL

    @StateTTL.setter
    def StateTTL(self, StateTTL):
        self._StateTTL = StateTTL


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Parallelism = params.get("Parallelism")
        self._SlotSharingGroup = params.get("SlotSharingGroup")
        if params.get("Configuration") is not None:
            self._Configuration = []
            for item in params.get("Configuration"):
                obj = Property()
                obj._deserialize(item)
                self._Configuration.append(obj)
        self._StateTTL = params.get("StateTTL")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Order(AbstractModel):
    r"""集群购买、扩缩容、续费订单信息

    """

    def __init__(self):
        r"""
        :param _Type: 创建、续费、扩缩容 1 2 3
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: int
        :param _AutoRenewFlag: 自动续费 1
注意：此字段可能返回 null，表示取不到有效值。
        :type AutoRenewFlag: int
        :param _OperateUin: 操作人的UIN
注意：此字段可能返回 null，表示取不到有效值。
        :type OperateUin: str
        :param _ComputeCu: 最终集群的CU数量
注意：此字段可能返回 null，表示取不到有效值。
        :type ComputeCu: int
        :param _OrderTime: 订单的时间
注意：此字段可能返回 null，表示取不到有效值。
        :type OrderTime: str
        """
        self._Type = None
        self._AutoRenewFlag = None
        self._OperateUin = None
        self._ComputeCu = None
        self._OrderTime = None

    @property
    def Type(self):
        r"""创建、续费、扩缩容 1 2 3
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def AutoRenewFlag(self):
        r"""自动续费 1
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AutoRenewFlag

    @AutoRenewFlag.setter
    def AutoRenewFlag(self, AutoRenewFlag):
        self._AutoRenewFlag = AutoRenewFlag

    @property
    def OperateUin(self):
        r"""操作人的UIN
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._OperateUin

    @OperateUin.setter
    def OperateUin(self, OperateUin):
        self._OperateUin = OperateUin

    @property
    def ComputeCu(self):
        r"""最终集群的CU数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ComputeCu

    @ComputeCu.setter
    def ComputeCu(self, ComputeCu):
        self._ComputeCu = ComputeCu

    @property
    def OrderTime(self):
        r"""订单的时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._OrderTime

    @OrderTime.setter
    def OrderTime(self, OrderTime):
        self._OrderTime = OrderTime


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._AutoRenewFlag = params.get("AutoRenewFlag")
        self._OperateUin = params.get("OperateUin")
        self._ComputeCu = params.get("ComputeCu")
        self._OrderTime = params.get("OrderTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ParseConnectorRequest(AbstractModel):
    r"""ParseConnector请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源id
        :type ResourceId: str
        :param _VersionId: 资源版本
        :type VersionId: int
        :param _WorkSpaceId: 空间
        :type WorkSpaceId: str
        """
        self._ResourceId = None
        self._VersionId = None
        self._WorkSpaceId = None

    @property
    def ResourceId(self):
        r"""资源id
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def VersionId(self):
        r"""资源版本
        :rtype: int
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def WorkSpaceId(self):
        r"""空间
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._VersionId = params.get("VersionId")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ParseConnectorResponse(AbstractModel):
    r"""ParseConnector返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Connectors: 连接器
        :type Connectors: list of Connectors
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Connectors = None
        self._RequestId = None

    @property
    def Connectors(self):
        r"""连接器
        :rtype: list of Connectors
        """
        return self._Connectors

    @Connectors.setter
    def Connectors(self, Connectors):
        self._Connectors = Connectors

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Connectors") is not None:
            self._Connectors = []
            for item in params.get("Connectors"):
                obj = Connectors()
                obj._deserialize(item)
                self._Connectors.append(obj)
        self._RequestId = params.get("RequestId")


class Property(AbstractModel):
    r"""系统配置属性

    """

    def __init__(self):
        r"""
        :param _Key: 系统配置的Key
        :type Key: str
        :param _Value: 系统配置的Value
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""系统配置的Key
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""系统配置的Value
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
        


class RecentInstance(AbstractModel):
    r"""RecentInstance

    """

    def __init__(self):
        r"""
        :param _JobInstanceId: <p>实例id</p>
        :type JobInstanceId: int
        :param _Status: <p>状态</p><p>枚举值：</p><ul><li>1： 创建</li><li>2： 运行中</li><li>3： 部署中</li><li>4： 完成</li><li>5： 故障</li><li>6： 停止</li><li>-1： 历史</li></ul>
        :type Status: int
        :param _StartTime: <p>开始时间</p>
        :type StartTime: str
        :param _StopTime: <p>结束时间</p>
        :type StopTime: str
        """
        self._JobInstanceId = None
        self._Status = None
        self._StartTime = None
        self._StopTime = None

    @property
    def JobInstanceId(self):
        r"""<p>实例id</p>
        :rtype: int
        """
        return self._JobInstanceId

    @JobInstanceId.setter
    def JobInstanceId(self, JobInstanceId):
        self._JobInstanceId = JobInstanceId

    @property
    def Status(self):
        r"""<p>状态</p><p>枚举值：</p><ul><li>1： 创建</li><li>2： 运行中</li><li>3： 部署中</li><li>4： 完成</li><li>5： 故障</li><li>6： 停止</li><li>-1： 历史</li></ul>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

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
    def StopTime(self):
        r"""<p>结束时间</p>
        :rtype: str
        """
        return self._StopTime

    @StopTime.setter
    def StopTime(self, StopTime):
        self._StopTime = StopTime


    def _deserialize(self, params):
        self._JobInstanceId = params.get("JobInstanceId")
        self._Status = params.get("Status")
        self._StartTime = params.get("StartTime")
        self._StopTime = params.get("StopTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RefJobStatusCountItem(AbstractModel):
    r"""依赖作业分状态计数信息

    """

    def __init__(self):
        r"""
        :param _JobStatus: 作业状态
注意：此字段可能返回 null，表示取不到有效值。
        :type JobStatus: int
        :param _Count: 作业数量
注意：此字段可能返回 null，表示取不到有效值。
        :type Count: int
        """
        self._JobStatus = None
        self._Count = None

    @property
    def JobStatus(self):
        r"""作业状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._JobStatus

    @JobStatus.setter
    def JobStatus(self, JobStatus):
        self._JobStatus = JobStatus

    @property
    def Count(self):
        r"""作业数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Count

    @Count.setter
    def Count(self, Count):
        self._Count = Count


    def _deserialize(self, params):
        self._JobStatus = params.get("JobStatus")
        self._Count = params.get("Count")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RenewOceanusClusterRequest(AbstractModel):
    r"""RenewOceanusCluster请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterId: <p>集群ID</p><p>参数格式：cluster-xxx</p>
        :type ClusterId: str
        :param _Period: <p>续费的时长，单位为月，只支持包年包月集群</p><p>取值范围：[1, 36]</p>
        :type Period: int
        """
        self._ClusterId = None
        self._Period = None

    @property
    def ClusterId(self):
        r"""<p>集群ID</p><p>参数格式：cluster-xxx</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def Period(self):
        r"""<p>续费的时长，单位为月，只支持包年包月集群</p><p>取值范围：[1, 36]</p>
        :rtype: int
        """
        return self._Period

    @Period.setter
    def Period(self, Period):
        self._Period = Period


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        self._Period = params.get("Period")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RenewOceanusClusterResponse(AbstractModel):
    r"""RenewOceanusCluster返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskExecResult: <p>参数值success代表操作执行成功</p>
        :type TaskExecResult: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskExecResult = None
        self._RequestId = None

    @property
    def TaskExecResult(self):
        r"""<p>参数值success代表操作执行成功</p>
        :rtype: str
        """
        return self._TaskExecResult

    @TaskExecResult.setter
    def TaskExecResult(self, TaskExecResult):
        self._TaskExecResult = TaskExecResult

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TaskExecResult = params.get("TaskExecResult")
        self._RequestId = params.get("RequestId")


class ResourceConfigItem(AbstractModel):
    r"""描述资源配置的返回参数

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源ID
        :type ResourceId: str
        :param _ResourceType: 资源类型
        :type ResourceType: int
        :param _Region: 资源所属地域
        :type Region: str
        :param _AppId: 资源所属AppId
        :type AppId: int
        :param _OwnerUin: 主账号Uin
        :type OwnerUin: str
        :param _CreatorUin: 子账号Uin
        :type CreatorUin: str
        :param _ResourceLoc: 资源位置描述
        :type ResourceLoc: :class:`tencentcloud.oceanus.v20190422.models.ResourceLoc`
        :param _CreateTime: 资源创建时间
        :type CreateTime: str
        :param _Version: 资源版本
        :type Version: int
        :param _Remark: 资源描述
        :type Remark: str
        :param _Status: 资源状态：0: 资源同步中，1:资源已就绪
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _RefJobCount: 关联作业个数
注意：此字段可能返回 null，表示取不到有效值。
        :type RefJobCount: int
        :param _RefJobStatusCountSet: 分状态统计关联作业数
注意：此字段可能返回 null，表示取不到有效值。
        :type RefJobStatusCountSet: list of RefJobStatusCountItem
        """
        self._ResourceId = None
        self._ResourceType = None
        self._Region = None
        self._AppId = None
        self._OwnerUin = None
        self._CreatorUin = None
        self._ResourceLoc = None
        self._CreateTime = None
        self._Version = None
        self._Remark = None
        self._Status = None
        self._RefJobCount = None
        self._RefJobStatusCountSet = None

    @property
    def ResourceId(self):
        r"""资源ID
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def ResourceType(self):
        r"""资源类型
        :rtype: int
        """
        return self._ResourceType

    @ResourceType.setter
    def ResourceType(self, ResourceType):
        self._ResourceType = ResourceType

    @property
    def Region(self):
        r"""资源所属地域
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def AppId(self):
        r"""资源所属AppId
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def OwnerUin(self):
        r"""主账号Uin
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def CreatorUin(self):
        r"""子账号Uin
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def ResourceLoc(self):
        r"""资源位置描述
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.ResourceLoc`
        """
        return self._ResourceLoc

    @ResourceLoc.setter
    def ResourceLoc(self, ResourceLoc):
        self._ResourceLoc = ResourceLoc

    @property
    def CreateTime(self):
        r"""资源创建时间
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Version(self):
        r"""资源版本
        :rtype: int
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def Remark(self):
        r"""资源描述
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Status(self):
        r"""资源状态：0: 资源同步中，1:资源已就绪
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def RefJobCount(self):
        r"""关联作业个数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RefJobCount

    @RefJobCount.setter
    def RefJobCount(self, RefJobCount):
        self._RefJobCount = RefJobCount

    @property
    def RefJobStatusCountSet(self):
        r"""分状态统计关联作业数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RefJobStatusCountItem
        """
        return self._RefJobStatusCountSet

    @RefJobStatusCountSet.setter
    def RefJobStatusCountSet(self, RefJobStatusCountSet):
        self._RefJobStatusCountSet = RefJobStatusCountSet


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._ResourceType = params.get("ResourceType")
        self._Region = params.get("Region")
        self._AppId = params.get("AppId")
        self._OwnerUin = params.get("OwnerUin")
        self._CreatorUin = params.get("CreatorUin")
        if params.get("ResourceLoc") is not None:
            self._ResourceLoc = ResourceLoc()
            self._ResourceLoc._deserialize(params.get("ResourceLoc"))
        self._CreateTime = params.get("CreateTime")
        self._Version = params.get("Version")
        self._Remark = params.get("Remark")
        self._Status = params.get("Status")
        self._RefJobCount = params.get("RefJobCount")
        if params.get("RefJobStatusCountSet") is not None:
            self._RefJobStatusCountSet = []
            for item in params.get("RefJobStatusCountSet"):
                obj = RefJobStatusCountItem()
                obj._deserialize(item)
                self._RefJobStatusCountSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceItem(AbstractModel):
    r"""资源详细描述

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源ID
        :type ResourceId: str
        :param _Name: 资源名称
        :type Name: str
        :param _ResourceType: 资源类型
        :type ResourceType: int
        :param _ResourceLoc: 资源位置
        :type ResourceLoc: :class:`tencentcloud.oceanus.v20190422.models.ResourceLoc`
        :param _Region: 资源地域
        :type Region: str
        :param _AppId: 应用ID
        :type AppId: int
        :param _OwnerUin: 主账号Uin
        :type OwnerUin: str
        :param _CreatorUin: 子账号Uin
        :type CreatorUin: str
        :param _CreateTime: 资源创建时间
        :type CreateTime: str
        :param _UpdateTime: 资源最后更新时间
        :type UpdateTime: str
        :param _LatestResourceConfigVersion: 资源的资源版本ID
        :type LatestResourceConfigVersion: int
        :param _Remark: 资源备注
注意：此字段可能返回 null，表示取不到有效值。
        :type Remark: str
        :param _VersionCount: 版本个数
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionCount: int
        :param _RefJobCount: 关联作业数
注意：此字段可能返回 null，表示取不到有效值。
        :type RefJobCount: int
        :param _IsJobRun: 作业运行状态
        :type IsJobRun: int
        :param _FileName: 文件名
注意：此字段可能返回 null，表示取不到有效值。
        :type FileName: str
        :param _WorkSpaceId: 工作空间ID
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkSpaceId: int
        :param _RefJobStatusCountSet: 分状态统计关联作业数
注意：此字段可能返回 null，表示取不到有效值。
        :type RefJobStatusCountSet: list of RefJobStatusCountItem
        :param _Connector: 连接器名称
        :type Connector: str
        :param _ConnectorVersion: 连接器版本
        :type ConnectorVersion: str
        :param _ConnectionMethod: 连接方式
        :type ConnectionMethod: str
        :param _RelatedResourceId: connector关联的资源id
        :type RelatedResourceId: str
        :param _Icon: 图标
        :type Icon: str
        :param _ConnectorName: 连接器中文名
        :type ConnectorName: str
        :param _ConnectorUrl: 连接器官网链接
        :type ConnectorUrl: str
        """
        self._ResourceId = None
        self._Name = None
        self._ResourceType = None
        self._ResourceLoc = None
        self._Region = None
        self._AppId = None
        self._OwnerUin = None
        self._CreatorUin = None
        self._CreateTime = None
        self._UpdateTime = None
        self._LatestResourceConfigVersion = None
        self._Remark = None
        self._VersionCount = None
        self._RefJobCount = None
        self._IsJobRun = None
        self._FileName = None
        self._WorkSpaceId = None
        self._RefJobStatusCountSet = None
        self._Connector = None
        self._ConnectorVersion = None
        self._ConnectionMethod = None
        self._RelatedResourceId = None
        self._Icon = None
        self._ConnectorName = None
        self._ConnectorUrl = None

    @property
    def ResourceId(self):
        r"""资源ID
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Name(self):
        r"""资源名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ResourceType(self):
        r"""资源类型
        :rtype: int
        """
        return self._ResourceType

    @ResourceType.setter
    def ResourceType(self, ResourceType):
        self._ResourceType = ResourceType

    @property
    def ResourceLoc(self):
        r"""资源位置
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.ResourceLoc`
        """
        return self._ResourceLoc

    @ResourceLoc.setter
    def ResourceLoc(self, ResourceLoc):
        self._ResourceLoc = ResourceLoc

    @property
    def Region(self):
        r"""资源地域
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def AppId(self):
        r"""应用ID
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def OwnerUin(self):
        r"""主账号Uin
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def CreatorUin(self):
        r"""子账号Uin
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def CreateTime(self):
        r"""资源创建时间
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""资源最后更新时间
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def LatestResourceConfigVersion(self):
        r"""资源的资源版本ID
        :rtype: int
        """
        return self._LatestResourceConfigVersion

    @LatestResourceConfigVersion.setter
    def LatestResourceConfigVersion(self, LatestResourceConfigVersion):
        self._LatestResourceConfigVersion = LatestResourceConfigVersion

    @property
    def Remark(self):
        r"""资源备注
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def VersionCount(self):
        r"""版本个数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._VersionCount

    @VersionCount.setter
    def VersionCount(self, VersionCount):
        self._VersionCount = VersionCount

    @property
    def RefJobCount(self):
        r"""关联作业数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RefJobCount

    @RefJobCount.setter
    def RefJobCount(self, RefJobCount):
        self._RefJobCount = RefJobCount

    @property
    def IsJobRun(self):
        r"""作业运行状态
        :rtype: int
        """
        return self._IsJobRun

    @IsJobRun.setter
    def IsJobRun(self, IsJobRun):
        self._IsJobRun = IsJobRun

    @property
    def FileName(self):
        r"""文件名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def WorkSpaceId(self):
        r"""工作空间ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def RefJobStatusCountSet(self):
        r"""分状态统计关联作业数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RefJobStatusCountItem
        """
        return self._RefJobStatusCountSet

    @RefJobStatusCountSet.setter
    def RefJobStatusCountSet(self, RefJobStatusCountSet):
        self._RefJobStatusCountSet = RefJobStatusCountSet

    @property
    def Connector(self):
        r"""连接器名称
        :rtype: str
        """
        return self._Connector

    @Connector.setter
    def Connector(self, Connector):
        self._Connector = Connector

    @property
    def ConnectorVersion(self):
        r"""连接器版本
        :rtype: str
        """
        return self._ConnectorVersion

    @ConnectorVersion.setter
    def ConnectorVersion(self, ConnectorVersion):
        self._ConnectorVersion = ConnectorVersion

    @property
    def ConnectionMethod(self):
        r"""连接方式
        :rtype: str
        """
        return self._ConnectionMethod

    @ConnectionMethod.setter
    def ConnectionMethod(self, ConnectionMethod):
        self._ConnectionMethod = ConnectionMethod

    @property
    def RelatedResourceId(self):
        r"""connector关联的资源id
        :rtype: str
        """
        return self._RelatedResourceId

    @RelatedResourceId.setter
    def RelatedResourceId(self, RelatedResourceId):
        self._RelatedResourceId = RelatedResourceId

    @property
    def Icon(self):
        r"""图标
        :rtype: str
        """
        return self._Icon

    @Icon.setter
    def Icon(self, Icon):
        self._Icon = Icon

    @property
    def ConnectorName(self):
        r"""连接器中文名
        :rtype: str
        """
        return self._ConnectorName

    @ConnectorName.setter
    def ConnectorName(self, ConnectorName):
        self._ConnectorName = ConnectorName

    @property
    def ConnectorUrl(self):
        r"""连接器官网链接
        :rtype: str
        """
        return self._ConnectorUrl

    @ConnectorUrl.setter
    def ConnectorUrl(self, ConnectorUrl):
        self._ConnectorUrl = ConnectorUrl


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._Name = params.get("Name")
        self._ResourceType = params.get("ResourceType")
        if params.get("ResourceLoc") is not None:
            self._ResourceLoc = ResourceLoc()
            self._ResourceLoc._deserialize(params.get("ResourceLoc"))
        self._Region = params.get("Region")
        self._AppId = params.get("AppId")
        self._OwnerUin = params.get("OwnerUin")
        self._CreatorUin = params.get("CreatorUin")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._LatestResourceConfigVersion = params.get("LatestResourceConfigVersion")
        self._Remark = params.get("Remark")
        self._VersionCount = params.get("VersionCount")
        self._RefJobCount = params.get("RefJobCount")
        self._IsJobRun = params.get("IsJobRun")
        self._FileName = params.get("FileName")
        self._WorkSpaceId = params.get("WorkSpaceId")
        if params.get("RefJobStatusCountSet") is not None:
            self._RefJobStatusCountSet = []
            for item in params.get("RefJobStatusCountSet"):
                obj = RefJobStatusCountItem()
                obj._deserialize(item)
                self._RefJobStatusCountSet.append(obj)
        self._Connector = params.get("Connector")
        self._ConnectorVersion = params.get("ConnectorVersion")
        self._ConnectionMethod = params.get("ConnectionMethod")
        self._RelatedResourceId = params.get("RelatedResourceId")
        self._Icon = params.get("Icon")
        self._ConnectorName = params.get("ConnectorName")
        self._ConnectorUrl = params.get("ConnectorUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceLoc(AbstractModel):
    r"""资源位置描述

    """

    def __init__(self):
        r"""
        :param _StorageType: 资源位置的存储类型，目前只支持1:COS
        :type StorageType: int
        :param _Param: 描述资源位置的json
        :type Param: :class:`tencentcloud.oceanus.v20190422.models.ResourceLocParam`
        """
        self._StorageType = None
        self._Param = None

    @property
    def StorageType(self):
        r"""资源位置的存储类型，目前只支持1:COS
        :rtype: int
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def Param(self):
        r"""描述资源位置的json
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.ResourceLocParam`
        """
        return self._Param

    @Param.setter
    def Param(self, Param):
        self._Param = Param


    def _deserialize(self, params):
        self._StorageType = params.get("StorageType")
        if params.get("Param") is not None:
            self._Param = ResourceLocParam()
            self._Param._deserialize(params.get("Param"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceLocParam(AbstractModel):
    r"""资源参数描述

    """

    def __init__(self):
        r"""
        :param _Bucket: 资源bucket
        :type Bucket: str
        :param _Path: 资源路径
        :type Path: str
        :param _Region: 资源所在地域，如果不填，则使用Resource的Region
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        """
        self._Bucket = None
        self._Path = None
        self._Region = None

    @property
    def Bucket(self):
        r"""资源bucket
        :rtype: str
        """
        return self._Bucket

    @Bucket.setter
    def Bucket(self, Bucket):
        self._Bucket = Bucket

    @property
    def Path(self):
        r"""资源路径
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path

    @property
    def Region(self):
        r"""资源所在地域，如果不填，则使用Resource的Region
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region


    def _deserialize(self, params):
        self._Bucket = params.get("Bucket")
        self._Path = params.get("Path")
        self._Region = params.get("Region")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceRef(AbstractModel):
    r"""资源引用参数

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源ID
        :type ResourceId: str
        :param _Version: 资源版本
        :type Version: int
        :param _Type: 0-引用 JAR 程序包，1-主程序包，2-引用配置文件，3-Python程序包，4-Python数据文件
        :type Type: int
        """
        self._ResourceId = None
        self._Version = None
        self._Type = None

    @property
    def ResourceId(self):
        r"""资源ID
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Version(self):
        r"""资源版本
        :rtype: int
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def Type(self):
        r"""0-引用 JAR 程序包，1-主程序包，2-引用配置文件，3-Python程序包，4-Python数据文件
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._Version = params.get("Version")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceRefDetail(AbstractModel):
    r"""JobConfig引用资源信息

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源id
        :type ResourceId: str
        :param _Version: 资源版本，-1表示使用最新版本
        :type Version: int
        :param _Name: 资源名称
        :type Name: str
        :param _Type: 1: 主资源
        :type Type: int
        :param _SystemProvide: 1: 系统内置资源
        :type SystemProvide: int
        :param _Connector: Connector
        :type Connector: str
        :param _ConnectorVersion: Connector版本
        :type ConnectorVersion: str
        """
        self._ResourceId = None
        self._Version = None
        self._Name = None
        self._Type = None
        self._SystemProvide = None
        self._Connector = None
        self._ConnectorVersion = None

    @property
    def ResourceId(self):
        r"""资源id
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Version(self):
        r"""资源版本，-1表示使用最新版本
        :rtype: int
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def Name(self):
        r"""资源名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""1: 主资源
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def SystemProvide(self):
        r"""1: 系统内置资源
        :rtype: int
        """
        return self._SystemProvide

    @SystemProvide.setter
    def SystemProvide(self, SystemProvide):
        self._SystemProvide = SystemProvide

    @property
    def Connector(self):
        r"""Connector
        :rtype: str
        """
        return self._Connector

    @Connector.setter
    def Connector(self, Connector):
        self._Connector = Connector

    @property
    def ConnectorVersion(self):
        r"""Connector版本
        :rtype: str
        """
        return self._ConnectorVersion

    @ConnectorVersion.setter
    def ConnectorVersion(self, ConnectorVersion):
        self._ConnectorVersion = ConnectorVersion


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._Version = params.get("Version")
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._SystemProvide = params.get("SystemProvide")
        self._Connector = params.get("Connector")
        self._ConnectorVersion = params.get("ConnectorVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceRefJobInfo(AbstractModel):
    r"""资源被Job 引用信息

    """

    def __init__(self):
        r"""
        :param _JobId: Job id
        :type JobId: str
        :param _JobConfigVersion: Job配置版本
        :type JobConfigVersion: int
        :param _ResourceVersion: 资源版本
        :type ResourceVersion: int
        """
        self._JobId = None
        self._JobConfigVersion = None
        self._ResourceVersion = None

    @property
    def JobId(self):
        r"""Job id
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def JobConfigVersion(self):
        r"""Job配置版本
        :rtype: int
        """
        return self._JobConfigVersion

    @JobConfigVersion.setter
    def JobConfigVersion(self, JobConfigVersion):
        self._JobConfigVersion = JobConfigVersion

    @property
    def ResourceVersion(self):
        r"""资源版本
        :rtype: int
        """
        return self._ResourceVersion

    @ResourceVersion.setter
    def ResourceVersion(self, ResourceVersion):
        self._ResourceVersion = ResourceVersion


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._JobConfigVersion = params.get("JobConfigVersion")
        self._ResourceVersion = params.get("ResourceVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceRefLatest(AbstractModel):
    r"""资源引用

    """

    def __init__(self):
        r"""
        :param _ResourceId: <p>资源id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResourceId: str
        :param _Version: <p>版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Version: int
        :param _Type: <p>资源类型</p><p>枚举值：</p><ul><li>1： Main资源</li><li>2： 依赖资源</li><li>3： python文件</li><li>4： 数据文件</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: int
        :param _Status: <p>状态</p><p>枚举值：</p><ul><li>1： 活跃</li><li>-2： 删除</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _WorkspaceId: <p>空间id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkspaceId: str
        :param _Name: <p>资源名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        """
        self._ResourceId = None
        self._Version = None
        self._Type = None
        self._Status = None
        self._WorkspaceId = None
        self._Name = None

    @property
    def ResourceId(self):
        r"""<p>资源id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Version(self):
        r"""<p>版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def Type(self):
        r"""<p>资源类型</p><p>枚举值：</p><ul><li>1： Main资源</li><li>2： 依赖资源</li><li>3： python文件</li><li>4： 数据文件</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Status(self):
        r"""<p>状态</p><p>枚举值：</p><ul><li>1： 活跃</li><li>-2： 删除</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def WorkspaceId(self):
        r"""<p>空间id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WorkspaceId

    @WorkspaceId.setter
    def WorkspaceId(self, WorkspaceId):
        self._WorkspaceId = WorkspaceId

    @property
    def Name(self):
        r"""<p>资源名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._Version = params.get("Version")
        self._Type = params.get("Type")
        self._Status = params.get("Status")
        self._WorkspaceId = params.get("WorkspaceId")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResultColumn(AbstractModel):
    r"""Sql Gateway返回Column类型

    """

    def __init__(self):
        r"""
        :param _Name: 名称
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _LogicalType: 本地类型描述
注意：此字段可能返回 null，表示取不到有效值。
        :type LogicalType: :class:`tencentcloud.oceanus.v20190422.models.LogicalType`
        :param _Comment: 备注
注意：此字段可能返回 null，表示取不到有效值。
        :type Comment: str
        """
        self._Name = None
        self._LogicalType = None
        self._Comment = None

    @property
    def Name(self):
        r"""名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def LogicalType(self):
        r"""本地类型描述
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.LogicalType`
        """
        return self._LogicalType

    @LogicalType.setter
    def LogicalType(self, LogicalType):
        self._LogicalType = LogicalType

    @property
    def Comment(self):
        r"""备注
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment


    def _deserialize(self, params):
        self._Name = params.get("Name")
        if params.get("LogicalType") is not None:
            self._LogicalType = LogicalType()
            self._LogicalType._deserialize(params.get("LogicalType"))
        self._Comment = params.get("Comment")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResultData(AbstractModel):
    r"""Sql Gateway返回数据

    """

    def __init__(self):
        r"""
        :param _Kind: 操作类型
注意：此字段可能返回 null，表示取不到有效值。
        :type Kind: str
        :param _Fields: 结果
注意：此字段可能返回 null，表示取不到有效值。
        :type Fields: list of str
        """
        self._Kind = None
        self._Fields = None

    @property
    def Kind(self):
        r"""操作类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Kind

    @Kind.setter
    def Kind(self, Kind):
        self._Kind = Kind

    @property
    def Fields(self):
        r"""结果
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Fields

    @Fields.setter
    def Fields(self, Fields):
        self._Fields = Fields


    def _deserialize(self, params):
        self._Kind = params.get("Kind")
        self._Fields = params.get("Fields")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RoleAuth(AbstractModel):
    r"""角色授权信息

    """

    def __init__(self):
        r"""
        :param _AppId: 用户 AppID
        :type AppId: int
        :param _WorkSpaceSerialId: 工作空间 SerialId
        :type WorkSpaceSerialId: str
        :param _OwnerUin: 主账号 UIN
        :type OwnerUin: str
        :param _CreatorUin: 创建者 UIN
        :type CreatorUin: str
        :param _AuthSubAccountUin: 绑定授权的 UIN
        :type AuthSubAccountUin: str
        :param _Permission: 对应 role表的id
        :type Permission: int
        :param _CreateTime: 创建时间
        :type CreateTime: str
        :param _UpdateTime: 最后一次操作时间
        :type UpdateTime: str
        :param _Status: 2 启用 1 停用
        :type Status: int
        :param _Id: id
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: int
        :param _WorkSpaceId: 工作空间id
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkSpaceId: int
        :param _RoleName: 权限名称
注意：此字段可能返回 null，表示取不到有效值。
        :type RoleName: str
        """
        self._AppId = None
        self._WorkSpaceSerialId = None
        self._OwnerUin = None
        self._CreatorUin = None
        self._AuthSubAccountUin = None
        self._Permission = None
        self._CreateTime = None
        self._UpdateTime = None
        self._Status = None
        self._Id = None
        self._WorkSpaceId = None
        self._RoleName = None

    @property
    def AppId(self):
        r"""用户 AppID
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def WorkSpaceSerialId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceSerialId

    @WorkSpaceSerialId.setter
    def WorkSpaceSerialId(self, WorkSpaceSerialId):
        self._WorkSpaceSerialId = WorkSpaceSerialId

    @property
    def OwnerUin(self):
        r"""主账号 UIN
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def CreatorUin(self):
        r"""创建者 UIN
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def AuthSubAccountUin(self):
        r"""绑定授权的 UIN
        :rtype: str
        """
        return self._AuthSubAccountUin

    @AuthSubAccountUin.setter
    def AuthSubAccountUin(self, AuthSubAccountUin):
        self._AuthSubAccountUin = AuthSubAccountUin

    @property
    def Permission(self):
        r"""对应 role表的id
        :rtype: int
        """
        return self._Permission

    @Permission.setter
    def Permission(self, Permission):
        self._Permission = Permission

    @property
    def CreateTime(self):
        r"""创建时间
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""最后一次操作时间
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Status(self):
        r"""2 启用 1 停用
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Id(self):
        r"""id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def WorkSpaceId(self):
        r"""工作空间id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def RoleName(self):
        r"""权限名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RoleName

    @RoleName.setter
    def RoleName(self, RoleName):
        self._RoleName = RoleName


    def _deserialize(self, params):
        self._AppId = params.get("AppId")
        self._WorkSpaceSerialId = params.get("WorkSpaceSerialId")
        self._OwnerUin = params.get("OwnerUin")
        self._CreatorUin = params.get("CreatorUin")
        self._AuthSubAccountUin = params.get("AuthSubAccountUin")
        self._Permission = params.get("Permission")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._Status = params.get("Status")
        self._Id = params.get("Id")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._RoleName = params.get("RoleName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RunJobDescription(AbstractModel):
    r"""作业启动详情

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业Id</p>
        :type JobId: str
        :param _RunType: <p>运行类型，1：启动，2：恢复</p>
        :type RunType: int
        :param _StartMode: <p>兼容旧版 SQL 类型作业启动参数：指定数据源消费起始时间点（建议传值）<br>保证参数为 LATEST、EARLIEST、T+Timestamp （例:T1557394288000）</p>
        :type StartMode: str
        :param _JobConfigVersion: <p>当前作业的某个版本<br>（不传默认为非草稿的作业版本）</p>
        :type JobConfigVersion: int
        :param _SavepointPath: <p>Savepoint路径</p>
        :type SavepointPath: str
        :param _SavepointId: <p>Savepoint的Id</p>
        :type SavepointId: str
        :param _UseOldSystemConnector: <p>使用历史版本系统依赖</p>
        :type UseOldSystemConnector: bool
        :param _CustomTimestamp: <p>自定义时间戳</p>
        :type CustomTimestamp: int
        :param _KafkaScanMode: <p>timestamp; latest-offset;  earliest-offset; 任选一种</p>
        :type KafkaScanMode: str
        :param _RuntimeVars: <p>变量</p>
        :type RuntimeVars: list of RuntimeVar
        """
        self._JobId = None
        self._RunType = None
        self._StartMode = None
        self._JobConfigVersion = None
        self._SavepointPath = None
        self._SavepointId = None
        self._UseOldSystemConnector = None
        self._CustomTimestamp = None
        self._KafkaScanMode = None
        self._RuntimeVars = None

    @property
    def JobId(self):
        r"""<p>作业Id</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def RunType(self):
        r"""<p>运行类型，1：启动，2：恢复</p>
        :rtype: int
        """
        return self._RunType

    @RunType.setter
    def RunType(self, RunType):
        self._RunType = RunType

    @property
    def StartMode(self):
        r"""<p>兼容旧版 SQL 类型作业启动参数：指定数据源消费起始时间点（建议传值）<br>保证参数为 LATEST、EARLIEST、T+Timestamp （例:T1557394288000）</p>
        :rtype: str
        """
        return self._StartMode

    @StartMode.setter
    def StartMode(self, StartMode):
        self._StartMode = StartMode

    @property
    def JobConfigVersion(self):
        r"""<p>当前作业的某个版本<br>（不传默认为非草稿的作业版本）</p>
        :rtype: int
        """
        return self._JobConfigVersion

    @JobConfigVersion.setter
    def JobConfigVersion(self, JobConfigVersion):
        self._JobConfigVersion = JobConfigVersion

    @property
    def SavepointPath(self):
        r"""<p>Savepoint路径</p>
        :rtype: str
        """
        return self._SavepointPath

    @SavepointPath.setter
    def SavepointPath(self, SavepointPath):
        self._SavepointPath = SavepointPath

    @property
    def SavepointId(self):
        r"""<p>Savepoint的Id</p>
        :rtype: str
        """
        return self._SavepointId

    @SavepointId.setter
    def SavepointId(self, SavepointId):
        self._SavepointId = SavepointId

    @property
    def UseOldSystemConnector(self):
        r"""<p>使用历史版本系统依赖</p>
        :rtype: bool
        """
        return self._UseOldSystemConnector

    @UseOldSystemConnector.setter
    def UseOldSystemConnector(self, UseOldSystemConnector):
        self._UseOldSystemConnector = UseOldSystemConnector

    @property
    def CustomTimestamp(self):
        r"""<p>自定义时间戳</p>
        :rtype: int
        """
        return self._CustomTimestamp

    @CustomTimestamp.setter
    def CustomTimestamp(self, CustomTimestamp):
        self._CustomTimestamp = CustomTimestamp

    @property
    def KafkaScanMode(self):
        r"""<p>timestamp; latest-offset;  earliest-offset; 任选一种</p>
        :rtype: str
        """
        return self._KafkaScanMode

    @KafkaScanMode.setter
    def KafkaScanMode(self, KafkaScanMode):
        self._KafkaScanMode = KafkaScanMode

    @property
    def RuntimeVars(self):
        r"""<p>变量</p>
        :rtype: list of RuntimeVar
        """
        return self._RuntimeVars

    @RuntimeVars.setter
    def RuntimeVars(self, RuntimeVars):
        self._RuntimeVars = RuntimeVars


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._RunType = params.get("RunType")
        self._StartMode = params.get("StartMode")
        self._JobConfigVersion = params.get("JobConfigVersion")
        self._SavepointPath = params.get("SavepointPath")
        self._SavepointId = params.get("SavepointId")
        self._UseOldSystemConnector = params.get("UseOldSystemConnector")
        self._CustomTimestamp = params.get("CustomTimestamp")
        self._KafkaScanMode = params.get("KafkaScanMode")
        if params.get("RuntimeVars") is not None:
            self._RuntimeVars = []
            for item in params.get("RuntimeVars"):
                obj = RuntimeVar()
                obj._deserialize(item)
                self._RuntimeVars.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RunJobsRequest(AbstractModel):
    r"""RunJobs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _RunJobDescriptions: <p>批量启动作业的描述信息</p>
        :type RunJobDescriptions: list of RunJobDescription
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        """
        self._RunJobDescriptions = None
        self._WorkSpaceId = None

    @property
    def RunJobDescriptions(self):
        r"""<p>批量启动作业的描述信息</p>
        :rtype: list of RunJobDescription
        """
        return self._RunJobDescriptions

    @RunJobDescriptions.setter
    def RunJobDescriptions(self, RunJobDescriptions):
        self._RunJobDescriptions = RunJobDescriptions

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        if params.get("RunJobDescriptions") is not None:
            self._RunJobDescriptions = []
            for item in params.get("RunJobDescriptions"):
                obj = RunJobDescription()
                obj._deserialize(item)
                self._RunJobDescriptions.append(obj)
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RunJobsResponse(AbstractModel):
    r"""RunJobs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _JobRunningOrders: <p>作业启动的实例</p>
        :type JobRunningOrders: list of JobRunningOrder
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._JobRunningOrders = None
        self._RequestId = None

    @property
    def JobRunningOrders(self):
        r"""<p>作业启动的实例</p>
        :rtype: list of JobRunningOrder
        """
        return self._JobRunningOrders

    @JobRunningOrders.setter
    def JobRunningOrders(self, JobRunningOrders):
        self._JobRunningOrders = JobRunningOrders

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("JobRunningOrders") is not None:
            self._JobRunningOrders = []
            for item in params.get("JobRunningOrders"):
                obj = JobRunningOrder()
                obj._deserialize(item)
                self._JobRunningOrders.append(obj)
        self._RequestId = params.get("RequestId")


class RunSqlGatewayStatementRequest(AbstractModel):
    r"""RunSqlGatewayStatement请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterId: <p>集群ID</p>
        :type ClusterId: str
        :param _Sql: <p>需要执行的sql，需要对其进行base64编译后传入</p>
        :type Sql: str
        :param _SessionId: <p>Sql Gateway会话ID，可不填，如果不填则会自动创建一个会话ID，每个会话ID都有一个存活时间，测试环境为10分钟，线上默认是30分钟</p>
        :type SessionId: str
        """
        self._ClusterId = None
        self._Sql = None
        self._SessionId = None

    @property
    def ClusterId(self):
        r"""<p>集群ID</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def Sql(self):
        r"""<p>需要执行的sql，需要对其进行base64编译后传入</p>
        :rtype: str
        """
        return self._Sql

    @Sql.setter
    def Sql(self, Sql):
        self._Sql = Sql

    @property
    def SessionId(self):
        r"""<p>Sql Gateway会话ID，可不填，如果不填则会自动创建一个会话ID，每个会话ID都有一个存活时间，测试环境为10分钟，线上默认是30分钟</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        self._Sql = params.get("Sql")
        self._SessionId = params.get("SessionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RunSqlGatewayStatementResponse(AbstractModel):
    r"""RunSqlGatewayStatement返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ErrorMessage: <p>错误信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorMessage: list of str
        :param _SessionId: <p>会话id，若入参未传，则返回自动创建的会话id，若入参已经传递，则返回值与原传入值一致</p>
        :type SessionId: str
        :param _OperationHandleId: <p>返回执行id，可以根据该执行id和会话id获取执行结果</p>
        :type OperationHandleId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ErrorMessage = None
        self._SessionId = None
        self._OperationHandleId = None
        self._RequestId = None

    @property
    def ErrorMessage(self):
        r"""<p>错误信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._ErrorMessage

    @ErrorMessage.setter
    def ErrorMessage(self, ErrorMessage):
        self._ErrorMessage = ErrorMessage

    @property
    def SessionId(self):
        r"""<p>会话id，若入参未传，则返回自动创建的会话id，若入参已经传递，则返回值与原传入值一致</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def OperationHandleId(self):
        r"""<p>返回执行id，可以根据该执行id和会话id获取执行结果</p>
        :rtype: str
        """
        return self._OperationHandleId

    @OperationHandleId.setter
    def OperationHandleId(self, OperationHandleId):
        self._OperationHandleId = OperationHandleId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ErrorMessage = params.get("ErrorMessage")
        self._SessionId = params.get("SessionId")
        self._OperationHandleId = params.get("OperationHandleId")
        self._RequestId = params.get("RequestId")


class RuntimeVar(AbstractModel):
    r"""该节点本次实际下发的变量列表

    """

    def __init__(self):
        r"""
        :param _Key: <p>变量key</p>
        :type Key: str
        :param _Value: <p>变量value</p>
        :type Value: str
        :param _Type: <p>变量type</p><p>枚举值：</p><ul><li>system： 系统变量</li><li>constant： 常亮</li><li>global： 全局变量</li></ul>
        :type Type: str
        """
        self._Key = None
        self._Value = None
        self._Type = None

    @property
    def Key(self):
        r"""<p>变量key</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>变量value</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Type(self):
        r"""<p>变量type</p><p>枚举值：</p><ul><li>system： 系统变量</li><li>constant： 常亮</li><li>global： 全局变量</li></ul>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Savepoint(AbstractModel):
    r"""描述Savepoint信息

    """

    def __init__(self):
        r"""
        :param _Id: <p>主键</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: int
        :param _VersionId: <p>版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionId: int
        :param _Status: <p>状态 1: Active; 2: Expired; 3: InProgress; 4: Failed; 5: Timeout</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _CreateTime: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: int
        :param _UpdateTime: <p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: int
        :param _Path: <p>路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Path: str
        :param _Size: <p>大小</p><p>单位：Byte</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Size: int
        :param _RecordType: <p>快照类型 1: savepoint；2: checkpoint；3: cancelWithSavepoint</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RecordType: int
        :param _JobRuntimeId: <p>运行作业实例的顺序 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobRuntimeId: int
        :param _Description: <p>描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _Timeout: <p>固定超时时间</p><p>单位：毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Timeout: int
        :param _SerialId: <p>快照 serialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SerialId: str
        :param _TimeConsuming: <p>耗时</p><p>单位：毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TimeConsuming: int
        :param _PathStatus: <p>快照路径状态 1：可用；2：不可用；</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PathStatus: int
        :param _FlinkVersion: <p>Flink版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FlinkVersion: str
        :param _IsIncremental: <p>CheckPoint是否增量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsIncremental: str
        :param _CheckpointSize: <p>checkpoint 大小</p><p>单位：Byte</p>
        :type CheckpointSize: int
        """
        self._Id = None
        self._VersionId = None
        self._Status = None
        self._CreateTime = None
        self._UpdateTime = None
        self._Path = None
        self._Size = None
        self._RecordType = None
        self._JobRuntimeId = None
        self._Description = None
        self._Timeout = None
        self._SerialId = None
        self._TimeConsuming = None
        self._PathStatus = None
        self._FlinkVersion = None
        self._IsIncremental = None
        self._CheckpointSize = None

    @property
    def Id(self):
        r"""<p>主键</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def VersionId(self):
        r"""<p>版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Status(self):
        r"""<p>状态 1: Active; 2: Expired; 3: InProgress; 4: Failed; 5: Timeout</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreateTime(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Path(self):
        r"""<p>路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path

    @property
    def Size(self):
        r"""<p>大小</p><p>单位：Byte</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Size

    @Size.setter
    def Size(self, Size):
        self._Size = Size

    @property
    def RecordType(self):
        r"""<p>快照类型 1: savepoint；2: checkpoint；3: cancelWithSavepoint</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RecordType

    @RecordType.setter
    def RecordType(self, RecordType):
        self._RecordType = RecordType

    @property
    def JobRuntimeId(self):
        r"""<p>运行作业实例的顺序 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._JobRuntimeId

    @JobRuntimeId.setter
    def JobRuntimeId(self, JobRuntimeId):
        self._JobRuntimeId = JobRuntimeId

    @property
    def Description(self):
        r"""<p>描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Timeout(self):
        r"""<p>固定超时时间</p><p>单位：毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Timeout

    @Timeout.setter
    def Timeout(self, Timeout):
        self._Timeout = Timeout

    @property
    def SerialId(self):
        r"""<p>快照 serialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def TimeConsuming(self):
        r"""<p>耗时</p><p>单位：毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TimeConsuming

    @TimeConsuming.setter
    def TimeConsuming(self, TimeConsuming):
        self._TimeConsuming = TimeConsuming

    @property
    def PathStatus(self):
        r"""<p>快照路径状态 1：可用；2：不可用；</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._PathStatus

    @PathStatus.setter
    def PathStatus(self, PathStatus):
        self._PathStatus = PathStatus

    @property
    def FlinkVersion(self):
        r"""<p>Flink版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def IsIncremental(self):
        r"""<p>CheckPoint是否增量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IsIncremental

    @IsIncremental.setter
    def IsIncremental(self, IsIncremental):
        self._IsIncremental = IsIncremental

    @property
    def CheckpointSize(self):
        r"""<p>checkpoint 大小</p><p>单位：Byte</p>
        :rtype: int
        """
        return self._CheckpointSize

    @CheckpointSize.setter
    def CheckpointSize(self, CheckpointSize):
        self._CheckpointSize = CheckpointSize


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._VersionId = params.get("VersionId")
        self._Status = params.get("Status")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._Path = params.get("Path")
        self._Size = params.get("Size")
        self._RecordType = params.get("RecordType")
        self._JobRuntimeId = params.get("JobRuntimeId")
        self._Description = params.get("Description")
        self._Timeout = params.get("Timeout")
        self._SerialId = params.get("SerialId")
        self._TimeConsuming = params.get("TimeConsuming")
        self._PathStatus = params.get("PathStatus")
        self._FlinkVersion = params.get("FlinkVersion")
        self._IsIncremental = params.get("IsIncremental")
        self._CheckpointSize = params.get("CheckpointSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ScaleOceanusClusterRequest(AbstractModel):
    r"""ScaleOceanusCluster请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterId: <p>集群ID</p>
        :type ClusterId: str
        :param _NewCU: <p>集群的目标CU，需大于12CU，并且集群CU需要满足 12 + 7*n (n&gt;=0)</p>
        :type NewCU: int
        :param _ScaleMode: <p>扩容集群或者缩容集群</p><p>枚举值：</p><ul><li>ScaleDown： 缩容集群</li><li>ScaleUp： 扩容集群</li></ul><p>默认值：ScaleUp</p>
        :type ScaleMode: str
        """
        self._ClusterId = None
        self._NewCU = None
        self._ScaleMode = None

    @property
    def ClusterId(self):
        r"""<p>集群ID</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def NewCU(self):
        r"""<p>集群的目标CU，需大于12CU，并且集群CU需要满足 12 + 7*n (n&gt;=0)</p>
        :rtype: int
        """
        return self._NewCU

    @NewCU.setter
    def NewCU(self, NewCU):
        self._NewCU = NewCU

    @property
    def ScaleMode(self):
        r"""<p>扩容集群或者缩容集群</p><p>枚举值：</p><ul><li>ScaleDown： 缩容集群</li><li>ScaleUp： 扩容集群</li></ul><p>默认值：ScaleUp</p>
        :rtype: str
        """
        return self._ScaleMode

    @ScaleMode.setter
    def ScaleMode(self, ScaleMode):
        self._ScaleMode = ScaleMode


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        self._NewCU = params.get("NewCU")
        self._ScaleMode = params.get("ScaleMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ScaleOceanusClusterResponse(AbstractModel):
    r"""ScaleOceanusCluster返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskExecResult: <p>参数值success代表操作执行成功</p>
        :type TaskExecResult: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskExecResult = None
        self._RequestId = None

    @property
    def TaskExecResult(self):
        r"""<p>参数值success代表操作执行成功</p>
        :rtype: str
        """
        return self._TaskExecResult

    @TaskExecResult.setter
    def TaskExecResult(self, TaskExecResult):
        self._TaskExecResult = TaskExecResult

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TaskExecResult = params.get("TaskExecResult")
        self._RequestId = params.get("RequestId")


class SessionClusterRefItem(AbstractModel):
    r"""session集群引用资源信息

    """

    def __init__(self):
        r"""
        :param _WorkspaceId: 空间唯一标识
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkspaceId: str
        :param _ResourceId: 资源唯一标识
注意：此字段可能返回 null，表示取不到有效值。
        :type ResourceId: str
        :param _Version: 版本号
注意：此字段可能返回 null，表示取不到有效值。
        :type Version: int
        :param _Type: 引用类型，0:用户资源
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: int
        """
        self._WorkspaceId = None
        self._ResourceId = None
        self._Version = None
        self._Type = None

    @property
    def WorkspaceId(self):
        r"""空间唯一标识
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WorkspaceId

    @WorkspaceId.setter
    def WorkspaceId(self, WorkspaceId):
        self._WorkspaceId = WorkspaceId

    @property
    def ResourceId(self):
        r"""资源唯一标识
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Version(self):
        r"""版本号
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def Type(self):
        r"""引用类型，0:用户资源
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._WorkspaceId = params.get("WorkspaceId")
        self._ResourceId = params.get("ResourceId")
        self._Version = params.get("Version")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Setats(AbstractModel):
    r"""setats类型

    """

    def __init__(self):
        r"""
        :param _SetatsSerialId: <p>setats serialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SetatsSerialId: str
        :param _Status: <p>1  // 停止<br>2  // 运行中<br>3  // 初始化中<br>4  // 扩容中<br>5  // Warehoouse未配置<br>6  // Warehoouse配置中<br>7  // 重启中<br>-2 // 已删除(集群被销毁时更新为此状态)</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _Warehouse: <p>setats warehouse</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Warehouse: :class:`tencentcloud.oceanus.v20190422.models.Warehouse`
        :param _MasterInfo: <p>setats master 机器规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MasterInfo: :class:`tencentcloud.oceanus.v20190422.models.SetatsCvmInfo`
        :param _WorkerInfo: <p>setats worker规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WorkerInfo: :class:`tencentcloud.oceanus.v20190422.models.SetatsCvmInfo`
        :param _Tags: <p>标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of Tag
        :param _AutoRenewFlag: <p>自动续费</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AutoRenewFlag: int
        :param _ExpireTime: <p>过期时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpireTime: str
        :param _SecondsUntilExpiry: <p>过期时间 秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SecondsUntilExpiry: str
        :param _CreateTime: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _ManagerUrl: <p>manager url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ManagerUrl: str
        :param _IsolatedTime: <p>隔离时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsolatedTime: str
        :param _OwnerClusterGroupSerialId: <p>Setats集群自己的id</p>
        :type OwnerClusterGroupSerialId: str
        :param _Type: <p>setats 集群类型</p>
        :type Type: int
        :param _SetatsUiUrl: <p>Setats UI url</p>
        :type SetatsUiUrl: str
        :param _ImageVersion: <p>setats镜像版本</p>
        :type ImageVersion: str
        :param _WebUIType: <p>类型：0 公网，1 内网</p><p>枚举值：</p><ul><li>0： 公网</li><li>1： 内网</li></ul><p>默认值：0</p>
        :type WebUIType: int
        :param _Name: <p>Setats集群名字</p>
        :type Name: str
        :param _Remark: <p>Setats集群描述</p>
        :type Remark: str
        :param _IsolationPolicyVersion: <p>集群隔离时间，0为7天，1为15天</p>
        :type IsolationPolicyVersion: int
        :param _SecurityGroupIds: <p>安全组信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SecurityGroupIds: list of str
        :param _CCNs: <p>网络信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CCNs: list of CCN
        :param _ClusterGroupSerialId: <p>挂靠的宿主集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ClusterGroupSerialId: str
        """
        self._SetatsSerialId = None
        self._Status = None
        self._Warehouse = None
        self._MasterInfo = None
        self._WorkerInfo = None
        self._Tags = None
        self._AutoRenewFlag = None
        self._ExpireTime = None
        self._SecondsUntilExpiry = None
        self._CreateTime = None
        self._ManagerUrl = None
        self._IsolatedTime = None
        self._OwnerClusterGroupSerialId = None
        self._Type = None
        self._SetatsUiUrl = None
        self._ImageVersion = None
        self._WebUIType = None
        self._Name = None
        self._Remark = None
        self._IsolationPolicyVersion = None
        self._SecurityGroupIds = None
        self._CCNs = None
        self._ClusterGroupSerialId = None

    @property
    def SetatsSerialId(self):
        r"""<p>setats serialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SetatsSerialId

    @SetatsSerialId.setter
    def SetatsSerialId(self, SetatsSerialId):
        self._SetatsSerialId = SetatsSerialId

    @property
    def Status(self):
        r"""<p>1  // 停止<br>2  // 运行中<br>3  // 初始化中<br>4  // 扩容中<br>5  // Warehoouse未配置<br>6  // Warehoouse配置中<br>7  // 重启中<br>-2 // 已删除(集群被销毁时更新为此状态)</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Warehouse(self):
        r"""<p>setats warehouse</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.Warehouse`
        """
        return self._Warehouse

    @Warehouse.setter
    def Warehouse(self, Warehouse):
        self._Warehouse = Warehouse

    @property
    def MasterInfo(self):
        r"""<p>setats master 机器规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.SetatsCvmInfo`
        """
        return self._MasterInfo

    @MasterInfo.setter
    def MasterInfo(self, MasterInfo):
        self._MasterInfo = MasterInfo

    @property
    def WorkerInfo(self):
        r"""<p>setats worker规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.SetatsCvmInfo`
        """
        return self._WorkerInfo

    @WorkerInfo.setter
    def WorkerInfo(self, WorkerInfo):
        self._WorkerInfo = WorkerInfo

    @property
    def Tags(self):
        r"""<p>标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def AutoRenewFlag(self):
        r"""<p>自动续费</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AutoRenewFlag

    @AutoRenewFlag.setter
    def AutoRenewFlag(self, AutoRenewFlag):
        self._AutoRenewFlag = AutoRenewFlag

    @property
    def ExpireTime(self):
        r"""<p>过期时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def SecondsUntilExpiry(self):
        r"""<p>过期时间 秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SecondsUntilExpiry

    @SecondsUntilExpiry.setter
    def SecondsUntilExpiry(self, SecondsUntilExpiry):
        self._SecondsUntilExpiry = SecondsUntilExpiry

    @property
    def CreateTime(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def ManagerUrl(self):
        r"""<p>manager url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ManagerUrl

    @ManagerUrl.setter
    def ManagerUrl(self, ManagerUrl):
        self._ManagerUrl = ManagerUrl

    @property
    def IsolatedTime(self):
        r"""<p>隔离时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IsolatedTime

    @IsolatedTime.setter
    def IsolatedTime(self, IsolatedTime):
        self._IsolatedTime = IsolatedTime

    @property
    def OwnerClusterGroupSerialId(self):
        r"""<p>Setats集群自己的id</p>
        :rtype: str
        """
        return self._OwnerClusterGroupSerialId

    @OwnerClusterGroupSerialId.setter
    def OwnerClusterGroupSerialId(self, OwnerClusterGroupSerialId):
        self._OwnerClusterGroupSerialId = OwnerClusterGroupSerialId

    @property
    def Type(self):
        r"""<p>setats 集群类型</p>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def SetatsUiUrl(self):
        r"""<p>Setats UI url</p>
        :rtype: str
        """
        return self._SetatsUiUrl

    @SetatsUiUrl.setter
    def SetatsUiUrl(self, SetatsUiUrl):
        self._SetatsUiUrl = SetatsUiUrl

    @property
    def ImageVersion(self):
        r"""<p>setats镜像版本</p>
        :rtype: str
        """
        return self._ImageVersion

    @ImageVersion.setter
    def ImageVersion(self, ImageVersion):
        self._ImageVersion = ImageVersion

    @property
    def WebUIType(self):
        r"""<p>类型：0 公网，1 内网</p><p>枚举值：</p><ul><li>0： 公网</li><li>1： 内网</li></ul><p>默认值：0</p>
        :rtype: int
        """
        return self._WebUIType

    @WebUIType.setter
    def WebUIType(self, WebUIType):
        self._WebUIType = WebUIType

    @property
    def Name(self):
        r"""<p>Setats集群名字</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Remark(self):
        r"""<p>Setats集群描述</p>
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def IsolationPolicyVersion(self):
        r"""<p>集群隔离时间，0为7天，1为15天</p>
        :rtype: int
        """
        return self._IsolationPolicyVersion

    @IsolationPolicyVersion.setter
    def IsolationPolicyVersion(self, IsolationPolicyVersion):
        self._IsolationPolicyVersion = IsolationPolicyVersion

    @property
    def SecurityGroupIds(self):
        r"""<p>安全组信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._SecurityGroupIds

    @SecurityGroupIds.setter
    def SecurityGroupIds(self, SecurityGroupIds):
        self._SecurityGroupIds = SecurityGroupIds

    @property
    def CCNs(self):
        r"""<p>网络信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CCN
        """
        return self._CCNs

    @CCNs.setter
    def CCNs(self, CCNs):
        self._CCNs = CCNs

    @property
    def ClusterGroupSerialId(self):
        r"""<p>挂靠的宿主集群</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ClusterGroupSerialId

    @ClusterGroupSerialId.setter
    def ClusterGroupSerialId(self, ClusterGroupSerialId):
        self._ClusterGroupSerialId = ClusterGroupSerialId


    def _deserialize(self, params):
        self._SetatsSerialId = params.get("SetatsSerialId")
        self._Status = params.get("Status")
        if params.get("Warehouse") is not None:
            self._Warehouse = Warehouse()
            self._Warehouse._deserialize(params.get("Warehouse"))
        if params.get("MasterInfo") is not None:
            self._MasterInfo = SetatsCvmInfo()
            self._MasterInfo._deserialize(params.get("MasterInfo"))
        if params.get("WorkerInfo") is not None:
            self._WorkerInfo = SetatsCvmInfo()
            self._WorkerInfo._deserialize(params.get("WorkerInfo"))
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._AutoRenewFlag = params.get("AutoRenewFlag")
        self._ExpireTime = params.get("ExpireTime")
        self._SecondsUntilExpiry = params.get("SecondsUntilExpiry")
        self._CreateTime = params.get("CreateTime")
        self._ManagerUrl = params.get("ManagerUrl")
        self._IsolatedTime = params.get("IsolatedTime")
        self._OwnerClusterGroupSerialId = params.get("OwnerClusterGroupSerialId")
        self._Type = params.get("Type")
        self._SetatsUiUrl = params.get("SetatsUiUrl")
        self._ImageVersion = params.get("ImageVersion")
        self._WebUIType = params.get("WebUIType")
        self._Name = params.get("Name")
        self._Remark = params.get("Remark")
        self._IsolationPolicyVersion = params.get("IsolationPolicyVersion")
        self._SecurityGroupIds = params.get("SecurityGroupIds")
        if params.get("CCNs") is not None:
            self._CCNs = []
            for item in params.get("CCNs"):
                obj = CCN()
                obj._deserialize(item)
                self._CCNs.append(obj)
        self._ClusterGroupSerialId = params.get("ClusterGroupSerialId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SetatsCvmInfo(AbstractModel):
    r"""setats 机器规格

    """

    def __init__(self):
        r"""
        :param _Cpu: setats机器cpu
注意：此字段可能返回 null，表示取不到有效值。
        :type Cpu: float
        :param _Mem: setats机器内存
注意：此字段可能返回 null，表示取不到有效值。
        :type Mem: float
        :param _DefaultParallelism: setats worker 并行度
注意：此字段可能返回 null，表示取不到有效值。
        :type DefaultParallelism: int
        :param _Disk: setats 机器磁盘
注意：此字段可能返回 null，表示取不到有效值。
        :type Disk: :class:`tencentcloud.oceanus.v20190422.models.SetatsDisk`
        """
        self._Cpu = None
        self._Mem = None
        self._DefaultParallelism = None
        self._Disk = None

    @property
    def Cpu(self):
        r"""setats机器cpu
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Mem(self):
        r"""setats机器内存
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Mem

    @Mem.setter
    def Mem(self, Mem):
        self._Mem = Mem

    @property
    def DefaultParallelism(self):
        r"""setats worker 并行度
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DefaultParallelism

    @DefaultParallelism.setter
    def DefaultParallelism(self, DefaultParallelism):
        self._DefaultParallelism = DefaultParallelism

    @property
    def Disk(self):
        r"""setats 机器磁盘
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.SetatsDisk`
        """
        return self._Disk

    @Disk.setter
    def Disk(self, Disk):
        self._Disk = Disk


    def _deserialize(self, params):
        self._Cpu = params.get("Cpu")
        self._Mem = params.get("Mem")
        self._DefaultParallelism = params.get("DefaultParallelism")
        if params.get("Disk") is not None:
            self._Disk = SetatsDisk()
            self._Disk._deserialize(params.get("Disk"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SetatsDisk(AbstractModel):
    r"""setats disk

    """

    def __init__(self):
        r"""
        :param _DiskType: <p>磁盘类型<br>CLOUD_BSSD<br>CLOUD_SSD<br>CLOUD_HSSD<br>CLOUD_PREMIUM</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskType: str
        :param _DiskSize: <p>磁盘大小</p><p>单位：GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskSize: int
        """
        self._DiskType = None
        self._DiskSize = None

    @property
    def DiskType(self):
        r"""<p>磁盘类型<br>CLOUD_BSSD<br>CLOUD_SSD<br>CLOUD_HSSD<br>CLOUD_PREMIUM</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def DiskSize(self):
        r"""<p>磁盘大小</p><p>单位：GB</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize


    def _deserialize(self, params):
        self._DiskType = params.get("DiskType")
        self._DiskSize = params.get("DiskSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SlaveVpcDescriptions(AbstractModel):
    r"""多可用区VPC

    """

    def __init__(self):
        r"""
        :param _VpcId: <p>私有网络ID</p>
        :type VpcId: str
        :param _SubnetId: <p>子网ID</p>
        :type SubnetId: str
        :param _AppId: <p>用户AppId</p>
        :type AppId: int
        :param _OwnerUin: <p>用户UIN</p>
        :type OwnerUin: str
        """
        self._VpcId = None
        self._SubnetId = None
        self._AppId = None
        self._OwnerUin = None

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
    def AppId(self):
        r"""<p>用户AppId</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def OwnerUin(self):
        r"""<p>用户UIN</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._AppId = params.get("AppId")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SlaveZone(AbstractModel):
    r"""多可用区支持备区域

    """

    def __init__(self):
        r"""
        :param _VpcId: vpc
注意：此字段可能返回 null，表示取不到有效值。
        :type VpcId: str
        :param _SubnetId: 子网
注意：此字段可能返回 null，表示取不到有效值。
        :type SubnetId: str
        :param _Zone: 区
注意：此字段可能返回 null，表示取不到有效值。
        :type Zone: str
        """
        self._VpcId = None
        self._SubnetId = None
        self._Zone = None

    @property
    def VpcId(self):
        r"""vpc
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""子网
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def Zone(self):
        r"""区
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._Zone = params.get("Zone")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SlotSharingGroup(AbstractModel):
    r"""SlotSharingGroup 描述

    """

    def __init__(self):
        r"""
        :param _Name: SlotSharingGroup的名字
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Spec: SlotSharingGroup的规格
注意：此字段可能返回 null，表示取不到有效值。
        :type Spec: :class:`tencentcloud.oceanus.v20190422.models.SlotSharingGroupSpec`
        :param _Description: SlotSharingGroup的描述
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _Configuration: SlotSharingGroup的配置
注意：此字段可能返回 null，表示取不到有效值。
        :type Configuration: list of Property
        """
        self._Name = None
        self._Spec = None
        self._Description = None
        self._Configuration = None

    @property
    def Name(self):
        r"""SlotSharingGroup的名字
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Spec(self):
        r"""SlotSharingGroup的规格
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.oceanus.v20190422.models.SlotSharingGroupSpec`
        """
        return self._Spec

    @Spec.setter
    def Spec(self, Spec):
        self._Spec = Spec

    @property
    def Description(self):
        r"""SlotSharingGroup的描述
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Configuration(self):
        r"""SlotSharingGroup的配置
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Property
        """
        return self._Configuration

    @Configuration.setter
    def Configuration(self, Configuration):
        self._Configuration = Configuration


    def _deserialize(self, params):
        self._Name = params.get("Name")
        if params.get("Spec") is not None:
            self._Spec = SlotSharingGroupSpec()
            self._Spec._deserialize(params.get("Spec"))
        self._Description = params.get("Description")
        if params.get("Configuration") is not None:
            self._Configuration = []
            for item in params.get("Configuration"):
                obj = Property()
                obj._deserialize(item)
                self._Configuration.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SlotSharingGroupSpec(AbstractModel):
    r"""SlotSharingGroup的规格描述

    """

    def __init__(self):
        r"""
        :param _CPU: 适用的cpu
注意：此字段可能返回 null，表示取不到有效值。
        :type CPU: float
        :param _HeapMemory: 默认为b, 支持单位有 b, kb, mb, gb
注意：此字段可能返回 null，表示取不到有效值。
        :type HeapMemory: str
        :param _OffHeapMemory: 默认为b, 支持单位有 b, kb, mb, gb
注意：此字段可能返回 null，表示取不到有效值。
        :type OffHeapMemory: str
        :param _ManagedMemory: 默认为b, 支持单位有 b, kb, mb, gb
注意：此字段可能返回 null，表示取不到有效值。
        :type ManagedMemory: str
        """
        self._CPU = None
        self._HeapMemory = None
        self._OffHeapMemory = None
        self._ManagedMemory = None

    @property
    def CPU(self):
        r"""适用的cpu
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._CPU

    @CPU.setter
    def CPU(self, CPU):
        self._CPU = CPU

    @property
    def HeapMemory(self):
        r"""默认为b, 支持单位有 b, kb, mb, gb
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._HeapMemory

    @HeapMemory.setter
    def HeapMemory(self, HeapMemory):
        self._HeapMemory = HeapMemory

    @property
    def OffHeapMemory(self):
        r"""默认为b, 支持单位有 b, kb, mb, gb
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._OffHeapMemory

    @OffHeapMemory.setter
    def OffHeapMemory(self, OffHeapMemory):
        self._OffHeapMemory = OffHeapMemory

    @property
    def ManagedMemory(self):
        r"""默认为b, 支持单位有 b, kb, mb, gb
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ManagedMemory

    @ManagedMemory.setter
    def ManagedMemory(self, ManagedMemory):
        self._ManagedMemory = ManagedMemory


    def _deserialize(self, params):
        self._CPU = params.get("CPU")
        self._HeapMemory = params.get("HeapMemory")
        self._OffHeapMemory = params.get("OffHeapMemory")
        self._ManagedMemory = params.get("ManagedMemory")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SqlGatewayEndpoint(AbstractModel):
    r"""对外接口访问信息

    """

    def __init__(self):
        r"""
        :param _Type: <p>类型</p><p>枚举值：</p><ul><li>rest： rest</li><li>hiveserver2： hiveserver2</li><li>pg： pg</li></ul>
        :type Type: str
        :param _Address: <p>地址</p>
        :type Address: str
        :param _Enabled: <p>是否开启</p>
        :type Enabled: bool
        :param _Extra: <p>其他信息</p>
        :type Extra: str
        """
        self._Type = None
        self._Address = None
        self._Enabled = None
        self._Extra = None

    @property
    def Type(self):
        r"""<p>类型</p><p>枚举值：</p><ul><li>rest： rest</li><li>hiveserver2： hiveserver2</li><li>pg： pg</li></ul>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Address(self):
        r"""<p>地址</p>
        :rtype: str
        """
        return self._Address

    @Address.setter
    def Address(self, Address):
        self._Address = Address

    @property
    def Enabled(self):
        r"""<p>是否开启</p>
        :rtype: bool
        """
        return self._Enabled

    @Enabled.setter
    def Enabled(self, Enabled):
        self._Enabled = Enabled

    @property
    def Extra(self):
        r"""<p>其他信息</p>
        :rtype: str
        """
        return self._Extra

    @Extra.setter
    def Extra(self, Extra):
        self._Extra = Extra


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Address = params.get("Address")
        self._Enabled = params.get("Enabled")
        self._Extra = params.get("Extra")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SqlGatewayItem(AbstractModel):
    r"""SqlGateway配置信息

    """

    def __init__(self):
        r"""
        :param _SerialId: <p>唯一标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SerialId: str
        :param _FlinkVersion: <p>Flink内核版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FlinkVersion: str
        :param _Status: <p>状态，1.停止 2. 开启中 3. 开启 4. 开启失败 5. 停止中</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _CreatorUin: <p>创建人</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorUin: str
        :param _ResourceRefs: <p>引用资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResourceRefs: list of GatewayRefItem
        :param _CuSpec: <p>Cu规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CuSpec: float
        :param _CreateTime: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdateTime: str
        :param _Properties: <p>配置参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Properties: list of Property
        :param _Cpu: <p>Cpu</p>
        :type Cpu: float
        :param _Mem: <p>Mem</p>
        :type Mem: float
        :param _JdkVersion: <p>jdk版本</p>
        :type JdkVersion: str
        :param _SessionClusterId: <p>session id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionClusterId: str
        :param _PgUser: <p>pg用户名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PgUser: str
        :param _Endpoints: <p>协议</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Endpoints: list of SqlGatewayEndpoint
        """
        self._SerialId = None
        self._FlinkVersion = None
        self._Status = None
        self._CreatorUin = None
        self._ResourceRefs = None
        self._CuSpec = None
        self._CreateTime = None
        self._UpdateTime = None
        self._Properties = None
        self._Cpu = None
        self._Mem = None
        self._JdkVersion = None
        self._SessionClusterId = None
        self._PgUser = None
        self._Endpoints = None

    @property
    def SerialId(self):
        r"""<p>唯一标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def FlinkVersion(self):
        r"""<p>Flink内核版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FlinkVersion

    @FlinkVersion.setter
    def FlinkVersion(self, FlinkVersion):
        self._FlinkVersion = FlinkVersion

    @property
    def Status(self):
        r"""<p>状态，1.停止 2. 开启中 3. 开启 4. 开启失败 5. 停止中</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreatorUin(self):
        r"""<p>创建人</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def ResourceRefs(self):
        r"""<p>引用资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of GatewayRefItem
        """
        return self._ResourceRefs

    @ResourceRefs.setter
    def ResourceRefs(self, ResourceRefs):
        self._ResourceRefs = ResourceRefs

    @property
    def CuSpec(self):
        r"""<p>Cu规格</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._CuSpec

    @CuSpec.setter
    def CuSpec(self, CuSpec):
        self._CuSpec = CuSpec

    @property
    def CreateTime(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Properties(self):
        r"""<p>配置参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Property
        """
        return self._Properties

    @Properties.setter
    def Properties(self, Properties):
        self._Properties = Properties

    @property
    def Cpu(self):
        r"""<p>Cpu</p>
        :rtype: float
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Mem(self):
        r"""<p>Mem</p>
        :rtype: float
        """
        return self._Mem

    @Mem.setter
    def Mem(self, Mem):
        self._Mem = Mem

    @property
    def JdkVersion(self):
        r"""<p>jdk版本</p>
        :rtype: str
        """
        return self._JdkVersion

    @JdkVersion.setter
    def JdkVersion(self, JdkVersion):
        self._JdkVersion = JdkVersion

    @property
    def SessionClusterId(self):
        r"""<p>session id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SessionClusterId

    @SessionClusterId.setter
    def SessionClusterId(self, SessionClusterId):
        self._SessionClusterId = SessionClusterId

    @property
    def PgUser(self):
        r"""<p>pg用户名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PgUser

    @PgUser.setter
    def PgUser(self, PgUser):
        self._PgUser = PgUser

    @property
    def Endpoints(self):
        r"""<p>协议</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SqlGatewayEndpoint
        """
        return self._Endpoints

    @Endpoints.setter
    def Endpoints(self, Endpoints):
        self._Endpoints = Endpoints


    def _deserialize(self, params):
        self._SerialId = params.get("SerialId")
        self._FlinkVersion = params.get("FlinkVersion")
        self._Status = params.get("Status")
        self._CreatorUin = params.get("CreatorUin")
        if params.get("ResourceRefs") is not None:
            self._ResourceRefs = []
            for item in params.get("ResourceRefs"):
                obj = GatewayRefItem()
                obj._deserialize(item)
                self._ResourceRefs.append(obj)
        self._CuSpec = params.get("CuSpec")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        if params.get("Properties") is not None:
            self._Properties = []
            for item in params.get("Properties"):
                obj = Property()
                obj._deserialize(item)
                self._Properties.append(obj)
        self._Cpu = params.get("Cpu")
        self._Mem = params.get("Mem")
        self._JdkVersion = params.get("JdkVersion")
        self._SessionClusterId = params.get("SessionClusterId")
        self._PgUser = params.get("PgUser")
        if params.get("Endpoints") is not None:
            self._Endpoints = []
            for item in params.get("Endpoints"):
                obj = SqlGatewayEndpoint()
                obj._deserialize(item)
                self._Endpoints.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StatementResult(AbstractModel):
    r"""Sql Gateway 返回Result结构类型

    """

    def __init__(self):
        r"""
        :param _Columns: 返回结果列
注意：此字段可能返回 null，表示取不到有效值。
        :type Columns: list of ResultColumn
        :param _RowFormat: 格式
注意：此字段可能返回 null，表示取不到有效值。
        :type RowFormat: str
        :param _Data: 结果值
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of ResultData
        """
        self._Columns = None
        self._RowFormat = None
        self._Data = None

    @property
    def Columns(self):
        r"""返回结果列
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ResultColumn
        """
        return self._Columns

    @Columns.setter
    def Columns(self, Columns):
        self._Columns = Columns

    @property
    def RowFormat(self):
        r"""格式
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RowFormat

    @RowFormat.setter
    def RowFormat(self, RowFormat):
        self._RowFormat = RowFormat

    @property
    def Data(self):
        r"""结果值
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ResultData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data


    def _deserialize(self, params):
        if params.get("Columns") is not None:
            self._Columns = []
            for item in params.get("Columns"):
                obj = ResultColumn()
                obj._deserialize(item)
                self._Columns.append(obj)
        self._RowFormat = params.get("RowFormat")
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = ResultData()
                obj._deserialize(item)
                self._Data.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StopJobDescription(AbstractModel):
    r"""停止作业的描述信息

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业Id</p>
        :type JobId: str
        :param _StopType: <p>停止类型，1 停止 2 暂停</p>
        :type StopType: int
        :param _JobInstanceSerialId: <p>实例id</p>
        :type JobInstanceSerialId: str
        """
        self._JobId = None
        self._StopType = None
        self._JobInstanceSerialId = None

    @property
    def JobId(self):
        r"""<p>作业Id</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def StopType(self):
        r"""<p>停止类型，1 停止 2 暂停</p>
        :rtype: int
        """
        return self._StopType

    @StopType.setter
    def StopType(self, StopType):
        self._StopType = StopType

    @property
    def JobInstanceSerialId(self):
        r"""<p>实例id</p>
        :rtype: str
        """
        return self._JobInstanceSerialId

    @JobInstanceSerialId.setter
    def JobInstanceSerialId(self, JobInstanceSerialId):
        self._JobInstanceSerialId = JobInstanceSerialId


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._StopType = params.get("StopType")
        self._JobInstanceSerialId = params.get("JobInstanceSerialId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StopJobsRequest(AbstractModel):
    r"""StopJobs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _StopJobDescriptions: 批量停止作业的描述信息
        :type StopJobDescriptions: list of StopJobDescription
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        """
        self._StopJobDescriptions = None
        self._WorkSpaceId = None

    @property
    def StopJobDescriptions(self):
        r"""批量停止作业的描述信息
        :rtype: list of StopJobDescription
        """
        return self._StopJobDescriptions

    @StopJobDescriptions.setter
    def StopJobDescriptions(self, StopJobDescriptions):
        self._StopJobDescriptions = StopJobDescriptions

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        if params.get("StopJobDescriptions") is not None:
            self._StopJobDescriptions = []
            for item in params.get("StopJobDescriptions"):
                obj = StopJobDescription()
                obj._deserialize(item)
                self._StopJobDescriptions.append(obj)
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class StopJobsResponse(AbstractModel):
    r"""StopJobs返回参数结构体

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


class SubEks(AbstractModel):
    r"""混合计费

    """

    def __init__(self):
        r"""
        :param _SerialId: 集群id
注意：此字段可能返回 null，表示取不到有效值。
        :type SerialId: str
        :param _CuNum: cu数
注意：此字段可能返回 null，表示取不到有效值。
        :type CuNum: int
        :param _Status: 状态
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _StatusDesc: 状态描述
注意：此字段可能返回 null，表示取不到有效值。
        :type StatusDesc: str
        :param _RunningCu: 运行cu
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningCu: float
        :param _TotalCpu: 总的CPU
        :type TotalCpu: float
        :param _TotalMem: 总的内存
        :type TotalMem: float
        :param _RunningCpu: 运行的CPU
        :type RunningCpu: float
        :param _RunningMem: 运行的内存
        :type RunningMem: float
        """
        self._SerialId = None
        self._CuNum = None
        self._Status = None
        self._StatusDesc = None
        self._RunningCu = None
        self._TotalCpu = None
        self._TotalMem = None
        self._RunningCpu = None
        self._RunningMem = None

    @property
    def SerialId(self):
        r"""集群id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def CuNum(self):
        r"""cu数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._CuNum

    @CuNum.setter
    def CuNum(self, CuNum):
        self._CuNum = CuNum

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
    def StatusDesc(self):
        r"""状态描述
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StatusDesc

    @StatusDesc.setter
    def StatusDesc(self, StatusDesc):
        self._StatusDesc = StatusDesc

    @property
    def RunningCu(self):
        r"""运行cu
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._RunningCu

    @RunningCu.setter
    def RunningCu(self, RunningCu):
        self._RunningCu = RunningCu

    @property
    def TotalCpu(self):
        r"""总的CPU
        :rtype: float
        """
        return self._TotalCpu

    @TotalCpu.setter
    def TotalCpu(self, TotalCpu):
        self._TotalCpu = TotalCpu

    @property
    def TotalMem(self):
        r"""总的内存
        :rtype: float
        """
        return self._TotalMem

    @TotalMem.setter
    def TotalMem(self, TotalMem):
        self._TotalMem = TotalMem

    @property
    def RunningCpu(self):
        r"""运行的CPU
        :rtype: float
        """
        return self._RunningCpu

    @RunningCpu.setter
    def RunningCpu(self, RunningCpu):
        self._RunningCpu = RunningCpu

    @property
    def RunningMem(self):
        r"""运行的内存
        :rtype: float
        """
        return self._RunningMem

    @RunningMem.setter
    def RunningMem(self, RunningMem):
        self._RunningMem = RunningMem


    def _deserialize(self, params):
        self._SerialId = params.get("SerialId")
        self._CuNum = params.get("CuNum")
        self._Status = params.get("Status")
        self._StatusDesc = params.get("StatusDesc")
        self._RunningCu = params.get("RunningCu")
        self._TotalCpu = params.get("TotalCpu")
        self._TotalMem = params.get("TotalMem")
        self._RunningCpu = params.get("RunningCpu")
        self._RunningMem = params.get("RunningMem")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SubFolderInfo(AbstractModel):
    r"""子目录信息

    """

    def __init__(self):
        r"""
        :param _FolderId: folder id
        :type FolderId: str
        :param _FolderName: folder name
        :type FolderName: str
        """
        self._FolderId = None
        self._FolderName = None

    @property
    def FolderId(self):
        r"""folder id
        :rtype: str
        """
        return self._FolderId

    @FolderId.setter
    def FolderId(self, FolderId):
        self._FolderId = FolderId

    @property
    def FolderName(self):
        r"""folder name
        :rtype: str
        """
        return self._FolderName

    @FolderName.setter
    def FolderName(self, FolderName):
        self._FolderName = FolderName


    def _deserialize(self, params):
        self._FolderId = params.get("FolderId")
        self._FolderName = params.get("FolderName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SystemResourceItem(AbstractModel):
    r"""系统资源返回值

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源ID
        :type ResourceId: str
        :param _Name: 资源名称
        :type Name: str
        :param _ResourceType: 资源类型。1 表示 JAR 包，目前只支持该值。
        :type ResourceType: int
        :param _Remark: 资源备注
        :type Remark: str
        :param _Region: 资源所属地域
        :type Region: str
        :param _LatestResourceConfigVersion: 资源的最新版本
        :type LatestResourceConfigVersion: int
        :param _SystemProvide: 1 是系统提供资源 2 用户提供CONNECTOR
        :type SystemProvide: int
        """
        self._ResourceId = None
        self._Name = None
        self._ResourceType = None
        self._Remark = None
        self._Region = None
        self._LatestResourceConfigVersion = None
        self._SystemProvide = None

    @property
    def ResourceId(self):
        r"""资源ID
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Name(self):
        r"""资源名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ResourceType(self):
        r"""资源类型。1 表示 JAR 包，目前只支持该值。
        :rtype: int
        """
        return self._ResourceType

    @ResourceType.setter
    def ResourceType(self, ResourceType):
        self._ResourceType = ResourceType

    @property
    def Remark(self):
        r"""资源备注
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Region(self):
        r"""资源所属地域
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def LatestResourceConfigVersion(self):
        r"""资源的最新版本
        :rtype: int
        """
        return self._LatestResourceConfigVersion

    @LatestResourceConfigVersion.setter
    def LatestResourceConfigVersion(self, LatestResourceConfigVersion):
        self._LatestResourceConfigVersion = LatestResourceConfigVersion

    @property
    def SystemProvide(self):
        r"""1 是系统提供资源 2 用户提供CONNECTOR
        :rtype: int
        """
        return self._SystemProvide

    @SystemProvide.setter
    def SystemProvide(self, SystemProvide):
        self._SystemProvide = SystemProvide


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._Name = params.get("Name")
        self._ResourceType = params.get("ResourceType")
        self._Remark = params.get("Remark")
        self._Region = params.get("Region")
        self._LatestResourceConfigVersion = params.get("LatestResourceConfigVersion")
        self._SystemProvide = params.get("SystemProvide")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Tag(AbstractModel):
    r"""标签

    """

    def __init__(self):
        r"""
        :param _TagKey: 标签键
注意：此字段可能返回 null，表示取不到有效值。
        :type TagKey: str
        :param _TagValue: 标签值
注意：此字段可能返回 null，表示取不到有效值。
        :type TagValue: str
        """
        self._TagKey = None
        self._TagValue = None

    @property
    def TagKey(self):
        r"""标签键
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagValue(self):
        r"""标签值
注意：此字段可能返回 null，表示取不到有效值。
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
        


class TraceModeConfiguration(AbstractModel):
    r"""{
      "Rate": "0.01",  ///如1%转换为0.01
      "Operator":  "1:OUT,2:IN_AND_OUT,3:IN"  ///如1%转换为0.01
    }
    Operator
    算子ID顺序配置，可以对每个算子配置IN、OUT、IN_AND_OUT三个值，分别表示采集输入数据、采集输出数据、同时采集输入和输出数据，配置示例:

    """

    def __init__(self):
        r"""
        :param _Rate: 如1%转换为0.01
注意：此字段可能返回 null，表示取不到有效值。
        :type Rate: str
        :param _Operator: 按照算子ID顺序配置，可以对每个算子配置IN、OUT、IN_AND_OUT三个值，分别表示采集输入数据、采集输出数据、同时采集输入和输出数据
注意：此字段可能返回 null，表示取不到有效值。
        :type Operator: str
        """
        self._Rate = None
        self._Operator = None

    @property
    def Rate(self):
        r"""如1%转换为0.01
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Rate

    @Rate.setter
    def Rate(self, Rate):
        self._Rate = Rate

    @property
    def Operator(self):
        r"""按照算子ID顺序配置，可以对每个算子配置IN、OUT、IN_AND_OUT三个值，分别表示采集输入数据、采集输出数据、同时采集输入和输出数据
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Operator

    @Operator.setter
    def Operator(self, Operator):
        self._Operator = Operator


    def _deserialize(self, params):
        self._Rate = params.get("Rate")
        self._Operator = params.get("Operator")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TreeJobSets(AbstractModel):
    r"""自定义树结构出参作业列表

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业Id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobId: str
        :param _Name: <p>作业名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _JobType: <p>作业类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobType: int
        :param _RunningCu: <p>作业占用资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningCu: float
        :param _Status: <p>作业状态 启动或者停止或者暂停</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _ScalingType: <p>0:代表没开启调优任务，1:开启智能调优，2:代表定时调优</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ScalingType: int
        :param _RunningCpu: <p>RunningCpu</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningCpu: float
        :param _RunningMem: <p>RunningMem</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RunningMem: float
        :param _DecodeSqlCode: <p>sql</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DecodeSqlCode: str
        :param _PublishedJobConfigId: <p>发布版本配置id</p>
        :type PublishedJobConfigId: int
        :param _FolderPath: <p>完整的文件夹路径，仅在平铺模式下返回</p>
        :type FolderPath: str
        """
        self._JobId = None
        self._Name = None
        self._JobType = None
        self._RunningCu = None
        self._Status = None
        self._ScalingType = None
        self._RunningCpu = None
        self._RunningMem = None
        self._DecodeSqlCode = None
        self._PublishedJobConfigId = None
        self._FolderPath = None

    @property
    def JobId(self):
        r"""<p>作业Id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def Name(self):
        r"""<p>作业名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def JobType(self):
        r"""<p>作业类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._JobType

    @JobType.setter
    def JobType(self, JobType):
        self._JobType = JobType

    @property
    def RunningCu(self):
        r"""<p>作业占用资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._RunningCu

    @RunningCu.setter
    def RunningCu(self, RunningCu):
        self._RunningCu = RunningCu

    @property
    def Status(self):
        r"""<p>作业状态 启动或者停止或者暂停</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ScalingType(self):
        r"""<p>0:代表没开启调优任务，1:开启智能调优，2:代表定时调优</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ScalingType

    @ScalingType.setter
    def ScalingType(self, ScalingType):
        self._ScalingType = ScalingType

    @property
    def RunningCpu(self):
        r"""<p>RunningCpu</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._RunningCpu

    @RunningCpu.setter
    def RunningCpu(self, RunningCpu):
        self._RunningCpu = RunningCpu

    @property
    def RunningMem(self):
        r"""<p>RunningMem</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._RunningMem

    @RunningMem.setter
    def RunningMem(self, RunningMem):
        self._RunningMem = RunningMem

    @property
    def DecodeSqlCode(self):
        r"""<p>sql</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DecodeSqlCode

    @DecodeSqlCode.setter
    def DecodeSqlCode(self, DecodeSqlCode):
        self._DecodeSqlCode = DecodeSqlCode

    @property
    def PublishedJobConfigId(self):
        r"""<p>发布版本配置id</p>
        :rtype: int
        """
        return self._PublishedJobConfigId

    @PublishedJobConfigId.setter
    def PublishedJobConfigId(self, PublishedJobConfigId):
        self._PublishedJobConfigId = PublishedJobConfigId

    @property
    def FolderPath(self):
        r"""<p>完整的文件夹路径，仅在平铺模式下返回</p>
        :rtype: str
        """
        return self._FolderPath

    @FolderPath.setter
    def FolderPath(self, FolderPath):
        self._FolderPath = FolderPath


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._Name = params.get("Name")
        self._JobType = params.get("JobType")
        self._RunningCu = params.get("RunningCu")
        self._Status = params.get("Status")
        self._ScalingType = params.get("ScalingType")
        self._RunningCpu = params.get("RunningCpu")
        self._RunningMem = params.get("RunningMem")
        self._DecodeSqlCode = params.get("DecodeSqlCode")
        self._PublishedJobConfigId = params.get("PublishedJobConfigId")
        self._FolderPath = params.get("FolderPath")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TreeResourceItem(AbstractModel):
    r"""树状结构资源对象

    """

    def __init__(self):
        r"""
        :param _ResourceId: 资源ID
        :type ResourceId: str
        :param _Name: 资源名称
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _ResourceType: 资源类型
        :type ResourceType: int
        :param _Remark: 备注
注意：此字段可能返回 null，表示取不到有效值。
        :type Remark: str
        :param _FileName: 文件名
注意：此字段可能返回 null，表示取不到有效值。
        :type FileName: str
        :param _FolderId: 目录ID
注意：此字段可能返回 null，表示取不到有效值。
        :type FolderId: str
        :param _RefJobStatusCountSet: 分状态统计关联作业数
注意：此字段可能返回 null，表示取不到有效值。
        :type RefJobStatusCountSet: list of RefJobStatusCountItem
        """
        self._ResourceId = None
        self._Name = None
        self._ResourceType = None
        self._Remark = None
        self._FileName = None
        self._FolderId = None
        self._RefJobStatusCountSet = None

    @property
    def ResourceId(self):
        r"""资源ID
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Name(self):
        r"""资源名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ResourceType(self):
        r"""资源类型
        :rtype: int
        """
        return self._ResourceType

    @ResourceType.setter
    def ResourceType(self, ResourceType):
        self._ResourceType = ResourceType

    @property
    def Remark(self):
        r"""备注
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def FileName(self):
        r"""文件名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def FolderId(self):
        r"""目录ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FolderId

    @FolderId.setter
    def FolderId(self, FolderId):
        self._FolderId = FolderId

    @property
    def RefJobStatusCountSet(self):
        r"""分状态统计关联作业数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RefJobStatusCountItem
        """
        return self._RefJobStatusCountSet

    @RefJobStatusCountSet.setter
    def RefJobStatusCountSet(self, RefJobStatusCountSet):
        self._RefJobStatusCountSet = RefJobStatusCountSet


    def _deserialize(self, params):
        self._ResourceId = params.get("ResourceId")
        self._Name = params.get("Name")
        self._ResourceType = params.get("ResourceType")
        self._Remark = params.get("Remark")
        self._FileName = params.get("FileName")
        self._FolderId = params.get("FolderId")
        if params.get("RefJobStatusCountSet") is not None:
            self._RefJobStatusCountSet = []
            for item in params.get("RefJobStatusCountSet"):
                obj = RefJobStatusCountItem()
                obj._deserialize(item)
                self._RefJobStatusCountSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TriggerJobSavepointRequest(AbstractModel):
    r"""TriggerJobSavepoint请求参数结构体

    """

    def __init__(self):
        r"""
        :param _JobId: <p>作业 SerialId</p>
        :type JobId: str
        :param _Description: <p>描述</p>
        :type Description: str
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        """
        self._JobId = None
        self._Description = None
        self._WorkSpaceId = None

    @property
    def JobId(self):
        r"""<p>作业 SerialId</p>
        :rtype: str
        """
        return self._JobId

    @JobId.setter
    def JobId(self, JobId):
        self._JobId = JobId

    @property
    def Description(self):
        r"""<p>描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId


    def _deserialize(self, params):
        self._JobId = params.get("JobId")
        self._Description = params.get("Description")
        self._WorkSpaceId = params.get("WorkSpaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TriggerJobSavepointResponse(AbstractModel):
    r"""TriggerJobSavepoint返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SavepointTrigger: <p>是否成功</p>
        :type SavepointTrigger: bool
        :param _ErrorMsg: <p>错误消息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorMsg: str
        :param _FinalSavepointPath: <p>快照路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FinalSavepointPath: str
        :param _SavepointId: <p>快照 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SavepointId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SavepointTrigger = None
        self._ErrorMsg = None
        self._FinalSavepointPath = None
        self._SavepointId = None
        self._RequestId = None

    @property
    def SavepointTrigger(self):
        r"""<p>是否成功</p>
        :rtype: bool
        """
        return self._SavepointTrigger

    @SavepointTrigger.setter
    def SavepointTrigger(self, SavepointTrigger):
        self._SavepointTrigger = SavepointTrigger

    @property
    def ErrorMsg(self):
        r"""<p>错误消息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ErrorMsg

    @ErrorMsg.setter
    def ErrorMsg(self, ErrorMsg):
        self._ErrorMsg = ErrorMsg

    @property
    def FinalSavepointPath(self):
        r"""<p>快照路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FinalSavepointPath

    @FinalSavepointPath.setter
    def FinalSavepointPath(self, FinalSavepointPath):
        self._FinalSavepointPath = FinalSavepointPath

    @property
    def SavepointId(self):
        r"""<p>快照 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SavepointId

    @SavepointId.setter
    def SavepointId(self, SavepointId):
        self._SavepointId = SavepointId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SavepointTrigger = params.get("SavepointTrigger")
        self._ErrorMsg = params.get("ErrorMsg")
        self._FinalSavepointPath = params.get("FinalSavepointPath")
        self._SavepointId = params.get("SavepointId")
        self._RequestId = params.get("RequestId")


class VPCDescription(AbstractModel):
    r"""客户VPC描述信息，包含VpcId和SubnetId参数

    """

    def __init__(self):
        r"""
        :param _VpcId: 私有网络ID
        :type VpcId: str
        :param _SubnetId: 子网ID
        :type SubnetId: str
        :param _AppId: 用户AppId
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: int
        :param _OwnerUin: 用户UIN
注意：此字段可能返回 null，表示取不到有效值。
        :type OwnerUin: str
        """
        self._VpcId = None
        self._SubnetId = None
        self._AppId = None
        self._OwnerUin = None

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
    def AppId(self):
        r"""用户AppId
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def OwnerUin(self):
        r"""用户UIN
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._AppId = params.get("AppId")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VariableItem(AbstractModel):
    r"""变量信息列表

    """

    def __init__(self):
        r"""
        :param _SerialId: <p>变量id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SerialId: str
        :param _Name: <p>变量名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Value: <p>变量值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        :param _ValueType: <p>变量值类型</p><p>枚举值：</p><ul><li>0： 自定义变量</li><li>1： 凭据值</li></ul>
        :type ValueType: int
        :param _SecretRegion: <p>凭据所在地域</p>
        :type SecretRegion: str
        :param _SecretName: <p>凭据名称</p>
        :type SecretName: str
        :param _SecretVersionId: <p>凭据版本</p>
        :type SecretVersionId: str
        :param _Type: <p>变量值是否隐藏</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: int
        :param _Remark: <p>变量描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Remark: str
        :param _CreateTime: <p>变量创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateTime: str
        :param _CreatorUin: <p>变量创建人</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorUin: str
        """
        self._SerialId = None
        self._Name = None
        self._Value = None
        self._ValueType = None
        self._SecretRegion = None
        self._SecretName = None
        self._SecretVersionId = None
        self._Type = None
        self._Remark = None
        self._CreateTime = None
        self._CreatorUin = None

    @property
    def SerialId(self):
        r"""<p>变量id</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def Name(self):
        r"""<p>变量名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Value(self):
        r"""<p>变量值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def ValueType(self):
        r"""<p>变量值类型</p><p>枚举值：</p><ul><li>0： 自定义变量</li><li>1： 凭据值</li></ul>
        :rtype: int
        """
        return self._ValueType

    @ValueType.setter
    def ValueType(self, ValueType):
        self._ValueType = ValueType

    @property
    def SecretRegion(self):
        r"""<p>凭据所在地域</p>
        :rtype: str
        """
        return self._SecretRegion

    @SecretRegion.setter
    def SecretRegion(self, SecretRegion):
        self._SecretRegion = SecretRegion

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
    def SecretVersionId(self):
        r"""<p>凭据版本</p>
        :rtype: str
        """
        return self._SecretVersionId

    @SecretVersionId.setter
    def SecretVersionId(self, SecretVersionId):
        self._SecretVersionId = SecretVersionId

    @property
    def Type(self):
        r"""<p>变量值是否隐藏</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Remark(self):
        r"""<p>变量描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def CreateTime(self):
        r"""<p>变量创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def CreatorUin(self):
        r"""<p>变量创建人</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin


    def _deserialize(self, params):
        self._SerialId = params.get("SerialId")
        self._Name = params.get("Name")
        self._Value = params.get("Value")
        self._ValueType = params.get("ValueType")
        self._SecretRegion = params.get("SecretRegion")
        self._SecretName = params.get("SecretName")
        self._SecretVersionId = params.get("SecretVersionId")
        self._Type = params.get("Type")
        self._Remark = params.get("Remark")
        self._CreateTime = params.get("CreateTime")
        self._CreatorUin = params.get("CreatorUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Warehouse(AbstractModel):
    r"""Setats Warehouse结构

    """

    def __init__(self):
        r"""
        :param _Status: <p>状态</p><p>枚举值：</p><ul><li>0： 未开启</li><li>1： 开启中</li><li>2： 已开启</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _Location: <p>location</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Location: str
        :param _CatalogType: <p>catalog类型</p><p>枚举值：</p><ul><li>hadoop： hadoop catalog</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type CatalogType: str
        :param _Uri: <p>uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Uri: str
        :param _WarehouseUrl: <p>warehouse url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WarehouseUrl: str
        :param _Authentication: <p>认证方式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Authentication: str
        :param _ResourceRefs: <p>资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResourceRefs: list of ResourceRefLatest
        :param _HiveUri: <p>hive warehouse uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HiveUri: str
        :param _Properties: <p>高级参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Properties: list of Property
        :param _HiveCatalogType: <p>hive cata 类型</p>
        :type HiveCatalogType: int
        :param _StorageSerialId: <p>流湖托管通serialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageSerialId: str
        """
        self._Status = None
        self._Location = None
        self._CatalogType = None
        self._Uri = None
        self._WarehouseUrl = None
        self._Authentication = None
        self._ResourceRefs = None
        self._HiveUri = None
        self._Properties = None
        self._HiveCatalogType = None
        self._StorageSerialId = None

    @property
    def Status(self):
        r"""<p>状态</p><p>枚举值：</p><ul><li>0： 未开启</li><li>1： 开启中</li><li>2： 已开启</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Location(self):
        r"""<p>location</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Location

    @Location.setter
    def Location(self, Location):
        self._Location = Location

    @property
    def CatalogType(self):
        r"""<p>catalog类型</p><p>枚举值：</p><ul><li>hadoop： hadoop catalog</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CatalogType

    @CatalogType.setter
    def CatalogType(self, CatalogType):
        self._CatalogType = CatalogType

    @property
    def Uri(self):
        r"""<p>uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Uri

    @Uri.setter
    def Uri(self, Uri):
        self._Uri = Uri

    @property
    def WarehouseUrl(self):
        r"""<p>warehouse url</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WarehouseUrl

    @WarehouseUrl.setter
    def WarehouseUrl(self, WarehouseUrl):
        self._WarehouseUrl = WarehouseUrl

    @property
    def Authentication(self):
        r"""<p>认证方式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Authentication

    @Authentication.setter
    def Authentication(self, Authentication):
        self._Authentication = Authentication

    @property
    def ResourceRefs(self):
        r"""<p>资源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ResourceRefLatest
        """
        return self._ResourceRefs

    @ResourceRefs.setter
    def ResourceRefs(self, ResourceRefs):
        self._ResourceRefs = ResourceRefs

    @property
    def HiveUri(self):
        r"""<p>hive warehouse uri</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._HiveUri

    @HiveUri.setter
    def HiveUri(self, HiveUri):
        self._HiveUri = HiveUri

    @property
    def Properties(self):
        r"""<p>高级参数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Property
        """
        return self._Properties

    @Properties.setter
    def Properties(self, Properties):
        self._Properties = Properties

    @property
    def HiveCatalogType(self):
        r"""<p>hive cata 类型</p>
        :rtype: int
        """
        return self._HiveCatalogType

    @HiveCatalogType.setter
    def HiveCatalogType(self, HiveCatalogType):
        self._HiveCatalogType = HiveCatalogType

    @property
    def StorageSerialId(self):
        r"""<p>流湖托管通serialId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StorageSerialId

    @StorageSerialId.setter
    def StorageSerialId(self, StorageSerialId):
        self._StorageSerialId = StorageSerialId


    def _deserialize(self, params):
        self._Status = params.get("Status")
        self._Location = params.get("Location")
        self._CatalogType = params.get("CatalogType")
        self._Uri = params.get("Uri")
        self._WarehouseUrl = params.get("WarehouseUrl")
        self._Authentication = params.get("Authentication")
        if params.get("ResourceRefs") is not None:
            self._ResourceRefs = []
            for item in params.get("ResourceRefs"):
                obj = ResourceRefLatest()
                obj._deserialize(item)
                self._ResourceRefs.append(obj)
        self._HiveUri = params.get("HiveUri")
        if params.get("Properties") is not None:
            self._Properties = []
            for item in params.get("Properties"):
                obj = Property()
                obj._deserialize(item)
                self._Properties.append(obj)
        self._HiveCatalogType = params.get("HiveCatalogType")
        self._StorageSerialId = params.get("StorageSerialId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class WorkSpaceClusterItem(AbstractModel):
    r"""空间和集群绑定关系

    """

    def __init__(self):
        r"""
        :param _ClusterGroupId: 集群 ID
        :type ClusterGroupId: int
        :param _ClusterGroupSerialId: 集群 SerialId
        :type ClusterGroupSerialId: str
        :param _ClusterName: 集群名称
        :type ClusterName: str
        :param _WorkSpaceId: 工作空间 SerialId
        :type WorkSpaceId: str
        :param _WorkSpaceName: 工作空间名称
        :type WorkSpaceName: str
        :param _Status: 绑定状态  2 绑定 1  解除绑定
        :type Status: int
        :param _ProjectId: 项目ID
        :type ProjectId: int
        :param _ProjectIdStr: 项目ID string类型
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectIdStr: str
        """
        self._ClusterGroupId = None
        self._ClusterGroupSerialId = None
        self._ClusterName = None
        self._WorkSpaceId = None
        self._WorkSpaceName = None
        self._Status = None
        self._ProjectId = None
        self._ProjectIdStr = None

    @property
    def ClusterGroupId(self):
        r"""集群 ID
        :rtype: int
        """
        return self._ClusterGroupId

    @ClusterGroupId.setter
    def ClusterGroupId(self, ClusterGroupId):
        self._ClusterGroupId = ClusterGroupId

    @property
    def ClusterGroupSerialId(self):
        r"""集群 SerialId
        :rtype: str
        """
        return self._ClusterGroupSerialId

    @ClusterGroupSerialId.setter
    def ClusterGroupSerialId(self, ClusterGroupSerialId):
        self._ClusterGroupSerialId = ClusterGroupSerialId

    @property
    def ClusterName(self):
        r"""集群名称
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def WorkSpaceId(self):
        r"""工作空间 SerialId
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def WorkSpaceName(self):
        r"""工作空间名称
        :rtype: str
        """
        return self._WorkSpaceName

    @WorkSpaceName.setter
    def WorkSpaceName(self, WorkSpaceName):
        self._WorkSpaceName = WorkSpaceName

    @property
    def Status(self):
        r"""绑定状态  2 绑定 1  解除绑定
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ProjectId(self):
        r"""项目ID
        :rtype: int
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def ProjectIdStr(self):
        r"""项目ID string类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectIdStr

    @ProjectIdStr.setter
    def ProjectIdStr(self, ProjectIdStr):
        self._ProjectIdStr = ProjectIdStr


    def _deserialize(self, params):
        self._ClusterGroupId = params.get("ClusterGroupId")
        self._ClusterGroupSerialId = params.get("ClusterGroupSerialId")
        self._ClusterName = params.get("ClusterName")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._WorkSpaceName = params.get("WorkSpaceName")
        self._Status = params.get("Status")
        self._ProjectId = params.get("ProjectId")
        self._ProjectIdStr = params.get("ProjectIdStr")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class WorkSpaceSetItem(AbstractModel):
    r"""工作空间详情

    """

    def __init__(self):
        r"""
        :param _SerialId: <p>工作空间 SerialId</p>
        :type SerialId: str
        :param _AppId: <p>用户 APPID</p>
        :type AppId: int
        :param _OwnerUin: <p>主账号 UIN</p>
        :type OwnerUin: str
        :param _CreatorUin: <p>创建者 UIN</p>
        :type CreatorUin: str
        :param _WorkSpaceName: <p>工作空间名称</p>
        :type WorkSpaceName: str
        :param _Region: <p>区域</p>
        :type Region: str
        :param _CreateTime: <p>创建时间</p>
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间</p>
        :type UpdateTime: str
        :param _Status: <p>1 未初始化 2 可用  -1 已删除</p>
        :type Status: int
        :param _Description: <p>工作空间描述</p>
        :type Description: str
        :param _ClusterGroupSetItem: <p>工作空间包含集群信息</p>
        :type ClusterGroupSetItem: list of ClusterGroupSetItem
        :param _RoleAuth: <p>工作空间角色的信息</p>
        :type RoleAuth: list of RoleAuth
        :param _RoleAuthCount: <p>工作空间成员数量</p>
        :type RoleAuthCount: int
        :param _WorkSpaceId: <p>工作空间 SerialId</p>
        :type WorkSpaceId: str
        :param _JobsCount: <p>1</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type JobsCount: int
        :param _Tags: <p>空间标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of Tag
        """
        self._SerialId = None
        self._AppId = None
        self._OwnerUin = None
        self._CreatorUin = None
        self._WorkSpaceName = None
        self._Region = None
        self._CreateTime = None
        self._UpdateTime = None
        self._Status = None
        self._Description = None
        self._ClusterGroupSetItem = None
        self._RoleAuth = None
        self._RoleAuthCount = None
        self._WorkSpaceId = None
        self._JobsCount = None
        self._Tags = None

    @property
    def SerialId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._SerialId

    @SerialId.setter
    def SerialId(self, SerialId):
        self._SerialId = SerialId

    @property
    def AppId(self):
        r"""<p>用户 APPID</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def OwnerUin(self):
        r"""<p>主账号 UIN</p>
        :rtype: str
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def CreatorUin(self):
        r"""<p>创建者 UIN</p>
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def WorkSpaceName(self):
        r"""<p>工作空间名称</p>
        :rtype: str
        """
        return self._WorkSpaceName

    @WorkSpaceName.setter
    def WorkSpaceName(self, WorkSpaceName):
        self._WorkSpaceName = WorkSpaceName

    @property
    def Region(self):
        r"""<p>区域</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def CreateTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Status(self):
        r"""<p>1 未初始化 2 可用  -1 已删除</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Description(self):
        r"""<p>工作空间描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def ClusterGroupSetItem(self):
        r"""<p>工作空间包含集群信息</p>
        :rtype: list of ClusterGroupSetItem
        """
        return self._ClusterGroupSetItem

    @ClusterGroupSetItem.setter
    def ClusterGroupSetItem(self, ClusterGroupSetItem):
        self._ClusterGroupSetItem = ClusterGroupSetItem

    @property
    def RoleAuth(self):
        r"""<p>工作空间角色的信息</p>
        :rtype: list of RoleAuth
        """
        return self._RoleAuth

    @RoleAuth.setter
    def RoleAuth(self, RoleAuth):
        self._RoleAuth = RoleAuth

    @property
    def RoleAuthCount(self):
        r"""<p>工作空间成员数量</p>
        :rtype: int
        """
        return self._RoleAuthCount

    @RoleAuthCount.setter
    def RoleAuthCount(self, RoleAuthCount):
        self._RoleAuthCount = RoleAuthCount

    @property
    def WorkSpaceId(self):
        r"""<p>工作空间 SerialId</p>
        :rtype: str
        """
        return self._WorkSpaceId

    @WorkSpaceId.setter
    def WorkSpaceId(self, WorkSpaceId):
        self._WorkSpaceId = WorkSpaceId

    @property
    def JobsCount(self):
        r"""<p>1</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._JobsCount

    @JobsCount.setter
    def JobsCount(self, JobsCount):
        self._JobsCount = JobsCount

    @property
    def Tags(self):
        r"""<p>空间标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._SerialId = params.get("SerialId")
        self._AppId = params.get("AppId")
        self._OwnerUin = params.get("OwnerUin")
        self._CreatorUin = params.get("CreatorUin")
        self._WorkSpaceName = params.get("WorkSpaceName")
        self._Region = params.get("Region")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._Status = params.get("Status")
        self._Description = params.get("Description")
        if params.get("ClusterGroupSetItem") is not None:
            self._ClusterGroupSetItem = []
            for item in params.get("ClusterGroupSetItem"):
                obj = ClusterGroupSetItem()
                obj._deserialize(item)
                self._ClusterGroupSetItem.append(obj)
        if params.get("RoleAuth") is not None:
            self._RoleAuth = []
            for item in params.get("RoleAuth"):
                obj = RoleAuth()
                obj._deserialize(item)
                self._RoleAuth.append(obj)
        self._RoleAuthCount = params.get("RoleAuthCount")
        self._WorkSpaceId = params.get("WorkSpaceId")
        self._JobsCount = params.get("JobsCount")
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
        