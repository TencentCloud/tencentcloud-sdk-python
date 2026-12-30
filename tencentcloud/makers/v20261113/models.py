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


class AgentMetricChart(AbstractModel):
    r"""Agent 时序图表

    """

    def __init__(self):
        r"""
        :param _Key: <p>图表标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Title: <p>图表标题</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Title: str
        :param _Unit: <p>单位</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Unit: str
        :param _IsMultiLine: <p>是否多条曲线</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsMultiLine: bool
        :param _Series: <p>时序数据点列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Series: list of AgentMetricPoint
        """
        self._Key = None
        self._Title = None
        self._Unit = None
        self._IsMultiLine = None
        self._Series = None

    @property
    def Key(self):
        r"""<p>图表标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Title(self):
        r"""<p>图表标题</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Title

    @Title.setter
    def Title(self, Title):
        self._Title = Title

    @property
    def Unit(self):
        r"""<p>单位</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Unit

    @Unit.setter
    def Unit(self, Unit):
        self._Unit = Unit

    @property
    def IsMultiLine(self):
        r"""<p>是否多条曲线</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._IsMultiLine

    @IsMultiLine.setter
    def IsMultiLine(self, IsMultiLine):
        self._IsMultiLine = IsMultiLine

    @property
    def Series(self):
        r"""<p>时序数据点列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of AgentMetricPoint
        """
        return self._Series

    @Series.setter
    def Series(self, Series):
        self._Series = Series


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Title = params.get("Title")
        self._Unit = params.get("Unit")
        self._IsMultiLine = params.get("IsMultiLine")
        if params.get("Series") is not None:
            self._Series = []
            for item in params.get("Series"):
                obj = AgentMetricPoint()
                obj._deserialize(item)
                self._Series.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentMetricPoint(AbstractModel):
    r"""Agent 图表数据点

    """

    def __init__(self):
        r"""
        :param _Name: <p>Unix 秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: int
        :param _Data: <p>指标值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: float
        :param _Type: <p>多曲线场景下的序列名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        """
        self._Name = None
        self._Data = None
        self._Type = None

    @property
    def Name(self):
        r"""<p>Unix 秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Data(self):
        r"""<p>指标值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def Type(self):
        r"""<p>多曲线场景下的序列名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Data = params.get("Data")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentOverviewItem(AbstractModel):
    r"""Agent 概览指标卡

    """

    def __init__(self):
        r"""
        :param _Key: <p>指标标识，如 agent_call、model_call、model_error_rate、model_avg_latency、token_total、avg_token_per_model</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Label: <p>指标展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Label: str
        :param _Value: <p>指标数值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: float
        :param _Unit: <p>单位，如 %、s</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Unit: str
        :param _Yoy: <p>环比/同比变化百分比</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Yoy: float
        :param _DeltaSemantic: <p>变化语义：higherIsBetter 或 lowerIsBetter</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeltaSemantic: str
        """
        self._Key = None
        self._Label = None
        self._Value = None
        self._Unit = None
        self._Yoy = None
        self._DeltaSemantic = None

    @property
    def Key(self):
        r"""<p>指标标识，如 agent_call、model_call、model_error_rate、model_avg_latency、token_total、avg_token_per_model</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Label(self):
        r"""<p>指标展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Label

    @Label.setter
    def Label(self, Label):
        self._Label = Label

    @property
    def Value(self):
        r"""<p>指标数值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Unit(self):
        r"""<p>单位，如 %、s</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Unit

    @Unit.setter
    def Unit(self, Unit):
        self._Unit = Unit

    @property
    def Yoy(self):
        r"""<p>环比/同比变化百分比</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Yoy

    @Yoy.setter
    def Yoy(self, Yoy):
        self._Yoy = Yoy

    @property
    def DeltaSemantic(self):
        r"""<p>变化语义：higherIsBetter 或 lowerIsBetter</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DeltaSemantic

    @DeltaSemantic.setter
    def DeltaSemantic(self, DeltaSemantic):
        self._DeltaSemantic = DeltaSemantic


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Label = params.get("Label")
        self._Value = params.get("Value")
        self._Unit = params.get("Unit")
        self._Yoy = params.get("Yoy")
        self._DeltaSemantic = params.get("DeltaSemantic")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentZoneProjectMetric(AbstractModel):
    r"""站点下单个 Agent 项目的调用明细

    """

    def __init__(self):
        r"""
        :param _ProjectId: <p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _ProjectName: <p>项目名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectName: str
        :param _AgentCall: <p>Agent 调用次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentCall: int
        :param _ModelCall: <p>模型调用次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ModelCall: int
        """
        self._ProjectId = None
        self._ProjectName = None
        self._AgentCall = None
        self._ModelCall = None

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def ProjectName(self):
        r"""<p>项目名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectName

    @ProjectName.setter
    def ProjectName(self, ProjectName):
        self._ProjectName = ProjectName

    @property
    def AgentCall(self):
        r"""<p>Agent 调用次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AgentCall

    @AgentCall.setter
    def AgentCall(self, AgentCall):
        self._AgentCall = AgentCall

    @property
    def ModelCall(self):
        r"""<p>模型调用次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ModelCall

    @ModelCall.setter
    def ModelCall(self, ModelCall):
        self._ModelCall = ModelCall


    def _deserialize(self, params):
        self._ProjectId = params.get("ProjectId")
        self._ProjectName = params.get("ProjectName")
        self._AgentCall = params.get("AgentCall")
        self._ModelCall = params.get("ModelCall")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AnalysisFilter(AbstractModel):
    r"""分析查询过滤条件

    """

    def __init__(self):
        r"""
        :param _Key: <p>过滤字段名，如 domain、host、functionName</p>
        :type Key: str
        :param _Operator: <p>运算符：equals、notEquals、include、notInclude、startWith、notStartWith、endWith、notEndWith</p>
        :type Operator: str
        :param _Value: <p>过滤值列表</p>
        :type Value: list of str
        """
        self._Key = None
        self._Operator = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>过滤字段名，如 domain、host、functionName</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Operator(self):
        r"""<p>运算符：equals、notEquals、include、notInclude、startWith、notStartWith、endWith、notEndWith</p>
        :rtype: str
        """
        return self._Operator

    @Operator.setter
    def Operator(self, Operator):
        self._Operator = Operator

    @property
    def Value(self):
        r"""<p>过滤值列表</p>
        :rtype: list of str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Operator = params.get("Operator")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindDatabaseRequest(AbstractModel):
    r"""BindDatabase请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID，数据库必须处于 READY 状态。</p><p>库 ID。只有 READY 可以绑</p>
        :type DatabaseId: str
        :param _ProjectId: <p>项目 ID。</p><p>项目 ID。与库须在同一站点</p>
        :type ProjectId: str
        :param _Alias: <p>环境变量前缀，以字母开头，仅含字母、数字和下划线，最长 63 个字符；同一项目内唯一。 默认为 MY_PG。</p><p>环境变量前缀，默认 MY_PG。^[A-Za-z][A-Za-z0-9_]{0,62}$，同一项目内唯一</p>
        :type Alias: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._Alias = None

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID，数据库必须处于 READY 状态。</p><p>库 ID。只有 READY 可以绑</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>项目 ID。</p><p>项目 ID。与库须在同一站点</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>环境变量前缀，以字母开头，仅含字母、数字和下划线，最长 63 个字符；同一项目内唯一。 默认为 MY_PG。</p><p>环境变量前缀，默认 MY_PG。^[A-Za-z][A-Za-z0-9_]{0,62}$，同一项目内唯一</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindDatabaseResponse(AbstractModel):
    r"""BindDatabase返回参数结构体

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>绑定记录 ID，以 pgbind- 开头。</p><p>绑定记录 ID，pgbind- 开头</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BindingId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _ProjectId: <p>项目 ID。</p><p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _Alias: <p>绑定的环境变量前缀。</p><p>别名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Alias: str
        :param _CreatedOn: <p>创建时间。</p><p>创建时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._BindingId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._Alias = None
        self._CreatedOn = None
        self._RequestId = None

    @property
    def BindingId(self):
        r"""<p>绑定记录 ID，以 pgbind- 开头。</p><p>绑定记录 ID，pgbind- 开头</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>项目 ID。</p><p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>绑定的环境变量前缀。</p><p>别名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def CreatedOn(self):
        r"""<p>创建时间。</p><p>创建时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        self._CreatedOn = params.get("CreatedOn")
        self._RequestId = params.get("RequestId")


class BindKVNamespaceToProjectRequest(AbstractModel):
    r"""BindKVNamespaceToProject请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _NamespaceId: <p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :type NamespaceId: str
        :param _ProjectId: <p>同一站点下的项目 ID，至少包含一个非空白字符</p>
        :type ProjectId: str
        :param _VarName: <p>绑定变量名，1–63 位字母、数字或下划线，不能以数字开头；精确名称 MAKERS_KV_CACHE 为缓存保留名（区分大小写）</p>
        :type VarName: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._ProjectId = None
        self._VarName = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def ProjectId(self):
        r"""<p>同一站点下的项目 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def VarName(self):
        r"""<p>绑定变量名，1–63 位字母、数字或下划线，不能以数字开头；精确名称 MAKERS_KV_CACHE 为缓存保留名（区分大小写）</p>
        :rtype: str
        """
        return self._VarName

    @VarName.setter
    def VarName(self, VarName):
        self._VarName = VarName


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._ProjectId = params.get("ProjectId")
        self._VarName = params.get("VarName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindKVNamespaceToProjectResponse(AbstractModel):
    r"""BindKVNamespaceToProject返回参数结构体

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


class BlobStoragePoint(AbstractModel):
    r"""Blob 存储容量快照点

    """

    def __init__(self):
        r"""
        :param _SnapshotTime: <p>快照时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SnapshotTime: str
        :param _TotalSizeBytes: <p>存储总大小（字节）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalSizeBytes: int
        :param _ObjectCount: <p>对象总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ObjectCount: int
        """
        self._SnapshotTime = None
        self._TotalSizeBytes = None
        self._ObjectCount = None

    @property
    def SnapshotTime(self):
        r"""<p>快照时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SnapshotTime

    @SnapshotTime.setter
    def SnapshotTime(self, SnapshotTime):
        self._SnapshotTime = SnapshotTime

    @property
    def TotalSizeBytes(self):
        r"""<p>存储总大小（字节）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalSizeBytes

    @TotalSizeBytes.setter
    def TotalSizeBytes(self, TotalSizeBytes):
        self._TotalSizeBytes = TotalSizeBytes

    @property
    def ObjectCount(self):
        r"""<p>对象总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ObjectCount

    @ObjectCount.setter
    def ObjectCount(self, ObjectCount):
        self._ObjectCount = ObjectCount


    def _deserialize(self, params):
        self._SnapshotTime = params.get("SnapshotTime")
        self._TotalSizeBytes = params.get("TotalSizeBytes")
        self._ObjectCount = params.get("ObjectCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BlobTimeSeriesItem(AbstractModel):
    r"""Blob 请求与流量时序点

    """

    def __init__(self):
        r"""
        :param _TimeBucket: <p>时间桶标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TimeBucket: str
        :param _SimpleOps: <p>简单操作（读）次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SimpleOps: int
        :param _ComplexOps: <p>复杂操作（写）次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ComplexOps: int
        :param _EgressBytes: <p>外网出流量（字节）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EgressBytes: int
        :param _IngressBytes: <p>入流量（字节）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IngressBytes: int
        """
        self._TimeBucket = None
        self._SimpleOps = None
        self._ComplexOps = None
        self._EgressBytes = None
        self._IngressBytes = None

    @property
    def TimeBucket(self):
        r"""<p>时间桶标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TimeBucket

    @TimeBucket.setter
    def TimeBucket(self, TimeBucket):
        self._TimeBucket = TimeBucket

    @property
    def SimpleOps(self):
        r"""<p>简单操作（读）次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SimpleOps

    @SimpleOps.setter
    def SimpleOps(self, SimpleOps):
        self._SimpleOps = SimpleOps

    @property
    def ComplexOps(self):
        r"""<p>复杂操作（写）次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ComplexOps

    @ComplexOps.setter
    def ComplexOps(self, ComplexOps):
        self._ComplexOps = ComplexOps

    @property
    def EgressBytes(self):
        r"""<p>外网出流量（字节）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._EgressBytes

    @EgressBytes.setter
    def EgressBytes(self, EgressBytes):
        self._EgressBytes = EgressBytes

    @property
    def IngressBytes(self):
        r"""<p>入流量（字节）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IngressBytes

    @IngressBytes.setter
    def IngressBytes(self, IngressBytes):
        self._IngressBytes = IngressBytes


    def _deserialize(self, params):
        self._TimeBucket = params.get("TimeBucket")
        self._SimpleOps = params.get("SimpleOps")
        self._ComplexOps = params.get("ComplexOps")
        self._EgressBytes = params.get("EgressBytes")
        self._IngressBytes = params.get("IngressBytes")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BlockProjectRequest(AbstractModel):
    r"""BlockProject请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Status: <p>操作类型，目前支持 Ban表示封禁项目， Normal表示解封项目。</p><p>枚举值：</p><ul><li>Ban： 表示封禁项目</li><li>Normal： 表示解封项目</li></ul>
        :type Status: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Status = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Status(self):
        r"""<p>操作类型，目前支持 Ban表示封禁项目， Normal表示解封项目。</p><p>枚举值：</p><ul><li>Ban： 表示封禁项目</li><li>Normal： 表示解封项目</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BlockProjectResponse(AbstractModel):
    r"""BlockProject返回参数结构体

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


class CancelDeploymentRequest(AbstractModel):
    r"""CancelDeployment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _DeploymentId: <p>部署 ID。只能取消 Pending 或 Process 状态的部署</p>
        :type DeploymentId: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._DeploymentId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def DeploymentId(self):
        r"""<p>部署 ID。只能取消 Pending 或 Process 状态的部署</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._DeploymentId = params.get("DeploymentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CancelDeploymentResponse(AbstractModel):
    r"""CancelDeployment返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>已取消的部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeploymentId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DeploymentId = None
        self._RequestId = None

    @property
    def DeploymentId(self):
        r"""<p>已取消的部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._RequestId = params.get("RequestId")


class CloudFunctionErrorRatePoint(AbstractModel):
    r"""云函数与 Agent 错误率时序点

    """

    def __init__(self):
        r"""
        :param _Ts: <p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Ts: int
        :param _ErrorCount: <p>错误请求数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorCount: int
        :param _TotalCount: <p>总请求数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _ErrorRate: <p>错误率（0~1）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorRate: float
        """
        self._Ts = None
        self._ErrorCount = None
        self._TotalCount = None
        self._ErrorRate = None

    @property
    def Ts(self):
        r"""<p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def ErrorCount(self):
        r"""<p>错误请求数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ErrorCount

    @ErrorCount.setter
    def ErrorCount(self, ErrorCount):
        self._ErrorCount = ErrorCount

    @property
    def TotalCount(self):
        r"""<p>总请求数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ErrorRate(self):
        r"""<p>错误率（0~1）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._ErrorRate

    @ErrorRate.setter
    def ErrorRate(self, ErrorRate):
        self._ErrorRate = ErrorRate


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._ErrorCount = params.get("ErrorCount")
        self._TotalCount = params.get("TotalCount")
        self._ErrorRate = params.get("ErrorRate")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMaxAvgPoint(AbstractModel):
    r"""云函数与 Agent 最大值与均值时序点

    """

    def __init__(self):
        r"""
        :param _Ts: <p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Ts: int
        :param _Max: <p>区间峰值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Max: float
        :param _Avg: <p>区间均值，无调用时为 null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Avg: float
        """
        self._Ts = None
        self._Max = None
        self._Avg = None

    @property
    def Ts(self):
        r"""<p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def Max(self):
        r"""<p>区间峰值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Max

    @Max.setter
    def Max(self, Max):
        self._Max = Max

    @property
    def Avg(self):
        r"""<p>区间均值，无调用时为 null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Avg

    @Avg.setter
    def Avg(self, Avg):
        self._Avg = Avg


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._Max = params.get("Max")
        self._Avg = params.get("Avg")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMemDurationPoint(AbstractModel):
    r"""云函数与 Agent 资源使用量时序点

    """

    def __init__(self):
        r"""
        :param _Ts: <p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Ts: int
        :param _Sum: <p>资源使用量（MB·ms）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Sum: float
        :param _GbSeconds: <p>计费口径 GB·s</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type GbSeconds: float
        """
        self._Ts = None
        self._Sum = None
        self._GbSeconds = None

    @property
    def Ts(self):
        r"""<p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def Sum(self):
        r"""<p>资源使用量（MB·ms）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Sum

    @Sum.setter
    def Sum(self, Sum):
        self._Sum = Sum

    @property
    def GbSeconds(self):
        r"""<p>计费口径 GB·s</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._GbSeconds

    @GbSeconds.setter
    def GbSeconds(self, GbSeconds):
        self._GbSeconds = GbSeconds


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._Sum = params.get("Sum")
        self._GbSeconds = params.get("GbSeconds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMetricsData(AbstractModel):
    r"""云函数与 Agent 时序指标响应体

    """

    def __init__(self):
        r"""
        :param _Interval: <p>聚合粒度：5min、hour、day</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Interval: str
        :param _Site: <p>站点大区：mainland、intl</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Site: str
        :param _ProjectType: <p>项目类型回显：cloud_function 或 agent，未传为 null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectType: str
        :param _Scope: <p>查询作用域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Scope: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsScope`
        :param _StartTime: <p>对齐后的查询起始 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StartTime: int
        :param _EndTime: <p>对齐后的查询结束 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EndTime: int
        :param _Series: <p>各指标时序数据</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Series: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsSeries`
        """
        self._Interval = None
        self._Site = None
        self._ProjectType = None
        self._Scope = None
        self._StartTime = None
        self._EndTime = None
        self._Series = None

    @property
    def Interval(self):
        r"""<p>聚合粒度：5min、hour、day</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Site(self):
        r"""<p>站点大区：mainland、intl</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Site

    @Site.setter
    def Site(self, Site):
        self._Site = Site

    @property
    def ProjectType(self):
        r"""<p>项目类型回显：cloud_function 或 agent，未传为 null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectType

    @ProjectType.setter
    def ProjectType(self, ProjectType):
        self._ProjectType = ProjectType

    @property
    def Scope(self):
        r"""<p>查询作用域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsScope`
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def StartTime(self):
        r"""<p>对齐后的查询起始 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>对齐后的查询结束 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Series(self):
        r"""<p>各指标时序数据</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsSeries`
        """
        return self._Series

    @Series.setter
    def Series(self, Series):
        self._Series = Series


    def _deserialize(self, params):
        self._Interval = params.get("Interval")
        self._Site = params.get("Site")
        self._ProjectType = params.get("ProjectType")
        if params.get("Scope") is not None:
            self._Scope = CloudFunctionMetricsScope()
            self._Scope._deserialize(params.get("Scope"))
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("Series") is not None:
            self._Series = CloudFunctionMetricsSeries()
            self._Series._deserialize(params.get("Series"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMetricsScope(AbstractModel):
    r"""云函数与 Agent 时序指标查询作用域

    """

    def __init__(self):
        r"""
        :param _AppId: <p>账号 AppId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: str
        :param _ZoneId: <p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        """
        self._AppId = None
        self._ZoneId = None
        self._ProjectId = None

    @property
    def AppId(self):
        r"""<p>账号 AppId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def ZoneId(self):
        r"""<p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._AppId = params.get("AppId")
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMetricsSeries(AbstractModel):
    r"""云函数与 Agent 各指标时序集合（按 Metrics 参数按需返回）

    """

    def __init__(self):
        r"""
        :param _RequestCount: <p>调用次数时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RequestCount: list of CloudFunctionRequestCountPoint
        :param _Duration: <p>执行时长（ms）时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Duration: list of CloudFunctionMaxAvgPoint
        :param _MemUsage: <p>内存占用时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MemUsage: list of CloudFunctionMaxAvgPoint
        :param _MemDuration: <p>资源使用量时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MemDuration: list of CloudFunctionMemDurationPoint
        :param _StatusCode: <p>状态码分布时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StatusCode: list of CloudFunctionStatusCodePoint
        :param _PathTop: <p>请求路径 Top 列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PathTop: list of CloudFunctionPathTopItem
        :param _ErrorRate: <p>错误率时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorRate: list of CloudFunctionErrorRatePoint
        """
        self._RequestCount = None
        self._Duration = None
        self._MemUsage = None
        self._MemDuration = None
        self._StatusCode = None
        self._PathTop = None
        self._ErrorRate = None

    @property
    def RequestCount(self):
        r"""<p>调用次数时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CloudFunctionRequestCountPoint
        """
        return self._RequestCount

    @RequestCount.setter
    def RequestCount(self, RequestCount):
        self._RequestCount = RequestCount

    @property
    def Duration(self):
        r"""<p>执行时长（ms）时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CloudFunctionMaxAvgPoint
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration

    @property
    def MemUsage(self):
        r"""<p>内存占用时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CloudFunctionMaxAvgPoint
        """
        return self._MemUsage

    @MemUsage.setter
    def MemUsage(self, MemUsage):
        self._MemUsage = MemUsage

    @property
    def MemDuration(self):
        r"""<p>资源使用量时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CloudFunctionMemDurationPoint
        """
        return self._MemDuration

    @MemDuration.setter
    def MemDuration(self, MemDuration):
        self._MemDuration = MemDuration

    @property
    def StatusCode(self):
        r"""<p>状态码分布时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CloudFunctionStatusCodePoint
        """
        return self._StatusCode

    @StatusCode.setter
    def StatusCode(self, StatusCode):
        self._StatusCode = StatusCode

    @property
    def PathTop(self):
        r"""<p>请求路径 Top 列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CloudFunctionPathTopItem
        """
        return self._PathTop

    @PathTop.setter
    def PathTop(self, PathTop):
        self._PathTop = PathTop

    @property
    def ErrorRate(self):
        r"""<p>错误率时序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CloudFunctionErrorRatePoint
        """
        return self._ErrorRate

    @ErrorRate.setter
    def ErrorRate(self, ErrorRate):
        self._ErrorRate = ErrorRate


    def _deserialize(self, params):
        if params.get("RequestCount") is not None:
            self._RequestCount = []
            for item in params.get("RequestCount"):
                obj = CloudFunctionRequestCountPoint()
                obj._deserialize(item)
                self._RequestCount.append(obj)
        if params.get("Duration") is not None:
            self._Duration = []
            for item in params.get("Duration"):
                obj = CloudFunctionMaxAvgPoint()
                obj._deserialize(item)
                self._Duration.append(obj)
        if params.get("MemUsage") is not None:
            self._MemUsage = []
            for item in params.get("MemUsage"):
                obj = CloudFunctionMaxAvgPoint()
                obj._deserialize(item)
                self._MemUsage.append(obj)
        if params.get("MemDuration") is not None:
            self._MemDuration = []
            for item in params.get("MemDuration"):
                obj = CloudFunctionMemDurationPoint()
                obj._deserialize(item)
                self._MemDuration.append(obj)
        if params.get("StatusCode") is not None:
            self._StatusCode = []
            for item in params.get("StatusCode"):
                obj = CloudFunctionStatusCodePoint()
                obj._deserialize(item)
                self._StatusCode.append(obj)
        if params.get("PathTop") is not None:
            self._PathTop = []
            for item in params.get("PathTop"):
                obj = CloudFunctionPathTopItem()
                obj._deserialize(item)
                self._PathTop.append(obj)
        if params.get("ErrorRate") is not None:
            self._ErrorRate = []
            for item in params.get("ErrorRate"):
                obj = CloudFunctionErrorRatePoint()
                obj._deserialize(item)
                self._ErrorRate.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionPathTopItem(AbstractModel):
    r"""云函数与 Agent 请求路径 Top 项

    """

    def __init__(self):
        r"""
        :param _Path: <p>请求路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Path: str
        :param _Calls: <p>调用次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Calls: int
        """
        self._Path = None
        self._Calls = None

    @property
    def Path(self):
        r"""<p>请求路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path

    @property
    def Calls(self):
        r"""<p>调用次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Calls

    @Calls.setter
    def Calls(self, Calls):
        self._Calls = Calls


    def _deserialize(self, params):
        self._Path = params.get("Path")
        self._Calls = params.get("Calls")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionProjectRequestCountData(AbstractModel):
    r"""按项目聚合云函数与 Agent 请求数响应体

    """

    def __init__(self):
        r"""
        :param _Site: <p>站点大区：mainland、intl</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Site: str
        :param _Scope: <p>查询作用域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Scope: :class:`tencentcloud.makers.v20261113.models.CloudFunctionProjectRequestCountScope`
        :param _StartTime: <p>对齐后的查询起始 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StartTime: int
        :param _EndTime: <p>对齐后的查询结束 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EndTime: int
        :param _Items: <p>按请求数倒序的项目列表，最多 1000 条</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of CloudFunctionProjectRequestCountItem
        """
        self._Site = None
        self._Scope = None
        self._StartTime = None
        self._EndTime = None
        self._Items = None

    @property
    def Site(self):
        r"""<p>站点大区：mainland、intl</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Site

    @Site.setter
    def Site(self, Site):
        self._Site = Site

    @property
    def Scope(self):
        r"""<p>查询作用域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionProjectRequestCountScope`
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def StartTime(self):
        r"""<p>对齐后的查询起始 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>对齐后的查询结束 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Items(self):
        r"""<p>按请求数倒序的项目列表，最多 1000 条</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CloudFunctionProjectRequestCountItem
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items


    def _deserialize(self, params):
        self._Site = params.get("Site")
        if params.get("Scope") is not None:
            self._Scope = CloudFunctionProjectRequestCountScope()
            self._Scope._deserialize(params.get("Scope"))
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = CloudFunctionProjectRequestCountItem()
                obj._deserialize(item)
                self._Items.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionProjectRequestCountItem(AbstractModel):
    r"""单个项目的云函数与 Agent 请求数汇总

    """

    def __init__(self):
        r"""
        :param _ProjectId: <p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _RequestCount: <p>时间范围内总请求数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RequestCount: int
        """
        self._ProjectId = None
        self._RequestCount = None

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def RequestCount(self):
        r"""<p>时间范围内总请求数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RequestCount

    @RequestCount.setter
    def RequestCount(self, RequestCount):
        self._RequestCount = RequestCount


    def _deserialize(self, params):
        self._ProjectId = params.get("ProjectId")
        self._RequestCount = params.get("RequestCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionProjectRequestCountScope(AbstractModel):
    r"""按项目聚合云函数与 Agent 请求数查询作用域

    """

    def __init__(self):
        r"""
        :param _AppId: <p>账号 AppId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: str
        :param _ZoneId: <p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ZoneId: str
        :param _ProjectType: <p>项目类型：cloud_function 或 agent</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectType: str
        """
        self._AppId = None
        self._ZoneId = None
        self._ProjectType = None

    @property
    def AppId(self):
        r"""<p>账号 AppId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def ZoneId(self):
        r"""<p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectType(self):
        r"""<p>项目类型：cloud_function 或 agent</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectType

    @ProjectType.setter
    def ProjectType(self, ProjectType):
        self._ProjectType = ProjectType


    def _deserialize(self, params):
        self._AppId = params.get("AppId")
        self._ZoneId = params.get("ZoneId")
        self._ProjectType = params.get("ProjectType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionRequestCountPoint(AbstractModel):
    r"""云函数与 Agent 请求数时序点

    """

    def __init__(self):
        r"""
        :param _Ts: <p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Ts: int
        :param _Value: <p>调用次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: int
        """
        self._Ts = None
        self._Value = None

    @property
    def Ts(self):
        r"""<p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def Value(self):
        r"""<p>调用次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionStatusCodePoint(AbstractModel):
    r"""云函数与 Agent 应用层状态码分布时序点

    """

    def __init__(self):
        r"""
        :param _Ts: <p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Ts: int
        :param _Code2xx: <p>2xx 次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Code2xx: int
        :param _Code3xx: <p>3xx 次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Code3xx: int
        :param _Code4xx: <p>4xx 次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Code4xx: int
        :param _Code5xx: <p>5xx 次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Code5xx: int
        """
        self._Ts = None
        self._Code2xx = None
        self._Code3xx = None
        self._Code4xx = None
        self._Code5xx = None

    @property
    def Ts(self):
        r"""<p>桶起点 UTC 毫秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def Code2xx(self):
        r"""<p>2xx 次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Code2xx

    @Code2xx.setter
    def Code2xx(self, Code2xx):
        self._Code2xx = Code2xx

    @property
    def Code3xx(self):
        r"""<p>3xx 次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Code3xx

    @Code3xx.setter
    def Code3xx(self, Code3xx):
        self._Code3xx = Code3xx

    @property
    def Code4xx(self):
        r"""<p>4xx 次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Code4xx

    @Code4xx.setter
    def Code4xx(self, Code4xx):
        self._Code4xx = Code4xx

    @property
    def Code5xx(self):
        r"""<p>5xx 次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Code5xx

    @Code5xx.setter
    def Code5xx(self, Code5xx):
        self._Code5xx = Code5xx


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._Code2xx = params.get("Code2xx")
        self._Code3xx = params.get("Code3xx")
        self._Code4xx = params.get("Code4xx")
        self._Code5xx = params.get("Code5xx")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CosCredentials(AbstractModel):
    r"""COS 临时密钥

    """

    def __init__(self):
        r"""
        :param _TmpSecretId: <p>临时 SecretId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TmpSecretId: str
        :param _TmpSecretKey: <p>临时 SecretKey</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TmpSecretKey: str
        :param _Token: <p>临时 Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Token: str
        """
        self._TmpSecretId = None
        self._TmpSecretKey = None
        self._Token = None

    @property
    def TmpSecretId(self):
        r"""<p>临时 SecretId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TmpSecretId

    @TmpSecretId.setter
    def TmpSecretId(self, TmpSecretId):
        self._TmpSecretId = TmpSecretId

    @property
    def TmpSecretKey(self):
        r"""<p>临时 SecretKey</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TmpSecretKey

    @TmpSecretKey.setter
    def TmpSecretKey(self, TmpSecretKey):
        self._TmpSecretKey = TmpSecretKey

    @property
    def Token(self):
        r"""<p>临时 Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token


    def _deserialize(self, params):
        self._TmpSecretId = params.get("TmpSecretId")
        self._TmpSecretKey = params.get("TmpSecretKey")
        self._Token = params.get("Token")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateDatabaseRequest(AbstractModel):
    r"""CreateDatabase请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _Name: <p>库名 1–31 字符，小写字母开头，仅含小写字母、数字或下划线，不允许保留字。</p><p>数据库名称。最长 31，^[a-z][a-z0-9_]{0,30}$，且不能是保留字</p>
        :type Name: str
        :param _DatabaseRegion: <p>数据库地域：ap-guangzhou 或 ap-singapore。不能用公共参数 Region 替代。</p><p>库所在地域。ap-guangzhou、ap-singapore</p>
        :type DatabaseRegion: str
        :param _ProjectId: <p>要绑定的项目 ID。省略则不绑定。</p><p>项目 ID。缺省不绑定；传入则库 READY 后绑定，别名缺省为 Name</p>
        :type ProjectId: str
        :param _Alias: <p>绑定别名，只在指定 ProjectId 时生效；默认为 Name，同一项目内唯一。</p><p>只在同时传入 ProjectId 时生效。缺省为 Name。^[A-Za-z][A-Za-z0-9_]{0,62}$，同一项目内唯一</p>
        :type Alias: str
        :param _DisplayName: <p>展示名，最长 128，默认等于 Name。</p><p>展示名。最长 128，默认等于 Name</p>
        :type DisplayName: str
        """
        self._ZoneId = None
        self._Name = None
        self._DatabaseRegion = None
        self._ProjectId = None
        self._Alias = None
        self._DisplayName = None

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Name(self):
        r"""<p>库名 1–31 字符，小写字母开头，仅含小写字母、数字或下划线，不允许保留字。</p><p>数据库名称。最长 31，^[a-z][a-z0-9_]{0,30}$，且不能是保留字</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DatabaseRegion(self):
        r"""<p>数据库地域：ap-guangzhou 或 ap-singapore。不能用公共参数 Region 替代。</p><p>库所在地域。ap-guangzhou、ap-singapore</p>
        :rtype: str
        """
        return self._DatabaseRegion

    @DatabaseRegion.setter
    def DatabaseRegion(self, DatabaseRegion):
        self._DatabaseRegion = DatabaseRegion

    @property
    def ProjectId(self):
        r"""<p>要绑定的项目 ID。省略则不绑定。</p><p>项目 ID。缺省不绑定；传入则库 READY 后绑定，别名缺省为 Name</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>绑定别名，只在指定 ProjectId 时生效；默认为 Name，同一项目内唯一。</p><p>只在同时传入 ProjectId 时生效。缺省为 Name。^[A-Za-z][A-Za-z0-9_]{0,62}$，同一项目内唯一</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def DisplayName(self):
        r"""<p>展示名，最长 128，默认等于 Name。</p><p>展示名。最长 128，默认等于 Name</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Name = params.get("Name")
        self._DatabaseRegion = params.get("DatabaseRegion")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        self._DisplayName = params.get("DisplayName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateDatabaseResponse(AbstractModel):
    r"""CreateDatabase返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>平台托管 PostgreSQL 的库 ID，makers- 加 8 位小写字母或数字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _Name: <p>数据库名称。</p><p>数据库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _DisplayName: <p>数据库展示名称。</p><p>展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DisplayName: str
        :param _Plan: <p>生效套餐，配额按此套餐计算。</p><p>按站点推导的套餐。plan-free、plan-makers-pro、plan-makers-business。库数上限按这个套餐算</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Plan: str
        :param _Region: <p>数据库所在地域，不是公共请求接入地域。</p><p>库所在地域。ap-guangzhou、ap-singapore。这是库地域，不是公共参数 Region</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _ZoneId: <p>数据库归属工作空间。</p><p>库归属站点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ZoneId: str
        :param _Status: <p>库状态：CREATING、READY、MIGRATING、DELETING、DELETED 或 FAILED。</p><p>库状态。CREATING、READY、MIGRATING、DELETING、DELETED、FAILED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _FailureCode: <p>建库失败码，例如 ProvisionFailed；成功时为 null。</p><p>失败码。成功时为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailureCode: str
        :param _StorageOverLimit: <p>是否因存储超限被设为只读；读取失败时为 false。</p><p>存储达到配额、库已被设为只读时为 true。查询失败按 false</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageOverLimit: bool
        :param _DataApiHost: <p>Data API 主机名；不可用时不返回。</p><p>Data API 主机名。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataApiHost: str
        :param _DataApiUrl: <p>Data API 地址；不可用时不返回。</p><p>Data API 地址，https://{DataApiHost}/rest/v1。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataApiUrl: str
        :param _PublishableKey: <p>Data API 可公开密钥，以 pk_ 开头；没有时不返回。</p><p>Data API 可公开密钥，pk_ 开头。台账里没有时不返回。sk_ 只在 RevealDatabaseCredential 下发</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PublishableKey: str
        :param _CreatedOn: <p>创建时间。</p><p>创建时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        :param _ModifiedOn: <p>最后修改时间。</p><p>最后修改时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedOn: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Name = None
        self._DisplayName = None
        self._Plan = None
        self._Region = None
        self._ZoneId = None
        self._Status = None
        self._FailureCode = None
        self._StorageOverLimit = None
        self._DataApiHost = None
        self._DataApiUrl = None
        self._PublishableKey = None
        self._CreatedOn = None
        self._ModifiedOn = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>平台托管 PostgreSQL 的库 ID，makers- 加 8 位小写字母或数字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Name(self):
        r"""<p>数据库名称。</p><p>数据库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DisplayName(self):
        r"""<p>数据库展示名称。</p><p>展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Plan(self):
        r"""<p>生效套餐，配额按此套餐计算。</p><p>按站点推导的套餐。plan-free、plan-makers-pro、plan-makers-business。库数上限按这个套餐算</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Plan

    @Plan.setter
    def Plan(self, Plan):
        self._Plan = Plan

    @property
    def Region(self):
        r"""<p>数据库所在地域，不是公共请求接入地域。</p><p>库所在地域。ap-guangzhou、ap-singapore。这是库地域，不是公共参数 Region</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def ZoneId(self):
        r"""<p>数据库归属工作空间。</p><p>库归属站点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Status(self):
        r"""<p>库状态：CREATING、READY、MIGRATING、DELETING、DELETED 或 FAILED。</p><p>库状态。CREATING、READY、MIGRATING、DELETING、DELETED、FAILED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailureCode(self):
        r"""<p>建库失败码，例如 ProvisionFailed；成功时为 null。</p><p>失败码。成功时为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FailureCode

    @FailureCode.setter
    def FailureCode(self, FailureCode):
        self._FailureCode = FailureCode

    @property
    def StorageOverLimit(self):
        r"""<p>是否因存储超限被设为只读；读取失败时为 false。</p><p>存储达到配额、库已被设为只读时为 true。查询失败按 false</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._StorageOverLimit

    @StorageOverLimit.setter
    def StorageOverLimit(self, StorageOverLimit):
        self._StorageOverLimit = StorageOverLimit

    @property
    def DataApiHost(self):
        r"""<p>Data API 主机名；不可用时不返回。</p><p>Data API 主机名。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataApiHost

    @DataApiHost.setter
    def DataApiHost(self, DataApiHost):
        self._DataApiHost = DataApiHost

    @property
    def DataApiUrl(self):
        r"""<p>Data API 地址；不可用时不返回。</p><p>Data API 地址，https://{DataApiHost}/rest/v1。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl

    @property
    def PublishableKey(self):
        r"""<p>Data API 可公开密钥，以 pk_ 开头；没有时不返回。</p><p>Data API 可公开密钥，pk_ 开头。台账里没有时不返回。sk_ 只在 RevealDatabaseCredential 下发</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PublishableKey

    @PublishableKey.setter
    def PublishableKey(self, PublishableKey):
        self._PublishableKey = PublishableKey

    @property
    def CreatedOn(self):
        r"""<p>创建时间。</p><p>创建时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>最后修改时间。</p><p>最后修改时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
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
        self._Name = params.get("Name")
        self._DisplayName = params.get("DisplayName")
        self._Plan = params.get("Plan")
        self._Region = params.get("Region")
        self._ZoneId = params.get("ZoneId")
        self._Status = params.get("Status")
        self._FailureCode = params.get("FailureCode")
        self._StorageOverLimit = params.get("StorageOverLimit")
        self._DataApiHost = params.get("DataApiHost")
        self._DataApiUrl = params.get("DataApiUrl")
        self._PublishableKey = params.get("PublishableKey")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        self._RequestId = params.get("RequestId")


class CreateDeploymentRequest(AbstractModel):
    r"""CreateDeployment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _ViaMeta: <p>触发来源。Github、ReDeploy、Api、Webhook、Upload、Coding、Gitee、Gitlab</p>
        :type ViaMeta: str
        :param _Env: <p>环境 slug。Production、Preview 或自定义环境</p>
        :type Env: str
        :param _Provider: <p>代码来源。上传制品传 Upload</p>
        :type Provider: str
        :param _DistType: <p>制品类型。Zip 或 Folder</p>
        :type DistType: str
        :param _TempBucketPath: <p>已上传制品在临时桶中的对象路径</p>
        :type TempBucketPath: str
        :param _RepoBranch: <p>构建分支</p>
        :type RepoBranch: str
        :param _RepoCommitHash: <p>提交哈希</p>
        :type RepoCommitHash: str
        :param _RepoCommitMsg: <p>提交说明</p>
        :type RepoCommitMsg: str
        :param _BuildFrom: <p>构建来源</p>
        :type BuildFrom: str
        :param _TemplateId: <p>模板 ID</p>
        :type TemplateId: str
        :param _CiSpec: <p>构建规格。当前服务端仍从 edgeone.json 读取，此字段先保留</p>
        :type CiSpec: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._ViaMeta = None
        self._Env = None
        self._Provider = None
        self._DistType = None
        self._TempBucketPath = None
        self._RepoBranch = None
        self._RepoCommitHash = None
        self._RepoCommitMsg = None
        self._BuildFrom = None
        self._TemplateId = None
        self._CiSpec = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def ViaMeta(self):
        r"""<p>触发来源。Github、ReDeploy、Api、Webhook、Upload、Coding、Gitee、Gitlab</p>
        :rtype: str
        """
        return self._ViaMeta

    @ViaMeta.setter
    def ViaMeta(self, ViaMeta):
        self._ViaMeta = ViaMeta

    @property
    def Env(self):
        r"""<p>环境 slug。Production、Preview 或自定义环境</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Provider(self):
        r"""<p>代码来源。上传制品传 Upload</p>
        :rtype: str
        """
        return self._Provider

    @Provider.setter
    def Provider(self, Provider):
        self._Provider = Provider

    @property
    def DistType(self):
        r"""<p>制品类型。Zip 或 Folder</p>
        :rtype: str
        """
        return self._DistType

    @DistType.setter
    def DistType(self, DistType):
        self._DistType = DistType

    @property
    def TempBucketPath(self):
        r"""<p>已上传制品在临时桶中的对象路径</p>
        :rtype: str
        """
        return self._TempBucketPath

    @TempBucketPath.setter
    def TempBucketPath(self, TempBucketPath):
        self._TempBucketPath = TempBucketPath

    @property
    def RepoBranch(self):
        r"""<p>构建分支</p>
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def RepoCommitHash(self):
        r"""<p>提交哈希</p>
        :rtype: str
        """
        return self._RepoCommitHash

    @RepoCommitHash.setter
    def RepoCommitHash(self, RepoCommitHash):
        self._RepoCommitHash = RepoCommitHash

    @property
    def RepoCommitMsg(self):
        r"""<p>提交说明</p>
        :rtype: str
        """
        return self._RepoCommitMsg

    @RepoCommitMsg.setter
    def RepoCommitMsg(self, RepoCommitMsg):
        self._RepoCommitMsg = RepoCommitMsg

    @property
    def BuildFrom(self):
        r"""<p>构建来源</p>
        :rtype: str
        """
        return self._BuildFrom

    @BuildFrom.setter
    def BuildFrom(self, BuildFrom):
        self._BuildFrom = BuildFrom

    @property
    def TemplateId(self):
        r"""<p>模板 ID</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def CiSpec(self):
        r"""<p>构建规格。当前服务端仍从 edgeone.json 读取，此字段先保留</p>
        :rtype: str
        """
        return self._CiSpec

    @CiSpec.setter
    def CiSpec(self, CiSpec):
        self._CiSpec = CiSpec


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._ViaMeta = params.get("ViaMeta")
        self._Env = params.get("Env")
        self._Provider = params.get("Provider")
        self._DistType = params.get("DistType")
        self._TempBucketPath = params.get("TempBucketPath")
        self._RepoBranch = params.get("RepoBranch")
        self._RepoCommitHash = params.get("RepoCommitHash")
        self._RepoCommitMsg = params.get("RepoCommitMsg")
        self._BuildFrom = params.get("BuildFrom")
        self._TemplateId = params.get("TemplateId")
        self._CiSpec = params.get("CiSpec")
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
        :param _DeploymentId: <p>部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeploymentId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DeploymentId = None
        self._RequestId = None

    @property
    def DeploymentId(self):
        r"""<p>部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._RequestId = params.get("RequestId")


class CreateEnvironmentRequest(AbstractModel):
    r"""CreateEnvironment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Name: <p>环境名称，2~32 个字符</p>
        :type Name: str
        :param _Slug: <p>环境标识，2~32 个字符，仅支持字母、数字和中划线，且必须以字母或数字开头和结尾；项目内唯一（不区分大小写）。不传时由 Name 自动生成</p>
        :type Slug: str
        :param _Branches: <p>关联的 Git 分支规则列表，支持 glob 通配符，单条最长 255 个字符；不能与项目内其他环境的分支规则重叠。不传默认为空</p>
        :type Branches: list of str
        :param _AutoDeploy: <p>推送关联分支时是否自动部署，默认 false</p>
        :type AutoDeploy: bool
        :param _EnvVars: <p>环境专属环境变量，创建后作用域固定为当前环境</p>
        :type EnvVars: list of EnvironmentVariableInput
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Name = None
        self._Slug = None
        self._Branches = None
        self._AutoDeploy = None
        self._EnvVars = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Name(self):
        r"""<p>环境名称，2~32 个字符</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Slug(self):
        r"""<p>环境标识，2~32 个字符，仅支持字母、数字和中划线，且必须以字母或数字开头和结尾；项目内唯一（不区分大小写）。不传时由 Name 自动生成</p>
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug

    @property
    def Branches(self):
        r"""<p>关联的 Git 分支规则列表，支持 glob 通配符，单条最长 255 个字符；不能与项目内其他环境的分支规则重叠。不传默认为空</p>
        :rtype: list of str
        """
        return self._Branches

    @Branches.setter
    def Branches(self, Branches):
        self._Branches = Branches

    @property
    def AutoDeploy(self):
        r"""<p>推送关联分支时是否自动部署，默认 false</p>
        :rtype: bool
        """
        return self._AutoDeploy

    @AutoDeploy.setter
    def AutoDeploy(self, AutoDeploy):
        self._AutoDeploy = AutoDeploy

    @property
    def EnvVars(self):
        r"""<p>环境专属环境变量，创建后作用域固定为当前环境</p>
        :rtype: list of EnvironmentVariableInput
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Name = params.get("Name")
        self._Slug = params.get("Slug")
        self._Branches = params.get("Branches")
        self._AutoDeploy = params.get("AutoDeploy")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvironmentVariableInput()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateEnvironmentResponse(AbstractModel):
    r"""CreateEnvironment返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Slug: <p>创建成功的环境标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Slug: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Slug = None
        self._RequestId = None

    @property
    def Slug(self):
        r"""<p>创建成功的环境标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Slug = params.get("Slug")
        self._RequestId = params.get("RequestId")


class CreateEventSubscriptionsRequest(AbstractModel):
    r"""CreateEventSubscriptions请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _EventTypes: <p>订阅的事件类型列表，至少 1 个。取值：deployment.created（部署创建）、deployment.building（部署构建中）、deployment.succeeded（部署成功）、deployment.failed（部署失败）、deployment.promoted（部署发布）、project.created（项目创建）、project.deleted（项目删除）、project.updated（项目更新）、domain.added（域名添加）、domain.verified（域名验证通过）、domain.ssl.issued（域名证书签发）</p>
        :type EventTypes: list of str
        :param _NotificationType: <p>通知方式。取值：webhook（Webhook 推送）、internal（站内信）</p>
        :type NotificationType: str
        :param _ProjectIds: <p>订阅的项目 ID 列表，单个 ID 长度 6~64。不传表示订阅站点下全部项目（含后续新建项目）</p>
        :type ProjectIds: list of str
        :param _TargetUrl: <p>Webhook 推送地址，必须以 http:// 或 https:// 开头，最长 500 个字符。NotificationType 为 webhook 时必填</p>
        :type TargetUrl: str
        :param _WebhookToken: <p>Webhook 鉴权 Token，长度 8~128，推送时携带供接收方校验来源。不传时自动生成并在出参中返回</p>
        :type WebhookToken: str
        :param _IsActive: <p>是否启用订阅，默认 true</p>
        :type IsActive: bool
        """
        self._ZoneId = None
        self._EventTypes = None
        self._NotificationType = None
        self._ProjectIds = None
        self._TargetUrl = None
        self._WebhookToken = None
        self._IsActive = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def EventTypes(self):
        r"""<p>订阅的事件类型列表，至少 1 个。取值：deployment.created（部署创建）、deployment.building（部署构建中）、deployment.succeeded（部署成功）、deployment.failed（部署失败）、deployment.promoted（部署发布）、project.created（项目创建）、project.deleted（项目删除）、project.updated（项目更新）、domain.added（域名添加）、domain.verified（域名验证通过）、domain.ssl.issued（域名证书签发）</p>
        :rtype: list of str
        """
        return self._EventTypes

    @EventTypes.setter
    def EventTypes(self, EventTypes):
        self._EventTypes = EventTypes

    @property
    def NotificationType(self):
        r"""<p>通知方式。取值：webhook（Webhook 推送）、internal（站内信）</p>
        :rtype: str
        """
        return self._NotificationType

    @NotificationType.setter
    def NotificationType(self, NotificationType):
        self._NotificationType = NotificationType

    @property
    def ProjectIds(self):
        r"""<p>订阅的项目 ID 列表，单个 ID 长度 6~64。不传表示订阅站点下全部项目（含后续新建项目）</p>
        :rtype: list of str
        """
        return self._ProjectIds

    @ProjectIds.setter
    def ProjectIds(self, ProjectIds):
        self._ProjectIds = ProjectIds

    @property
    def TargetUrl(self):
        r"""<p>Webhook 推送地址，必须以 http:// 或 https:// 开头，最长 500 个字符。NotificationType 为 webhook 时必填</p>
        :rtype: str
        """
        return self._TargetUrl

    @TargetUrl.setter
    def TargetUrl(self, TargetUrl):
        self._TargetUrl = TargetUrl

    @property
    def WebhookToken(self):
        r"""<p>Webhook 鉴权 Token，长度 8~128，推送时携带供接收方校验来源。不传时自动生成并在出参中返回</p>
        :rtype: str
        """
        return self._WebhookToken

    @WebhookToken.setter
    def WebhookToken(self, WebhookToken):
        self._WebhookToken = WebhookToken

    @property
    def IsActive(self):
        r"""<p>是否启用订阅，默认 true</p>
        :rtype: bool
        """
        return self._IsActive

    @IsActive.setter
    def IsActive(self, IsActive):
        self._IsActive = IsActive


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._EventTypes = params.get("EventTypes")
        self._NotificationType = params.get("NotificationType")
        self._ProjectIds = params.get("ProjectIds")
        self._TargetUrl = params.get("TargetUrl")
        self._WebhookToken = params.get("WebhookToken")
        self._IsActive = params.get("IsActive")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateEventSubscriptionsResponse(AbstractModel):
    r"""CreateEventSubscriptions返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SubscriptionId: <p>订阅 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SubscriptionId: str
        :param _WebhookToken: <p>Webhook 鉴权 Token。请妥善保存，查询接口不会再返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WebhookToken: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SubscriptionId = None
        self._WebhookToken = None
        self._RequestId = None

    @property
    def SubscriptionId(self):
        r"""<p>订阅 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubscriptionId

    @SubscriptionId.setter
    def SubscriptionId(self, SubscriptionId):
        self._SubscriptionId = SubscriptionId

    @property
    def WebhookToken(self):
        r"""<p>Webhook 鉴权 Token。请妥善保存，查询接口不会再返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._WebhookToken

    @WebhookToken.setter
    def WebhookToken(self, WebhookToken):
        self._WebhookToken = WebhookToken

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SubscriptionId = params.get("SubscriptionId")
        self._WebhookToken = params.get("WebhookToken")
        self._RequestId = params.get("RequestId")


class CreateKVNamespaceRequest(AbstractModel):
    r"""CreateKVNamespace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _Name: <p>命名空间名称，1–50 位 ASCII 字母、数字、下划线或短横线；短横线不能位于首尾，也不能连续</p>
        :type Name: str
        """
        self._ZoneId = None
        self._Name = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Name(self):
        r"""<p>命名空间名称，1–50 位 ASCII 字母、数字、下划线或短横线；短横线不能位于首尾，也不能连续</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateKVNamespaceResponse(AbstractModel):
    r"""CreateKVNamespace返回参数结构体

    """

    def __init__(self):
        r"""
        :param _NamespaceId: <p>新创建命名空间的 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NamespaceId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._NamespaceId = None
        self._RequestId = None

    @property
    def NamespaceId(self):
        r"""<p>新创建命名空间的 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._NamespaceId = params.get("NamespaceId")
        self._RequestId = params.get("RequestId")


class CreateProjectRequest(AbstractModel):
    r"""CreateProject请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _Name: <p>项目名称</p>
        :type Name: str
        :param _Channel: <p>创建来源。Template、Custom、CLI、Guest</p>
        :type Channel: str
        :param _Provider: <p>代码来源。Upload、Github、Gitee、Gitlab、Coding</p>
        :type Provider: str
        :param _Source: <p>接入方标识</p>
        :type Source: str
        :param _Area: <p>加速区域。mainland、overseas、global</p>
        :type Area: str
        :param _NodeJsVersion: <p>Node.js 版本。14.21.3、16.20.2、18.20.4、20.18.0、22.11.0、22.17.1、22.21.1、24.5.0、24.11.0、24.18.0</p>
        :type NodeJsVersion: str
        :param _RootDir: <p>项目根目录</p>
        :type RootDir: str
        :param _OutputDir: <p>构建产物目录</p>
        :type OutputDir: str
        :param _BuildCmd: <p>构建命令</p>
        :type BuildCmd: str
        :param _InstallCmd: <p>安装命令</p>
        :type InstallCmd: str
        :param _Framework: <p>框架</p>
        :type Framework: str
        :param _TemplateId: <p>模板 ID</p>
        :type TemplateId: str
        :param _RepoUrl: <p>仓库地址</p>
        :type RepoUrl: str
        :param _RepoOwner: <p>仓库所有者</p>
        :type RepoOwner: str
        :param _RepoName: <p>仓库名称</p>
        :type RepoName: str
        :param _RepoBranch: <p>生产分支</p>
        :type RepoBranch: str
        :param _EnvVars: <p>初始环境变量</p>
        :type EnvVars: list of EnvVar
        :param _Namespace: <p>Coding 命名空间。Provider 为 Coding 时使用</p>
        :type Namespace: str
        :param _CodingProjectId: <p>Coding 项目 ID。Provider 为 Coding 时使用</p>
        :type CodingProjectId: int
        :param _BuildMachine: <p>构建规格</p><p>枚举值：</p><ul><li>standard： 4C6G，默认档，所有套餐可用</li><li>enhanced： 8C14G，专业版及以上可用；低配套餐声明时按 standard 处理并提示升级</li></ul>
        :type BuildMachine: str
        """
        self._ZoneId = None
        self._Name = None
        self._Channel = None
        self._Provider = None
        self._Source = None
        self._Area = None
        self._NodeJsVersion = None
        self._RootDir = None
        self._OutputDir = None
        self._BuildCmd = None
        self._InstallCmd = None
        self._Framework = None
        self._TemplateId = None
        self._RepoUrl = None
        self._RepoOwner = None
        self._RepoName = None
        self._RepoBranch = None
        self._EnvVars = None
        self._Namespace = None
        self._CodingProjectId = None
        self._BuildMachine = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Name(self):
        r"""<p>项目名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Channel(self):
        r"""<p>创建来源。Template、Custom、CLI、Guest</p>
        :rtype: str
        """
        return self._Channel

    @Channel.setter
    def Channel(self, Channel):
        self._Channel = Channel

    @property
    def Provider(self):
        r"""<p>代码来源。Upload、Github、Gitee、Gitlab、Coding</p>
        :rtype: str
        """
        return self._Provider

    @Provider.setter
    def Provider(self, Provider):
        self._Provider = Provider

    @property
    def Source(self):
        r"""<p>接入方标识</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Area(self):
        r"""<p>加速区域。mainland、overseas、global</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def NodeJsVersion(self):
        r"""<p>Node.js 版本。14.21.3、16.20.2、18.20.4、20.18.0、22.11.0、22.17.1、22.21.1、24.5.0、24.11.0、24.18.0</p>
        :rtype: str
        """
        return self._NodeJsVersion

    @NodeJsVersion.setter
    def NodeJsVersion(self, NodeJsVersion):
        self._NodeJsVersion = NodeJsVersion

    @property
    def RootDir(self):
        r"""<p>项目根目录</p>
        :rtype: str
        """
        return self._RootDir

    @RootDir.setter
    def RootDir(self, RootDir):
        self._RootDir = RootDir

    @property
    def OutputDir(self):
        r"""<p>构建产物目录</p>
        :rtype: str
        """
        return self._OutputDir

    @OutputDir.setter
    def OutputDir(self, OutputDir):
        self._OutputDir = OutputDir

    @property
    def BuildCmd(self):
        r"""<p>构建命令</p>
        :rtype: str
        """
        return self._BuildCmd

    @BuildCmd.setter
    def BuildCmd(self, BuildCmd):
        self._BuildCmd = BuildCmd

    @property
    def InstallCmd(self):
        r"""<p>安装命令</p>
        :rtype: str
        """
        return self._InstallCmd

    @InstallCmd.setter
    def InstallCmd(self, InstallCmd):
        self._InstallCmd = InstallCmd

    @property
    def Framework(self):
        r"""<p>框架</p>
        :rtype: str
        """
        return self._Framework

    @Framework.setter
    def Framework(self, Framework):
        self._Framework = Framework

    @property
    def TemplateId(self):
        r"""<p>模板 ID</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def RepoUrl(self):
        r"""<p>仓库地址</p>
        :rtype: str
        """
        return self._RepoUrl

    @RepoUrl.setter
    def RepoUrl(self, RepoUrl):
        self._RepoUrl = RepoUrl

    @property
    def RepoOwner(self):
        r"""<p>仓库所有者</p>
        :rtype: str
        """
        return self._RepoOwner

    @RepoOwner.setter
    def RepoOwner(self, RepoOwner):
        self._RepoOwner = RepoOwner

    @property
    def RepoName(self):
        r"""<p>仓库名称</p>
        :rtype: str
        """
        return self._RepoName

    @RepoName.setter
    def RepoName(self, RepoName):
        self._RepoName = RepoName

    @property
    def RepoBranch(self):
        r"""<p>生产分支</p>
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def EnvVars(self):
        r"""<p>初始环境变量</p>
        :rtype: list of EnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars

    @property
    def Namespace(self):
        r"""<p>Coding 命名空间。Provider 为 Coding 时使用</p>
        :rtype: str
        """
        return self._Namespace

    @Namespace.setter
    def Namespace(self, Namespace):
        self._Namespace = Namespace

    @property
    def CodingProjectId(self):
        r"""<p>Coding 项目 ID。Provider 为 Coding 时使用</p>
        :rtype: int
        """
        return self._CodingProjectId

    @CodingProjectId.setter
    def CodingProjectId(self, CodingProjectId):
        self._CodingProjectId = CodingProjectId

    @property
    def BuildMachine(self):
        r"""<p>构建规格</p><p>枚举值：</p><ul><li>standard： 4C6G，默认档，所有套餐可用</li><li>enhanced： 8C14G，专业版及以上可用；低配套餐声明时按 standard 处理并提示升级</li></ul>
        :rtype: str
        """
        return self._BuildMachine

    @BuildMachine.setter
    def BuildMachine(self, BuildMachine):
        self._BuildMachine = BuildMachine


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Name = params.get("Name")
        self._Channel = params.get("Channel")
        self._Provider = params.get("Provider")
        self._Source = params.get("Source")
        self._Area = params.get("Area")
        self._NodeJsVersion = params.get("NodeJsVersion")
        self._RootDir = params.get("RootDir")
        self._OutputDir = params.get("OutputDir")
        self._BuildCmd = params.get("BuildCmd")
        self._InstallCmd = params.get("InstallCmd")
        self._Framework = params.get("Framework")
        self._TemplateId = params.get("TemplateId")
        self._RepoUrl = params.get("RepoUrl")
        self._RepoOwner = params.get("RepoOwner")
        self._RepoName = params.get("RepoName")
        self._RepoBranch = params.get("RepoBranch")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        self._Namespace = params.get("Namespace")
        self._CodingProjectId = params.get("CodingProjectId")
        self._BuildMachine = params.get("BuildMachine")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateProjectResponse(AbstractModel):
    r"""CreateProject返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ProjectId: <p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ProjectId = None
        self._RequestId = None

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ProjectId = params.get("ProjectId")
        self._RequestId = params.get("RequestId")


class CreateTenantTokenRequest(AbstractModel):
    r"""CreateTenantToken请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _Name: <p>Token 名称，1 到 128 个字符</p>
        :type Name: str
        :param _TenantId: <p>租户 ID，最长 64 个字符。子 Token 只能访问用同一 TenantId 创建的项目</p>
        :type TenantId: str
        :param _Expired: <p>有效期，从签发时起算</p><p>取值范围：[10, 315360000]</p><p>单位：秒</p>
        :type Expired: int
        """
        self._ZoneId = None
        self._Name = None
        self._TenantId = None
        self._Expired = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Name(self):
        r"""<p>Token 名称，1 到 128 个字符</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TenantId(self):
        r"""<p>租户 ID，最长 64 个字符。子 Token 只能访问用同一 TenantId 创建的项目</p>
        :rtype: str
        """
        return self._TenantId

    @TenantId.setter
    def TenantId(self, TenantId):
        self._TenantId = TenantId

    @property
    def Expired(self):
        r"""<p>有效期，从签发时起算</p><p>取值范围：[10, 315360000]</p><p>单位：秒</p>
        :rtype: int
        """
        return self._Expired

    @Expired.setter
    def Expired(self, Expired):
        self._Expired = Expired


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Name = params.get("Name")
        self._TenantId = params.get("TenantId")
        self._Expired = params.get("Expired")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateTenantTokenResponse(AbstractModel):
    r"""CreateTenantToken返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TokenData: <p>签发的子 Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TokenData: :class:`tencentcloud.makers.v20261113.models.TenantTokenData`
        :param _AppId: <p>账号 AppId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppId: int
        :param _Uin: <p>主账号 Uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Uin: str
        :param _SubAccountUin: <p>调用方子账号 Uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SubAccountUin: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TokenData = None
        self._AppId = None
        self._Uin = None
        self._SubAccountUin = None
        self._RequestId = None

    @property
    def TokenData(self):
        r"""<p>签发的子 Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.TenantTokenData`
        """
        return self._TokenData

    @TokenData.setter
    def TokenData(self, TokenData):
        self._TokenData = TokenData

    @property
    def AppId(self):
        r"""<p>账号 AppId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""<p>主账号 Uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def SubAccountUin(self):
        r"""<p>调用方子账号 Uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubAccountUin

    @SubAccountUin.setter
    def SubAccountUin(self, SubAccountUin):
        self._SubAccountUin = SubAccountUin

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("TokenData") is not None:
            self._TokenData = TenantTokenData()
            self._TokenData._deserialize(params.get("TokenData"))
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._SubAccountUin = params.get("SubAccountUin")
        self._RequestId = params.get("RequestId")


class CreateZoneCustomDomainRequest(AbstractModel):
    r"""CreateZoneCustomDomain请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Domain: <p>自定义域名</p>
        :type Domain: str
        :param _Env: <p>环境 slug。不传时由后端决定</p>
        :type Env: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Domain = None
        self._Env = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Domain(self):
        r"""<p>自定义域名</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Env(self):
        r"""<p>环境 slug。不传时由后端决定</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Domain = params.get("Domain")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateZoneCustomDomainResponse(AbstractModel):
    r"""CreateZoneCustomDomain返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Domain: <p>域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Domain: str
        :param _Id: <p>域名配置 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Domain = None
        self._Id = None
        self._RequestId = None

    @property
    def Domain(self):
        r"""<p>域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Id(self):
        r"""<p>域名配置 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Domain = params.get("Domain")
        self._Id = params.get("Id")
        self._RequestId = params.get("RequestId")


class CustomDomainInput(AbstractModel):
    r"""绑定自定义域名时的域名项

    """

    def __init__(self):
        r"""
        :param _Domain: <p>域名</p>
        :type Domain: str
        :param _CertificateId: <p>证书 ID</p>
        :type CertificateId: str
        :param _Status: <p>校验状态。Verify、Pass、Fail</p>
        :type Status: str
        :param _NoCertificate: <p>是否不申请证书</p>
        :type NoCertificate: bool
        """
        self._Domain = None
        self._CertificateId = None
        self._Status = None
        self._NoCertificate = None

    @property
    def Domain(self):
        r"""<p>域名</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def CertificateId(self):
        r"""<p>证书 ID</p>
        :rtype: str
        """
        return self._CertificateId

    @CertificateId.setter
    def CertificateId(self, CertificateId):
        self._CertificateId = CertificateId

    @property
    def Status(self):
        r"""<p>校验状态。Verify、Pass、Fail</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def NoCertificate(self):
        r"""<p>是否不申请证书</p>
        :rtype: bool
        """
        return self._NoCertificate

    @NoCertificate.setter
    def NoCertificate(self, NoCertificate):
        self._NoCertificate = NoCertificate


    def _deserialize(self, params):
        self._Domain = params.get("Domain")
        self._CertificateId = params.get("CertificateId")
        self._Status = params.get("Status")
        self._NoCertificate = params.get("NoCertificate")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CustomDomainItem(AbstractModel):
    r"""自定义域名

    """

    def __init__(self):
        r"""
        :param _Domain: <p>域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Domain: str
        """
        self._Domain = None

    @property
    def Domain(self):
        r"""<p>域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain


    def _deserialize(self, params):
        self._Domain = params.get("Domain")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Database(AbstractModel):
    r"""平台托管 PostgreSQL 数据库

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID，makers- 加 8 位小写字母或数字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _Name: <p>数据库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _DisplayName: <p>展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DisplayName: str
        :param _Plan: <p>按站点推导的套餐。plan-free、plan-makers-pro、plan-makers-business。库数上限按这个套餐算</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Plan: str
        :param _Region: <p>库所在地域。ap-guangzhou、ap-singapore。这是库地域，不是公共参数 Region</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _ZoneId: <p>库归属站点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ZoneId: str
        :param _Status: <p>库状态。CREATING、READY、MIGRATING、DELETING、DELETED、FAILED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _FailureCode: <p>失败码。成功时为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailureCode: str
        :param _StorageOverLimit: <p>存储达到配额、库已被设为只读时为 true。查询失败按 false</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageOverLimit: bool
        :param _DataApiHost: <p>Data API 主机名。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataApiHost: str
        :param _DataApiUrl: <p>Data API 地址，https://{DataApiHost}/rest/v1。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataApiUrl: str
        :param _PublishableKey: <p>Data API 可公开密钥，pk_ 开头。台账里没有时不返回。sk_ 只在 RevealDatabaseCredential 下发</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PublishableKey: str
        :param _CreatedOn: <p>创建时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        :param _ModifiedOn: <p>最后修改时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedOn: str
        """
        self._DatabaseId = None
        self._Name = None
        self._DisplayName = None
        self._Plan = None
        self._Region = None
        self._ZoneId = None
        self._Status = None
        self._FailureCode = None
        self._StorageOverLimit = None
        self._DataApiHost = None
        self._DataApiUrl = None
        self._PublishableKey = None
        self._CreatedOn = None
        self._ModifiedOn = None

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID，makers- 加 8 位小写字母或数字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Name(self):
        r"""<p>数据库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DisplayName(self):
        r"""<p>展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Plan(self):
        r"""<p>按站点推导的套餐。plan-free、plan-makers-pro、plan-makers-business。库数上限按这个套餐算</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Plan

    @Plan.setter
    def Plan(self, Plan):
        self._Plan = Plan

    @property
    def Region(self):
        r"""<p>库所在地域。ap-guangzhou、ap-singapore。这是库地域，不是公共参数 Region</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def ZoneId(self):
        r"""<p>库归属站点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Status(self):
        r"""<p>库状态。CREATING、READY、MIGRATING、DELETING、DELETED、FAILED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailureCode(self):
        r"""<p>失败码。成功时为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FailureCode

    @FailureCode.setter
    def FailureCode(self, FailureCode):
        self._FailureCode = FailureCode

    @property
    def StorageOverLimit(self):
        r"""<p>存储达到配额、库已被设为只读时为 true。查询失败按 false</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._StorageOverLimit

    @StorageOverLimit.setter
    def StorageOverLimit(self, StorageOverLimit):
        self._StorageOverLimit = StorageOverLimit

    @property
    def DataApiHost(self):
        r"""<p>Data API 主机名。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataApiHost

    @DataApiHost.setter
    def DataApiHost(self, DataApiHost):
        self._DataApiHost = DataApiHost

    @property
    def DataApiUrl(self):
        r"""<p>Data API 地址，https://{DataApiHost}/rest/v1。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl

    @property
    def PublishableKey(self):
        r"""<p>Data API 可公开密钥，pk_ 开头。台账里没有时不返回。sk_ 只在 RevealDatabaseCredential 下发</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PublishableKey

    @PublishableKey.setter
    def PublishableKey(self, PublishableKey):
        self._PublishableKey = PublishableKey

    @property
    def CreatedOn(self):
        r"""<p>创建时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>最后修改时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._Name = params.get("Name")
        self._DisplayName = params.get("DisplayName")
        self._Plan = params.get("Plan")
        self._Region = params.get("Region")
        self._ZoneId = params.get("ZoneId")
        self._Status = params.get("Status")
        self._FailureCode = params.get("FailureCode")
        self._StorageOverLimit = params.get("StorageOverLimit")
        self._DataApiHost = params.get("DataApiHost")
        self._DataApiUrl = params.get("DataApiUrl")
        self._PublishableKey = params.get("PublishableKey")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DatabaseBinding(AbstractModel):
    r"""数据库已绑定的项目

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>绑定记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BindingId: str
        :param _ProjectId: <p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _Alias: <p>环境变量前缀</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Alias: str
        :param _CreatedOn: <p>绑定时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        """
        self._BindingId = None
        self._ProjectId = None
        self._Alias = None
        self._CreatedOn = None

    @property
    def BindingId(self):
        r"""<p>绑定记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>环境变量前缀</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def CreatedOn(self):
        r"""<p>绑定时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        self._CreatedOn = params.get("CreatedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DatabaseFilter(AbstractModel):
    r"""数据库列表过滤条件

    """

    def __init__(self):
        r"""
        :param _Name: <p>库名前缀匹配，LIKE 通配符已转义。最长 64</p>
        :type Name: str
        :param _Status: <p>精确匹配。CREATING、READY、MIGRATING、DELETING、FAILED。不接受 DELETED</p>
        :type Status: str
        :param _Region: <p>库地域精确匹配。ap-guangzhou、ap-singapore</p>
        :type Region: str
        :param _ZoneId: <p>站点精确匹配。最长 64</p>
        :type ZoneId: str
        """
        self._Name = None
        self._Status = None
        self._Region = None
        self._ZoneId = None

    @property
    def Name(self):
        r"""<p>库名前缀匹配，LIKE 通配符已转义。最长 64</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Status(self):
        r"""<p>精确匹配。CREATING、READY、MIGRATING、DELETING、FAILED。不接受 DELETED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Region(self):
        r"""<p>库地域精确匹配。ap-guangzhou、ap-singapore</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def ZoneId(self):
        r"""<p>站点精确匹配。最长 64</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Status = params.get("Status")
        self._Region = params.get("Region")
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DatabaseTable(AbstractModel):
    r"""public 下的表或视图

    """

    def __init__(self):
        r"""
        :param _Name: <p>表名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Type: <p>BASE TABLE、VIEW 等</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        """
        self._Name = None
        self._Type = None

    @property
    def Name(self):
        r"""<p>表名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""<p>BASE TABLE、VIEW 等</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteDatabaseRequest(AbstractModel):
    r"""DeleteDatabase请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
        :type DatabaseId: str
        """
        self._ZoneId = None
        self._DatabaseId = None

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteDatabaseResponse(AbstractModel):
    r"""DeleteDatabase返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _Status: <p>成功时为 DELETED。</p><p>成功为 DELETED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Status = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Status(self):
        r"""<p>成功时为 DELETED。</p><p>成功为 DELETED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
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
        self._DatabaseId = params.get("DatabaseId")
        self._Status = params.get("Status")
        self._RequestId = params.get("RequestId")


class DeleteEnvironmentRequest(AbstractModel):
    r"""DeleteEnvironment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Slug: <p>要删除的环境标识（不区分大小写）</p>
        :type Slug: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Slug = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Slug(self):
        r"""<p>要删除的环境标识（不区分大小写）</p>
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Slug = params.get("Slug")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteEnvironmentResponse(AbstractModel):
    r"""DeleteEnvironment返回参数结构体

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


class DeleteEventSubscriptionsRequest(AbstractModel):
    r"""DeleteEventSubscriptions请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _SubscriptionIds: <p>要删除的订阅 ID 列表，每项为数字字符串，最多 100 个</p>
        :type SubscriptionIds: list of str
        """
        self._ZoneId = None
        self._SubscriptionIds = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def SubscriptionIds(self):
        r"""<p>要删除的订阅 ID 列表，每项为数字字符串，最多 100 个</p>
        :rtype: list of str
        """
        return self._SubscriptionIds

    @SubscriptionIds.setter
    def SubscriptionIds(self, SubscriptionIds):
        self._SubscriptionIds = SubscriptionIds


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._SubscriptionIds = params.get("SubscriptionIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteEventSubscriptionsResponse(AbstractModel):
    r"""DeleteEventSubscriptions返回参数结构体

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


class DeleteKVNamespaceRequest(AbstractModel):
    r"""DeleteKVNamespace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _NamespaceId: <p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :type NamespaceId: str
        """
        self._ZoneId = None
        self._NamespaceId = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteKVNamespaceResponse(AbstractModel):
    r"""DeleteKVNamespace返回参数结构体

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


class DeleteKVRecordRequest(AbstractModel):
    r"""DeleteKVRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _NamespaceId: <p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :type NamespaceId: str
        :param _Key: <p>UTF-8 文本，1–512 字节；保留空格，不允许 C0/C1 控制字符（含 DEL）或未配对的 UTF-16 代理项</p>
        :type Key: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Key = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Key(self):
        r"""<p>UTF-8 文本，1–512 字节；保留空格，不允许 C0/C1 控制字符（含 DEL）或未配对的 UTF-16 代理项</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Key = params.get("Key")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteKVRecordResponse(AbstractModel):
    r"""DeleteKVRecord返回参数结构体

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


class DeletePlatformMiddlewareRequest(AbstractModel):
    r"""DeletePlatformMiddleware请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间ID。</p>
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""<p>工作空间ID。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeletePlatformMiddlewareResponse(AbstractModel):
    r"""DeletePlatformMiddleware返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间ID。</p>
        :type ZoneId: str
        :param _Published: <p>中间件生效状态。false为中间件已下线。</p>
        :type Published: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ZoneId = None
        self._Published = None
        self._RequestId = None

    @property
    def ZoneId(self):
        r"""<p>工作空间ID。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Published(self):
        r"""<p>中间件生效状态。false为中间件已下线。</p>
        :rtype: bool
        """
        return self._Published

    @Published.setter
    def Published(self, Published):
        self._Published = Published

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Published = params.get("Published")
        self._RequestId = params.get("RequestId")


class DeleteProjectCustomDomainsRequest(AbstractModel):
    r"""DeleteProjectCustomDomains请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _CustomDomains: <p>要解绑的域名</p>
        :type CustomDomains: list of str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._CustomDomains = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def CustomDomains(self):
        r"""<p>要解绑的域名</p>
        :rtype: list of str
        """
        return self._CustomDomains

    @CustomDomains.setter
    def CustomDomains(self, CustomDomains):
        self._CustomDomains = CustomDomains


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._CustomDomains = params.get("CustomDomains")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteProjectCustomDomainsResponse(AbstractModel):
    r"""DeleteProjectCustomDomains返回参数结构体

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


class DeleteProjectEnvsRequest(AbstractModel):
    r"""DeleteProjectEnvs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _EnvVars: <p>要删除的环境变量。传 Key（或 Id），Value 必填但不参与匹配</p>
        :type EnvVars: list of EnvVar
        """
        self._ZoneId = None
        self._ProjectId = None
        self._EnvVars = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def EnvVars(self):
        r"""<p>要删除的环境变量。传 Key（或 Id），Value 必填但不参与匹配</p>
        :rtype: list of EnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteProjectEnvsResponse(AbstractModel):
    r"""DeleteProjectEnvs返回参数结构体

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


class DeleteProjectRequest(AbstractModel):
    r"""DeleteProject请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteProjectResponse(AbstractModel):
    r"""DeleteProject返回参数结构体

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


class DeleteTokensRequest(AbstractModel):
    r"""DeleteTokens请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _TokenIds: <p>要删除的 Token ID 列表</p>
        :type TokenIds: list of str
        :param _TenantId: <p>租户 ID。传了就作废该租户下的全部子 Token</p>
        :type TenantId: str
        """
        self._ZoneId = None
        self._TokenIds = None
        self._TenantId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def TokenIds(self):
        r"""<p>要删除的 Token ID 列表</p>
        :rtype: list of str
        """
        return self._TokenIds

    @TokenIds.setter
    def TokenIds(self, TokenIds):
        self._TokenIds = TokenIds

    @property
    def TenantId(self):
        r"""<p>租户 ID。传了就作废该租户下的全部子 Token</p>
        :rtype: str
        """
        return self._TenantId

    @TenantId.setter
    def TenantId(self, TenantId):
        self._TenantId = TenantId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._TokenIds = params.get("TokenIds")
        self._TenantId = params.get("TenantId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteTokensResponse(AbstractModel):
    r"""DeleteTokens返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DeleteCount: <p>删除的 Token 数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeleteCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DeleteCount = None
        self._RequestId = None

    @property
    def DeleteCount(self):
        r"""<p>删除的 Token 数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DeleteCount

    @DeleteCount.setter
    def DeleteCount(self, DeleteCount):
        self._DeleteCount = DeleteCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DeleteCount = params.get("DeleteCount")
        self._RequestId = params.get("RequestId")


class Deployment(AbstractModel):
    r"""部署记录

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeploymentId: str
        :param _ProjectId: <p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _Status: <p>Success、Failed、Process、Invalid、Pending、Timeout、Cancelled</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _OriginalStatus: <p>部署被移除前的原始状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OriginalStatus: str
        :param _Code: <p>构建退出码，0 表示成功</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Code: int
        :param _BuildCost: <p>构建耗时，单位毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BuildCost: str
        :param _ViaMeta: <p>触发来源。Github、ReDeploy、Api、Coding、Gitee、Upload、Gitlab</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ViaMeta: str
        :param _Env: <p>环境 slug</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Env: str
        :param _RepoBranch: <p>分支</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoBranch: str
        :param _RepoCommitHash: <p>提交哈希</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoCommitHash: str
        :param _RepoCommitMsg: <p>提交说明</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoCommitMsg: str
        :param _PreviewUrl: <p>本次部署的访问地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PreviewUrl: str
        :param _ProjectUrl: <p>项目默认域名地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectUrl: str
        :param _UsedInProd: <p>是否为当前生产版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UsedInProd: bool
        :param _CoverUrl: <p>封面地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CoverUrl: str
        :param _MetaData: <p>路由配置，JSON 字符串</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MetaData: str
        :param _DplRepoUrl: <p>本次部署使用的仓库地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DplRepoUrl: str
        :param _CreatedOn: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        :param _ModifiedOn: <p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedOn: str
        """
        self._DeploymentId = None
        self._ProjectId = None
        self._Status = None
        self._OriginalStatus = None
        self._Code = None
        self._BuildCost = None
        self._ViaMeta = None
        self._Env = None
        self._RepoBranch = None
        self._RepoCommitHash = None
        self._RepoCommitMsg = None
        self._PreviewUrl = None
        self._ProjectUrl = None
        self._UsedInProd = None
        self._CoverUrl = None
        self._MetaData = None
        self._DplRepoUrl = None
        self._CreatedOn = None
        self._ModifiedOn = None

    @property
    def DeploymentId(self):
        r"""<p>部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Status(self):
        r"""<p>Success、Failed、Process、Invalid、Pending、Timeout、Cancelled</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def OriginalStatus(self):
        r"""<p>部署被移除前的原始状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._OriginalStatus

    @OriginalStatus.setter
    def OriginalStatus(self, OriginalStatus):
        self._OriginalStatus = OriginalStatus

    @property
    def Code(self):
        r"""<p>构建退出码，0 表示成功</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Code

    @Code.setter
    def Code(self, Code):
        self._Code = Code

    @property
    def BuildCost(self):
        r"""<p>构建耗时，单位毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BuildCost

    @BuildCost.setter
    def BuildCost(self, BuildCost):
        self._BuildCost = BuildCost

    @property
    def ViaMeta(self):
        r"""<p>触发来源。Github、ReDeploy、Api、Coding、Gitee、Upload、Gitlab</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ViaMeta

    @ViaMeta.setter
    def ViaMeta(self, ViaMeta):
        self._ViaMeta = ViaMeta

    @property
    def Env(self):
        r"""<p>环境 slug</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def RepoBranch(self):
        r"""<p>分支</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def RepoCommitHash(self):
        r"""<p>提交哈希</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoCommitHash

    @RepoCommitHash.setter
    def RepoCommitHash(self, RepoCommitHash):
        self._RepoCommitHash = RepoCommitHash

    @property
    def RepoCommitMsg(self):
        r"""<p>提交说明</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoCommitMsg

    @RepoCommitMsg.setter
    def RepoCommitMsg(self, RepoCommitMsg):
        self._RepoCommitMsg = RepoCommitMsg

    @property
    def PreviewUrl(self):
        r"""<p>本次部署的访问地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PreviewUrl

    @PreviewUrl.setter
    def PreviewUrl(self, PreviewUrl):
        self._PreviewUrl = PreviewUrl

    @property
    def ProjectUrl(self):
        r"""<p>项目默认域名地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectUrl

    @ProjectUrl.setter
    def ProjectUrl(self, ProjectUrl):
        self._ProjectUrl = ProjectUrl

    @property
    def UsedInProd(self):
        r"""<p>是否为当前生产版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._UsedInProd

    @UsedInProd.setter
    def UsedInProd(self, UsedInProd):
        self._UsedInProd = UsedInProd

    @property
    def CoverUrl(self):
        r"""<p>封面地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CoverUrl

    @CoverUrl.setter
    def CoverUrl(self, CoverUrl):
        self._CoverUrl = CoverUrl

    @property
    def MetaData(self):
        r"""<p>路由配置，JSON 字符串</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._MetaData

    @MetaData.setter
    def MetaData(self, MetaData):
        self._MetaData = MetaData

    @property
    def DplRepoUrl(self):
        r"""<p>本次部署使用的仓库地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DplRepoUrl

    @DplRepoUrl.setter
    def DplRepoUrl(self, DplRepoUrl):
        self._DplRepoUrl = DplRepoUrl

    @property
    def CreatedOn(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._ProjectId = params.get("ProjectId")
        self._Status = params.get("Status")
        self._OriginalStatus = params.get("OriginalStatus")
        self._Code = params.get("Code")
        self._BuildCost = params.get("BuildCost")
        self._ViaMeta = params.get("ViaMeta")
        self._Env = params.get("Env")
        self._RepoBranch = params.get("RepoBranch")
        self._RepoCommitHash = params.get("RepoCommitHash")
        self._RepoCommitMsg = params.get("RepoCommitMsg")
        self._PreviewUrl = params.get("PreviewUrl")
        self._ProjectUrl = params.get("ProjectUrl")
        self._UsedInProd = params.get("UsedInProd")
        self._CoverUrl = params.get("CoverUrl")
        self._MetaData = params.get("MetaData")
        self._DplRepoUrl = params.get("DplRepoUrl")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeploymentFilter(AbstractModel):
    r"""部署列表过滤条件

    """

    def __init__(self):
        r"""
        :param _Name: <p>过滤字段。ProjectId、DeploymentId、Name、Status、StartTime、EndTime、RepoBranch</p>
        :type Name: str
        :param _Values: <p>过滤值</p>
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""<p>过滤字段。ProjectId、DeploymentId、Name、Status、StartTime、EndTime、RepoBranch</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""<p>过滤值</p>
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
        


class DescribeAgentMetricsByZoneRequest(AbstractModel):
    r"""DescribeAgentMetricsByZone请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _StartTime: <p>开始时间，Unix 秒（与 EndTime 配合；不传时按 TimeRange 生效）</p>
        :type StartTime: int
        :param _EndTime: <p>结束时间，Unix 秒</p>
        :type EndTime: int
        :param _TimeRange: <p>快捷时间范围：15min、30min、1hour、6hour、24hour、3day、7day、14day、30day，默认 24hour</p>
        :type TimeRange: str
        :param _Environment: <p>环境过滤：all、production、preview，默认 all</p>
        :type Environment: str
        :param _Offset: <p>页号（从 0 起，跳过条数 = Offset × Limit），仅作用于 Projects 明细</p>
        :type Offset: int
        :param _Limit: <p>每页项目数上限（1~100，默认 10），仅作用于 Projects 明细</p>
        :type Limit: int
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._TimeRange = None
        self._Environment = None
        self._Offset = None
        self._Limit = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>开始时间，Unix 秒（与 EndTime 配合；不传时按 TimeRange 生效）</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间，Unix 秒</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def TimeRange(self):
        r"""<p>快捷时间范围：15min、30min、1hour、6hour、24hour、3day、7day、14day、30day，默认 24hour</p>
        :rtype: str
        """
        return self._TimeRange

    @TimeRange.setter
    def TimeRange(self, TimeRange):
        self._TimeRange = TimeRange

    @property
    def Environment(self):
        r"""<p>环境过滤：all、production、preview，默认 all</p>
        :rtype: str
        """
        return self._Environment

    @Environment.setter
    def Environment(self, Environment):
        self._Environment = Environment

    @property
    def Offset(self):
        r"""<p>页号（从 0 起，跳过条数 = Offset × Limit），仅作用于 Projects 明细</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页项目数上限（1~100，默认 10），仅作用于 Projects 明细</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._TimeRange = params.get("TimeRange")
        self._Environment = params.get("Environment")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentMetricsByZoneResponse(AbstractModel):
    r"""DescribeAgentMetricsByZone返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Overview: <p>概览 KPI 指标列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Overview: list of AgentOverviewItem
        :param _Charts: <p>时序图表列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Charts: list of AgentMetricChart
        :param _Total: <p>站点下全量 Agent 项目数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Total: int
        :param _Projects: <p>当前页按项目拆分的明细列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Projects: list of AgentZoneProjectMetric
        :param _HitLimit: <p>是否触达 APM 单次返回上限</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type HitLimit: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Overview = None
        self._Charts = None
        self._Total = None
        self._Projects = None
        self._HitLimit = None
        self._RequestId = None

    @property
    def Overview(self):
        r"""<p>概览 KPI 指标列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of AgentOverviewItem
        """
        return self._Overview

    @Overview.setter
    def Overview(self, Overview):
        self._Overview = Overview

    @property
    def Charts(self):
        r"""<p>时序图表列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of AgentMetricChart
        """
        return self._Charts

    @Charts.setter
    def Charts(self, Charts):
        self._Charts = Charts

    @property
    def Total(self):
        r"""<p>站点下全量 Agent 项目数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Projects(self):
        r"""<p>当前页按项目拆分的明细列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of AgentZoneProjectMetric
        """
        return self._Projects

    @Projects.setter
    def Projects(self, Projects):
        self._Projects = Projects

    @property
    def HitLimit(self):
        r"""<p>是否触达 APM 单次返回上限</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._HitLimit

    @HitLimit.setter
    def HitLimit(self, HitLimit):
        self._HitLimit = HitLimit

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Overview") is not None:
            self._Overview = []
            for item in params.get("Overview"):
                obj = AgentOverviewItem()
                obj._deserialize(item)
                self._Overview.append(obj)
        if params.get("Charts") is not None:
            self._Charts = []
            for item in params.get("Charts"):
                obj = AgentMetricChart()
                obj._deserialize(item)
                self._Charts.append(obj)
        self._Total = params.get("Total")
        if params.get("Projects") is not None:
            self._Projects = []
            for item in params.get("Projects"):
                obj = AgentZoneProjectMetric()
                obj._deserialize(item)
                self._Projects.append(obj)
        self._HitLimit = params.get("HitLimit")
        self._RequestId = params.get("RequestId")


class DescribeBlobStatsRequest(AbstractModel):
    r"""DescribeBlobStats请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _Granularity: <p>聚合粒度：5min、1hour、1day</p>
        :type Granularity: str
        :param _StartTime: <p>UTC 开始时间，格式 YYYY-MM-DD HH:mm:ss</p>
        :type StartTime: str
        :param _EndTime: <p>UTC 结束时间，格式 YYYY-MM-DD HH:mm:ss</p>
        :type EndTime: str
        :param _ProjectId: <p>项目 ID，不传则按站点汇总</p>
        :type ProjectId: str
        :param _TimezoneOffset: <p>时区偏移（分钟，UTC 以东为正，如 UTC+8 为 480）</p>
        :type TimezoneOffset: int
        """
        self._ZoneId = None
        self._Granularity = None
        self._StartTime = None
        self._EndTime = None
        self._ProjectId = None
        self._TimezoneOffset = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Granularity(self):
        r"""<p>聚合粒度：5min、1hour、1day</p>
        :rtype: str
        """
        return self._Granularity

    @Granularity.setter
    def Granularity(self, Granularity):
        self._Granularity = Granularity

    @property
    def StartTime(self):
        r"""<p>UTC 开始时间，格式 YYYY-MM-DD HH:mm:ss</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>UTC 结束时间，格式 YYYY-MM-DD HH:mm:ss</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def ProjectId(self):
        r"""<p>项目 ID，不传则按站点汇总</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def TimezoneOffset(self):
        r"""<p>时区偏移（分钟，UTC 以东为正，如 UTC+8 为 480）</p>
        :rtype: int
        """
        return self._TimezoneOffset

    @TimezoneOffset.setter
    def TimezoneOffset(self, TimezoneOffset):
        self._TimezoneOffset = TimezoneOffset


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Granularity = params.get("Granularity")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._ProjectId = params.get("ProjectId")
        self._TimezoneOffset = params.get("TimezoneOffset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBlobStatsResponse(AbstractModel):
    r"""DescribeBlobStats返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TimeSeries: <p>请求与流量时序列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TimeSeries: list of BlobTimeSeriesItem
        :param _Storage: <p>存储容量快照曲线</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Storage: list of BlobStoragePoint
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TimeSeries = None
        self._Storage = None
        self._RequestId = None

    @property
    def TimeSeries(self):
        r"""<p>请求与流量时序列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of BlobTimeSeriesItem
        """
        return self._TimeSeries

    @TimeSeries.setter
    def TimeSeries(self, TimeSeries):
        self._TimeSeries = TimeSeries

    @property
    def Storage(self):
        r"""<p>存储容量快照曲线</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of BlobStoragePoint
        """
        return self._Storage

    @Storage.setter
    def Storage(self, Storage):
        self._Storage = Storage

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("TimeSeries") is not None:
            self._TimeSeries = []
            for item in params.get("TimeSeries"):
                obj = BlobTimeSeriesItem()
                obj._deserialize(item)
                self._TimeSeries.append(obj)
        if params.get("Storage") is not None:
            self._Storage = []
            for item in params.get("Storage"):
                obj = BlobStoragePoint()
                obj._deserialize(item)
                self._Storage.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeCloudFunctionMetricsRequest(AbstractModel):
    r"""DescribeCloudFunctionMetrics请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _StartTime: <p>开始时间，带显式时区的严格 ISO 8601（Z 或 ±HH:mm）</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间，格式同 StartTime</p>
        :type EndTime: str
        :param _Interval: <p>聚合粒度：5min（跨度 ≤ 3 天）、hour（≤ 8 天）、day（≤ 32 天）</p>
        :type Interval: str
        :param _Metrics: <p>非空指标列表：request_count、duration、mem_usage、mem_duration、status_code、path_top、error_rate</p>
        :type Metrics: list of str
        :param _ProjectId: <p>项目 ID，按单项目过滤</p>
        :type ProjectId: str
        :param _ProjectType: <p>项目类型：cloud_function、agent</p>
        :type ProjectType: str
        :param _Env: <p>部署环境 slug（大小写敏感）：Production、Preview</p>
        :type Env: str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._Metrics = None
        self._ProjectId = None
        self._ProjectType = None
        self._Env = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>开始时间，带显式时区的严格 ISO 8601（Z 或 ±HH:mm）</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间，格式同 StartTime</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>聚合粒度：5min（跨度 ≤ 3 天）、hour（≤ 8 天）、day（≤ 32 天）</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Metrics(self):
        r"""<p>非空指标列表：request_count、duration、mem_usage、mem_duration、status_code、path_top、error_rate</p>
        :rtype: list of str
        """
        return self._Metrics

    @Metrics.setter
    def Metrics(self, Metrics):
        self._Metrics = Metrics

    @property
    def ProjectId(self):
        r"""<p>项目 ID，按单项目过滤</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def ProjectType(self):
        r"""<p>项目类型：cloud_function、agent</p>
        :rtype: str
        """
        return self._ProjectType

    @ProjectType.setter
    def ProjectType(self, ProjectType):
        self._ProjectType = ProjectType

    @property
    def Env(self):
        r"""<p>部署环境 slug（大小写敏感）：Production、Preview</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        self._Metrics = params.get("Metrics")
        self._ProjectId = params.get("ProjectId")
        self._ProjectType = params.get("ProjectType")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCloudFunctionMetricsResponse(AbstractModel):
    r"""DescribeCloudFunctionMetrics返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>时序指标数据</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>时序指标数据</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsData`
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
        if params.get("Data") is not None:
            self._Data = CloudFunctionMetricsData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeCloudFunctionProjectRequestCountRequest(AbstractModel):
    r"""DescribeCloudFunctionProjectRequestCount请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _StartTime: <p>开始时间，带显式时区的严格 ISO 8601；跨度上限 32 天</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间，格式同 StartTime</p>
        :type EndTime: str
        :param _ProjectType: <p>项目类型：cloud_function、agent</p>
        :type ProjectType: str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._ProjectType = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>开始时间，带显式时区的严格 ISO 8601；跨度上限 32 天</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间，格式同 StartTime</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def ProjectType(self):
        r"""<p>项目类型：cloud_function、agent</p>
        :rtype: str
        """
        return self._ProjectType

    @ProjectType.setter
    def ProjectType(self, ProjectType):
        self._ProjectType = ProjectType


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._ProjectType = params.get("ProjectType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCloudFunctionProjectRequestCountResponse(AbstractModel):
    r"""DescribeCloudFunctionProjectRequestCount返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>项目请求数聚合结果</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: :class:`tencentcloud.makers.v20261113.models.CloudFunctionProjectRequestCountData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>项目请求数聚合结果</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionProjectRequestCountData`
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
        if params.get("Data") is not None:
            self._Data = CloudFunctionProjectRequestCountData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeCosTempTokenRequest(AbstractModel):
    r"""DescribeCosTempToken请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectName: <p>项目名称。临时路径按它拼接</p>
        :type ProjectName: str
        :param _ProjectId: <p>项目 ID。不传 ProjectName 时用来反查项目名</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._ProjectName = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectName(self):
        r"""<p>项目名称。临时路径按它拼接</p>
        :rtype: str
        """
        return self._ProjectName

    @ProjectName.setter
    def ProjectName(self, ProjectName):
        self._ProjectName = ProjectName

    @property
    def ProjectId(self):
        r"""<p>项目 ID。不传 ProjectName 时用来反查项目名</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectName = params.get("ProjectName")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCosTempTokenResponse(AbstractModel):
    r"""DescribeCosTempToken返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Bucket: <p>COS 桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Bucket: str
        :param _Region: <p>COS 地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _TargetPath: <p>上传路径，格式 appId/projectName/时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TargetPath: str
        :param _ExpiredTime: <p>临时密钥过期时间，Unix 秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpiredTime: int
        :param _Expiration: <p>临时密钥过期时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Expiration: str
        :param _Credentials: <p>临时密钥</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Credentials: :class:`tencentcloud.makers.v20261113.models.CosCredentials`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Bucket = None
        self._Region = None
        self._TargetPath = None
        self._ExpiredTime = None
        self._Expiration = None
        self._Credentials = None
        self._RequestId = None

    @property
    def Bucket(self):
        r"""<p>COS 桶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Bucket

    @Bucket.setter
    def Bucket(self, Bucket):
        self._Bucket = Bucket

    @property
    def Region(self):
        r"""<p>COS 地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def TargetPath(self):
        r"""<p>上传路径，格式 appId/projectName/时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TargetPath

    @TargetPath.setter
    def TargetPath(self, TargetPath):
        self._TargetPath = TargetPath

    @property
    def ExpiredTime(self):
        r"""<p>临时密钥过期时间，Unix 秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ExpiredTime

    @ExpiredTime.setter
    def ExpiredTime(self, ExpiredTime):
        self._ExpiredTime = ExpiredTime

    @property
    def Expiration(self):
        r"""<p>临时密钥过期时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Expiration

    @Expiration.setter
    def Expiration(self, Expiration):
        self._Expiration = Expiration

    @property
    def Credentials(self):
        r"""<p>临时密钥</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.CosCredentials`
        """
        return self._Credentials

    @Credentials.setter
    def Credentials(self, Credentials):
        self._Credentials = Credentials

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Bucket = params.get("Bucket")
        self._Region = params.get("Region")
        self._TargetPath = params.get("TargetPath")
        self._ExpiredTime = params.get("ExpiredTime")
        self._Expiration = params.get("Expiration")
        if params.get("Credentials") is not None:
            self._Credentials = CosCredentials()
            self._Credentials._deserialize(params.get("Credentials"))
        self._RequestId = params.get("RequestId")


class DescribeDatabaseBindingsRequest(AbstractModel):
    r"""DescribeDatabaseBindings请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _DatabaseId: <p>库 ID</p>
        :type DatabaseId: str
        """
        self._ZoneId = None
        self._DatabaseId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>库 ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabaseBindingsResponse(AbstractModel):
    r"""DescribeDatabaseBindings返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Bindings: <p>绑定列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Bindings: list of DatabaseBinding
        :param _TotalCount: <p>总条数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Bindings = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Bindings(self):
        r"""<p>绑定列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DatabaseBinding
        """
        return self._Bindings

    @Bindings.setter
    def Bindings(self, Bindings):
        self._Bindings = Bindings

    @property
    def TotalCount(self):
        r"""<p>总条数</p>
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
        if params.get("Bindings") is not None:
            self._Bindings = []
            for item in params.get("Bindings"):
                obj = DatabaseBinding()
                obj._deserialize(item)
                self._Bindings.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeDatabaseDetailRequest(AbstractModel):
    r"""DescribeDatabaseDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID，makers- 加 8 位小写字母或数字</p>
        :type DatabaseId: str
        """
        self._ZoneId = None
        self._DatabaseId = None

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID，makers- 加 8 位小写字母或数字</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabaseDetailResponse(AbstractModel):
    r"""DescribeDatabaseDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>平台托管 PostgreSQL 的库 ID，makers- 加 8 位小写字母或数字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _Name: <p>数据库名称。</p><p>数据库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _DisplayName: <p>数据库展示名称。</p><p>展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DisplayName: str
        :param _Plan: <p>生效套餐，配额按此套餐计算。</p><p>按站点推导的套餐。plan-free、plan-makers-pro、plan-makers-business。库数上限按这个套餐算</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Plan: str
        :param _Region: <p>数据库所在地域，不是公共请求接入地域。</p><p>库所在地域。ap-guangzhou、ap-singapore。这是库地域，不是公共参数 Region</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _ZoneId: <p>数据库归属工作空间。</p><p>库归属站点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ZoneId: str
        :param _Status: <p>库状态：CREATING、READY、MIGRATING、DELETING、DELETED 或 FAILED。</p><p>库状态。CREATING、READY、MIGRATING、DELETING、DELETED、FAILED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _FailureCode: <p>建库失败码，例如 ProvisionFailed；成功时为 null。</p><p>失败码。成功时为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailureCode: str
        :param _StorageOverLimit: <p>是否因存储超限被设为只读；读取失败时为 false。</p><p>存储达到配额、库已被设为只读时为 true。查询失败按 false</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageOverLimit: bool
        :param _DataApiHost: <p>Data API 主机名；不可用时不返回。</p><p>Data API 主机名。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataApiHost: str
        :param _DataApiUrl: <p>Data API 地址；不可用时不返回。</p><p>Data API 地址，https://{DataApiHost}/rest/v1。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataApiUrl: str
        :param _PublishableKey: <p>Data API 可公开密钥，以 pk_ 开头；没有时不返回。</p><p>Data API 可公开密钥，pk_ 开头。台账里没有时不返回。sk_ 只在 RevealDatabaseCredential 下发</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PublishableKey: str
        :param _CreatedOn: <p>创建时间。</p><p>创建时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        :param _ModifiedOn: <p>最后修改时间。</p><p>最后修改时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedOn: str
        :param _StorageUsedBytes: <p>数据库实际磁盘用量（字节）；仅 READY 且读到用量时返回，缺省不等于 0。</p>
        :type StorageUsedBytes: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Name = None
        self._DisplayName = None
        self._Plan = None
        self._Region = None
        self._ZoneId = None
        self._Status = None
        self._FailureCode = None
        self._StorageOverLimit = None
        self._DataApiHost = None
        self._DataApiUrl = None
        self._PublishableKey = None
        self._CreatedOn = None
        self._ModifiedOn = None
        self._StorageUsedBytes = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>平台托管 PostgreSQL 的库 ID，makers- 加 8 位小写字母或数字</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Name(self):
        r"""<p>数据库名称。</p><p>数据库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DisplayName(self):
        r"""<p>数据库展示名称。</p><p>展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Plan(self):
        r"""<p>生效套餐，配额按此套餐计算。</p><p>按站点推导的套餐。plan-free、plan-makers-pro、plan-makers-business。库数上限按这个套餐算</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Plan

    @Plan.setter
    def Plan(self, Plan):
        self._Plan = Plan

    @property
    def Region(self):
        r"""<p>数据库所在地域，不是公共请求接入地域。</p><p>库所在地域。ap-guangzhou、ap-singapore。这是库地域，不是公共参数 Region</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def ZoneId(self):
        r"""<p>数据库归属工作空间。</p><p>库归属站点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Status(self):
        r"""<p>库状态：CREATING、READY、MIGRATING、DELETING、DELETED 或 FAILED。</p><p>库状态。CREATING、READY、MIGRATING、DELETING、DELETED、FAILED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailureCode(self):
        r"""<p>建库失败码，例如 ProvisionFailed；成功时为 null。</p><p>失败码。成功时为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FailureCode

    @FailureCode.setter
    def FailureCode(self, FailureCode):
        self._FailureCode = FailureCode

    @property
    def StorageOverLimit(self):
        r"""<p>是否因存储超限被设为只读；读取失败时为 false。</p><p>存储达到配额、库已被设为只读时为 true。查询失败按 false</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._StorageOverLimit

    @StorageOverLimit.setter
    def StorageOverLimit(self, StorageOverLimit):
        self._StorageOverLimit = StorageOverLimit

    @property
    def DataApiHost(self):
        r"""<p>Data API 主机名；不可用时不返回。</p><p>Data API 主机名。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataApiHost

    @DataApiHost.setter
    def DataApiHost(self, DataApiHost):
        self._DataApiHost = DataApiHost

    @property
    def DataApiUrl(self):
        r"""<p>Data API 地址；不可用时不返回。</p><p>Data API 地址，https://{DataApiHost}/rest/v1。未知地域时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl

    @property
    def PublishableKey(self):
        r"""<p>Data API 可公开密钥，以 pk_ 开头；没有时不返回。</p><p>Data API 可公开密钥，pk_ 开头。台账里没有时不返回。sk_ 只在 RevealDatabaseCredential 下发</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PublishableKey

    @PublishableKey.setter
    def PublishableKey(self, PublishableKey):
        self._PublishableKey = PublishableKey

    @property
    def CreatedOn(self):
        r"""<p>创建时间。</p><p>创建时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>最后修改时间。</p><p>最后修改时间，ISO 8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def StorageUsedBytes(self):
        r"""<p>数据库实际磁盘用量（字节）；仅 READY 且读到用量时返回，缺省不等于 0。</p>
        :rtype: int
        """
        return self._StorageUsedBytes

    @StorageUsedBytes.setter
    def StorageUsedBytes(self, StorageUsedBytes):
        self._StorageUsedBytes = StorageUsedBytes

    @property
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
        self._Name = params.get("Name")
        self._DisplayName = params.get("DisplayName")
        self._Plan = params.get("Plan")
        self._Region = params.get("Region")
        self._ZoneId = params.get("ZoneId")
        self._Status = params.get("Status")
        self._FailureCode = params.get("FailureCode")
        self._StorageOverLimit = params.get("StorageOverLimit")
        self._DataApiHost = params.get("DataApiHost")
        self._DataApiUrl = params.get("DataApiUrl")
        self._PublishableKey = params.get("PublishableKey")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        self._StorageUsedBytes = params.get("StorageUsedBytes")
        self._RequestId = params.get("RequestId")


class DescribeDatabaseObjectsRequest(AbstractModel):
    r"""DescribeDatabaseObjects请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _DatabaseId: <p>库 ID。库必须 READY</p>
        :type DatabaseId: str
        """
        self._ZoneId = None
        self._DatabaseId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>库 ID。库必须 READY</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabaseObjectsResponse(AbstractModel):
    r"""DescribeDatabaseObjects返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _Tables: <p>public 下的表和视图</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tables: list of DatabaseTable
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Tables = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Tables(self):
        r"""<p>public 下的表和视图</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of DatabaseTable
        """
        return self._Tables

    @Tables.setter
    def Tables(self, Tables):
        self._Tables = Tables

    @property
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
        if params.get("Tables") is not None:
            self._Tables = []
            for item in params.get("Tables"):
                obj = DatabaseTable()
                obj._deserialize(item)
                self._Tables.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeDatabaseQuotaRequest(AbstractModel):
    r"""DescribeDatabaseQuota请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabaseQuotaResponse(AbstractModel):
    r"""DescribeDatabaseQuota返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Plan: <p>回显入参套餐。缺省 plan-free</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Plan: str
        :param _Limit: <p>该套餐的库数上限。白名单 AppId 为 9007199254740991，表示不封顶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Limit: int
        :param _Used: <p>该 AppId 下未删除的库数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Used: int
        :param _StorageQuotaMb: <p>套餐单库存储上限（MB）</p><p>默认值：100</p><p>Free 100、Pro 8192、Business 153600。</p>
        :type StorageQuotaMb: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Plan = None
        self._Limit = None
        self._Used = None
        self._StorageQuotaMb = None
        self._RequestId = None

    @property
    def Plan(self):
        r"""<p>回显入参套餐。缺省 plan-free</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Plan

    @Plan.setter
    def Plan(self, Plan):
        self._Plan = Plan

    @property
    def Limit(self):
        r"""<p>该套餐的库数上限。白名单 AppId 为 9007199254740991，表示不封顶</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Used(self):
        r"""<p>该 AppId 下未删除的库数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Used

    @Used.setter
    def Used(self, Used):
        self._Used = Used

    @property
    def StorageQuotaMb(self):
        r"""<p>套餐单库存储上限（MB）</p><p>默认值：100</p><p>Free 100、Pro 8192、Business 153600。</p>
        :rtype: int
        """
        return self._StorageQuotaMb

    @StorageQuotaMb.setter
    def StorageQuotaMb(self, StorageQuotaMb):
        self._StorageQuotaMb = StorageQuotaMb

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Plan = params.get("Plan")
        self._Limit = params.get("Limit")
        self._Used = params.get("Used")
        self._StorageQuotaMb = params.get("StorageQuotaMb")
        self._RequestId = params.get("RequestId")


class DescribeDatabasesRequest(AbstractModel):
    r"""DescribeDatabases请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _PageNumber: <p>页码，从 1 起。不传 PageSize 时被忽略</p>
        :type PageNumber: int
        :param _PageSize: <p>每页条数，1~100。不传则返回全部</p>
        :type PageSize: int
        :param _Filters: <p>过滤条件。一个对象</p>
        :type Filters: :class:`tencentcloud.makers.v20261113.models.DatabaseFilter`
        """
        self._ZoneId = None
        self._PageNumber = None
        self._PageSize = None
        self._Filters = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def PageNumber(self):
        r"""<p>页码，从 1 起。不传 PageSize 时被忽略</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>每页条数，1~100。不传则返回全部</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Filters(self):
        r"""<p>过滤条件。一个对象</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.DatabaseFilter`
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        if params.get("Filters") is not None:
            self._Filters = DatabaseFilter()
            self._Filters._deserialize(params.get("Filters"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabasesResponse(AbstractModel):
    r"""DescribeDatabases返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Databases: <p>数据库列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Databases: list of Database
        :param _TotalCount: <p>过滤后的总条数，忽略分页</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Databases = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Databases(self):
        r"""<p>数据库列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Database
        """
        return self._Databases

    @Databases.setter
    def Databases(self, Databases):
        self._Databases = Databases

    @property
    def TotalCount(self):
        r"""<p>过滤后的总条数，忽略分页</p>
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
        if params.get("Databases") is not None:
            self._Databases = []
            for item in params.get("Databases"):
                obj = Database()
                obj._deserialize(item)
                self._Databases.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeDeploymentLogRequest(AbstractModel):
    r"""DescribeDeploymentLog请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _DeploymentId: <p>部署 ID</p>
        :type DeploymentId: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._DeploymentId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def DeploymentId(self):
        r"""<p>部署 ID</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._DeploymentId = params.get("DeploymentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeploymentLogResponse(AbstractModel):
    r"""DescribeDeploymentLog返回参数结构体

    """

    def __init__(self):
        r"""
        :param _LogUrl: <p>构建日志地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LogUrl: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._LogUrl = None
        self._RequestId = None

    @property
    def LogUrl(self):
        r"""<p>构建日志地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LogUrl

    @LogUrl.setter
    def LogUrl(self, LogUrl):
        self._LogUrl = LogUrl

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._LogUrl = params.get("LogUrl")
        self._RequestId = params.get("RequestId")


class DescribeDeploymentsRequest(AbstractModel):
    r"""DescribeDeployments请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _DeploymentIds: <p>按部署 ID 查询</p>
        :type DeploymentIds: list of str
        :param _Filters: <p>过滤条件</p>
        :type Filters: list of DeploymentFilter
        :param _Offset: <p>偏移</p>
        :type Offset: int
        :param _Limit: <p>每页数量，最大 100</p>
        :type Limit: int
        :param _OrderBy: <p>CreatedOn 或 ModifiedOn</p>
        :type OrderBy: str
        :param _OrderType: <p>Asc 或 Desc</p>
        :type OrderType: str
        :param _StartTime: <p>开始时间</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间</p>
        :type EndTime: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._DeploymentIds = None
        self._Filters = None
        self._Offset = None
        self._Limit = None
        self._OrderBy = None
        self._OrderType = None
        self._StartTime = None
        self._EndTime = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def DeploymentIds(self):
        r"""<p>按部署 ID 查询</p>
        :rtype: list of str
        """
        return self._DeploymentIds

    @DeploymentIds.setter
    def DeploymentIds(self, DeploymentIds):
        self._DeploymentIds = DeploymentIds

    @property
    def Filters(self):
        r"""<p>过滤条件</p>
        :rtype: list of DeploymentFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""<p>偏移</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页数量，最大 100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderBy(self):
        r"""<p>CreatedOn 或 ModifiedOn</p>
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def OrderType(self):
        r"""<p>Asc 或 Desc</p>
        :rtype: str
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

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


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._DeploymentIds = params.get("DeploymentIds")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = DeploymentFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderBy = params.get("OrderBy")
        self._OrderType = params.get("OrderType")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeploymentsResponse(AbstractModel):
    r"""DescribeDeployments返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _Deployments: <p>部署列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Deployments: list of Deployment
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Deployments = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Deployments(self):
        r"""<p>部署列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Deployment
        """
        return self._Deployments

    @Deployments.setter
    def Deployments(self, Deployments):
        self._Deployments = Deployments

    @property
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
        if params.get("Deployments") is not None:
            self._Deployments = []
            for item in params.get("Deployments"):
                obj = Deployment()
                obj._deserialize(item)
                self._Deployments.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeEnvironmentsRequest(AbstractModel):
    r"""DescribeEnvironments请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEnvironmentsResponse(AbstractModel):
    r"""DescribeEnvironments返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _Environments: <p>环境列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Environments: list of Environment
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Environments = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Environments(self):
        r"""<p>环境列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Environment
        """
        return self._Environments

    @Environments.setter
    def Environments(self, Environments):
        self._Environments = Environments

    @property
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
        if params.get("Environments") is not None:
            self._Environments = []
            for item in params.get("Environments"):
                obj = Environment()
                obj._deserialize(item)
                self._Environments.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeEventSubscriptionsRequest(AbstractModel):
    r"""DescribeEventSubscriptions请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _PageNumber: <p>页码，从 1 开始</p>
        :type PageNumber: int
        :param _PageSize: <p>每页条数，取值 1~100</p>
        :type PageSize: int
        :param _ProjectId: <p>按项目 ID 筛选，返回订阅了该项目或订阅了全部项目的记录</p>
        :type ProjectId: str
        :param _EventType: <p>按事件类型筛选，返回包含该事件类型的订阅。取值同 CreateEventSubscriptions 的 EventTypes</p>
        :type EventType: str
        :param _NotificationType: <p>按通知方式筛选。取值：webhook（Webhook 推送）、internal（站内信）</p>
        :type NotificationType: str
        :param _IsActive: <p>按启用状态筛选</p>
        :type IsActive: bool
        """
        self._ZoneId = None
        self._PageNumber = None
        self._PageSize = None
        self._ProjectId = None
        self._EventType = None
        self._NotificationType = None
        self._IsActive = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def PageNumber(self):
        r"""<p>页码，从 1 开始</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>每页条数，取值 1~100</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def ProjectId(self):
        r"""<p>按项目 ID 筛选，返回订阅了该项目或订阅了全部项目的记录</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def EventType(self):
        r"""<p>按事件类型筛选，返回包含该事件类型的订阅。取值同 CreateEventSubscriptions 的 EventTypes</p>
        :rtype: str
        """
        return self._EventType

    @EventType.setter
    def EventType(self, EventType):
        self._EventType = EventType

    @property
    def NotificationType(self):
        r"""<p>按通知方式筛选。取值：webhook（Webhook 推送）、internal（站内信）</p>
        :rtype: str
        """
        return self._NotificationType

    @NotificationType.setter
    def NotificationType(self, NotificationType):
        self._NotificationType = NotificationType

    @property
    def IsActive(self):
        r"""<p>按启用状态筛选</p>
        :rtype: bool
        """
        return self._IsActive

    @IsActive.setter
    def IsActive(self, IsActive):
        self._IsActive = IsActive


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._ProjectId = params.get("ProjectId")
        self._EventType = params.get("EventType")
        self._NotificationType = params.get("NotificationType")
        self._IsActive = params.get("IsActive")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEventSubscriptionsResponse(AbstractModel):
    r"""DescribeEventSubscriptions返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>符合条件的订阅总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _SubscriptionList: <p>订阅列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SubscriptionList: list of EventSubscription
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._SubscriptionList = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>符合条件的订阅总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def SubscriptionList(self):
        r"""<p>订阅列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of EventSubscription
        """
        return self._SubscriptionList

    @SubscriptionList.setter
    def SubscriptionList(self, SubscriptionList):
        self._SubscriptionList = SubscriptionList

    @property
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
        if params.get("SubscriptionList") is not None:
            self._SubscriptionList = []
            for item in params.get("SubscriptionList"):
                obj = EventSubscription()
                obj._deserialize(item)
                self._SubscriptionList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeKVBindingsRequest(AbstractModel):
    r"""DescribeKVBindings请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _NamespaceId: <p>精确筛选命名空间 ID，至少包含一个非空白字符</p>
        :type NamespaceId: str
        :param _ProjectId: <p>精确筛选本站项目 ID，至少包含一个非空白字符</p>
        :type ProjectId: str
        :param _Offset: <p>从第几行开始返回（从 0 计，不是页码）。仅接受非负安全整数，默认 0</p>
        :type Offset: int
        :param _Limit: <p>每页最多返回的行数，取值为 1–100 的整数，默认 20</p>
        :type Limit: int
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._ProjectId = None
        self._Offset = None
        self._Limit = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>精确筛选命名空间 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def ProjectId(self):
        r"""<p>精确筛选本站项目 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Offset(self):
        r"""<p>从第几行开始返回（从 0 计，不是页码）。仅接受非负安全整数，默认 0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页最多返回的行数，取值为 1–100 的整数，默认 20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._ProjectId = params.get("ProjectId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKVBindingsResponse(AbstractModel):
    r"""DescribeKVBindings返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>同时满足所有过滤条件的总行数，不受 Offset 和 Limit 影响</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _Bindings: <p>本页的绑定列表；本页无结果时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Bindings: list of KVBindingItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Bindings = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>同时满足所有过滤条件的总行数，不受 Offset 和 Limit 影响</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Bindings(self):
        r"""<p>本页的绑定列表；本页无结果时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of KVBindingItem
        """
        return self._Bindings

    @Bindings.setter
    def Bindings(self, Bindings):
        self._Bindings = Bindings

    @property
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
        if params.get("Bindings") is not None:
            self._Bindings = []
            for item in params.get("Bindings"):
                obj = KVBindingItem()
                obj._deserialize(item)
                self._Bindings.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeKVKeysRequest(AbstractModel):
    r"""DescribeKVKeys请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _NamespaceId: <p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :type NamespaceId: str
        :param _Prefix: <p>按键前缀过滤，不过滤时省略。提供时为 1–512 字节 UTF-8 文本，保留空格，不允许 C0/C1 控制字符（含 DEL）或未配对的 UTF-16 代理项</p>
        :type Prefix: str
        :param _Cursor: <p>不透明分页游标，1–4096 字节 UTF-8 文本，不允许未配对的 UTF-16 代理项。首页省略；后续页原样传入上页非空的 NextCursor，不要传空字符串</p>
        :type Cursor: str
        :param _Limit: <p>每页最多返回的键数；省略时为 20；范围 1–1000</p>
        :type Limit: int
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Prefix = None
        self._Cursor = None
        self._Limit = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Prefix(self):
        r"""<p>按键前缀过滤，不过滤时省略。提供时为 1–512 字节 UTF-8 文本，保留空格，不允许 C0/C1 控制字符（含 DEL）或未配对的 UTF-16 代理项</p>
        :rtype: str
        """
        return self._Prefix

    @Prefix.setter
    def Prefix(self, Prefix):
        self._Prefix = Prefix

    @property
    def Cursor(self):
        r"""<p>不透明分页游标，1–4096 字节 UTF-8 文本，不允许未配对的 UTF-16 代理项。首页省略；后续页原样传入上页非空的 NextCursor，不要传空字符串</p>
        :rtype: str
        """
        return self._Cursor

    @Cursor.setter
    def Cursor(self, Cursor):
        self._Cursor = Cursor

    @property
    def Limit(self):
        r"""<p>每页最多返回的键数；省略时为 20；范围 1–1000</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Prefix = params.get("Prefix")
        self._Cursor = params.get("Cursor")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKVKeysResponse(AbstractModel):
    r"""DescribeKVKeys返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Keys: <p>匹配的键名列表，不含值；没有匹配项时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Keys: list of str
        :param _NextCursor: <p>还有下一页时，作为下次请求的 Cursor 原样传入；末页为空字符串</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NextCursor: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Keys = None
        self._NextCursor = None
        self._RequestId = None

    @property
    def Keys(self):
        r"""<p>匹配的键名列表，不含值；没有匹配项时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Keys

    @Keys.setter
    def Keys(self, Keys):
        self._Keys = Keys

    @property
    def NextCursor(self):
        r"""<p>还有下一页时，作为下次请求的 Cursor 原样传入；末页为空字符串</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NextCursor

    @NextCursor.setter
    def NextCursor(self, NextCursor):
        self._NextCursor = NextCursor

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Keys = params.get("Keys")
        self._NextCursor = params.get("NextCursor")
        self._RequestId = params.get("RequestId")


class DescribeKVNamespacesRequest(AbstractModel):
    r"""DescribeKVNamespaces请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _NamespaceId: <p>精确筛选命名空间 ID，至少包含一个非空白字符</p>
        :type NamespaceId: str
        :param _Name: <p>按名称精确相等过滤，不支持 LIKE 模糊匹配。限 1–63 个 ASCII 字母、数字、下划线或短横线</p>
        :type Name: str
        :param _Offset: <p>从第几行开始返回（从 0 计，不是页码）。仅接受非负安全整数，默认 0</p>
        :type Offset: int
        :param _Limit: <p>每页最多返回的行数，取值为 1–100 的整数，默认 20</p>
        :type Limit: int
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Name = None
        self._Offset = None
        self._Limit = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>精确筛选命名空间 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Name(self):
        r"""<p>按名称精确相等过滤，不支持 LIKE 模糊匹配。限 1–63 个 ASCII 字母、数字、下划线或短横线</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Offset(self):
        r"""<p>从第几行开始返回（从 0 计，不是页码）。仅接受非负安全整数，默认 0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页最多返回的行数，取值为 1–100 的整数，默认 20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Name = params.get("Name")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKVNamespacesResponse(AbstractModel):
    r"""DescribeKVNamespaces返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>同时满足所有过滤条件的总行数，不受 Offset 和 Limit 影响</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _Namespaces: <p>本页的命名空间列表；本页无结果时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Namespaces: list of KVNamespaceItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Namespaces = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>同时满足所有过滤条件的总行数，不受 Offset 和 Limit 影响</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Namespaces(self):
        r"""<p>本页的命名空间列表；本页无结果时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of KVNamespaceItem
        """
        return self._Namespaces

    @Namespaces.setter
    def Namespaces(self, Namespaces):
        self._Namespaces = Namespaces

    @property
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
        if params.get("Namespaces") is not None:
            self._Namespaces = []
            for item in params.get("Namespaces"):
                obj = KVNamespaceItem()
                obj._deserialize(item)
                self._Namespaces.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeKVRecordRequest(AbstractModel):
    r"""DescribeKVRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _NamespaceId: <p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :type NamespaceId: str
        :param _Key: <p>UTF-8 文本，1–512 字节；保留空格，不允许 C0/C1 控制字符（含 DEL）或未配对的 UTF-16 代理项</p>
        :type Key: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Key = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Key(self):
        r"""<p>UTF-8 文本，1–512 字节；保留空格，不允许 C0/C1 控制字符（含 DEL）或未配对的 UTF-16 代理项</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Key = params.get("Key")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKVRecordResponse(AbstractModel):
    r"""DescribeKVRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Found: <p>键存在时为 true；仅在已确认该键不存在时为 false</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Found: bool
        :param _Value: <p>键存在时为文本，空文本也算命中；仅在已确认缺键时为 null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Found = None
        self._Value = None
        self._RequestId = None

    @property
    def Found(self):
        r"""<p>键存在时为 true；仅在已确认该键不存在时为 false</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._Found

    @Found.setter
    def Found(self, Found):
        self._Found = Found

    @property
    def Value(self):
        r"""<p>键存在时为文本，空文本也算命中；仅在已确认缺键时为 null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Found = params.get("Found")
        self._Value = params.get("Value")
        self._RequestId = params.get("RequestId")


class DescribePlatformMiddlewareEnvsRequest(AbstractModel):
    r"""DescribePlatformMiddlewareEnvs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: 站点 ID，须显式指定，至少包含一个非空白字符。
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""站点 ID，须显式指定，至少包含一个非空白字符。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePlatformMiddlewareEnvsResponse(AbstractModel):
    r"""DescribePlatformMiddlewareEnvs返回参数结构体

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


class DescribePlatformMiddlewareKvBindsRequest(AbstractModel):
    r"""DescribePlatformMiddlewareKvBinds请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: 站点 ID，须显式指定，至少包含一个非空白字符。
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""站点 ID，须显式指定，至少包含一个非空白字符。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePlatformMiddlewareKvBindsResponse(AbstractModel):
    r"""DescribePlatformMiddlewareKvBinds返回参数结构体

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


class DescribePlatformMiddlewareRequest(AbstractModel):
    r"""DescribePlatformMiddleware请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间ID。</p>
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""<p>工作空间ID。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePlatformMiddlewareResponse(AbstractModel):
    r"""DescribePlatformMiddleware返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Scripts: <p>中间件列表。</p>
        :type Scripts: list of MiddlewareScript
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Scripts = None
        self._RequestId = None

    @property
    def Scripts(self):
        r"""<p>中间件列表。</p>
        :rtype: list of MiddlewareScript
        """
        return self._Scripts

    @Scripts.setter
    def Scripts(self, Scripts):
        self._Scripts = Scripts

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Scripts") is not None:
            self._Scripts = []
            for item in params.get("Scripts"):
                obj = MiddlewareScript()
                obj._deserialize(item)
                self._Scripts.append(obj)
        self._RequestId = params.get("RequestId")


class DescribePlatformMiddlewareTokenRequest(AbstractModel):
    r"""DescribePlatformMiddlewareToken请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间ID。</p>
        :type ZoneId: str
        :param _FileName: <p>中间件文件名。</p>
        :type FileName: str
        """
        self._ZoneId = None
        self._FileName = None

    @property
    def ZoneId(self):
        r"""<p>工作空间ID。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def FileName(self):
        r"""<p>中间件文件名。</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._FileName = params.get("FileName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePlatformMiddlewareTokenResponse(AbstractModel):
    r"""DescribePlatformMiddlewareToken返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Bucket: <p>腾讯云 COS 桶。</p>
        :type Bucket: str
        :param _Region: <p>腾讯云 COS 地域。</p>
        :type Region: str
        :param _SourceKey: <p>实际上传路径，调用ModifyPlatformMiddleware时传入。</p>
        :type SourceKey: str
        :param _TmpSecretId: <p>腾讯云 COS 桶临时密钥ID。</p>
        :type TmpSecretId: str
        :param _TmpSecretKey: <p>腾讯云 COS 桶临时密钥Key。</p>
        :type TmpSecretKey: str
        :param _SessionToken: <p>腾讯云 COS Token。</p>
        :type SessionToken: str
        :param _ExpiredTime: <p>临时秘钥过期时间戳。</p><p>单位：秒</p>
        :type ExpiredTime: int
        :param _MaxFileSizeBytes: <p>可上传最大文件大小。</p><p>单位：字节</p>
        :type MaxFileSizeBytes: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Bucket = None
        self._Region = None
        self._SourceKey = None
        self._TmpSecretId = None
        self._TmpSecretKey = None
        self._SessionToken = None
        self._ExpiredTime = None
        self._MaxFileSizeBytes = None
        self._RequestId = None

    @property
    def Bucket(self):
        r"""<p>腾讯云 COS 桶。</p>
        :rtype: str
        """
        return self._Bucket

    @Bucket.setter
    def Bucket(self, Bucket):
        self._Bucket = Bucket

    @property
    def Region(self):
        r"""<p>腾讯云 COS 地域。</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def SourceKey(self):
        r"""<p>实际上传路径，调用ModifyPlatformMiddleware时传入。</p>
        :rtype: str
        """
        return self._SourceKey

    @SourceKey.setter
    def SourceKey(self, SourceKey):
        self._SourceKey = SourceKey

    @property
    def TmpSecretId(self):
        r"""<p>腾讯云 COS 桶临时密钥ID。</p>
        :rtype: str
        """
        return self._TmpSecretId

    @TmpSecretId.setter
    def TmpSecretId(self, TmpSecretId):
        self._TmpSecretId = TmpSecretId

    @property
    def TmpSecretKey(self):
        r"""<p>腾讯云 COS 桶临时密钥Key。</p>
        :rtype: str
        """
        return self._TmpSecretKey

    @TmpSecretKey.setter
    def TmpSecretKey(self, TmpSecretKey):
        self._TmpSecretKey = TmpSecretKey

    @property
    def SessionToken(self):
        r"""<p>腾讯云 COS Token。</p>
        :rtype: str
        """
        return self._SessionToken

    @SessionToken.setter
    def SessionToken(self, SessionToken):
        self._SessionToken = SessionToken

    @property
    def ExpiredTime(self):
        r"""<p>临时秘钥过期时间戳。</p><p>单位：秒</p>
        :rtype: int
        """
        return self._ExpiredTime

    @ExpiredTime.setter
    def ExpiredTime(self, ExpiredTime):
        self._ExpiredTime = ExpiredTime

    @property
    def MaxFileSizeBytes(self):
        r"""<p>可上传最大文件大小。</p><p>单位：字节</p>
        :rtype: int
        """
        return self._MaxFileSizeBytes

    @MaxFileSizeBytes.setter
    def MaxFileSizeBytes(self, MaxFileSizeBytes):
        self._MaxFileSizeBytes = MaxFileSizeBytes

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Bucket = params.get("Bucket")
        self._Region = params.get("Region")
        self._SourceKey = params.get("SourceKey")
        self._TmpSecretId = params.get("TmpSecretId")
        self._TmpSecretKey = params.get("TmpSecretKey")
        self._SessionToken = params.get("SessionToken")
        self._ExpiredTime = params.get("ExpiredTime")
        self._MaxFileSizeBytes = params.get("MaxFileSizeBytes")
        self._RequestId = params.get("RequestId")


class DescribeProjectDatabasesRequest(AbstractModel):
    r"""DescribeProjectDatabases请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID。</p><p>项目 ID</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID。</p><p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeProjectDatabasesResponse(AbstractModel):
    r"""DescribeProjectDatabases返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Databases: <p>项目绑定的未删除数据库。</p><p>已绑定的库</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Databases: list of ProjectDatabase
        :param _TotalCount: <p>匹配的总条数。</p><p>总条数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Databases = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Databases(self):
        r"""<p>项目绑定的未删除数据库。</p><p>已绑定的库</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ProjectDatabase
        """
        return self._Databases

    @Databases.setter
    def Databases(self, Databases):
        self._Databases = Databases

    @property
    def TotalCount(self):
        r"""<p>匹配的总条数。</p><p>总条数</p>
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
        if params.get("Databases") is not None:
            self._Databases = []
            for item in params.get("Databases"):
                obj = ProjectDatabase()
                obj._deserialize(item)
                self._Databases.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeProjectEnvsRequest(AbstractModel):
    r"""DescribeProjectEnvs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Env: <p>只返回该环境 slug 的变量</p>
        :type Env: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Env = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Env(self):
        r"""<p>只返回该环境 slug 的变量</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeProjectEnvsResponse(AbstractModel):
    r"""DescribeProjectEnvs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EnvVars: <p>环境变量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnvVars: list of EnvVar
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EnvVars = None
        self._RequestId = None

    @property
    def EnvVars(self):
        r"""<p>环境变量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of EnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeProjectsRequest(AbstractModel):
    r"""DescribeProjects请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _Offset: <p>页码偏移，从 0 开始。后端跳过 Offset * Limit 条</p>
        :type Offset: int
        :param _Limit: <p>每页数量，最大 100</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。Name 取值 ProjectId、Name、Status、Provider</p>
        :type Filters: list of ProjectFilter
        :param _ProjectIds: <p>按项目 ID 查询</p>
        :type ProjectIds: list of str
        :param _OrderBy: <p>排序字段。CreatedOn、ModifiedOn。默认 CreatedOn</p>
        :type OrderBy: str
        :param _OrderType: <p>排序方向。Asc、Desc、ASC、DESC。默认 DESC</p>
        :type OrderType: str
        :param _Source: <p>来源。drop 时只返回 Upload 项目</p>
        :type Source: str
        :param _Query: <p>按项目名称模糊搜索</p>
        :type Query: str
        """
        self._ZoneId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._ProjectIds = None
        self._OrderBy = None
        self._OrderType = None
        self._Source = None
        self._Query = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Offset(self):
        r"""<p>页码偏移，从 0 开始。后端跳过 Offset * Limit 条</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页数量，最大 100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。Name 取值 ProjectId、Name、Status、Provider</p>
        :rtype: list of ProjectFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def ProjectIds(self):
        r"""<p>按项目 ID 查询</p>
        :rtype: list of str
        """
        return self._ProjectIds

    @ProjectIds.setter
    def ProjectIds(self, ProjectIds):
        self._ProjectIds = ProjectIds

    @property
    def OrderBy(self):
        r"""<p>排序字段。CreatedOn、ModifiedOn。默认 CreatedOn</p>
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def OrderType(self):
        r"""<p>排序方向。Asc、Desc、ASC、DESC。默认 DESC</p>
        :rtype: str
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def Source(self):
        r"""<p>来源。drop 时只返回 Upload 项目</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Query(self):
        r"""<p>按项目名称模糊搜索</p>
        :rtype: str
        """
        return self._Query

    @Query.setter
    def Query(self, Query):
        self._Query = Query


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = ProjectFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._ProjectIds = params.get("ProjectIds")
        self._OrderBy = params.get("OrderBy")
        self._OrderType = params.get("OrderType")
        self._Source = params.get("Source")
        self._Query = params.get("Query")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeProjectsResponse(AbstractModel):
    r"""DescribeProjects返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _Projects: <p>项目列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Projects: list of Project
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Projects = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Projects(self):
        r"""<p>项目列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Project
        """
        return self._Projects

    @Projects.setter
    def Projects(self, Projects):
        self._Projects = Projects

    @property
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
        if params.get("Projects") is not None:
            self._Projects = []
            for item in params.get("Projects"):
                obj = Project()
                obj._deserialize(item)
                self._Projects.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeTimingFunctionAnalysisDataRequest(AbstractModel):
    r"""DescribeTimingFunctionAnalysisData请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _StartTime: <p>开始时间，ISO 8601 带时区</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间，ISO 8601 带时区</p>
        :type EndTime: str
        :param _Interval: <p>时间粒度：min、5min、hour、day</p>
        :type Interval: str
        :param _MetricNames: <p>指标名列表：function_requestCount、function_cpuCostTime、function_wallClockTime 及 p50/p90/p99 分位指标</p>
        :type MetricNames: list of str
        :param _Filters: <p>过滤条件列表</p>
        :type Filters: list of AnalysisFilter
        :param _Area: <p>统计地域：global、mainland、overseas</p>
        :type Area: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Env: <p>部署环境 slug</p>
        :type Env: str
        :param _Hosts: <p>指定域名列表</p>
        :type Hosts: list of str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._MetricNames = None
        self._Filters = None
        self._Area = None
        self._ProjectId = None
        self._Env = None
        self._Hosts = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>开始时间，ISO 8601 带时区</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间，ISO 8601 带时区</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>时间粒度：min、5min、hour、day</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def MetricNames(self):
        r"""<p>指标名列表：function_requestCount、function_cpuCostTime、function_wallClockTime 及 p50/p90/p99 分位指标</p>
        :rtype: list of str
        """
        return self._MetricNames

    @MetricNames.setter
    def MetricNames(self, MetricNames):
        self._MetricNames = MetricNames

    @property
    def Filters(self):
        r"""<p>过滤条件列表</p>
        :rtype: list of AnalysisFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Area(self):
        r"""<p>统计地域：global、mainland、overseas</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Env(self):
        r"""<p>部署环境 slug</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Hosts(self):
        r"""<p>指定域名列表</p>
        :rtype: list of str
        """
        return self._Hosts

    @Hosts.setter
    def Hosts(self, Hosts):
        self._Hosts = Hosts


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        self._MetricNames = params.get("MetricNames")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = AnalysisFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Area = params.get("Area")
        self._ProjectId = params.get("ProjectId")
        self._Env = params.get("Env")
        self._Hosts = params.get("Hosts")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTimingFunctionAnalysisDataResponse(AbstractModel):
    r"""DescribeTimingFunctionAnalysisData返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>边缘函数时序数据列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of L7AnalysisDataItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>边缘函数时序数据列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of L7AnalysisDataItem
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = L7AnalysisDataItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeTimingFunctionRequestCountDataRequest(AbstractModel):
    r"""DescribeTimingFunctionRequestCountData请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _StartTime: <p>开始时间，ISO 8601 带时区</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间，ISO 8601 带时区</p>
        :type EndTime: str
        :param _Interval: <p>时间粒度：min、5min、hour、day</p>
        :type Interval: str
        :param _Area: <p>统计地域：global、mainland、overseas</p>
        :type Area: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Env: <p>部署环境 slug</p>
        :type Env: str
        :param _Hosts: <p>指定域名列表</p>
        :type Hosts: list of str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._Area = None
        self._ProjectId = None
        self._Env = None
        self._Hosts = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>开始时间，ISO 8601 带时区</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间，ISO 8601 带时区</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>时间粒度：min、5min、hour、day</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Area(self):
        r"""<p>统计地域：global、mainland、overseas</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Env(self):
        r"""<p>部署环境 slug</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Hosts(self):
        r"""<p>指定域名列表</p>
        :rtype: list of str
        """
        return self._Hosts

    @Hosts.setter
    def Hosts(self, Hosts):
        self._Hosts = Hosts


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        self._Area = params.get("Area")
        self._ProjectId = params.get("ProjectId")
        self._Env = params.get("Env")
        self._Hosts = params.get("Hosts")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTimingFunctionRequestCountDataResponse(AbstractModel):
    r"""DescribeTimingFunctionRequestCountData返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>总请求数/执行成功/执行异常三条曲线</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of GroupedTypeValueItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>总请求数/执行成功/执行异常三条曲线</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of GroupedTypeValueItem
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = GroupedTypeValueItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeTimingL7StatusCategoryDataRequest(AbstractModel):
    r"""DescribeTimingL7StatusCategoryData请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _StartTime: <p>开始时间，ISO 8601 带时区</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间，ISO 8601 带时区</p>
        :type EndTime: str
        :param _Interval: <p>时间粒度：min、5min、hour、day</p>
        :type Interval: str
        :param _Filters: <p>过滤条件列表</p>
        :type Filters: list of AnalysisFilter
        :param _Area: <p>统计地域：global、mainland、overseas</p>
        :type Area: str
        :param _ProjectId: <p>项目 ID，按单项目过滤</p>
        :type ProjectId: str
        :param _Env: <p>部署环境 slug</p>
        :type Env: str
        :param _Hosts: <p>指定域名列表（优先于 ProjectId 自动查域名）</p>
        :type Hosts: list of str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._Filters = None
        self._Area = None
        self._ProjectId = None
        self._Env = None
        self._Hosts = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>开始时间，ISO 8601 带时区</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间，ISO 8601 带时区</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>时间粒度：min、5min、hour、day</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Filters(self):
        r"""<p>过滤条件列表</p>
        :rtype: list of AnalysisFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Area(self):
        r"""<p>统计地域：global、mainland、overseas</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def ProjectId(self):
        r"""<p>项目 ID，按单项目过滤</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Env(self):
        r"""<p>部署环境 slug</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Hosts(self):
        r"""<p>指定域名列表（优先于 ProjectId 自动查域名）</p>
        :rtype: list of str
        """
        return self._Hosts

    @Hosts.setter
    def Hosts(self, Hosts):
        self._Hosts = Hosts


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = AnalysisFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Area = params.get("Area")
        self._ProjectId = params.get("ProjectId")
        self._Env = params.get("Env")
        self._Hosts = params.get("Hosts")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTimingL7StatusCategoryDataResponse(AbstractModel):
    r"""DescribeTimingL7StatusCategoryData返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>按状态码分类的 5 条时序曲线</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of GroupedTypeValueItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>按状态码分类的 5 条时序曲线</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of GroupedTypeValueItem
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = GroupedTypeValueItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeZoneCustomDomainsRequest(AbstractModel):
    r"""DescribeZoneCustomDomains请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _CustomDomains: <p>只查询这些域名。不传则返回项目下的域名</p>
        :type CustomDomains: list of CustomDomainInput
        """
        self._ZoneId = None
        self._ProjectId = None
        self._CustomDomains = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def CustomDomains(self):
        r"""<p>只查询这些域名。不传则返回项目下的域名</p>
        :rtype: list of CustomDomainInput
        """
        return self._CustomDomains

    @CustomDomains.setter
    def CustomDomains(self, CustomDomains):
        self._CustomDomains = CustomDomains


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        if params.get("CustomDomains") is not None:
            self._CustomDomains = []
            for item in params.get("CustomDomains"):
                obj = CustomDomainInput()
                obj._deserialize(item)
                self._CustomDomains.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeZoneCustomDomainsResponse(AbstractModel):
    r"""DescribeZoneCustomDomains返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _PagesDomains: <p>域名列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PagesDomains: list of ZoneDomain
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._PagesDomains = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def PagesDomains(self):
        r"""<p>域名列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ZoneDomain
        """
        return self._PagesDomains

    @PagesDomains.setter
    def PagesDomains(self, PagesDomains):
        self._PagesDomains = PagesDomains

    @property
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
        if params.get("PagesDomains") is not None:
            self._PagesDomains = []
            for item in params.get("PagesDomains"):
                obj = ZoneDomain()
                obj._deserialize(item)
                self._PagesDomains.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeZoneL7AnalysisDataRequest(AbstractModel):
    r"""DescribeZoneL7AnalysisData请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _StartTime: <p>开始时间，ISO 8601 带时区，如 2026-12-08T15:00:00+08:00；跨度上限 32 天</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间，ISO 8601 带时区</p>
        :type EndTime: str
        :param _Interval: <p>时间粒度：min、5min、hour、day</p>
        :type Interval: str
        :param _MetricNames: <p>指标名列表，如 l7Flow_flux、l7Flow_request、l7Flow_bandwidth</p>
        :type MetricNames: list of str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._MetricNames = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>开始时间，ISO 8601 带时区，如 2026-12-08T15:00:00+08:00；跨度上限 32 天</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间，ISO 8601 带时区</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>时间粒度：min、5min、hour、day</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def MetricNames(self):
        r"""<p>指标名列表，如 l7Flow_flux、l7Flow_request、l7Flow_bandwidth</p>
        :rtype: list of str
        """
        return self._MetricNames

    @MetricNames.setter
    def MetricNames(self, MetricNames):
        self._MetricNames = MetricNames


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        self._MetricNames = params.get("MetricNames")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeZoneL7AnalysisDataResponse(AbstractModel):
    r"""DescribeZoneL7AnalysisData返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>L7 访问时序数据列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of L7AnalysisDataItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>L7 访问时序数据列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of L7AnalysisDataItem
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = L7AnalysisDataItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DnsVerification(AbstractModel):
    r"""DNS 归属校验记录

    """

    def __init__(self):
        r"""
        :param _RecordType: <p>记录类型，TXT</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RecordType: str
        :param _Subdomain: <p>主机记录</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Subdomain: str
        :param _RecordValue: <p>记录值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RecordValue: str
        """
        self._RecordType = None
        self._Subdomain = None
        self._RecordValue = None

    @property
    def RecordType(self):
        r"""<p>记录类型，TXT</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RecordType

    @RecordType.setter
    def RecordType(self, RecordType):
        self._RecordType = RecordType

    @property
    def Subdomain(self):
        r"""<p>主机记录</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Subdomain

    @Subdomain.setter
    def Subdomain(self, Subdomain):
        self._Subdomain = Subdomain

    @property
    def RecordValue(self):
        r"""<p>记录值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RecordValue

    @RecordValue.setter
    def RecordValue(self, RecordValue):
        self._RecordValue = RecordValue


    def _deserialize(self, params):
        self._RecordType = params.get("RecordType")
        self._Subdomain = params.get("Subdomain")
        self._RecordValue = params.get("RecordValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnvVar(AbstractModel):
    r"""环境变量。Env 缺省或空数组表示全局，写入时展开为项目当前全部环境

    """

    def __init__(self):
        r"""
        :param _Key: <p>变量名，最长 255</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: <p>变量值，最长 1000</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        :param _Id: <p>变量 ID。创建时不传</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: int
        :param _Comment: <p>备注，最长 255</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Comment: str
        :param _Env: <p>生效环境 slug，例如 Production、Preview。同 Key 的多行环境不能重叠</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Env: list of str
        """
        self._Key = None
        self._Value = None
        self._Id = None
        self._Comment = None
        self._Env = None

    @property
    def Key(self):
        r"""<p>变量名，最长 255</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>变量值，最长 1000</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Id(self):
        r"""<p>变量 ID。创建时不传</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Comment(self):
        r"""<p>备注，最长 255</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment

    @property
    def Env(self):
        r"""<p>生效环境 slug，例如 Production、Preview。同 Key 的多行环境不能重叠</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._Id = params.get("Id")
        self._Comment = params.get("Comment")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Environment(AbstractModel):
    r"""环境

    """

    def __init__(self):
        r"""
        :param _Slug: <p>环境标识，创建后不可改</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Slug: str
        :param _Name: <p>环境名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Type: <p>Production、Preview、Custom</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Branches: <p>关联分支，支持通配</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Branches: list of str
        :param _AutoDeploy: <p>是否自动部署。Production 恒为 true</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AutoDeploy: bool
        :param _CustomDomains: <p>绑定的自定义域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CustomDomains: list of str
        :param _EnvVars: <p>环境变量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnvVars: list of EnvironmentEnvVar
        :param _CreatedOn: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        :param _ModifiedOn: <p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedOn: str
        """
        self._Slug = None
        self._Name = None
        self._Type = None
        self._Branches = None
        self._AutoDeploy = None
        self._CustomDomains = None
        self._EnvVars = None
        self._CreatedOn = None
        self._ModifiedOn = None

    @property
    def Slug(self):
        r"""<p>环境标识，创建后不可改</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug

    @property
    def Name(self):
        r"""<p>环境名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""<p>Production、Preview、Custom</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Branches(self):
        r"""<p>关联分支，支持通配</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Branches

    @Branches.setter
    def Branches(self, Branches):
        self._Branches = Branches

    @property
    def AutoDeploy(self):
        r"""<p>是否自动部署。Production 恒为 true</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._AutoDeploy

    @AutoDeploy.setter
    def AutoDeploy(self, AutoDeploy):
        self._AutoDeploy = AutoDeploy

    @property
    def CustomDomains(self):
        r"""<p>绑定的自定义域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._CustomDomains

    @CustomDomains.setter
    def CustomDomains(self, CustomDomains):
        self._CustomDomains = CustomDomains

    @property
    def EnvVars(self):
        r"""<p>环境变量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of EnvironmentEnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars

    @property
    def CreatedOn(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn


    def _deserialize(self, params):
        self._Slug = params.get("Slug")
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._Branches = params.get("Branches")
        self._AutoDeploy = params.get("AutoDeploy")
        self._CustomDomains = params.get("CustomDomains")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvironmentEnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnvironmentEnvVar(AbstractModel):
    r"""环境上的变量

    """

    def __init__(self):
        r"""
        :param _Id: <p>变量 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: int
        :param _Key: <p>变量名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: <p>变量值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        :param _Comment: <p>备注</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Comment: str
        :param _Env: <p>生效环境 slug</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Env: list of str
        """
        self._Id = None
        self._Key = None
        self._Value = None
        self._Comment = None
        self._Env = None

    @property
    def Id(self):
        r"""<p>变量 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Key(self):
        r"""<p>变量名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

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
    def Comment(self):
        r"""<p>备注</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment

    @property
    def Env(self):
        r"""<p>生效环境 slug</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._Comment = params.get("Comment")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnvironmentVariableInput(AbstractModel):
    r"""环境专属环境变量

    """

    def __init__(self):
        r"""
        :param _Id: <p>环境变量 ID。仅 ModifyEnvironment 使用：传入已有变量的 ID 表示按 ID 修改该变量（可改 Key）；CreateEnvironment 忽略此字段</p>
        :type Id: int
        :param _Key: <p>变量名，最长 255 个字符，同一请求内不可重复</p>
        :type Key: str
        :param _Value: <p>变量值，最长 1000 个字符</p>
        :type Value: str
        :param _Comment: <p>备注，最长 255 个字符</p>
        :type Comment: str
        """
        self._Id = None
        self._Key = None
        self._Value = None
        self._Comment = None

    @property
    def Id(self):
        r"""<p>环境变量 ID。仅 ModifyEnvironment 使用：传入已有变量的 ID 表示按 ID 修改该变量（可改 Key）；CreateEnvironment 忽略此字段</p>
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Key(self):
        r"""<p>变量名，最长 255 个字符，同一请求内不可重复</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>变量值，最长 1000 个字符</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Comment(self):
        r"""<p>备注，最长 255 个字符</p>
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._Comment = params.get("Comment")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventSubscription(AbstractModel):
    r"""事件订阅详情

    """

    def __init__(self):
        r"""
        :param _SubscriptionId: <p>订阅 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SubscriptionId: str
        :param _ZoneId: <p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ZoneId: str
        :param _ProjectIds: <p>订阅的项目 ID 列表；为 null 表示订阅站点下全部项目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectIds: list of str
        :param _EventTypes: <p>订阅的事件类型列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EventTypes: list of str
        :param _NotificationType: <p>通知方式：webhook（Webhook 推送）、internal（站内信）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NotificationType: str
        :param _TargetUrl: <p>Webhook 推送地址；非 webhook 方式为 null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TargetUrl: str
        :param _IsActive: <p>是否启用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsActive: bool
        :param _CreatedAt: <p>创建时间，ISO 8601 格式（UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedAt: str
        :param _UpdatedAt: <p>更新时间，ISO 8601 格式（UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UpdatedAt: str
        """
        self._SubscriptionId = None
        self._ZoneId = None
        self._ProjectIds = None
        self._EventTypes = None
        self._NotificationType = None
        self._TargetUrl = None
        self._IsActive = None
        self._CreatedAt = None
        self._UpdatedAt = None

    @property
    def SubscriptionId(self):
        r"""<p>订阅 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubscriptionId

    @SubscriptionId.setter
    def SubscriptionId(self, SubscriptionId):
        self._SubscriptionId = SubscriptionId

    @property
    def ZoneId(self):
        r"""<p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectIds(self):
        r"""<p>订阅的项目 ID 列表；为 null 表示订阅站点下全部项目</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._ProjectIds

    @ProjectIds.setter
    def ProjectIds(self, ProjectIds):
        self._ProjectIds = ProjectIds

    @property
    def EventTypes(self):
        r"""<p>订阅的事件类型列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._EventTypes

    @EventTypes.setter
    def EventTypes(self, EventTypes):
        self._EventTypes = EventTypes

    @property
    def NotificationType(self):
        r"""<p>通知方式：webhook（Webhook 推送）、internal（站内信）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NotificationType

    @NotificationType.setter
    def NotificationType(self, NotificationType):
        self._NotificationType = NotificationType

    @property
    def TargetUrl(self):
        r"""<p>Webhook 推送地址；非 webhook 方式为 null</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TargetUrl

    @TargetUrl.setter
    def TargetUrl(self, TargetUrl):
        self._TargetUrl = TargetUrl

    @property
    def IsActive(self):
        r"""<p>是否启用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._IsActive

    @IsActive.setter
    def IsActive(self, IsActive):
        self._IsActive = IsActive

    @property
    def CreatedAt(self):
        r"""<p>创建时间，ISO 8601 格式（UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>更新时间，ISO 8601 格式（UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt


    def _deserialize(self, params):
        self._SubscriptionId = params.get("SubscriptionId")
        self._ZoneId = params.get("ZoneId")
        self._ProjectIds = params.get("ProjectIds")
        self._EventTypes = params.get("EventTypes")
        self._NotificationType = params.get("NotificationType")
        self._TargetUrl = params.get("TargetUrl")
        self._IsActive = params.get("IsActive")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ExecuteDatabaseStatementRequest(AbstractModel):
    r"""ExecuteDatabaseStatement请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID，数据库必须处于 READY 状态。</p>
        :type DatabaseId: str
        :param _Scope: <p>仅支持 ADMIN，兼容历史小写 admin。</p>
        :type Scope: str
        :param _SQL: <p>待执行 SQL，最长 10000 字符；控制台代执行，每条 15 秒、最多返回 200 行。</p>
        :type SQL: str
        :param _Parameters: <p>绑定参数，JSON 数组字符串。使用时仅允许一条 SQL。</p>
        :type Parameters: str
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p>
        :type ZoneId: str
        """
        self._DatabaseId = None
        self._Scope = None
        self._SQL = None
        self._Parameters = None
        self._ZoneId = None

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID，数据库必须处于 READY 状态。</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Scope(self):
        r"""<p>仅支持 ADMIN，兼容历史小写 admin。</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def SQL(self):
        r"""<p>待执行 SQL，最长 10000 字符；控制台代执行，每条 15 秒、最多返回 200 行。</p>
        :rtype: str
        """
        return self._SQL

    @SQL.setter
    def SQL(self, SQL):
        self._SQL = SQL

    @property
    def Parameters(self):
        r"""<p>绑定参数，JSON 数组字符串。使用时仅允许一条 SQL。</p>
        :rtype: str
        """
        return self._Parameters

    @Parameters.setter
    def Parameters(self, Parameters):
        self._Parameters = Parameters

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._Scope = params.get("Scope")
        self._SQL = params.get("SQL")
        self._Parameters = params.get("Parameters")
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ExecuteDatabaseStatementResponse(AbstractModel):
    r"""ExecuteDatabaseStatement返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p>
        :type DatabaseId: str
        :param _Scope: <p>实际执行范围，回显 ADMIN。</p>
        :type Scope: str
        :param _Command: <p>最后一条语句的 PostgreSQL 命令标签。</p>
        :type Command: str
        :param _RowCount: <p>最后一条语句影响或返回的行数。</p>
        :type RowCount: int
        :param _Rows: <p>最后一条语句的行结果，JSON 数组字符串。</p>
        :type Rows: str
        :param _Truncated: <p>最后一条语句的结果是否截断。</p>
        :type Truncated: bool
        :param _Results: <p>逐条结果的 JSON 数组字符串；解码后的 Rows 是数组。</p>
        :type Results: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Scope = None
        self._Command = None
        self._RowCount = None
        self._Rows = None
        self._Truncated = None
        self._Results = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Scope(self):
        r"""<p>实际执行范围，回显 ADMIN。</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def Command(self):
        r"""<p>最后一条语句的 PostgreSQL 命令标签。</p>
        :rtype: str
        """
        return self._Command

    @Command.setter
    def Command(self, Command):
        self._Command = Command

    @property
    def RowCount(self):
        r"""<p>最后一条语句影响或返回的行数。</p>
        :rtype: int
        """
        return self._RowCount

    @RowCount.setter
    def RowCount(self, RowCount):
        self._RowCount = RowCount

    @property
    def Rows(self):
        r"""<p>最后一条语句的行结果，JSON 数组字符串。</p>
        :rtype: str
        """
        return self._Rows

    @Rows.setter
    def Rows(self, Rows):
        self._Rows = Rows

    @property
    def Truncated(self):
        r"""<p>最后一条语句的结果是否截断。</p>
        :rtype: bool
        """
        return self._Truncated

    @Truncated.setter
    def Truncated(self, Truncated):
        self._Truncated = Truncated

    @property
    def Results(self):
        r"""<p>逐条结果的 JSON 数组字符串；解码后的 Rows 是数组。</p>
        :rtype: str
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
        self._DatabaseId = params.get("DatabaseId")
        self._Scope = params.get("Scope")
        self._Command = params.get("Command")
        self._RowCount = params.get("RowCount")
        self._Rows = params.get("Rows")
        self._Truncated = params.get("Truncated")
        self._Results = params.get("Results")
        self._RequestId = params.get("RequestId")


class FileVerification(AbstractModel):
    r"""文件归属校验信息

    """

    def __init__(self):
        r"""
        :param _Path: <p>校验文件路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Path: str
        :param _Content: <p>校验文件内容</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Content: str
        """
        self._Path = None
        self._Content = None

    @property
    def Path(self):
        r"""<p>校验文件路径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path

    @property
    def Content(self):
        r"""<p>校验文件内容</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content


    def _deserialize(self, params):
        self._Path = params.get("Path")
        self._Content = params.get("Content")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ForceRedirectConfig(AbstractModel):
    r"""强制 HTTPS 跳转

    """

    def __init__(self):
        r"""
        :param _Switch: on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :type Switch: str
        :param _RedirectStatusCode: 301、302、307、308
注意：此字段可能返回 null，表示取不到有效值。
        :type RedirectStatusCode: int
        """
        self._Switch = None
        self._RedirectStatusCode = None

    @property
    def Switch(self):
        r"""on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Switch

    @Switch.setter
    def Switch(self, Switch):
        self._Switch = Switch

    @property
    def RedirectStatusCode(self):
        r"""301、302、307、308
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RedirectStatusCode

    @RedirectStatusCode.setter
    def RedirectStatusCode(self, RedirectStatusCode):
        self._RedirectStatusCode = RedirectStatusCode


    def _deserialize(self, params):
        self._Switch = params.get("Switch")
        self._RedirectStatusCode = params.get("RedirectStatusCode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GroupedTypeValueItem(AbstractModel):
    r"""分组时序曲线（如状态码分类或执行状态）

    """

    def __init__(self):
        r"""
        :param _Type: <p>分组标识，如 1XX~5XX 或 total/ok/exception</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Legend: <p>曲线图例名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Legend: str
        :param _TypeValue: <p>该分组下的指标时序列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TypeValue: list of MetricTypeValue
        """
        self._Type = None
        self._Legend = None
        self._TypeValue = None

    @property
    def Type(self):
        r"""<p>分组标识，如 1XX~5XX 或 total/ok/exception</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Legend(self):
        r"""<p>曲线图例名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Legend

    @Legend.setter
    def Legend(self, Legend):
        self._Legend = Legend

    @property
    def TypeValue(self):
        r"""<p>该分组下的指标时序列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of MetricTypeValue
        """
        return self._TypeValue

    @TypeValue.setter
    def TypeValue(self, TypeValue):
        self._TypeValue = TypeValue


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Legend = params.get("Legend")
        if params.get("TypeValue") is not None:
            self._TypeValue = []
            for item in params.get("TypeValue"):
                obj = MetricTypeValue()
                obj._deserialize(item)
                self._TypeValue.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class HstsConfig(AbstractModel):
    r"""HSTS 配置

    """

    def __init__(self):
        r"""
        :param _Switch: on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :type Switch: str
        :param _MaxAge: 有效期，秒
注意：此字段可能返回 null，表示取不到有效值。
        :type MaxAge: int
        :param _IncludeSubDomains: on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :type IncludeSubDomains: str
        :param _Preload: on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :type Preload: str
        """
        self._Switch = None
        self._MaxAge = None
        self._IncludeSubDomains = None
        self._Preload = None

    @property
    def Switch(self):
        r"""on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Switch

    @Switch.setter
    def Switch(self, Switch):
        self._Switch = Switch

    @property
    def MaxAge(self):
        r"""有效期，秒
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MaxAge

    @MaxAge.setter
    def MaxAge(self, MaxAge):
        self._MaxAge = MaxAge

    @property
    def IncludeSubDomains(self):
        r"""on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IncludeSubDomains

    @IncludeSubDomains.setter
    def IncludeSubDomains(self, IncludeSubDomains):
        self._IncludeSubDomains = IncludeSubDomains

    @property
    def Preload(self):
        r"""on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Preload

    @Preload.setter
    def Preload(self, Preload):
        self._Preload = Preload


    def _deserialize(self, params):
        self._Switch = params.get("Switch")
        self._MaxAge = params.get("MaxAge")
        self._IncludeSubDomains = params.get("IncludeSubDomains")
        self._Preload = params.get("Preload")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class KVBindingItem(AbstractModel):
    r"""KV 命名空间与项目的绑定关系

    """

    def __init__(self):
        r"""
        :param _NamespaceId: <p>命名空间 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NamespaceId: str
        :param _ProjectId: <p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _VarName: <p>项目中绑定此命名空间的变量名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VarName: str
        """
        self._NamespaceId = None
        self._ProjectId = None
        self._VarName = None

    @property
    def NamespaceId(self):
        r"""<p>命名空间 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def VarName(self):
        r"""<p>项目中绑定此命名空间的变量名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VarName

    @VarName.setter
    def VarName(self, VarName):
        self._VarName = VarName


    def _deserialize(self, params):
        self._NamespaceId = params.get("NamespaceId")
        self._ProjectId = params.get("ProjectId")
        self._VarName = params.get("VarName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class KVNamespaceItem(AbstractModel):
    r"""KV 命名空间元数据

    """

    def __init__(self):
        r"""
        :param _NamespaceId: <p>命名空间 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NamespaceId: str
        :param _Name: <p>命名空间名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        """
        self._NamespaceId = None
        self._Name = None

    @property
    def NamespaceId(self):
        r"""<p>命名空间 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Name(self):
        r"""<p>命名空间名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._NamespaceId = params.get("NamespaceId")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class L7AnalysisDataItem(AbstractModel):
    r"""L7 或边缘函数时序数据块

    """

    def __init__(self):
        r"""
        :param _TypeValue: <p>各指标时序数据列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TypeValue: list of MetricTypeValue
        """
        self._TypeValue = None

    @property
    def TypeValue(self):
        r"""<p>各指标时序数据列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of MetricTypeValue
        """
        return self._TypeValue

    @TypeValue.setter
    def TypeValue(self, TypeValue):
        self._TypeValue = TypeValue


    def _deserialize(self, params):
        if params.get("TypeValue") is not None:
            self._TypeValue = []
            for item in params.get("TypeValue"):
                obj = MetricTypeValue()
                obj._deserialize(item)
                self._TypeValue.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MetricTypeValue(AbstractModel):
    r"""单指标时序与汇总统计

    """

    def __init__(self):
        r"""
        :param _MetricName: <p>指标名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MetricName: str
        :param _Sum: <p>区间累计值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Sum: float
        :param _Max: <p>区间最大值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Max: float
        :param _Avg: <p>区间均值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Avg: float
        :param _Detail: <p>时序明细点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Detail: list of TimingDetail
        """
        self._MetricName = None
        self._Sum = None
        self._Max = None
        self._Avg = None
        self._Detail = None

    @property
    def MetricName(self):
        r"""<p>指标名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._MetricName

    @MetricName.setter
    def MetricName(self, MetricName):
        self._MetricName = MetricName

    @property
    def Sum(self):
        r"""<p>区间累计值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Sum

    @Sum.setter
    def Sum(self, Sum):
        self._Sum = Sum

    @property
    def Max(self):
        r"""<p>区间最大值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Max

    @Max.setter
    def Max(self, Max):
        self._Max = Max

    @property
    def Avg(self):
        r"""<p>区间均值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Avg

    @Avg.setter
    def Avg(self, Avg):
        self._Avg = Avg

    @property
    def Detail(self):
        r"""<p>时序明细点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of TimingDetail
        """
        return self._Detail

    @Detail.setter
    def Detail(self, Detail):
        self._Detail = Detail


    def _deserialize(self, params):
        self._MetricName = params.get("MetricName")
        self._Sum = params.get("Sum")
        self._Max = params.get("Max")
        self._Avg = params.get("Avg")
        if params.get("Detail") is not None:
            self._Detail = []
            for item in params.get("Detail"):
                obj = TimingDetail()
                obj._deserialize(item)
                self._Detail.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MiddlewareScript(AbstractModel):
    r"""平台中间件

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间ID。</p>
        :type ZoneId: str
        :param _FileName: <p>中间件文件名。</p>
        :type FileName: str
        :param _FileSize: <p>中间件文件大小。</p>
        :type FileSize: int
        :param _ModifiedOn: <p>最后一次上传时间。</p>
        :type ModifiedOn: str
        :param _Published: <p>中间件生效状态。</p>
        :type Published: bool
        """
        self._ZoneId = None
        self._FileName = None
        self._FileSize = None
        self._ModifiedOn = None
        self._Published = None

    @property
    def ZoneId(self):
        r"""<p>工作空间ID。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def FileName(self):
        r"""<p>中间件文件名。</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def FileSize(self):
        r"""<p>中间件文件大小。</p>
        :rtype: int
        """
        return self._FileSize

    @FileSize.setter
    def FileSize(self, FileSize):
        self._FileSize = FileSize

    @property
    def ModifiedOn(self):
        r"""<p>最后一次上传时间。</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def Published(self):
        r"""<p>中间件生效状态。</p>
        :rtype: bool
        """
        return self._Published

    @Published.setter
    def Published(self, Published):
        self._Published = Published


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._FileName = params.get("FileName")
        self._FileSize = params.get("FileSize")
        self._ModifiedOn = params.get("ModifiedOn")
        self._Published = params.get("Published")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDatabaseBindingRequest(AbstractModel):
    r"""ModifyDatabaseBinding请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
        :type DatabaseId: str
        :param _ProjectId: <p>项目 ID。</p><p>项目 ID</p>
        :type ProjectId: str
        :param _Alias: <p>环境变量前缀，以字母开头，仅含字母、数字和下划线，最长 63 个字符；同一项目内唯一。</p><p>新的环境变量前缀。^[A-Za-z][A-Za-z0-9_]{0,62}$，同一项目内唯一</p>
        :type Alias: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._Alias = None

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>项目 ID。</p><p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>环境变量前缀，以字母开头，仅含字母、数字和下划线，最长 63 个字符；同一项目内唯一。</p><p>新的环境变量前缀。^[A-Za-z][A-Za-z0-9_]{0,62}$，同一项目内唯一</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDatabaseBindingResponse(AbstractModel):
    r"""ModifyDatabaseBinding返回参数结构体

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>绑定记录 ID，以 pgbind- 开头。</p><p>绑定记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BindingId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _ProjectId: <p>项目 ID。</p><p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _Alias: <p>绑定的环境变量前缀。</p><p>别名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Alias: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._BindingId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._Alias = None
        self._RequestId = None

    @property
    def BindingId(self):
        r"""<p>绑定记录 ID，以 pgbind- 开头。</p><p>绑定记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>项目 ID。</p><p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>绑定的环境变量前缀。</p><p>别名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        self._RequestId = params.get("RequestId")


class ModifyDomainHttpConfigRequest(AbstractModel):
    r"""ModifyDomainHttpConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _Domain: <p>要修改 HTTP 配置的域名</p>
        :type Domain: str
        :param _Ipv6: <p>IPv6 开关</p>
        :type Ipv6: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _Http2: <p>HTTP/2 开关</p>
        :type Http2: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _OcspStapling: <p>OCSP 装订开关</p>
        :type OcspStapling: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _ForceRedirect: <p>强制 HTTPS 跳转</p>
        :type ForceRedirect: :class:`tencentcloud.makers.v20261113.models.ForceRedirectConfig`
        :param _Hsts: <p>HSTS 配置</p>
        :type Hsts: :class:`tencentcloud.makers.v20261113.models.HstsConfig`
        """
        self._ZoneId = None
        self._Domain = None
        self._Ipv6 = None
        self._Http2 = None
        self._OcspStapling = None
        self._ForceRedirect = None
        self._Hsts = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Domain(self):
        r"""<p>要修改 HTTP 配置的域名</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Ipv6(self):
        r"""<p>IPv6 开关</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._Ipv6

    @Ipv6.setter
    def Ipv6(self, Ipv6):
        self._Ipv6 = Ipv6

    @property
    def Http2(self):
        r"""<p>HTTP/2 开关</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._Http2

    @Http2.setter
    def Http2(self, Http2):
        self._Http2 = Http2

    @property
    def OcspStapling(self):
        r"""<p>OCSP 装订开关</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._OcspStapling

    @OcspStapling.setter
    def OcspStapling(self, OcspStapling):
        self._OcspStapling = OcspStapling

    @property
    def ForceRedirect(self):
        r"""<p>强制 HTTPS 跳转</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.ForceRedirectConfig`
        """
        return self._ForceRedirect

    @ForceRedirect.setter
    def ForceRedirect(self, ForceRedirect):
        self._ForceRedirect = ForceRedirect

    @property
    def Hsts(self):
        r"""<p>HSTS 配置</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.HstsConfig`
        """
        return self._Hsts

    @Hsts.setter
    def Hsts(self, Hsts):
        self._Hsts = Hsts


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Domain = params.get("Domain")
        if params.get("Ipv6") is not None:
            self._Ipv6 = SwitchConfig()
            self._Ipv6._deserialize(params.get("Ipv6"))
        if params.get("Http2") is not None:
            self._Http2 = SwitchConfig()
            self._Http2._deserialize(params.get("Http2"))
        if params.get("OcspStapling") is not None:
            self._OcspStapling = SwitchConfig()
            self._OcspStapling._deserialize(params.get("OcspStapling"))
        if params.get("ForceRedirect") is not None:
            self._ForceRedirect = ForceRedirectConfig()
            self._ForceRedirect._deserialize(params.get("ForceRedirect"))
        if params.get("Hsts") is not None:
            self._Hsts = HstsConfig()
            self._Hsts._deserialize(params.get("Hsts"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDomainHttpConfigResponse(AbstractModel):
    r"""ModifyDomainHttpConfig返回参数结构体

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


class ModifyEnvironmentRequest(AbstractModel):
    r"""ModifyEnvironment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Slug: <p>要修改的环境标识（不区分大小写），内置环境为 Production、Preview</p>
        :type Slug: str
        :param _Name: <p>环境名称，2~32 个字符；内置环境不允许修改</p>
        :type Name: str
        :param _Branches: <p>关联的 Git 分支规则列表，支持 glob 通配符，单条最长 255 个字符；传入即整体替换，不能与项目内其他环境重叠</p>
        :type Branches: list of str
        :param _AutoDeploy: <p>推送关联分支时是否自动部署；对 Production 环境不生效</p>
        :type AutoDeploy: bool
        :param _EnvVars: <p>环境专属环境变量。不传则保持不变；传入（包括空数组）则全量替换：未出现在列表中的变量会被删除，新 Key 会新增</p>
        :type EnvVars: list of EnvironmentVariableInput
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Slug = None
        self._Name = None
        self._Branches = None
        self._AutoDeploy = None
        self._EnvVars = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Slug(self):
        r"""<p>要修改的环境标识（不区分大小写），内置环境为 Production、Preview</p>
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug

    @property
    def Name(self):
        r"""<p>环境名称，2~32 个字符；内置环境不允许修改</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Branches(self):
        r"""<p>关联的 Git 分支规则列表，支持 glob 通配符，单条最长 255 个字符；传入即整体替换，不能与项目内其他环境重叠</p>
        :rtype: list of str
        """
        return self._Branches

    @Branches.setter
    def Branches(self, Branches):
        self._Branches = Branches

    @property
    def AutoDeploy(self):
        r"""<p>推送关联分支时是否自动部署；对 Production 环境不生效</p>
        :rtype: bool
        """
        return self._AutoDeploy

    @AutoDeploy.setter
    def AutoDeploy(self, AutoDeploy):
        self._AutoDeploy = AutoDeploy

    @property
    def EnvVars(self):
        r"""<p>环境专属环境变量。不传则保持不变；传入（包括空数组）则全量替换：未出现在列表中的变量会被删除，新 Key 会新增</p>
        :rtype: list of EnvironmentVariableInput
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Slug = params.get("Slug")
        self._Name = params.get("Name")
        self._Branches = params.get("Branches")
        self._AutoDeploy = params.get("AutoDeploy")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvironmentVariableInput()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyEnvironmentResponse(AbstractModel):
    r"""ModifyEnvironment返回参数结构体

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


class ModifyEventSubscriptionsRequest(AbstractModel):
    r"""ModifyEventSubscriptions请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _SubscriptionId: <p>要修改的订阅 ID，即 CreateEventSubscriptions / DescribeEventSubscriptions 返回的 SubscriptionId</p>
        :type SubscriptionId: str
        :param _ProjectIds: <p>订阅的项目 ID 列表，单个 ID 长度 6~64。传入即整体替换，不传则保持不变</p>
        :type ProjectIds: list of str
        :param _EventTypes: <p>订阅的事件类型列表，传入时至少 1 个，整体替换；不传则保持不变。取值：deployment.created（部署创建）、deployment.building（部署构建中）、deployment.succeeded（部署成功）、deployment.failed（部署失败）、deployment.promoted（部署发布）、project.created（项目创建）、project.deleted（项目删除）、project.updated（项目更新）、domain.added（域名添加）、domain.verified（域名验证通过）、domain.ssl.issued（域名证书签发）</p>
        :type EventTypes: list of str
        :param _TargetUrl: <p>Webhook 推送地址，最长 500 个字符；不传则保持不变</p>
        :type TargetUrl: str
        :param _WebhookToken: <p>Webhook 鉴权 Token，长度 8~128；不传则保持不变</p>
        :type WebhookToken: str
        :param _IsActive: <p>是否启用订阅；不传则保持不变</p>
        :type IsActive: bool
        """
        self._ZoneId = None
        self._SubscriptionId = None
        self._ProjectIds = None
        self._EventTypes = None
        self._TargetUrl = None
        self._WebhookToken = None
        self._IsActive = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def SubscriptionId(self):
        r"""<p>要修改的订阅 ID，即 CreateEventSubscriptions / DescribeEventSubscriptions 返回的 SubscriptionId</p>
        :rtype: str
        """
        return self._SubscriptionId

    @SubscriptionId.setter
    def SubscriptionId(self, SubscriptionId):
        self._SubscriptionId = SubscriptionId

    @property
    def ProjectIds(self):
        r"""<p>订阅的项目 ID 列表，单个 ID 长度 6~64。传入即整体替换，不传则保持不变</p>
        :rtype: list of str
        """
        return self._ProjectIds

    @ProjectIds.setter
    def ProjectIds(self, ProjectIds):
        self._ProjectIds = ProjectIds

    @property
    def EventTypes(self):
        r"""<p>订阅的事件类型列表，传入时至少 1 个，整体替换；不传则保持不变。取值：deployment.created（部署创建）、deployment.building（部署构建中）、deployment.succeeded（部署成功）、deployment.failed（部署失败）、deployment.promoted（部署发布）、project.created（项目创建）、project.deleted（项目删除）、project.updated（项目更新）、domain.added（域名添加）、domain.verified（域名验证通过）、domain.ssl.issued（域名证书签发）</p>
        :rtype: list of str
        """
        return self._EventTypes

    @EventTypes.setter
    def EventTypes(self, EventTypes):
        self._EventTypes = EventTypes

    @property
    def TargetUrl(self):
        r"""<p>Webhook 推送地址，最长 500 个字符；不传则保持不变</p>
        :rtype: str
        """
        return self._TargetUrl

    @TargetUrl.setter
    def TargetUrl(self, TargetUrl):
        self._TargetUrl = TargetUrl

    @property
    def WebhookToken(self):
        r"""<p>Webhook 鉴权 Token，长度 8~128；不传则保持不变</p>
        :rtype: str
        """
        return self._WebhookToken

    @WebhookToken.setter
    def WebhookToken(self, WebhookToken):
        self._WebhookToken = WebhookToken

    @property
    def IsActive(self):
        r"""<p>是否启用订阅；不传则保持不变</p>
        :rtype: bool
        """
        return self._IsActive

    @IsActive.setter
    def IsActive(self, IsActive):
        self._IsActive = IsActive


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._SubscriptionId = params.get("SubscriptionId")
        self._ProjectIds = params.get("ProjectIds")
        self._EventTypes = params.get("EventTypes")
        self._TargetUrl = params.get("TargetUrl")
        self._WebhookToken = params.get("WebhookToken")
        self._IsActive = params.get("IsActive")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyEventSubscriptionsResponse(AbstractModel):
    r"""ModifyEventSubscriptions返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SubscriptionId: <p>被修改的订阅 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SubscriptionId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SubscriptionId = None
        self._RequestId = None

    @property
    def SubscriptionId(self):
        r"""<p>被修改的订阅 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SubscriptionId

    @SubscriptionId.setter
    def SubscriptionId(self, SubscriptionId):
        self._SubscriptionId = SubscriptionId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SubscriptionId = params.get("SubscriptionId")
        self._RequestId = params.get("RequestId")


class ModifyPlatformMiddlewareEnvsRequest(AbstractModel):
    r"""ModifyPlatformMiddlewareEnvs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: 站点 ID，须显式指定，至少包含一个非空白字符。
        :type ZoneId: str
        :param _Envs: 完整目标环境变量列表，最多 64 项；传空数组清空全部变量。
        :type Envs: list of PlatformMiddlewareEnvItem
        """
        self._ZoneId = None
        self._Envs = None

    @property
    def ZoneId(self):
        r"""站点 ID，须显式指定，至少包含一个非空白字符。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Envs(self):
        r"""完整目标环境变量列表，最多 64 项；传空数组清空全部变量。
        :rtype: list of PlatformMiddlewareEnvItem
        """
        return self._Envs

    @Envs.setter
    def Envs(self, Envs):
        self._Envs = Envs


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        if params.get("Envs") is not None:
            self._Envs = []
            for item in params.get("Envs"):
                obj = PlatformMiddlewareEnvItem()
                obj._deserialize(item)
                self._Envs.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyPlatformMiddlewareEnvsResponse(AbstractModel):
    r"""ModifyPlatformMiddlewareEnvs返回参数结构体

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


class ModifyPlatformMiddlewareKvBindsRequest(AbstractModel):
    r"""ModifyPlatformMiddlewareKvBinds请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符。</p>
        :type ZoneId: str
        :param _Binds: <p>完整目标绑定列表；传空数组清空全部绑定。</p>
        :type Binds: list of PlatformMiddlewareKvBindItem
        """
        self._ZoneId = None
        self._Binds = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Binds(self):
        r"""<p>完整目标绑定列表；传空数组清空全部绑定。</p>
        :rtype: list of PlatformMiddlewareKvBindItem
        """
        return self._Binds

    @Binds.setter
    def Binds(self, Binds):
        self._Binds = Binds


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        if params.get("Binds") is not None:
            self._Binds = []
            for item in params.get("Binds"):
                obj = PlatformMiddlewareKvBindItem()
                obj._deserialize(item)
                self._Binds.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyPlatformMiddlewareKvBindsResponse(AbstractModel):
    r"""ModifyPlatformMiddlewareKvBinds返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Binds: <p>完整绑定列表。</p>
        :type Binds: list of PlatformMiddlewareKvBind
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Binds = None
        self._RequestId = None

    @property
    def Binds(self):
        r"""<p>完整绑定列表。</p>
        :rtype: list of PlatformMiddlewareKvBind
        """
        return self._Binds

    @Binds.setter
    def Binds(self, Binds):
        self._Binds = Binds

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Binds") is not None:
            self._Binds = []
            for item in params.get("Binds"):
                obj = PlatformMiddlewareKvBind()
                obj._deserialize(item)
                self._Binds.append(obj)
        self._RequestId = params.get("RequestId")


class ModifyPlatformMiddlewareRequest(AbstractModel):
    r"""ModifyPlatformMiddleware请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间ID。</p>
        :type ZoneId: str
        :param _FileName: <p>上传的中间件文件名。</p>
        :type FileName: str
        :param _SourceKey: <p>DescribePlatformMiddlewareToken 返回的 SourceKey。<br>调用此接口前请务必先使用上述接口查询COS临时秘钥后再将中间件内容传至平台COS桶。</p>
        :type SourceKey: str
        """
        self._ZoneId = None
        self._FileName = None
        self._SourceKey = None

    @property
    def ZoneId(self):
        r"""<p>工作空间ID。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def FileName(self):
        r"""<p>上传的中间件文件名。</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def SourceKey(self):
        r"""<p>DescribePlatformMiddlewareToken 返回的 SourceKey。<br>调用此接口前请务必先使用上述接口查询COS临时秘钥后再将中间件内容传至平台COS桶。</p>
        :rtype: str
        """
        return self._SourceKey

    @SourceKey.setter
    def SourceKey(self, SourceKey):
        self._SourceKey = SourceKey


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._FileName = params.get("FileName")
        self._SourceKey = params.get("SourceKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyPlatformMiddlewareResponse(AbstractModel):
    r"""ModifyPlatformMiddleware返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间ID。</p>
        :type ZoneId: str
        :param _FileName: <p>上传的中间件文件名。</p>
        :type FileName: str
        :param _FileSize: <p>文件大小。</p>
        :type FileSize: int
        :param _ModifiedOn: <p>最后一次上传时间。</p>
        :type ModifiedOn: str
        :param _Published: <p>平台中间件生效状态。</p><p>枚举值：</p><ul><li>true： 已生效</li><li>false： 未生效</li></ul>
        :type Published: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ZoneId = None
        self._FileName = None
        self._FileSize = None
        self._ModifiedOn = None
        self._Published = None
        self._RequestId = None

    @property
    def ZoneId(self):
        r"""<p>工作空间ID。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def FileName(self):
        r"""<p>上传的中间件文件名。</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def FileSize(self):
        r"""<p>文件大小。</p>
        :rtype: int
        """
        return self._FileSize

    @FileSize.setter
    def FileSize(self, FileSize):
        self._FileSize = FileSize

    @property
    def ModifiedOn(self):
        r"""<p>最后一次上传时间。</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def Published(self):
        r"""<p>平台中间件生效状态。</p><p>枚举值：</p><ul><li>true： 已生效</li><li>false： 未生效</li></ul>
        :rtype: bool
        """
        return self._Published

    @Published.setter
    def Published(self, Published):
        self._Published = Published

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._FileName = params.get("FileName")
        self._FileSize = params.get("FileSize")
        self._ModifiedOn = params.get("ModifiedOn")
        self._Published = params.get("Published")
        self._RequestId = params.get("RequestId")


class ModifyProjectEnvsRequest(AbstractModel):
    r"""ModifyProjectEnvs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _EnvVars: <p>要写入的环境变量</p>
        :type EnvVars: list of EnvVar
        """
        self._ZoneId = None
        self._ProjectId = None
        self._EnvVars = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def EnvVars(self):
        r"""<p>要写入的环境变量</p>
        :rtype: list of EnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyProjectEnvsResponse(AbstractModel):
    r"""ModifyProjectEnvs返回参数结构体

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


class ModifyProjectRequest(AbstractModel):
    r"""ModifyProject请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Name: <p>项目名称</p>
        :type Name: str
        :param _RootDir: <p>项目根目录</p>
        :type RootDir: str
        :param _OutputDir: <p>构建产物目录</p>
        :type OutputDir: str
        :param _BuildCmd: <p>构建命令</p>
        :type BuildCmd: str
        :param _InstallCmd: <p>安装命令</p>
        :type InstallCmd: str
        :param _Framework: <p>框架</p>
        :type Framework: str
        :param _CoverUrl: <p>封面地址</p>
        :type CoverUrl: str
        :param _NodeJsVersion: <p>Node.js 版本</p>
        :type NodeJsVersion: str
        :param _BuildMachine: <p>构建规格</p><p>枚举值：</p><ul><li>standard： 4C6G，默认档，所有套餐可用</li><li>enhanced： 8C14G，专业版及以上可用；低配套餐声明时按 standard 处理并提示升级</li></ul>
        :type BuildMachine: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Name = None
        self._RootDir = None
        self._OutputDir = None
        self._BuildCmd = None
        self._InstallCmd = None
        self._Framework = None
        self._CoverUrl = None
        self._NodeJsVersion = None
        self._BuildMachine = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Name(self):
        r"""<p>项目名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def RootDir(self):
        r"""<p>项目根目录</p>
        :rtype: str
        """
        return self._RootDir

    @RootDir.setter
    def RootDir(self, RootDir):
        self._RootDir = RootDir

    @property
    def OutputDir(self):
        r"""<p>构建产物目录</p>
        :rtype: str
        """
        return self._OutputDir

    @OutputDir.setter
    def OutputDir(self, OutputDir):
        self._OutputDir = OutputDir

    @property
    def BuildCmd(self):
        r"""<p>构建命令</p>
        :rtype: str
        """
        return self._BuildCmd

    @BuildCmd.setter
    def BuildCmd(self, BuildCmd):
        self._BuildCmd = BuildCmd

    @property
    def InstallCmd(self):
        r"""<p>安装命令</p>
        :rtype: str
        """
        return self._InstallCmd

    @InstallCmd.setter
    def InstallCmd(self, InstallCmd):
        self._InstallCmd = InstallCmd

    @property
    def Framework(self):
        r"""<p>框架</p>
        :rtype: str
        """
        return self._Framework

    @Framework.setter
    def Framework(self, Framework):
        self._Framework = Framework

    @property
    def CoverUrl(self):
        r"""<p>封面地址</p>
        :rtype: str
        """
        return self._CoverUrl

    @CoverUrl.setter
    def CoverUrl(self, CoverUrl):
        self._CoverUrl = CoverUrl

    @property
    def NodeJsVersion(self):
        r"""<p>Node.js 版本</p>
        :rtype: str
        """
        return self._NodeJsVersion

    @NodeJsVersion.setter
    def NodeJsVersion(self, NodeJsVersion):
        self._NodeJsVersion = NodeJsVersion

    @property
    def BuildMachine(self):
        r"""<p>构建规格</p><p>枚举值：</p><ul><li>standard： 4C6G，默认档，所有套餐可用</li><li>enhanced： 8C14G，专业版及以上可用；低配套餐声明时按 standard 处理并提示升级</li></ul>
        :rtype: str
        """
        return self._BuildMachine

    @BuildMachine.setter
    def BuildMachine(self, BuildMachine):
        self._BuildMachine = BuildMachine


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Name = params.get("Name")
        self._RootDir = params.get("RootDir")
        self._OutputDir = params.get("OutputDir")
        self._BuildCmd = params.get("BuildCmd")
        self._InstallCmd = params.get("InstallCmd")
        self._Framework = params.get("Framework")
        self._CoverUrl = params.get("CoverUrl")
        self._NodeJsVersion = params.get("NodeJsVersion")
        self._BuildMachine = params.get("BuildMachine")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyProjectResponse(AbstractModel):
    r"""ModifyProject返回参数结构体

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


class ModifyZoneCustomDomainEnvRequest(AbstractModel):
    r"""ModifyZoneCustomDomainEnv请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _Domain: <p>域名</p>
        :type Domain: str
        :param _Env: <p>目标环境 slug</p>
        :type Env: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Domain = None
        self._Env = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Domain(self):
        r"""<p>域名</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Env(self):
        r"""<p>目标环境 slug</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Domain = params.get("Domain")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyZoneCustomDomainEnvResponse(AbstractModel):
    r"""ModifyZoneCustomDomainEnv返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Domain: <p>域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Domain: str
        :param _Env: <p>切换后的环境 slug</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Env: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Domain = None
        self._Env = None
        self._RequestId = None

    @property
    def Domain(self):
        r"""<p>域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Env(self):
        r"""<p>切换后的环境 slug</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Domain = params.get("Domain")
        self._Env = params.get("Env")
        self._RequestId = params.get("RequestId")


class NsVerification(AbstractModel):
    r"""NS 归属校验信息。Makers 目前恒为 null

    """

    def __init__(self):
        r"""
        :param _NameServers: <p>NS 服务器</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NameServers: list of str
        """
        self._NameServers = None

    @property
    def NameServers(self):
        r"""<p>NS 服务器</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._NameServers

    @NameServers.setter
    def NameServers(self, NameServers):
        self._NameServers = NameServers


    def _deserialize(self, params):
        self._NameServers = params.get("NameServers")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OwnershipVerification(AbstractModel):
    r"""域名归属校验信息

    """

    def __init__(self):
        r"""
        :param _DnsVerification: <p>DNS 校验</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DnsVerification: :class:`tencentcloud.makers.v20261113.models.DnsVerification`
        :param _FileVerification: <p>文件校验</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FileVerification: :class:`tencentcloud.makers.v20261113.models.FileVerification`
        :param _NsVerification: <p>NS 校验</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NsVerification: :class:`tencentcloud.makers.v20261113.models.NsVerification`
        """
        self._DnsVerification = None
        self._FileVerification = None
        self._NsVerification = None

    @property
    def DnsVerification(self):
        r"""<p>DNS 校验</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.DnsVerification`
        """
        return self._DnsVerification

    @DnsVerification.setter
    def DnsVerification(self, DnsVerification):
        self._DnsVerification = DnsVerification

    @property
    def FileVerification(self):
        r"""<p>文件校验</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.FileVerification`
        """
        return self._FileVerification

    @FileVerification.setter
    def FileVerification(self, FileVerification):
        self._FileVerification = FileVerification

    @property
    def NsVerification(self):
        r"""<p>NS 校验</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.NsVerification`
        """
        return self._NsVerification

    @NsVerification.setter
    def NsVerification(self, NsVerification):
        self._NsVerification = NsVerification


    def _deserialize(self, params):
        if params.get("DnsVerification") is not None:
            self._DnsVerification = DnsVerification()
            self._DnsVerification._deserialize(params.get("DnsVerification"))
        if params.get("FileVerification") is not None:
            self._FileVerification = FileVerification()
            self._FileVerification._deserialize(params.get("FileVerification"))
        if params.get("NsVerification") is not None:
            self._NsVerification = NsVerification()
            self._NsVerification._deserialize(params.get("NsVerification"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PlatformMiddlewareEnvItem(AbstractModel):
    r"""平台请求中间件环境变量的保存项

    """

    def __init__(self):
        r"""
        :param _Key: <p>变量名，1–63 位字母、数字、下划线，且不能以数字开头。</p>
        :type Key: str
        :param _Value: <p>变量值。明文必填且非空；加密变量新建时必填，更新时可省略或留空以沿用原密文。单个值最多 5 KB（UTF-8 字节）。</p>
        :type Value: str
        :param _IsSecret: <p>是否加密存储。创建后不可修改，需删除后按新类型重建。</p>
        :type IsSecret: bool
        :param _SourceKey: <p>加密变量改名时填原来的变量名，用于沿用原密文。</p>
        :type SourceKey: str
        """
        self._Key = None
        self._Value = None
        self._IsSecret = None
        self._SourceKey = None

    @property
    def Key(self):
        r"""<p>变量名，1–63 位字母、数字、下划线，且不能以数字开头。</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>变量值。明文必填且非空；加密变量新建时必填，更新时可省略或留空以沿用原密文。单个值最多 5 KB（UTF-8 字节）。</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def IsSecret(self):
        r"""<p>是否加密存储。创建后不可修改，需删除后按新类型重建。</p>
        :rtype: bool
        """
        return self._IsSecret

    @IsSecret.setter
    def IsSecret(self, IsSecret):
        self._IsSecret = IsSecret

    @property
    def SourceKey(self):
        r"""<p>加密变量改名时填原来的变量名，用于沿用原密文。</p>
        :rtype: str
        """
        return self._SourceKey

    @SourceKey.setter
    def SourceKey(self, SourceKey):
        self._SourceKey = SourceKey


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._IsSecret = params.get("IsSecret")
        self._SourceKey = params.get("SourceKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PlatformMiddlewareKvBind(AbstractModel):
    r"""平台请求中间件的 KV 命名空间绑定

    """

    def __init__(self):
        r"""
        :param _Id: <p>绑定记录 ID。</p>
        :type Id: str
        :param _ZoneId: <p>所属站点 ID。</p>
        :type ZoneId: str
        :param _NamespaceId: <p>命名空间 ID，与其它 KV 接口里的 OeKvNsId 相同。</p>
        :type NamespaceId: str
        :param _VarName: <p>脚本里使用的全局变量名。</p>
        :type VarName: str
        :param _Namespace: <p>命名空间名称。</p>
        :type Namespace: str
        :param _CreatedOn: <p>创建时间。</p>
        :type CreatedOn: str
        :param _ModifiedOn: <p>最近修改时间。</p>
        :type ModifiedOn: str
        """
        self._Id = None
        self._ZoneId = None
        self._NamespaceId = None
        self._VarName = None
        self._Namespace = None
        self._CreatedOn = None
        self._ModifiedOn = None

    @property
    def Id(self):
        r"""<p>绑定记录 ID。</p>
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def ZoneId(self):
        r"""<p>所属站点 ID。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>命名空间 ID，与其它 KV 接口里的 OeKvNsId 相同。</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def VarName(self):
        r"""<p>脚本里使用的全局变量名。</p>
        :rtype: str
        """
        return self._VarName

    @VarName.setter
    def VarName(self, VarName):
        self._VarName = VarName

    @property
    def Namespace(self):
        r"""<p>命名空间名称。</p>
        :rtype: str
        """
        return self._Namespace

    @Namespace.setter
    def Namespace(self, Namespace):
        self._Namespace = Namespace

    @property
    def CreatedOn(self):
        r"""<p>创建时间。</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>最近修改时间。</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._VarName = params.get("VarName")
        self._Namespace = params.get("Namespace")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PlatformMiddlewareKvBindItem(AbstractModel):
    r"""平台请求中间件 KV 绑定的保存项

    """

    def __init__(self):
        r"""
        :param _NamespaceId: <p>本站点 KV 命名空间 ID，用于指定请求中间件 KV 绑定关联的命名空间。</p>
        :type NamespaceId: str
        :param _VarName: <p>脚本里使用的全局变量名，不能为 MAKERS_KV_CACHE。</p>
        :type VarName: str
        """
        self._NamespaceId = None
        self._VarName = None

    @property
    def NamespaceId(self):
        r"""<p>本站点 KV 命名空间 ID，用于指定请求中间件 KV 绑定关联的命名空间。</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def VarName(self):
        r"""<p>脚本里使用的全局变量名，不能为 MAKERS_KV_CACHE。</p>
        :rtype: str
        """
        return self._VarName

    @VarName.setter
    def VarName(self, VarName):
        self._VarName = VarName


    def _deserialize(self, params):
        self._NamespaceId = params.get("NamespaceId")
        self._VarName = params.get("VarName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Project(AbstractModel):
    r"""项目。字段与 DescribeProjects 的实际返回一致

    """

    def __init__(self):
        r"""
        :param _ProjectId: <p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _Name: <p>项目名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Status: <p>项目状态。Normal、Ban、Unlink、Process、Pending、Offline</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _ZoneId: <p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ZoneId: str
        :param _Area: <p>加速区域。mainland、overseas、global</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Area: str
        :param _Provider: <p>代码来源。Github、Gitee、Coding、Upload、Gitlab、Bitbucket、Cnb</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Provider: str
        :param _Channel: <p>创建来源。Template、Custom、CLI、Guest</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Channel: str
        :param _PresetDomain: <p>预设域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PresetDomain: str
        :param _PresetDomainStatus: <p>预设域名状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PresetDomainStatus: str
        :param _RootDir: <p>项目根目录</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RootDir: str
        :param _OutputDir: <p>构建产物目录</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OutputDir: str
        :param _BuildCmd: <p>构建命令</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BuildCmd: str
        :param _InstallCmd: <p>安装命令</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InstallCmd: str
        :param _Framework: <p>框架</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Framework: str
        :param _NodejsVersion: <p>Node.js 版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NodejsVersion: str
        :param _RepoUrl: <p>仓库地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoUrl: str
        :param _RepoOwner: <p>仓库所有者</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoOwner: str
        :param _RepoName: <p>仓库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoName: str
        :param _RepoBranch: <p>生产分支</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoBranch: str
        :param _RepoPreBranches: <p>预览分支</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoPreBranches: list of str
        :param _Regions: <p>部署地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Regions: :class:`tencentcloud.makers.v20261113.models.Regions`
        :param _EnvVars: <p>环境变量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnvVars: list of ProjectEnvVar
        :param _CustomDomains: <p>自定义域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CustomDomains: list of CustomDomainItem
        :param _Deployment: <p>最近一次部署</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Deployment: :class:`tencentcloud.makers.v20261113.models.ProjectDeployment`
        :param _IsAgent: <p>是否 Agent 项目。1 是，0 否</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsAgent: int
        :param _AgentFramework: <p>Agent 框架。非 Agent 项目为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentFramework: str
        :param _IsTld: <p>是否命中用户级泛域名。1 是，0 否</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsTld: int
        :param _CreatedOn: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        :param _ModifiedOn: <p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedOn: str
        :param _BuildMachine: <p>构建规格客户契约</p><p>枚举值：</p><ul><li>standard： 4C6G，默认档，所有套餐可用</li><li>enhanced： 8C14G，专业版及以上可用；低配套餐声明时按 standard 处理并提示升级</li></ul><p>默认值：standard</p>
        :type BuildMachine: str
        """
        self._ProjectId = None
        self._Name = None
        self._Status = None
        self._ZoneId = None
        self._Area = None
        self._Provider = None
        self._Channel = None
        self._PresetDomain = None
        self._PresetDomainStatus = None
        self._RootDir = None
        self._OutputDir = None
        self._BuildCmd = None
        self._InstallCmd = None
        self._Framework = None
        self._NodejsVersion = None
        self._RepoUrl = None
        self._RepoOwner = None
        self._RepoName = None
        self._RepoBranch = None
        self._RepoPreBranches = None
        self._Regions = None
        self._EnvVars = None
        self._CustomDomains = None
        self._Deployment = None
        self._IsAgent = None
        self._AgentFramework = None
        self._IsTld = None
        self._CreatedOn = None
        self._ModifiedOn = None
        self._BuildMachine = None

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Name(self):
        r"""<p>项目名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Status(self):
        r"""<p>项目状态。Normal、Ban、Unlink、Process、Pending、Offline</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ZoneId(self):
        r"""<p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Area(self):
        r"""<p>加速区域。mainland、overseas、global</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def Provider(self):
        r"""<p>代码来源。Github、Gitee、Coding、Upload、Gitlab、Bitbucket、Cnb</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Provider

    @Provider.setter
    def Provider(self, Provider):
        self._Provider = Provider

    @property
    def Channel(self):
        r"""<p>创建来源。Template、Custom、CLI、Guest</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Channel

    @Channel.setter
    def Channel(self, Channel):
        self._Channel = Channel

    @property
    def PresetDomain(self):
        r"""<p>预设域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PresetDomain

    @PresetDomain.setter
    def PresetDomain(self, PresetDomain):
        self._PresetDomain = PresetDomain

    @property
    def PresetDomainStatus(self):
        r"""<p>预设域名状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PresetDomainStatus

    @PresetDomainStatus.setter
    def PresetDomainStatus(self, PresetDomainStatus):
        self._PresetDomainStatus = PresetDomainStatus

    @property
    def RootDir(self):
        r"""<p>项目根目录</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RootDir

    @RootDir.setter
    def RootDir(self, RootDir):
        self._RootDir = RootDir

    @property
    def OutputDir(self):
        r"""<p>构建产物目录</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._OutputDir

    @OutputDir.setter
    def OutputDir(self, OutputDir):
        self._OutputDir = OutputDir

    @property
    def BuildCmd(self):
        r"""<p>构建命令</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BuildCmd

    @BuildCmd.setter
    def BuildCmd(self, BuildCmd):
        self._BuildCmd = BuildCmd

    @property
    def InstallCmd(self):
        r"""<p>安装命令</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InstallCmd

    @InstallCmd.setter
    def InstallCmd(self, InstallCmd):
        self._InstallCmd = InstallCmd

    @property
    def Framework(self):
        r"""<p>框架</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Framework

    @Framework.setter
    def Framework(self, Framework):
        self._Framework = Framework

    @property
    def NodejsVersion(self):
        r"""<p>Node.js 版本</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NodejsVersion

    @NodejsVersion.setter
    def NodejsVersion(self, NodejsVersion):
        self._NodejsVersion = NodejsVersion

    @property
    def RepoUrl(self):
        r"""<p>仓库地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoUrl

    @RepoUrl.setter
    def RepoUrl(self, RepoUrl):
        self._RepoUrl = RepoUrl

    @property
    def RepoOwner(self):
        r"""<p>仓库所有者</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoOwner

    @RepoOwner.setter
    def RepoOwner(self, RepoOwner):
        self._RepoOwner = RepoOwner

    @property
    def RepoName(self):
        r"""<p>仓库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoName

    @RepoName.setter
    def RepoName(self, RepoName):
        self._RepoName = RepoName

    @property
    def RepoBranch(self):
        r"""<p>生产分支</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def RepoPreBranches(self):
        r"""<p>预览分支</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._RepoPreBranches

    @RepoPreBranches.setter
    def RepoPreBranches(self, RepoPreBranches):
        self._RepoPreBranches = RepoPreBranches

    @property
    def Regions(self):
        r"""<p>部署地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.Regions`
        """
        return self._Regions

    @Regions.setter
    def Regions(self, Regions):
        self._Regions = Regions

    @property
    def EnvVars(self):
        r"""<p>环境变量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ProjectEnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars

    @property
    def CustomDomains(self):
        r"""<p>自定义域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CustomDomainItem
        """
        return self._CustomDomains

    @CustomDomains.setter
    def CustomDomains(self, CustomDomains):
        self._CustomDomains = CustomDomains

    @property
    def Deployment(self):
        r"""<p>最近一次部署</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.ProjectDeployment`
        """
        return self._Deployment

    @Deployment.setter
    def Deployment(self, Deployment):
        self._Deployment = Deployment

    @property
    def IsAgent(self):
        r"""<p>是否 Agent 项目。1 是，0 否</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsAgent

    @IsAgent.setter
    def IsAgent(self, IsAgent):
        self._IsAgent = IsAgent

    @property
    def AgentFramework(self):
        r"""<p>Agent 框架。非 Agent 项目为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentFramework

    @AgentFramework.setter
    def AgentFramework(self, AgentFramework):
        self._AgentFramework = AgentFramework

    @property
    def IsTld(self):
        r"""<p>是否命中用户级泛域名。1 是，0 否</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsTld

    @IsTld.setter
    def IsTld(self, IsTld):
        self._IsTld = IsTld

    @property
    def CreatedOn(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def BuildMachine(self):
        r"""<p>构建规格客户契约</p><p>枚举值：</p><ul><li>standard： 4C6G，默认档，所有套餐可用</li><li>enhanced： 8C14G，专业版及以上可用；低配套餐声明时按 standard 处理并提示升级</li></ul><p>默认值：standard</p>
        :rtype: str
        """
        return self._BuildMachine

    @BuildMachine.setter
    def BuildMachine(self, BuildMachine):
        self._BuildMachine = BuildMachine


    def _deserialize(self, params):
        self._ProjectId = params.get("ProjectId")
        self._Name = params.get("Name")
        self._Status = params.get("Status")
        self._ZoneId = params.get("ZoneId")
        self._Area = params.get("Area")
        self._Provider = params.get("Provider")
        self._Channel = params.get("Channel")
        self._PresetDomain = params.get("PresetDomain")
        self._PresetDomainStatus = params.get("PresetDomainStatus")
        self._RootDir = params.get("RootDir")
        self._OutputDir = params.get("OutputDir")
        self._BuildCmd = params.get("BuildCmd")
        self._InstallCmd = params.get("InstallCmd")
        self._Framework = params.get("Framework")
        self._NodejsVersion = params.get("NodejsVersion")
        self._RepoUrl = params.get("RepoUrl")
        self._RepoOwner = params.get("RepoOwner")
        self._RepoName = params.get("RepoName")
        self._RepoBranch = params.get("RepoBranch")
        self._RepoPreBranches = params.get("RepoPreBranches")
        if params.get("Regions") is not None:
            self._Regions = Regions()
            self._Regions._deserialize(params.get("Regions"))
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = ProjectEnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        if params.get("CustomDomains") is not None:
            self._CustomDomains = []
            for item in params.get("CustomDomains"):
                obj = CustomDomainItem()
                obj._deserialize(item)
                self._CustomDomains.append(obj)
        if params.get("Deployment") is not None:
            self._Deployment = ProjectDeployment()
            self._Deployment._deserialize(params.get("Deployment"))
        self._IsAgent = params.get("IsAgent")
        self._AgentFramework = params.get("AgentFramework")
        self._IsTld = params.get("IsTld")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        self._BuildMachine = params.get("BuildMachine")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProjectDatabase(AbstractModel):
    r"""项目已绑定的数据库

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>绑定记录 ID，pgbind- 开头</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BindingId: str
        :param _DatabaseId: <p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _Name: <p>数据库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _DisplayName: <p>展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DisplayName: str
        :param _Status: <p>库状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _StorageOverLimit: <p>存储是否已超限被设为只读</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StorageOverLimit: bool
        :param _Alias: <p>环境变量前缀</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Alias: str
        :param _DataApiUrl: <p>Data API 地址。没有时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataApiUrl: str
        """
        self._BindingId = None
        self._DatabaseId = None
        self._Name = None
        self._DisplayName = None
        self._Status = None
        self._StorageOverLimit = None
        self._Alias = None
        self._DataApiUrl = None

    @property
    def BindingId(self):
        r"""<p>绑定记录 ID，pgbind- 开头</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def DatabaseId(self):
        r"""<p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Name(self):
        r"""<p>数据库名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DisplayName(self):
        r"""<p>展示名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Status(self):
        r"""<p>库状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StorageOverLimit(self):
        r"""<p>存储是否已超限被设为只读</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._StorageOverLimit

    @StorageOverLimit.setter
    def StorageOverLimit(self, StorageOverLimit):
        self._StorageOverLimit = StorageOverLimit

    @property
    def Alias(self):
        r"""<p>环境变量前缀</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def DataApiUrl(self):
        r"""<p>Data API 地址。没有时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._DatabaseId = params.get("DatabaseId")
        self._Name = params.get("Name")
        self._DisplayName = params.get("DisplayName")
        self._Status = params.get("Status")
        self._StorageOverLimit = params.get("StorageOverLimit")
        self._Alias = params.get("Alias")
        self._DataApiUrl = params.get("DataApiUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProjectDeployment(AbstractModel):
    r"""项目最近一次部署

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeploymentId: str
        :param _ProjectId: <p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _Status: <p>部署状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _BuildCost: <p>构建耗时，单位毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BuildCost: str
        :param _ViaMeta: <p>触发来源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ViaMeta: str
        :param _Env: <p>环境 slug</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Env: str
        :param _RepoBranch: <p>分支</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoBranch: str
        :param _RepoCommitHash: <p>提交哈希</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoCommitHash: str
        :param _RepoCommitMsg: <p>提交说明</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RepoCommitMsg: str
        :param _PreviewUrl: <p>预览地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PreviewUrl: str
        :param _CoverUrl: <p>封面地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CoverUrl: str
        :param _CreatedOn: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        :param _ModifiedOn: <p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedOn: str
        :param _DplRepoUrl: <p>本次部署使用的仓库地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DplRepoUrl: str
        """
        self._DeploymentId = None
        self._ProjectId = None
        self._Status = None
        self._BuildCost = None
        self._ViaMeta = None
        self._Env = None
        self._RepoBranch = None
        self._RepoCommitHash = None
        self._RepoCommitMsg = None
        self._PreviewUrl = None
        self._CoverUrl = None
        self._CreatedOn = None
        self._ModifiedOn = None
        self._DplRepoUrl = None

    @property
    def DeploymentId(self):
        r"""<p>部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Status(self):
        r"""<p>部署状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def BuildCost(self):
        r"""<p>构建耗时，单位毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BuildCost

    @BuildCost.setter
    def BuildCost(self, BuildCost):
        self._BuildCost = BuildCost

    @property
    def ViaMeta(self):
        r"""<p>触发来源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ViaMeta

    @ViaMeta.setter
    def ViaMeta(self, ViaMeta):
        self._ViaMeta = ViaMeta

    @property
    def Env(self):
        r"""<p>环境 slug</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def RepoBranch(self):
        r"""<p>分支</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def RepoCommitHash(self):
        r"""<p>提交哈希</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoCommitHash

    @RepoCommitHash.setter
    def RepoCommitHash(self, RepoCommitHash):
        self._RepoCommitHash = RepoCommitHash

    @property
    def RepoCommitMsg(self):
        r"""<p>提交说明</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RepoCommitMsg

    @RepoCommitMsg.setter
    def RepoCommitMsg(self, RepoCommitMsg):
        self._RepoCommitMsg = RepoCommitMsg

    @property
    def PreviewUrl(self):
        r"""<p>预览地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PreviewUrl

    @PreviewUrl.setter
    def PreviewUrl(self, PreviewUrl):
        self._PreviewUrl = PreviewUrl

    @property
    def CoverUrl(self):
        r"""<p>封面地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CoverUrl

    @CoverUrl.setter
    def CoverUrl(self, CoverUrl):
        self._CoverUrl = CoverUrl

    @property
    def CreatedOn(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def DplRepoUrl(self):
        r"""<p>本次部署使用的仓库地址</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DplRepoUrl

    @DplRepoUrl.setter
    def DplRepoUrl(self, DplRepoUrl):
        self._DplRepoUrl = DplRepoUrl


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._ProjectId = params.get("ProjectId")
        self._Status = params.get("Status")
        self._BuildCost = params.get("BuildCost")
        self._ViaMeta = params.get("ViaMeta")
        self._Env = params.get("Env")
        self._RepoBranch = params.get("RepoBranch")
        self._RepoCommitHash = params.get("RepoCommitHash")
        self._RepoCommitMsg = params.get("RepoCommitMsg")
        self._PreviewUrl = params.get("PreviewUrl")
        self._CoverUrl = params.get("CoverUrl")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        self._DplRepoUrl = params.get("DplRepoUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProjectEnvVar(AbstractModel):
    r"""项目列表里返回的环境变量，只有键和值

    """

    def __init__(self):
        r"""
        :param _Key: <p>变量名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: <p>变量值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>变量名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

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
        


class ProjectFilter(AbstractModel):
    r"""项目列表过滤条件。同一条件的 Values 之间为或

    """

    def __init__(self):
        r"""
        :param _Name: <p>过滤字段。ProjectId、Name、Status、Provider</p>
        :type Name: str
        :param _Values: <p>过滤值</p>
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""<p>过滤字段。ProjectId、Name、Status、Provider</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""<p>过滤值</p>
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
        


class PutKVRecordRequest(AbstractModel):
    r"""PutKVRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _NamespaceId: <p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :type NamespaceId: str
        :param _Key: <p>UTF-8 文本，1–512 字节；保留空格，不允许 C0/C1 控制字符（含 DEL）或未配对的 UTF-16 代理项</p>
        :type Key: str
        :param _Value: <p>非空 UTF-8 文本，1–1048576 字节（1 MiB）；不允许未配对的 UTF-16 代理项。直接提交文本，不做 Base64 编码</p>
        :type Value: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Key = None
        self._Value = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Key(self):
        r"""<p>UTF-8 文本，1–512 字节；保留空格，不允许 C0/C1 控制字符（含 DEL）或未配对的 UTF-16 代理项</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>非空 UTF-8 文本，1–1048576 字节（1 MiB）；不允许未配对的 UTF-16 代理项。直接提交文本，不做 Base64 编码</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PutKVRecordResponse(AbstractModel):
    r"""PutKVRecord返回参数结构体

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


class Regions(AbstractModel):
    r"""项目部署地域

    """

    def __init__(self):
        r"""
        :param _Mainland: <p>中国大陆地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Mainland: list of str
        :param _Overseas: <p>海外地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Overseas: list of str
        """
        self._Mainland = None
        self._Overseas = None

    @property
    def Mainland(self):
        r"""<p>中国大陆地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Mainland

    @Mainland.setter
    def Mainland(self, Mainland):
        self._Mainland = Mainland

    @property
    def Overseas(self):
        r"""<p>海外地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Overseas

    @Overseas.setter
    def Overseas(self, Overseas):
        self._Overseas = Overseas


    def _deserialize(self, params):
        self._Mainland = params.get("Mainland")
        self._Overseas = params.get("Overseas")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RevealDatabaseCredentialRequest(AbstractModel):
    r"""RevealDatabaseCredential请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID，数据库必须处于 READY 状态。</p><p>库 ID。库必须 READY</p>
        :type DatabaseId: str
        :param _Scope: <p>凭据范围，仅接受 authenticator；缺省也是 authenticator。</p><p>只接受 authenticator。不传等同 authenticator</p>
        :type Scope: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._Scope = None

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID，数据库必须处于 READY 状态。</p><p>库 ID。库必须 READY</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Scope(self):
        r"""<p>凭据范围，仅接受 authenticator；缺省也是 authenticator。</p><p>只接受 authenticator。不传等同 authenticator</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._Scope = params.get("Scope")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RevealDatabaseCredentialResponse(AbstractModel):
    r"""RevealDatabaseCredential返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _Scope: <p>固定为 authenticator。</p><p>固定 authenticator</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Scope: str
        :param _PublishableKey: <p>Data API 可公开密钥，以 pk_ 开头；没有时不返回。</p><p>pk_ 开头。台账里没有时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PublishableKey: str
        :param _SecretKey: <p>只在服务端使用，以 sk_ 开头；没有时不返回。</p><p>sk_ 开头。只能放服务端。台账里没有时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SecretKey: str
        :param _DataApiHost: <p>Data API 主机名；不可用时不返回。</p><p>Data API 主机名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataApiHost: str
        :param _DataApiUrl: <p>Data API 地址；不可用时不返回。</p><p>https://{DataApiHost}/rest/v1</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DataApiUrl: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Scope = None
        self._PublishableKey = None
        self._SecretKey = None
        self._DataApiHost = None
        self._DataApiUrl = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Scope(self):
        r"""<p>固定为 authenticator。</p><p>固定 authenticator</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def PublishableKey(self):
        r"""<p>Data API 可公开密钥，以 pk_ 开头；没有时不返回。</p><p>pk_ 开头。台账里没有时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PublishableKey

    @PublishableKey.setter
    def PublishableKey(self, PublishableKey):
        self._PublishableKey = PublishableKey

    @property
    def SecretKey(self):
        r"""<p>只在服务端使用，以 sk_ 开头；没有时不返回。</p><p>sk_ 开头。只能放服务端。台账里没有时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SecretKey

    @SecretKey.setter
    def SecretKey(self, SecretKey):
        self._SecretKey = SecretKey

    @property
    def DataApiHost(self):
        r"""<p>Data API 主机名；不可用时不返回。</p><p>Data API 主机名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataApiHost

    @DataApiHost.setter
    def DataApiHost(self, DataApiHost):
        self._DataApiHost = DataApiHost

    @property
    def DataApiUrl(self):
        r"""<p>Data API 地址；不可用时不返回。</p><p>https://{DataApiHost}/rest/v1</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl

    @property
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
        self._Scope = params.get("Scope")
        self._PublishableKey = params.get("PublishableKey")
        self._SecretKey = params.get("SecretKey")
        self._DataApiHost = params.get("DataApiHost")
        self._DataApiUrl = params.get("DataApiUrl")
        self._RequestId = params.get("RequestId")


class RevertDeploymentRequest(AbstractModel):
    r"""RevertDeployment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers 站点 ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>项目 ID</p>
        :type ProjectId: str
        :param _DeploymentId: <p>目标部署 ID。必须是 Env 为 Production、Status 为 Success 的部署</p>
        :type DeploymentId: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._DeploymentId = None

    @property
    def ZoneId(self):
        r"""<p>Makers 站点 ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def DeploymentId(self):
        r"""<p>目标部署 ID。必须是 Env 为 Production、Status 为 Success 的部署</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._DeploymentId = params.get("DeploymentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RevertDeploymentResponse(AbstractModel):
    r"""RevertDeployment返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>切换后的生产部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeploymentId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DeploymentId = None
        self._RequestId = None

    @property
    def DeploymentId(self):
        r"""<p>切换后的生产部署 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._RequestId = params.get("RequestId")


class RotateDatabaseCredentialRequest(AbstractModel):
    r"""RotateDatabaseCredential请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p>
        :type ZoneId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。库必须处于 READY 状态。</p>
        :type DatabaseId: str
        :param _CredentialType: <p>PUBLISHABLE_KEY：只轮换 PublishableKey；SECRET_KEY：只轮换 SecretKey；ALL：同时轮换两把。无默认值。</p>
        :type CredentialType: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._CredentialType = None

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。库必须处于 READY 状态。</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def CredentialType(self):
        r"""<p>PUBLISHABLE_KEY：只轮换 PublishableKey；SECRET_KEY：只轮换 SecretKey；ALL：同时轮换两把。无默认值。</p>
        :rtype: str
        """
        return self._CredentialType

    @CredentialType.setter
    def CredentialType(self, CredentialType):
        self._CredentialType = CredentialType


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._CredentialType = params.get("CredentialType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RotateDatabaseCredentialResponse(AbstractModel):
    r"""RotateDatabaseCredential返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>已轮换密钥的数据库 ID。</p>
        :type DatabaseId: str
        :param _CredentialType: <p>本次轮换的范围，与请求值一致。</p>
        :type CredentialType: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DatabaseId = None
        self._CredentialType = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>已轮换密钥的数据库 ID。</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def CredentialType(self):
        r"""<p>本次轮换的范围，与请求值一致。</p>
        :rtype: str
        """
        return self._CredentialType

    @CredentialType.setter
    def CredentialType(self, CredentialType):
        self._CredentialType = CredentialType

    @property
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
        self._CredentialType = params.get("CredentialType")
        self._RequestId = params.get("RequestId")


class SwitchConfig(AbstractModel):
    r"""开关配置

    """

    def __init__(self):
        r"""
        :param _Switch: on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :type Switch: str
        """
        self._Switch = None

    @property
    def Switch(self):
        r"""on 或 off
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Switch

    @Switch.setter
    def Switch(self, Switch):
        self._Switch = Switch


    def _deserialize(self, params):
        self._Switch = params.get("Switch")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TenantTokenData(AbstractModel):
    r"""子 API Token

    """

    def __init__(self):
        r"""
        :param _TokenId: <p>Token ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TokenId: str
        :param _Token: <p>Token 明文。沙箱里的 CLI 用它调 Token 网关</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Token: str
        :param _Name: <p>Token 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Type: <p>Token 类型，恒为 tenant</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Active: <p>最近活跃时间，Unix 秒。从未使用时为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Active: int
        :param _Expired: <p>过期时间，Unix 秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Expired: int
        :param _CreatedOn: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedOn: str
        """
        self._TokenId = None
        self._Token = None
        self._Name = None
        self._Type = None
        self._Active = None
        self._Expired = None
        self._CreatedOn = None

    @property
    def TokenId(self):
        r"""<p>Token ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TokenId

    @TokenId.setter
    def TokenId(self, TokenId):
        self._TokenId = TokenId

    @property
    def Token(self):
        r"""<p>Token 明文。沙箱里的 CLI 用它调 Token 网关</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token

    @property
    def Name(self):
        r"""<p>Token 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""<p>Token 类型，恒为 tenant</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Active(self):
        r"""<p>最近活跃时间，Unix 秒。从未使用时为空</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Active

    @Active.setter
    def Active(self, Active):
        self._Active = Active

    @property
    def Expired(self):
        r"""<p>过期时间，Unix 秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Expired

    @Expired.setter
    def Expired(self, Expired):
        self._Expired = Expired

    @property
    def CreatedOn(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn


    def _deserialize(self, params):
        self._TokenId = params.get("TokenId")
        self._Token = params.get("Token")
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._Active = params.get("Active")
        self._Expired = params.get("Expired")
        self._CreatedOn = params.get("CreatedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TimingDetail(AbstractModel):
    r"""时序数据点

    """

    def __init__(self):
        r"""
        :param _Timestamp: <p>Unix 秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Timestamp: int
        :param _Value: <p>该时间点指标值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: float
        """
        self._Timestamp = None
        self._Value = None

    @property
    def Timestamp(self):
        r"""<p>Unix 秒时间戳</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp

    @property
    def Value(self):
        r"""<p>该时间点指标值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Timestamp = params.get("Timestamp")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnbindDatabaseRequest(AbstractModel):
    r"""UnbindDatabase请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :type ZoneId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
        :type DatabaseId: str
        :param _ProjectId: <p>项目 ID。</p><p>项目 ID</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>工作空间 ID，必须属于当前账号。</p><p>Makers 站点 ID。站点守卫用来确认站点属于当前账号</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>项目 ID。</p><p>项目 ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnbindDatabaseResponse(AbstractModel):
    r"""UnbindDatabase返回参数结构体

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>绑定记录 ID，以 pgbind- 开头。</p><p>绑定记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BindingId: str
        :param _DatabaseId: <p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DatabaseId: str
        :param _ProjectId: <p>项目 ID。</p><p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ProjectId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._BindingId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._RequestId = None

    @property
    def BindingId(self):
        r"""<p>绑定记录 ID，以 pgbind- 开头。</p><p>绑定记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def DatabaseId(self):
        r"""<p>平台托管 PostgreSQL 的库 ID。</p><p>库 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>项目 ID。</p><p>项目 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._RequestId = params.get("RequestId")


class UnbindKVNamespaceFromProjectRequest(AbstractModel):
    r"""UnbindKVNamespaceFromProject请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :type ZoneId: str
        :param _NamespaceId: <p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :type NamespaceId: str
        :param _ProjectId: <p>同一站点下的项目 ID，至少包含一个非空白字符</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>站点 ID，须显式指定，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>该站点下的 KV 命名空间 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def ProjectId(self):
        r"""<p>同一站点下的项目 ID，至少包含一个非空白字符</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnbindKVNamespaceFromProjectResponse(AbstractModel):
    r"""UnbindKVNamespaceFromProject返回参数结构体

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


class ZoneDomain(AbstractModel):
    r"""站点下的自定义域名

    """

    def __init__(self):
        r"""
        :param _Type: <p>Custom 或 Preset</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Domain: <p>域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Domain: str
        :param _Status: <p>域名状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _Env: <p>绑定的环境 slug，默认 Production</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Env: str
        :param _ZoneId: <p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ZoneId: str
        :param _Area: <p>加速区域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Area: str
        :param _Cname: <p>CNAME</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Cname: str
        :param _MainDomain: <p>主域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MainDomain: str
        :param _Ipv6: <p>IPv6</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Ipv6: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _Http2: <p>HTTP/2</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Http2: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _OcspStapling: <p>OCSP</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OcspStapling: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _ForceRedirect: <p>强制 HTTPS</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ForceRedirect: :class:`tencentcloud.makers.v20261113.models.ForceRedirectConfig`
        :param _Hsts: <p>HSTS</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Hsts: :class:`tencentcloud.makers.v20261113.models.HstsConfig`
        :param _OwnershipVerification: <p>归属校验</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OwnershipVerification: :class:`tencentcloud.makers.v20261113.models.OwnershipVerification`
        """
        self._Type = None
        self._Domain = None
        self._Status = None
        self._Env = None
        self._ZoneId = None
        self._Area = None
        self._Cname = None
        self._MainDomain = None
        self._Ipv6 = None
        self._Http2 = None
        self._OcspStapling = None
        self._ForceRedirect = None
        self._Hsts = None
        self._OwnershipVerification = None

    @property
    def Type(self):
        r"""<p>Custom 或 Preset</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Domain(self):
        r"""<p>域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Status(self):
        r"""<p>域名状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Env(self):
        r"""<p>绑定的环境 slug，默认 Production</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def ZoneId(self):
        r"""<p>站点 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Area(self):
        r"""<p>加速区域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def Cname(self):
        r"""<p>CNAME</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Cname

    @Cname.setter
    def Cname(self, Cname):
        self._Cname = Cname

    @property
    def MainDomain(self):
        r"""<p>主域名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._MainDomain

    @MainDomain.setter
    def MainDomain(self, MainDomain):
        self._MainDomain = MainDomain

    @property
    def Ipv6(self):
        r"""<p>IPv6</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._Ipv6

    @Ipv6.setter
    def Ipv6(self, Ipv6):
        self._Ipv6 = Ipv6

    @property
    def Http2(self):
        r"""<p>HTTP/2</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._Http2

    @Http2.setter
    def Http2(self, Http2):
        self._Http2 = Http2

    @property
    def OcspStapling(self):
        r"""<p>OCSP</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._OcspStapling

    @OcspStapling.setter
    def OcspStapling(self, OcspStapling):
        self._OcspStapling = OcspStapling

    @property
    def ForceRedirect(self):
        r"""<p>强制 HTTPS</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.ForceRedirectConfig`
        """
        return self._ForceRedirect

    @ForceRedirect.setter
    def ForceRedirect(self, ForceRedirect):
        self._ForceRedirect = ForceRedirect

    @property
    def Hsts(self):
        r"""<p>HSTS</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.HstsConfig`
        """
        return self._Hsts

    @Hsts.setter
    def Hsts(self, Hsts):
        self._Hsts = Hsts

    @property
    def OwnershipVerification(self):
        r"""<p>归属校验</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.makers.v20261113.models.OwnershipVerification`
        """
        return self._OwnershipVerification

    @OwnershipVerification.setter
    def OwnershipVerification(self, OwnershipVerification):
        self._OwnershipVerification = OwnershipVerification


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Domain = params.get("Domain")
        self._Status = params.get("Status")
        self._Env = params.get("Env")
        self._ZoneId = params.get("ZoneId")
        self._Area = params.get("Area")
        self._Cname = params.get("Cname")
        self._MainDomain = params.get("MainDomain")
        if params.get("Ipv6") is not None:
            self._Ipv6 = SwitchConfig()
            self._Ipv6._deserialize(params.get("Ipv6"))
        if params.get("Http2") is not None:
            self._Http2 = SwitchConfig()
            self._Http2._deserialize(params.get("Http2"))
        if params.get("OcspStapling") is not None:
            self._OcspStapling = SwitchConfig()
            self._OcspStapling._deserialize(params.get("OcspStapling"))
        if params.get("ForceRedirect") is not None:
            self._ForceRedirect = ForceRedirectConfig()
            self._ForceRedirect._deserialize(params.get("ForceRedirect"))
        if params.get("Hsts") is not None:
            self._Hsts = HstsConfig()
            self._Hsts._deserialize(params.get("Hsts"))
        if params.get("OwnershipVerification") is not None:
            self._OwnershipVerification = OwnershipVerification()
            self._OwnershipVerification._deserialize(params.get("OwnershipVerification"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        