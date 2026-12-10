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


class APMKV(AbstractModel):
    r"""APM 浮点数类型键值对

    """

    def __init__(self):
        r"""
        :param _Key: Key 值定义
        :type Key: str
        :param _Value: Value 值定义
        :type Value: float
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""Key 值定义
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""Value 值定义
        :rtype: float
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
        


class APMKVItem(AbstractModel):
    r"""APM 通用 KV 结构

    """

    def __init__(self):
        r"""
        :param _Key: Key 值定义
        :type Key: str
        :param _Value: Value 值定义
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""Key 值定义
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""Value 值定义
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
        


class AgentOperationConfigView(AbstractModel):
    r"""探针有关接口的相关配置

    """

    def __init__(self):
        r"""
        :param _RetentionValid: 当前接口配置是否开启了接口白名单配置
注意：此字段可能返回 null，表示取不到有效值。
        :type RetentionValid: bool
        :param _IgnoreOperation: RetentionValid为false时生效，接口配置中的黑名单配置，配置中的接口不采集
注意：此字段可能返回 null，表示取不到有效值。
        :type IgnoreOperation: str
        :param _RetentionOperation: RetentionValid为true时生效，接口配置中的白名单配置，仅采集配置中的接口
注意：此字段可能返回 null，表示取不到有效值。
        :type RetentionOperation: str
        """
        self._RetentionValid = None
        self._IgnoreOperation = None
        self._RetentionOperation = None

    @property
    def RetentionValid(self):
        r"""当前接口配置是否开启了接口白名单配置
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._RetentionValid

    @RetentionValid.setter
    def RetentionValid(self, RetentionValid):
        self._RetentionValid = RetentionValid

    @property
    def IgnoreOperation(self):
        r"""RetentionValid为false时生效，接口配置中的黑名单配置，配置中的接口不采集
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IgnoreOperation

    @IgnoreOperation.setter
    def IgnoreOperation(self, IgnoreOperation):
        self._IgnoreOperation = IgnoreOperation

    @property
    def RetentionOperation(self):
        r"""RetentionValid为true时生效，接口配置中的白名单配置，仅采集配置中的接口
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RetentionOperation

    @RetentionOperation.setter
    def RetentionOperation(self, RetentionOperation):
        self._RetentionOperation = RetentionOperation


    def _deserialize(self, params):
        self._RetentionValid = params.get("RetentionValid")
        self._IgnoreOperation = params.get("IgnoreOperation")
        self._RetentionOperation = params.get("RetentionOperation")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmAgentInfo(AbstractModel):
    r"""APM Agent 信息

    """

    def __init__(self):
        r"""
        :param _AgentDownloadURL: Agent 下载地址
        :type AgentDownloadURL: str
        :param _CollectorURL: Collector 上报地址
        :type CollectorURL: str
        :param _Token: Token 信息
        :type Token: str
        :param _PublicCollectorURL: 外网上报地址
        :type PublicCollectorURL: str
        :param _InnerCollectorURL: 自研 VPC 上报地址
        :type InnerCollectorURL: str
        :param _PrivateLinkCollectorURL: 内网上报地址( Private Link 上报地址)
        :type PrivateLinkCollectorURL: str
        """
        self._AgentDownloadURL = None
        self._CollectorURL = None
        self._Token = None
        self._PublicCollectorURL = None
        self._InnerCollectorURL = None
        self._PrivateLinkCollectorURL = None

    @property
    def AgentDownloadURL(self):
        r"""Agent 下载地址
        :rtype: str
        """
        return self._AgentDownloadURL

    @AgentDownloadURL.setter
    def AgentDownloadURL(self, AgentDownloadURL):
        self._AgentDownloadURL = AgentDownloadURL

    @property
    def CollectorURL(self):
        r"""Collector 上报地址
        :rtype: str
        """
        return self._CollectorURL

    @CollectorURL.setter
    def CollectorURL(self, CollectorURL):
        self._CollectorURL = CollectorURL

    @property
    def Token(self):
        r"""Token 信息
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token

    @property
    def PublicCollectorURL(self):
        r"""外网上报地址
        :rtype: str
        """
        return self._PublicCollectorURL

    @PublicCollectorURL.setter
    def PublicCollectorURL(self, PublicCollectorURL):
        self._PublicCollectorURL = PublicCollectorURL

    @property
    def InnerCollectorURL(self):
        r"""自研 VPC 上报地址
        :rtype: str
        """
        return self._InnerCollectorURL

    @InnerCollectorURL.setter
    def InnerCollectorURL(self, InnerCollectorURL):
        self._InnerCollectorURL = InnerCollectorURL

    @property
    def PrivateLinkCollectorURL(self):
        r"""内网上报地址( Private Link 上报地址)
        :rtype: str
        """
        return self._PrivateLinkCollectorURL

    @PrivateLinkCollectorURL.setter
    def PrivateLinkCollectorURL(self, PrivateLinkCollectorURL):
        self._PrivateLinkCollectorURL = PrivateLinkCollectorURL


    def _deserialize(self, params):
        self._AgentDownloadURL = params.get("AgentDownloadURL")
        self._CollectorURL = params.get("CollectorURL")
        self._Token = params.get("Token")
        self._PublicCollectorURL = params.get("PublicCollectorURL")
        self._InnerCollectorURL = params.get("InnerCollectorURL")
        self._PrivateLinkCollectorURL = params.get("PrivateLinkCollectorURL")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmAppConfig(AbstractModel):
    r"""查询应用配置返回参数

    """

    def __init__(self):
        r"""
        :param _InstanceKey: <p>实例ID</p>
        :type InstanceKey: str
        :param _ServiceName: <p>服务名</p>
        :type ServiceName: str
        :param _UrlConvergenceSwitch: <p>URL收敛开关</p>
        :type UrlConvergenceSwitch: int
        :param _UrlConvergenceThreshold: <p>URL收敛阈值</p>
        :type UrlConvergenceThreshold: int
        :param _UrlConvergence: <p>URL收敛正则</p>
        :type UrlConvergence: str
        :param _ExceptionFilter: <p>异常过滤正则</p>
        :type ExceptionFilter: str
        :param _ErrorCodeFilter: <p>错误码过滤</p>
        :type ErrorCodeFilter: str
        :param _Components: <p>服务组件类型</p>
        :type Components: str
        :param _UrlExclude: <p>URL排除正则</p>
        :type UrlExclude: str
        :param _LogSource: <p>日志来源</p>
        :type LogSource: str
        :param _LogRegion: <p>日志所在地域</p>
        :type LogRegion: str
        :param _IsRelatedLog: <p>是否开启日志 0 关 1 开</p>
        :type IsRelatedLog: int
        :param _LogTopicID: <p>日志主题ID</p>
        :type LogTopicID: str
        :param _IgnoreOperationName: <p>需过滤的接口名</p>
        :type IgnoreOperationName: str
        :param _LogSet: <p>CLS日志集 | ES集群ID</p>
        :type LogSet: str
        :param _TraceRateLimit: <p>探针每秒上报trace数</p>
        :type TraceRateLimit: int
        :param _EnableSnapshot: <p>是否开启线程剖析</p>
        :type EnableSnapshot: bool
        :param _SnapshotTimeout: <p>线程剖析超时阈值</p>
        :type SnapshotTimeout: int
        :param _AgentEnable: <p>是否开启agent</p>
        :type AgentEnable: bool
        :param _InstrumentList: <p>组件列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InstrumentList: list of Instrument
        :param _TraceSquash: <p>是否开启链路压缩</p>
        :type TraceSquash: bool
        :param _EventEnable: <p>是否开启应用诊断开关</p>
        :type EventEnable: bool
        :param _AgentOperationConfigView: <p>探针接口相关配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentOperationConfigView: :class:`tencentcloud.apm.v20210622.models.AgentOperationConfigView`
        :param _EnableLogConfig: <p>是否开启应用日志配置</p>
        :type EnableLogConfig: bool
        :param _ServiceID: <p>应用ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceID: str
        :param _EnableDashboardConfig: <p>应用是否开启dashboard配置： false 关（与业务系统保持一致）/true 开（应用级配置）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableDashboardConfig: bool
        :param _IsRelatedDashboard: <p>是否关联dashboard： 0 关 1 开</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsRelatedDashboard: int
        :param _DashboardTopicID: <p>dashboard ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DashboardTopicID: str
        :param _EnableSecurityConfig: <p>是否开启应用级别配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableSecurityConfig: bool
        :param _IsInstrumentationVulnerabilityScan: <p>是否开启组件漏洞检测</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsInstrumentationVulnerabilityScan: int
        :param _IsSqlInjectionAnalysis: <p>是否开启SQL注入分析</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsSqlInjectionAnalysis: int
        :param _IsRemoteCommandExecutionAnalysis: <p>是否开启远程命令执行分析</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsRemoteCommandExecutionAnalysis: int
        :param _IsMemoryHijackingAnalysis: <p>是否开启内存马检测分析</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsMemoryHijackingAnalysis: int
        :param _LogIndexType: <p>CLS索引类型(0=全文索引，1=键值索引)</p>
        :type LogIndexType: int
        :param _LogTraceIdKey: <p>traceId的索引key: 当CLS索引类型为键值索引时生效</p>
        :type LogTraceIdKey: str
        :param _IsDeleteAnyFileAnalysis: <p>是否开启删除任意文件检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsDeleteAnyFileAnalysis: int
        :param _IsReadAnyFileAnalysis: <p>是否开启读取任意文件检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsReadAnyFileAnalysis: int
        :param _IsUploadAnyFileAnalysis: <p>是否开启上传任意文件检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsUploadAnyFileAnalysis: int
        :param _IsIncludeAnyFileAnalysis: <p>是否开启包含任意文件检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsIncludeAnyFileAnalysis: int
        :param _IsDirectoryTraversalAnalysis: <p>是否开启目录遍历检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsDirectoryTraversalAnalysis: int
        :param _IsTemplateEngineInjectionAnalysis: <p>是否开启模板引擎注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsTemplateEngineInjectionAnalysis: int
        :param _IsScriptEngineInjectionAnalysis: <p>是否开启脚本引擎注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsScriptEngineInjectionAnalysis: int
        :param _IsExpressionInjectionAnalysis: <p>是否开启表达式注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsExpressionInjectionAnalysis: int
        :param _IsJNDIInjectionAnalysis: <p>是否开启JNDI注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsJNDIInjectionAnalysis: int
        :param _IsJNIInjectionAnalysis: <p>是否开启JNI注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsJNIInjectionAnalysis: int
        :param _IsWebshellBackdoorAnalysis: <p>是否开启Webshell后门检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsWebshellBackdoorAnalysis: int
        :param _IsDeserializationAnalysis: <p>是否开启反序列化检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsDeserializationAnalysis: int
        :param _UrlAutoConvergenceEnable: <p>接口名称自动收敛开关（0-关闭，1-开启）</p>
        :type UrlAutoConvergenceEnable: bool
        :param _UrlLongSegmentThreshold: <p>URL长分段收敛阈值</p>
        :type UrlLongSegmentThreshold: int
        :param _UrlNumberSegmentThreshold: <p>URL数字分段收敛阈值</p>
        :type UrlNumberSegmentThreshold: int
        :param _DisableMemoryUsed: <p>探针熔断内存阈值</p>
        :type DisableMemoryUsed: int
        :param _DisableCpuUsed: <p>探针熔断CPU阈值</p>
        :type DisableCpuUsed: int
        :param _DbStatementParametersEnabled: <p>是否开启SQL参数获取</p>
        :type DbStatementParametersEnabled: bool
        :param _SlowSQLThresholds: <p>慢SQL阈值</p>
        :type SlowSQLThresholds: list of ApmTag
        :param _EnableDesensitizationRule: <p>是否开启脱敏规则</p>
        :type EnableDesensitizationRule: int
        :param _DesensitizationRule: <p>脱敏规则</p>
        :type DesensitizationRule: str
        :param _LogSpanIdKey: <p>spanId的索引key: 当CLS索引类型为键值索引时生效</p>
        :type LogSpanIdKey: str
        :param _AutoProfilingConfig: <p>自动性能剖析配置</p>
        :type AutoProfilingConfig: :class:`tencentcloud.apm.v20210622.models.AutoProfilingConfig`
        :param _EnableThresholdConfig: <p>阈值配置开关。true 表示使用应用级阈值；false 表示使用业务系统级阈值</p>
        :type EnableThresholdConfig: bool
        :param _ErrRateThreshold: <p>错误率阈值（%），用于判断应用健康状态为&quot;红色&quot;</p>
        :type ErrRateThreshold: int
        :param _ResponseDurationWarningThreshold: <p>响应时间预警阈值（ms），用于判断应用健康状态为&quot;黄色&quot;</p>
        :type ResponseDurationWarningThreshold: int
        :param _UseDefaultFuseConfig: <p>是否默认使用探针自带熔断阈值</p>
        :type UseDefaultFuseConfig: bool
        :param _AnalysisAutoEnable: <p>是否开启自动分析</p>
        :type AnalysisAutoEnable: bool
        :param _EnableHeadSampler: <p>头采样开关</p>
        :type EnableHeadSampler: bool
        :param _HeadSamplerType: <p>头采样类型</p><p>枚举值：</p><ul><li>parentbased_traceidratio： 跟随父类型</li></ul>
        :type HeadSamplerType: str
        :param _HeadSamplerArg: <p>采样阈值，100等于关闭采样，0表示全采样</p>
        :type HeadSamplerArg: int
        :param _CrossAccountStatus: <p>是否为跨账号</p><p>枚举值：</p><ul><li>0： 否</li><li>1： 是</li></ul>
        :type CrossAccountStatus: int
        :param _CrossAccountPeerId: <p>跨账号关联ID</p>
        :type CrossAccountPeerId: str
        :param _SpanStatusConfig: <p>自定义 Span 状态配置</p>
        :type SpanStatusConfig: :class:`tencentcloud.apm.v20210622.models.SpanStatusConfig`
        :param _EnableSpanStatusConfig: <p>应用级自定义 Span 状态开关</p>
        :type EnableSpanStatusConfig: bool
        """
        self._InstanceKey = None
        self._ServiceName = None
        self._UrlConvergenceSwitch = None
        self._UrlConvergenceThreshold = None
        self._UrlConvergence = None
        self._ExceptionFilter = None
        self._ErrorCodeFilter = None
        self._Components = None
        self._UrlExclude = None
        self._LogSource = None
        self._LogRegion = None
        self._IsRelatedLog = None
        self._LogTopicID = None
        self._IgnoreOperationName = None
        self._LogSet = None
        self._TraceRateLimit = None
        self._EnableSnapshot = None
        self._SnapshotTimeout = None
        self._AgentEnable = None
        self._InstrumentList = None
        self._TraceSquash = None
        self._EventEnable = None
        self._AgentOperationConfigView = None
        self._EnableLogConfig = None
        self._ServiceID = None
        self._EnableDashboardConfig = None
        self._IsRelatedDashboard = None
        self._DashboardTopicID = None
        self._EnableSecurityConfig = None
        self._IsInstrumentationVulnerabilityScan = None
        self._IsSqlInjectionAnalysis = None
        self._IsRemoteCommandExecutionAnalysis = None
        self._IsMemoryHijackingAnalysis = None
        self._LogIndexType = None
        self._LogTraceIdKey = None
        self._IsDeleteAnyFileAnalysis = None
        self._IsReadAnyFileAnalysis = None
        self._IsUploadAnyFileAnalysis = None
        self._IsIncludeAnyFileAnalysis = None
        self._IsDirectoryTraversalAnalysis = None
        self._IsTemplateEngineInjectionAnalysis = None
        self._IsScriptEngineInjectionAnalysis = None
        self._IsExpressionInjectionAnalysis = None
        self._IsJNDIInjectionAnalysis = None
        self._IsJNIInjectionAnalysis = None
        self._IsWebshellBackdoorAnalysis = None
        self._IsDeserializationAnalysis = None
        self._UrlAutoConvergenceEnable = None
        self._UrlLongSegmentThreshold = None
        self._UrlNumberSegmentThreshold = None
        self._DisableMemoryUsed = None
        self._DisableCpuUsed = None
        self._DbStatementParametersEnabled = None
        self._SlowSQLThresholds = None
        self._EnableDesensitizationRule = None
        self._DesensitizationRule = None
        self._LogSpanIdKey = None
        self._AutoProfilingConfig = None
        self._EnableThresholdConfig = None
        self._ErrRateThreshold = None
        self._ResponseDurationWarningThreshold = None
        self._UseDefaultFuseConfig = None
        self._AnalysisAutoEnable = None
        self._EnableHeadSampler = None
        self._HeadSamplerType = None
        self._HeadSamplerArg = None
        self._CrossAccountStatus = None
        self._CrossAccountPeerId = None
        self._SpanStatusConfig = None
        self._EnableSpanStatusConfig = None

    @property
    def InstanceKey(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceKey

    @InstanceKey.setter
    def InstanceKey(self, InstanceKey):
        self._InstanceKey = InstanceKey

    @property
    def ServiceName(self):
        r"""<p>服务名</p>
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def UrlConvergenceSwitch(self):
        r"""<p>URL收敛开关</p>
        :rtype: int
        """
        return self._UrlConvergenceSwitch

    @UrlConvergenceSwitch.setter
    def UrlConvergenceSwitch(self, UrlConvergenceSwitch):
        self._UrlConvergenceSwitch = UrlConvergenceSwitch

    @property
    def UrlConvergenceThreshold(self):
        r"""<p>URL收敛阈值</p>
        :rtype: int
        """
        return self._UrlConvergenceThreshold

    @UrlConvergenceThreshold.setter
    def UrlConvergenceThreshold(self, UrlConvergenceThreshold):
        self._UrlConvergenceThreshold = UrlConvergenceThreshold

    @property
    def UrlConvergence(self):
        r"""<p>URL收敛正则</p>
        :rtype: str
        """
        return self._UrlConvergence

    @UrlConvergence.setter
    def UrlConvergence(self, UrlConvergence):
        self._UrlConvergence = UrlConvergence

    @property
    def ExceptionFilter(self):
        r"""<p>异常过滤正则</p>
        :rtype: str
        """
        return self._ExceptionFilter

    @ExceptionFilter.setter
    def ExceptionFilter(self, ExceptionFilter):
        self._ExceptionFilter = ExceptionFilter

    @property
    def ErrorCodeFilter(self):
        r"""<p>错误码过滤</p>
        :rtype: str
        """
        return self._ErrorCodeFilter

    @ErrorCodeFilter.setter
    def ErrorCodeFilter(self, ErrorCodeFilter):
        self._ErrorCodeFilter = ErrorCodeFilter

    @property
    def Components(self):
        r"""<p>服务组件类型</p>
        :rtype: str
        """
        return self._Components

    @Components.setter
    def Components(self, Components):
        self._Components = Components

    @property
    def UrlExclude(self):
        r"""<p>URL排除正则</p>
        :rtype: str
        """
        return self._UrlExclude

    @UrlExclude.setter
    def UrlExclude(self, UrlExclude):
        self._UrlExclude = UrlExclude

    @property
    def LogSource(self):
        r"""<p>日志来源</p>
        :rtype: str
        """
        return self._LogSource

    @LogSource.setter
    def LogSource(self, LogSource):
        self._LogSource = LogSource

    @property
    def LogRegion(self):
        r"""<p>日志所在地域</p>
        :rtype: str
        """
        return self._LogRegion

    @LogRegion.setter
    def LogRegion(self, LogRegion):
        self._LogRegion = LogRegion

    @property
    def IsRelatedLog(self):
        r"""<p>是否开启日志 0 关 1 开</p>
        :rtype: int
        """
        return self._IsRelatedLog

    @IsRelatedLog.setter
    def IsRelatedLog(self, IsRelatedLog):
        self._IsRelatedLog = IsRelatedLog

    @property
    def LogTopicID(self):
        r"""<p>日志主题ID</p>
        :rtype: str
        """
        return self._LogTopicID

    @LogTopicID.setter
    def LogTopicID(self, LogTopicID):
        self._LogTopicID = LogTopicID

    @property
    def IgnoreOperationName(self):
        r"""<p>需过滤的接口名</p>
        :rtype: str
        """
        return self._IgnoreOperationName

    @IgnoreOperationName.setter
    def IgnoreOperationName(self, IgnoreOperationName):
        self._IgnoreOperationName = IgnoreOperationName

    @property
    def LogSet(self):
        r"""<p>CLS日志集 | ES集群ID</p>
        :rtype: str
        """
        return self._LogSet

    @LogSet.setter
    def LogSet(self, LogSet):
        self._LogSet = LogSet

    @property
    def TraceRateLimit(self):
        r"""<p>探针每秒上报trace数</p>
        :rtype: int
        """
        return self._TraceRateLimit

    @TraceRateLimit.setter
    def TraceRateLimit(self, TraceRateLimit):
        self._TraceRateLimit = TraceRateLimit

    @property
    def EnableSnapshot(self):
        r"""<p>是否开启线程剖析</p>
        :rtype: bool
        """
        return self._EnableSnapshot

    @EnableSnapshot.setter
    def EnableSnapshot(self, EnableSnapshot):
        self._EnableSnapshot = EnableSnapshot

    @property
    def SnapshotTimeout(self):
        r"""<p>线程剖析超时阈值</p>
        :rtype: int
        """
        return self._SnapshotTimeout

    @SnapshotTimeout.setter
    def SnapshotTimeout(self, SnapshotTimeout):
        self._SnapshotTimeout = SnapshotTimeout

    @property
    def AgentEnable(self):
        r"""<p>是否开启agent</p>
        :rtype: bool
        """
        return self._AgentEnable

    @AgentEnable.setter
    def AgentEnable(self, AgentEnable):
        self._AgentEnable = AgentEnable

    @property
    def InstrumentList(self):
        r"""<p>组件列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Instrument
        """
        return self._InstrumentList

    @InstrumentList.setter
    def InstrumentList(self, InstrumentList):
        self._InstrumentList = InstrumentList

    @property
    def TraceSquash(self):
        r"""<p>是否开启链路压缩</p>
        :rtype: bool
        """
        return self._TraceSquash

    @TraceSquash.setter
    def TraceSquash(self, TraceSquash):
        self._TraceSquash = TraceSquash

    @property
    def EventEnable(self):
        r"""<p>是否开启应用诊断开关</p>
        :rtype: bool
        """
        return self._EventEnable

    @EventEnable.setter
    def EventEnable(self, EventEnable):
        self._EventEnable = EventEnable

    @property
    def AgentOperationConfigView(self):
        r"""<p>探针接口相关配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.AgentOperationConfigView`
        """
        return self._AgentOperationConfigView

    @AgentOperationConfigView.setter
    def AgentOperationConfigView(self, AgentOperationConfigView):
        self._AgentOperationConfigView = AgentOperationConfigView

    @property
    def EnableLogConfig(self):
        r"""<p>是否开启应用日志配置</p>
        :rtype: bool
        """
        return self._EnableLogConfig

    @EnableLogConfig.setter
    def EnableLogConfig(self, EnableLogConfig):
        self._EnableLogConfig = EnableLogConfig

    @property
    def ServiceID(self):
        r"""<p>应用ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ServiceID

    @ServiceID.setter
    def ServiceID(self, ServiceID):
        self._ServiceID = ServiceID

    @property
    def EnableDashboardConfig(self):
        r"""<p>应用是否开启dashboard配置： false 关（与业务系统保持一致）/true 开（应用级配置）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._EnableDashboardConfig

    @EnableDashboardConfig.setter
    def EnableDashboardConfig(self, EnableDashboardConfig):
        self._EnableDashboardConfig = EnableDashboardConfig

    @property
    def IsRelatedDashboard(self):
        r"""<p>是否关联dashboard： 0 关 1 开</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsRelatedDashboard

    @IsRelatedDashboard.setter
    def IsRelatedDashboard(self, IsRelatedDashboard):
        self._IsRelatedDashboard = IsRelatedDashboard

    @property
    def DashboardTopicID(self):
        r"""<p>dashboard ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DashboardTopicID

    @DashboardTopicID.setter
    def DashboardTopicID(self, DashboardTopicID):
        self._DashboardTopicID = DashboardTopicID

    @property
    def EnableSecurityConfig(self):
        r"""<p>是否开启应用级别配置</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._EnableSecurityConfig

    @EnableSecurityConfig.setter
    def EnableSecurityConfig(self, EnableSecurityConfig):
        self._EnableSecurityConfig = EnableSecurityConfig

    @property
    def IsInstrumentationVulnerabilityScan(self):
        r"""<p>是否开启组件漏洞检测</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsInstrumentationVulnerabilityScan

    @IsInstrumentationVulnerabilityScan.setter
    def IsInstrumentationVulnerabilityScan(self, IsInstrumentationVulnerabilityScan):
        self._IsInstrumentationVulnerabilityScan = IsInstrumentationVulnerabilityScan

    @property
    def IsSqlInjectionAnalysis(self):
        r"""<p>是否开启SQL注入分析</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsSqlInjectionAnalysis

    @IsSqlInjectionAnalysis.setter
    def IsSqlInjectionAnalysis(self, IsSqlInjectionAnalysis):
        self._IsSqlInjectionAnalysis = IsSqlInjectionAnalysis

    @property
    def IsRemoteCommandExecutionAnalysis(self):
        r"""<p>是否开启远程命令执行分析</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsRemoteCommandExecutionAnalysis

    @IsRemoteCommandExecutionAnalysis.setter
    def IsRemoteCommandExecutionAnalysis(self, IsRemoteCommandExecutionAnalysis):
        self._IsRemoteCommandExecutionAnalysis = IsRemoteCommandExecutionAnalysis

    @property
    def IsMemoryHijackingAnalysis(self):
        r"""<p>是否开启内存马检测分析</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsMemoryHijackingAnalysis

    @IsMemoryHijackingAnalysis.setter
    def IsMemoryHijackingAnalysis(self, IsMemoryHijackingAnalysis):
        self._IsMemoryHijackingAnalysis = IsMemoryHijackingAnalysis

    @property
    def LogIndexType(self):
        r"""<p>CLS索引类型(0=全文索引，1=键值索引)</p>
        :rtype: int
        """
        return self._LogIndexType

    @LogIndexType.setter
    def LogIndexType(self, LogIndexType):
        self._LogIndexType = LogIndexType

    @property
    def LogTraceIdKey(self):
        r"""<p>traceId的索引key: 当CLS索引类型为键值索引时生效</p>
        :rtype: str
        """
        return self._LogTraceIdKey

    @LogTraceIdKey.setter
    def LogTraceIdKey(self, LogTraceIdKey):
        self._LogTraceIdKey = LogTraceIdKey

    @property
    def IsDeleteAnyFileAnalysis(self):
        r"""<p>是否开启删除任意文件检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsDeleteAnyFileAnalysis

    @IsDeleteAnyFileAnalysis.setter
    def IsDeleteAnyFileAnalysis(self, IsDeleteAnyFileAnalysis):
        self._IsDeleteAnyFileAnalysis = IsDeleteAnyFileAnalysis

    @property
    def IsReadAnyFileAnalysis(self):
        r"""<p>是否开启读取任意文件检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsReadAnyFileAnalysis

    @IsReadAnyFileAnalysis.setter
    def IsReadAnyFileAnalysis(self, IsReadAnyFileAnalysis):
        self._IsReadAnyFileAnalysis = IsReadAnyFileAnalysis

    @property
    def IsUploadAnyFileAnalysis(self):
        r"""<p>是否开启上传任意文件检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsUploadAnyFileAnalysis

    @IsUploadAnyFileAnalysis.setter
    def IsUploadAnyFileAnalysis(self, IsUploadAnyFileAnalysis):
        self._IsUploadAnyFileAnalysis = IsUploadAnyFileAnalysis

    @property
    def IsIncludeAnyFileAnalysis(self):
        r"""<p>是否开启包含任意文件检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsIncludeAnyFileAnalysis

    @IsIncludeAnyFileAnalysis.setter
    def IsIncludeAnyFileAnalysis(self, IsIncludeAnyFileAnalysis):
        self._IsIncludeAnyFileAnalysis = IsIncludeAnyFileAnalysis

    @property
    def IsDirectoryTraversalAnalysis(self):
        r"""<p>是否开启目录遍历检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsDirectoryTraversalAnalysis

    @IsDirectoryTraversalAnalysis.setter
    def IsDirectoryTraversalAnalysis(self, IsDirectoryTraversalAnalysis):
        self._IsDirectoryTraversalAnalysis = IsDirectoryTraversalAnalysis

    @property
    def IsTemplateEngineInjectionAnalysis(self):
        r"""<p>是否开启模板引擎注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsTemplateEngineInjectionAnalysis

    @IsTemplateEngineInjectionAnalysis.setter
    def IsTemplateEngineInjectionAnalysis(self, IsTemplateEngineInjectionAnalysis):
        self._IsTemplateEngineInjectionAnalysis = IsTemplateEngineInjectionAnalysis

    @property
    def IsScriptEngineInjectionAnalysis(self):
        r"""<p>是否开启脚本引擎注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsScriptEngineInjectionAnalysis

    @IsScriptEngineInjectionAnalysis.setter
    def IsScriptEngineInjectionAnalysis(self, IsScriptEngineInjectionAnalysis):
        self._IsScriptEngineInjectionAnalysis = IsScriptEngineInjectionAnalysis

    @property
    def IsExpressionInjectionAnalysis(self):
        r"""<p>是否开启表达式注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsExpressionInjectionAnalysis

    @IsExpressionInjectionAnalysis.setter
    def IsExpressionInjectionAnalysis(self, IsExpressionInjectionAnalysis):
        self._IsExpressionInjectionAnalysis = IsExpressionInjectionAnalysis

    @property
    def IsJNDIInjectionAnalysis(self):
        r"""<p>是否开启JNDI注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsJNDIInjectionAnalysis

    @IsJNDIInjectionAnalysis.setter
    def IsJNDIInjectionAnalysis(self, IsJNDIInjectionAnalysis):
        self._IsJNDIInjectionAnalysis = IsJNDIInjectionAnalysis

    @property
    def IsJNIInjectionAnalysis(self):
        r"""<p>是否开启JNI注入检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsJNIInjectionAnalysis

    @IsJNIInjectionAnalysis.setter
    def IsJNIInjectionAnalysis(self, IsJNIInjectionAnalysis):
        self._IsJNIInjectionAnalysis = IsJNIInjectionAnalysis

    @property
    def IsWebshellBackdoorAnalysis(self):
        r"""<p>是否开启Webshell后门检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsWebshellBackdoorAnalysis

    @IsWebshellBackdoorAnalysis.setter
    def IsWebshellBackdoorAnalysis(self, IsWebshellBackdoorAnalysis):
        self._IsWebshellBackdoorAnalysis = IsWebshellBackdoorAnalysis

    @property
    def IsDeserializationAnalysis(self):
        r"""<p>是否开启反序列化检测（0-关闭，1-开启）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._IsDeserializationAnalysis

    @IsDeserializationAnalysis.setter
    def IsDeserializationAnalysis(self, IsDeserializationAnalysis):
        self._IsDeserializationAnalysis = IsDeserializationAnalysis

    @property
    def UrlAutoConvergenceEnable(self):
        r"""<p>接口名称自动收敛开关（0-关闭，1-开启）</p>
        :rtype: bool
        """
        return self._UrlAutoConvergenceEnable

    @UrlAutoConvergenceEnable.setter
    def UrlAutoConvergenceEnable(self, UrlAutoConvergenceEnable):
        self._UrlAutoConvergenceEnable = UrlAutoConvergenceEnable

    @property
    def UrlLongSegmentThreshold(self):
        r"""<p>URL长分段收敛阈值</p>
        :rtype: int
        """
        return self._UrlLongSegmentThreshold

    @UrlLongSegmentThreshold.setter
    def UrlLongSegmentThreshold(self, UrlLongSegmentThreshold):
        self._UrlLongSegmentThreshold = UrlLongSegmentThreshold

    @property
    def UrlNumberSegmentThreshold(self):
        r"""<p>URL数字分段收敛阈值</p>
        :rtype: int
        """
        return self._UrlNumberSegmentThreshold

    @UrlNumberSegmentThreshold.setter
    def UrlNumberSegmentThreshold(self, UrlNumberSegmentThreshold):
        self._UrlNumberSegmentThreshold = UrlNumberSegmentThreshold

    @property
    def DisableMemoryUsed(self):
        r"""<p>探针熔断内存阈值</p>
        :rtype: int
        """
        return self._DisableMemoryUsed

    @DisableMemoryUsed.setter
    def DisableMemoryUsed(self, DisableMemoryUsed):
        self._DisableMemoryUsed = DisableMemoryUsed

    @property
    def DisableCpuUsed(self):
        r"""<p>探针熔断CPU阈值</p>
        :rtype: int
        """
        return self._DisableCpuUsed

    @DisableCpuUsed.setter
    def DisableCpuUsed(self, DisableCpuUsed):
        self._DisableCpuUsed = DisableCpuUsed

    @property
    def DbStatementParametersEnabled(self):
        r"""<p>是否开启SQL参数获取</p>
        :rtype: bool
        """
        return self._DbStatementParametersEnabled

    @DbStatementParametersEnabled.setter
    def DbStatementParametersEnabled(self, DbStatementParametersEnabled):
        self._DbStatementParametersEnabled = DbStatementParametersEnabled

    @property
    def SlowSQLThresholds(self):
        r"""<p>慢SQL阈值</p>
        :rtype: list of ApmTag
        """
        return self._SlowSQLThresholds

    @SlowSQLThresholds.setter
    def SlowSQLThresholds(self, SlowSQLThresholds):
        self._SlowSQLThresholds = SlowSQLThresholds

    @property
    def EnableDesensitizationRule(self):
        r"""<p>是否开启脱敏规则</p>
        :rtype: int
        """
        return self._EnableDesensitizationRule

    @EnableDesensitizationRule.setter
    def EnableDesensitizationRule(self, EnableDesensitizationRule):
        self._EnableDesensitizationRule = EnableDesensitizationRule

    @property
    def DesensitizationRule(self):
        r"""<p>脱敏规则</p>
        :rtype: str
        """
        return self._DesensitizationRule

    @DesensitizationRule.setter
    def DesensitizationRule(self, DesensitizationRule):
        self._DesensitizationRule = DesensitizationRule

    @property
    def LogSpanIdKey(self):
        r"""<p>spanId的索引key: 当CLS索引类型为键值索引时生效</p>
        :rtype: str
        """
        return self._LogSpanIdKey

    @LogSpanIdKey.setter
    def LogSpanIdKey(self, LogSpanIdKey):
        self._LogSpanIdKey = LogSpanIdKey

    @property
    def AutoProfilingConfig(self):
        r"""<p>自动性能剖析配置</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.AutoProfilingConfig`
        """
        return self._AutoProfilingConfig

    @AutoProfilingConfig.setter
    def AutoProfilingConfig(self, AutoProfilingConfig):
        self._AutoProfilingConfig = AutoProfilingConfig

    @property
    def EnableThresholdConfig(self):
        r"""<p>阈值配置开关。true 表示使用应用级阈值；false 表示使用业务系统级阈值</p>
        :rtype: bool
        """
        return self._EnableThresholdConfig

    @EnableThresholdConfig.setter
    def EnableThresholdConfig(self, EnableThresholdConfig):
        self._EnableThresholdConfig = EnableThresholdConfig

    @property
    def ErrRateThreshold(self):
        r"""<p>错误率阈值（%），用于判断应用健康状态为&quot;红色&quot;</p>
        :rtype: int
        """
        return self._ErrRateThreshold

    @ErrRateThreshold.setter
    def ErrRateThreshold(self, ErrRateThreshold):
        self._ErrRateThreshold = ErrRateThreshold

    @property
    def ResponseDurationWarningThreshold(self):
        r"""<p>响应时间预警阈值（ms），用于判断应用健康状态为&quot;黄色&quot;</p>
        :rtype: int
        """
        return self._ResponseDurationWarningThreshold

    @ResponseDurationWarningThreshold.setter
    def ResponseDurationWarningThreshold(self, ResponseDurationWarningThreshold):
        self._ResponseDurationWarningThreshold = ResponseDurationWarningThreshold

    @property
    def UseDefaultFuseConfig(self):
        r"""<p>是否默认使用探针自带熔断阈值</p>
        :rtype: bool
        """
        return self._UseDefaultFuseConfig

    @UseDefaultFuseConfig.setter
    def UseDefaultFuseConfig(self, UseDefaultFuseConfig):
        self._UseDefaultFuseConfig = UseDefaultFuseConfig

    @property
    def AnalysisAutoEnable(self):
        r"""<p>是否开启自动分析</p>
        :rtype: bool
        """
        return self._AnalysisAutoEnable

    @AnalysisAutoEnable.setter
    def AnalysisAutoEnable(self, AnalysisAutoEnable):
        self._AnalysisAutoEnable = AnalysisAutoEnable

    @property
    def EnableHeadSampler(self):
        r"""<p>头采样开关</p>
        :rtype: bool
        """
        return self._EnableHeadSampler

    @EnableHeadSampler.setter
    def EnableHeadSampler(self, EnableHeadSampler):
        self._EnableHeadSampler = EnableHeadSampler

    @property
    def HeadSamplerType(self):
        r"""<p>头采样类型</p><p>枚举值：</p><ul><li>parentbased_traceidratio： 跟随父类型</li></ul>
        :rtype: str
        """
        return self._HeadSamplerType

    @HeadSamplerType.setter
    def HeadSamplerType(self, HeadSamplerType):
        self._HeadSamplerType = HeadSamplerType

    @property
    def HeadSamplerArg(self):
        r"""<p>采样阈值，100等于关闭采样，0表示全采样</p>
        :rtype: int
        """
        return self._HeadSamplerArg

    @HeadSamplerArg.setter
    def HeadSamplerArg(self, HeadSamplerArg):
        self._HeadSamplerArg = HeadSamplerArg

    @property
    def CrossAccountStatus(self):
        r"""<p>是否为跨账号</p><p>枚举值：</p><ul><li>0： 否</li><li>1： 是</li></ul>
        :rtype: int
        """
        return self._CrossAccountStatus

    @CrossAccountStatus.setter
    def CrossAccountStatus(self, CrossAccountStatus):
        self._CrossAccountStatus = CrossAccountStatus

    @property
    def CrossAccountPeerId(self):
        r"""<p>跨账号关联ID</p>
        :rtype: str
        """
        return self._CrossAccountPeerId

    @CrossAccountPeerId.setter
    def CrossAccountPeerId(self, CrossAccountPeerId):
        self._CrossAccountPeerId = CrossAccountPeerId

    @property
    def SpanStatusConfig(self):
        r"""<p>自定义 Span 状态配置</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.SpanStatusConfig`
        """
        return self._SpanStatusConfig

    @SpanStatusConfig.setter
    def SpanStatusConfig(self, SpanStatusConfig):
        self._SpanStatusConfig = SpanStatusConfig

    @property
    def EnableSpanStatusConfig(self):
        r"""<p>应用级自定义 Span 状态开关</p>
        :rtype: bool
        """
        return self._EnableSpanStatusConfig

    @EnableSpanStatusConfig.setter
    def EnableSpanStatusConfig(self, EnableSpanStatusConfig):
        self._EnableSpanStatusConfig = EnableSpanStatusConfig


    def _deserialize(self, params):
        self._InstanceKey = params.get("InstanceKey")
        self._ServiceName = params.get("ServiceName")
        self._UrlConvergenceSwitch = params.get("UrlConvergenceSwitch")
        self._UrlConvergenceThreshold = params.get("UrlConvergenceThreshold")
        self._UrlConvergence = params.get("UrlConvergence")
        self._ExceptionFilter = params.get("ExceptionFilter")
        self._ErrorCodeFilter = params.get("ErrorCodeFilter")
        self._Components = params.get("Components")
        self._UrlExclude = params.get("UrlExclude")
        self._LogSource = params.get("LogSource")
        self._LogRegion = params.get("LogRegion")
        self._IsRelatedLog = params.get("IsRelatedLog")
        self._LogTopicID = params.get("LogTopicID")
        self._IgnoreOperationName = params.get("IgnoreOperationName")
        self._LogSet = params.get("LogSet")
        self._TraceRateLimit = params.get("TraceRateLimit")
        self._EnableSnapshot = params.get("EnableSnapshot")
        self._SnapshotTimeout = params.get("SnapshotTimeout")
        self._AgentEnable = params.get("AgentEnable")
        if params.get("InstrumentList") is not None:
            self._InstrumentList = []
            for item in params.get("InstrumentList"):
                obj = Instrument()
                obj._deserialize(item)
                self._InstrumentList.append(obj)
        self._TraceSquash = params.get("TraceSquash")
        self._EventEnable = params.get("EventEnable")
        if params.get("AgentOperationConfigView") is not None:
            self._AgentOperationConfigView = AgentOperationConfigView()
            self._AgentOperationConfigView._deserialize(params.get("AgentOperationConfigView"))
        self._EnableLogConfig = params.get("EnableLogConfig")
        self._ServiceID = params.get("ServiceID")
        self._EnableDashboardConfig = params.get("EnableDashboardConfig")
        self._IsRelatedDashboard = params.get("IsRelatedDashboard")
        self._DashboardTopicID = params.get("DashboardTopicID")
        self._EnableSecurityConfig = params.get("EnableSecurityConfig")
        self._IsInstrumentationVulnerabilityScan = params.get("IsInstrumentationVulnerabilityScan")
        self._IsSqlInjectionAnalysis = params.get("IsSqlInjectionAnalysis")
        self._IsRemoteCommandExecutionAnalysis = params.get("IsRemoteCommandExecutionAnalysis")
        self._IsMemoryHijackingAnalysis = params.get("IsMemoryHijackingAnalysis")
        self._LogIndexType = params.get("LogIndexType")
        self._LogTraceIdKey = params.get("LogTraceIdKey")
        self._IsDeleteAnyFileAnalysis = params.get("IsDeleteAnyFileAnalysis")
        self._IsReadAnyFileAnalysis = params.get("IsReadAnyFileAnalysis")
        self._IsUploadAnyFileAnalysis = params.get("IsUploadAnyFileAnalysis")
        self._IsIncludeAnyFileAnalysis = params.get("IsIncludeAnyFileAnalysis")
        self._IsDirectoryTraversalAnalysis = params.get("IsDirectoryTraversalAnalysis")
        self._IsTemplateEngineInjectionAnalysis = params.get("IsTemplateEngineInjectionAnalysis")
        self._IsScriptEngineInjectionAnalysis = params.get("IsScriptEngineInjectionAnalysis")
        self._IsExpressionInjectionAnalysis = params.get("IsExpressionInjectionAnalysis")
        self._IsJNDIInjectionAnalysis = params.get("IsJNDIInjectionAnalysis")
        self._IsJNIInjectionAnalysis = params.get("IsJNIInjectionAnalysis")
        self._IsWebshellBackdoorAnalysis = params.get("IsWebshellBackdoorAnalysis")
        self._IsDeserializationAnalysis = params.get("IsDeserializationAnalysis")
        self._UrlAutoConvergenceEnable = params.get("UrlAutoConvergenceEnable")
        self._UrlLongSegmentThreshold = params.get("UrlLongSegmentThreshold")
        self._UrlNumberSegmentThreshold = params.get("UrlNumberSegmentThreshold")
        self._DisableMemoryUsed = params.get("DisableMemoryUsed")
        self._DisableCpuUsed = params.get("DisableCpuUsed")
        self._DbStatementParametersEnabled = params.get("DbStatementParametersEnabled")
        if params.get("SlowSQLThresholds") is not None:
            self._SlowSQLThresholds = []
            for item in params.get("SlowSQLThresholds"):
                obj = ApmTag()
                obj._deserialize(item)
                self._SlowSQLThresholds.append(obj)
        self._EnableDesensitizationRule = params.get("EnableDesensitizationRule")
        self._DesensitizationRule = params.get("DesensitizationRule")
        self._LogSpanIdKey = params.get("LogSpanIdKey")
        if params.get("AutoProfilingConfig") is not None:
            self._AutoProfilingConfig = AutoProfilingConfig()
            self._AutoProfilingConfig._deserialize(params.get("AutoProfilingConfig"))
        self._EnableThresholdConfig = params.get("EnableThresholdConfig")
        self._ErrRateThreshold = params.get("ErrRateThreshold")
        self._ResponseDurationWarningThreshold = params.get("ResponseDurationWarningThreshold")
        self._UseDefaultFuseConfig = params.get("UseDefaultFuseConfig")
        self._AnalysisAutoEnable = params.get("AnalysisAutoEnable")
        self._EnableHeadSampler = params.get("EnableHeadSampler")
        self._HeadSamplerType = params.get("HeadSamplerType")
        self._HeadSamplerArg = params.get("HeadSamplerArg")
        self._CrossAccountStatus = params.get("CrossAccountStatus")
        self._CrossAccountPeerId = params.get("CrossAccountPeerId")
        if params.get("SpanStatusConfig") is not None:
            self._SpanStatusConfig = SpanStatusConfig()
            self._SpanStatusConfig._deserialize(params.get("SpanStatusConfig"))
        self._EnableSpanStatusConfig = params.get("EnableSpanStatusConfig")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmApplicationConfigView(AbstractModel):
    r"""应用相关的配置列表项

    """

    def __init__(self):
        r"""
        :param _InstanceKey: <p>业务系统 ID</p>
        :type InstanceKey: str
        :param _ServiceName: <p>应用名</p>
        :type ServiceName: str
        :param _OperationNameFilter: <p>接口过滤</p>
        :type OperationNameFilter: str
        :param _ExceptionFilter: <p>错误类型过滤</p>
        :type ExceptionFilter: str
        :param _ErrorCodeFilter: <p>HTTP 状态码过滤</p>
        :type ErrorCodeFilter: str
        :param _EventEnable: <p>应用诊断开关</p>
        :type EventEnable: bool
        :param _UrlConvergenceSwitch: <p>URL 收敛开关 0 关 1 开</p>
        :type UrlConvergenceSwitch: int
        :param _UrlConvergenceThreshold: <p>URL 收敛阈值</p>
        :type UrlConvergenceThreshold: int
        :param _UrlConvergence: <p>URL 收敛规则正则</p>
        :type UrlConvergence: str
        :param _UrlExclude: <p>URL 排除规则正则</p>
        :type UrlExclude: str
        :param _IsRelatedLog: <p>是否开启日志 0 关 1 开</p>
        :type IsRelatedLog: int
        :param _LogSource: <p>日志源</p>
        :type LogSource: str
        :param _LogSet: <p>日志集</p>
        :type LogSet: str
        :param _LogTopicID: <p>日志主题</p>
        :type LogTopicID: str
        :param _SnapshotEnable: <p>方法栈快照开关 true 开启 false 关闭</p>
        :type SnapshotEnable: bool
        :param _SnapshotTimeout: <p>慢调用监听触发阈值</p>
        :type SnapshotTimeout: int
        :param _AgentEnable: <p>探针总开关</p>
        :type AgentEnable: bool
        :param _InstrumentList: <p>组件列表开关</p>
        :type InstrumentList: list of Instrument
        :param _TraceSquash: <p>链路压缩开关</p>
        :type TraceSquash: bool
        :param _AgentIgnoreOperation: <p>链路过滤配置</p>
        :type AgentIgnoreOperation: str
        :param _EnableSecurityConfig: <p>开启应用安全开关</p>
        :type EnableSecurityConfig: bool
        :param _IsSqlInjectionAnalysis: <p>是否开启SQL注入检测</p>
        :type IsSqlInjectionAnalysis: int
        :param _IsInstrumentationVulnerabilityScan: <p>是否开启组件漏洞检测</p>
        :type IsInstrumentationVulnerabilityScan: int
        :param _IsRemoteCommandExecutionAnalysis: <p>是否开启远程命令执行检测</p>
        :type IsRemoteCommandExecutionAnalysis: int
        :param _IsMemoryHijackingAnalysis: <p>是否开启内存泄漏检测</p>
        :type IsMemoryHijackingAnalysis: int
        :param _IsDeleteAnyFileAnalysis: <p>是否开启删除任意文件检测</p>
        :type IsDeleteAnyFileAnalysis: int
        :param _IsReadAnyFileAnalysis: <p>是否开启读取任意文件检测</p>
        :type IsReadAnyFileAnalysis: int
        :param _IsUploadAnyFileAnalysis: <p>是否开启上传任意文件检测</p>
        :type IsUploadAnyFileAnalysis: int
        :param _IsIncludeAnyFileAnalysis: <p>是否开启包含任意文件检测</p>
        :type IsIncludeAnyFileAnalysis: int
        :param _IsDirectoryTraversalAnalysis: <p>是否开启目录遍历检测</p>
        :type IsDirectoryTraversalAnalysis: int
        :param _IsTemplateEngineInjectionAnalysis: <p>是否开启模板引擎注入检测</p>
        :type IsTemplateEngineInjectionAnalysis: int
        :param _IsScriptEngineInjectionAnalysis: <p>是否开启脚本引擎注入检测</p>
        :type IsScriptEngineInjectionAnalysis: int
        :param _IsExpressionInjectionAnalysis: <p>是否开启表达式注入检测</p>
        :type IsExpressionInjectionAnalysis: int
        :param _IsJndiInjectionAnalysis: <p>是否开启JNDI注入检测</p>
        :type IsJndiInjectionAnalysis: int
        :param _IsJniInjectionAnalysis: <p>是否开启JNI注入检测</p>
        :type IsJniInjectionAnalysis: int
        :param _IsWebshellBackdoorAnalysis: <p>是否开启Webshell后门检测</p>
        :type IsWebshellBackdoorAnalysis: int
        :param _IsDeserializationAnalysis: <p>是否开启反序列化检测</p>
        :type IsDeserializationAnalysis: int
        :param _EnableDashboardConfig: <p>是否开启控制台开关</p>
        :type EnableDashboardConfig: bool
        :param _IsRelatedDashboard: <p>是否关联Dashboard</p>
        :type IsRelatedDashboard: int
        :param _DashboardTopicID: <p>Dashboard topic</p>
        :type DashboardTopicID: str
        :param _DisableMemoryUsed: <p>探针熔断内存阈值</p>
        :type DisableMemoryUsed: int
        :param _DisableCpuUsed: <p>探针熔断CPU阈值</p>
        :type DisableCpuUsed: int
        :param _DbStatementParametersEnabled: <p>是否开启SQL参数获取</p>
        :type DbStatementParametersEnabled: bool
        :param _SlowSQLThresholds: <p>慢SQL阈值</p>
        :type SlowSQLThresholds: list of ApmTag
        :param _EnableDesensitizationRule: <p>是否开启脱敏规则</p>
        :type EnableDesensitizationRule: int
        :param _DesensitizationRule: <p>脱敏规则</p>
        :type DesensitizationRule: str
        :param _AutoProfilingConfig: <p>自动性能剖析任务配置</p>
        :type AutoProfilingConfig: :class:`tencentcloud.apm.v20210622.models.AutoProfilingConfig`
        :param _EnableThresholdConfig: <p>阈值配置开关</p>
        :type EnableThresholdConfig: bool
        :param _ErrRateThreshold: <p>错误率阈值</p><p>单位：%</p>
        :type ErrRateThreshold: int
        :param _ResponseDurationWarningThreshold: <p>响应时间预警阈值</p><p>单位：ms</p>
        :type ResponseDurationWarningThreshold: int
        :param _UseDefaultFuseConfig: <p>是否使用探针默认熔断阈值</p>
        :type UseDefaultFuseConfig: bool
        :param _IsJNDIInjectionAnalysis: <p>是否开启JNDI注入检测</p>
        :type IsJNDIInjectionAnalysis: str
        :param _IsJNIInjectionAnalysis: <p>是否开启JNI注入检测</p>
        :type IsJNIInjectionAnalysis: str
        """
        self._InstanceKey = None
        self._ServiceName = None
        self._OperationNameFilter = None
        self._ExceptionFilter = None
        self._ErrorCodeFilter = None
        self._EventEnable = None
        self._UrlConvergenceSwitch = None
        self._UrlConvergenceThreshold = None
        self._UrlConvergence = None
        self._UrlExclude = None
        self._IsRelatedLog = None
        self._LogSource = None
        self._LogSet = None
        self._LogTopicID = None
        self._SnapshotEnable = None
        self._SnapshotTimeout = None
        self._AgentEnable = None
        self._InstrumentList = None
        self._TraceSquash = None
        self._AgentIgnoreOperation = None
        self._EnableSecurityConfig = None
        self._IsSqlInjectionAnalysis = None
        self._IsInstrumentationVulnerabilityScan = None
        self._IsRemoteCommandExecutionAnalysis = None
        self._IsMemoryHijackingAnalysis = None
        self._IsDeleteAnyFileAnalysis = None
        self._IsReadAnyFileAnalysis = None
        self._IsUploadAnyFileAnalysis = None
        self._IsIncludeAnyFileAnalysis = None
        self._IsDirectoryTraversalAnalysis = None
        self._IsTemplateEngineInjectionAnalysis = None
        self._IsScriptEngineInjectionAnalysis = None
        self._IsExpressionInjectionAnalysis = None
        self._IsJndiInjectionAnalysis = None
        self._IsJniInjectionAnalysis = None
        self._IsWebshellBackdoorAnalysis = None
        self._IsDeserializationAnalysis = None
        self._EnableDashboardConfig = None
        self._IsRelatedDashboard = None
        self._DashboardTopicID = None
        self._DisableMemoryUsed = None
        self._DisableCpuUsed = None
        self._DbStatementParametersEnabled = None
        self._SlowSQLThresholds = None
        self._EnableDesensitizationRule = None
        self._DesensitizationRule = None
        self._AutoProfilingConfig = None
        self._EnableThresholdConfig = None
        self._ErrRateThreshold = None
        self._ResponseDurationWarningThreshold = None
        self._UseDefaultFuseConfig = None
        self._IsJNDIInjectionAnalysis = None
        self._IsJNIInjectionAnalysis = None

    @property
    def InstanceKey(self):
        r"""<p>业务系统 ID</p>
        :rtype: str
        """
        return self._InstanceKey

    @InstanceKey.setter
    def InstanceKey(self, InstanceKey):
        self._InstanceKey = InstanceKey

    @property
    def ServiceName(self):
        r"""<p>应用名</p>
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def OperationNameFilter(self):
        r"""<p>接口过滤</p>
        :rtype: str
        """
        return self._OperationNameFilter

    @OperationNameFilter.setter
    def OperationNameFilter(self, OperationNameFilter):
        self._OperationNameFilter = OperationNameFilter

    @property
    def ExceptionFilter(self):
        r"""<p>错误类型过滤</p>
        :rtype: str
        """
        return self._ExceptionFilter

    @ExceptionFilter.setter
    def ExceptionFilter(self, ExceptionFilter):
        self._ExceptionFilter = ExceptionFilter

    @property
    def ErrorCodeFilter(self):
        r"""<p>HTTP 状态码过滤</p>
        :rtype: str
        """
        return self._ErrorCodeFilter

    @ErrorCodeFilter.setter
    def ErrorCodeFilter(self, ErrorCodeFilter):
        self._ErrorCodeFilter = ErrorCodeFilter

    @property
    def EventEnable(self):
        r"""<p>应用诊断开关</p>
        :rtype: bool
        """
        return self._EventEnable

    @EventEnable.setter
    def EventEnable(self, EventEnable):
        self._EventEnable = EventEnable

    @property
    def UrlConvergenceSwitch(self):
        r"""<p>URL 收敛开关 0 关 1 开</p>
        :rtype: int
        """
        return self._UrlConvergenceSwitch

    @UrlConvergenceSwitch.setter
    def UrlConvergenceSwitch(self, UrlConvergenceSwitch):
        self._UrlConvergenceSwitch = UrlConvergenceSwitch

    @property
    def UrlConvergenceThreshold(self):
        r"""<p>URL 收敛阈值</p>
        :rtype: int
        """
        return self._UrlConvergenceThreshold

    @UrlConvergenceThreshold.setter
    def UrlConvergenceThreshold(self, UrlConvergenceThreshold):
        self._UrlConvergenceThreshold = UrlConvergenceThreshold

    @property
    def UrlConvergence(self):
        r"""<p>URL 收敛规则正则</p>
        :rtype: str
        """
        return self._UrlConvergence

    @UrlConvergence.setter
    def UrlConvergence(self, UrlConvergence):
        self._UrlConvergence = UrlConvergence

    @property
    def UrlExclude(self):
        r"""<p>URL 排除规则正则</p>
        :rtype: str
        """
        return self._UrlExclude

    @UrlExclude.setter
    def UrlExclude(self, UrlExclude):
        self._UrlExclude = UrlExclude

    @property
    def IsRelatedLog(self):
        r"""<p>是否开启日志 0 关 1 开</p>
        :rtype: int
        """
        return self._IsRelatedLog

    @IsRelatedLog.setter
    def IsRelatedLog(self, IsRelatedLog):
        self._IsRelatedLog = IsRelatedLog

    @property
    def LogSource(self):
        r"""<p>日志源</p>
        :rtype: str
        """
        return self._LogSource

    @LogSource.setter
    def LogSource(self, LogSource):
        self._LogSource = LogSource

    @property
    def LogSet(self):
        r"""<p>日志集</p>
        :rtype: str
        """
        return self._LogSet

    @LogSet.setter
    def LogSet(self, LogSet):
        self._LogSet = LogSet

    @property
    def LogTopicID(self):
        r"""<p>日志主题</p>
        :rtype: str
        """
        return self._LogTopicID

    @LogTopicID.setter
    def LogTopicID(self, LogTopicID):
        self._LogTopicID = LogTopicID

    @property
    def SnapshotEnable(self):
        r"""<p>方法栈快照开关 true 开启 false 关闭</p>
        :rtype: bool
        """
        return self._SnapshotEnable

    @SnapshotEnable.setter
    def SnapshotEnable(self, SnapshotEnable):
        self._SnapshotEnable = SnapshotEnable

    @property
    def SnapshotTimeout(self):
        r"""<p>慢调用监听触发阈值</p>
        :rtype: int
        """
        return self._SnapshotTimeout

    @SnapshotTimeout.setter
    def SnapshotTimeout(self, SnapshotTimeout):
        self._SnapshotTimeout = SnapshotTimeout

    @property
    def AgentEnable(self):
        r"""<p>探针总开关</p>
        :rtype: bool
        """
        return self._AgentEnable

    @AgentEnable.setter
    def AgentEnable(self, AgentEnable):
        self._AgentEnable = AgentEnable

    @property
    def InstrumentList(self):
        r"""<p>组件列表开关</p>
        :rtype: list of Instrument
        """
        return self._InstrumentList

    @InstrumentList.setter
    def InstrumentList(self, InstrumentList):
        self._InstrumentList = InstrumentList

    @property
    def TraceSquash(self):
        r"""<p>链路压缩开关</p>
        :rtype: bool
        """
        return self._TraceSquash

    @TraceSquash.setter
    def TraceSquash(self, TraceSquash):
        self._TraceSquash = TraceSquash

    @property
    def AgentIgnoreOperation(self):
        r"""<p>链路过滤配置</p>
        :rtype: str
        """
        return self._AgentIgnoreOperation

    @AgentIgnoreOperation.setter
    def AgentIgnoreOperation(self, AgentIgnoreOperation):
        self._AgentIgnoreOperation = AgentIgnoreOperation

    @property
    def EnableSecurityConfig(self):
        r"""<p>开启应用安全开关</p>
        :rtype: bool
        """
        return self._EnableSecurityConfig

    @EnableSecurityConfig.setter
    def EnableSecurityConfig(self, EnableSecurityConfig):
        self._EnableSecurityConfig = EnableSecurityConfig

    @property
    def IsSqlInjectionAnalysis(self):
        r"""<p>是否开启SQL注入检测</p>
        :rtype: int
        """
        return self._IsSqlInjectionAnalysis

    @IsSqlInjectionAnalysis.setter
    def IsSqlInjectionAnalysis(self, IsSqlInjectionAnalysis):
        self._IsSqlInjectionAnalysis = IsSqlInjectionAnalysis

    @property
    def IsInstrumentationVulnerabilityScan(self):
        r"""<p>是否开启组件漏洞检测</p>
        :rtype: int
        """
        return self._IsInstrumentationVulnerabilityScan

    @IsInstrumentationVulnerabilityScan.setter
    def IsInstrumentationVulnerabilityScan(self, IsInstrumentationVulnerabilityScan):
        self._IsInstrumentationVulnerabilityScan = IsInstrumentationVulnerabilityScan

    @property
    def IsRemoteCommandExecutionAnalysis(self):
        r"""<p>是否开启远程命令执行检测</p>
        :rtype: int
        """
        return self._IsRemoteCommandExecutionAnalysis

    @IsRemoteCommandExecutionAnalysis.setter
    def IsRemoteCommandExecutionAnalysis(self, IsRemoteCommandExecutionAnalysis):
        self._IsRemoteCommandExecutionAnalysis = IsRemoteCommandExecutionAnalysis

    @property
    def IsMemoryHijackingAnalysis(self):
        r"""<p>是否开启内存泄漏检测</p>
        :rtype: int
        """
        return self._IsMemoryHijackingAnalysis

    @IsMemoryHijackingAnalysis.setter
    def IsMemoryHijackingAnalysis(self, IsMemoryHijackingAnalysis):
        self._IsMemoryHijackingAnalysis = IsMemoryHijackingAnalysis

    @property
    def IsDeleteAnyFileAnalysis(self):
        r"""<p>是否开启删除任意文件检测</p>
        :rtype: int
        """
        return self._IsDeleteAnyFileAnalysis

    @IsDeleteAnyFileAnalysis.setter
    def IsDeleteAnyFileAnalysis(self, IsDeleteAnyFileAnalysis):
        self._IsDeleteAnyFileAnalysis = IsDeleteAnyFileAnalysis

    @property
    def IsReadAnyFileAnalysis(self):
        r"""<p>是否开启读取任意文件检测</p>
        :rtype: int
        """
        return self._IsReadAnyFileAnalysis

    @IsReadAnyFileAnalysis.setter
    def IsReadAnyFileAnalysis(self, IsReadAnyFileAnalysis):
        self._IsReadAnyFileAnalysis = IsReadAnyFileAnalysis

    @property
    def IsUploadAnyFileAnalysis(self):
        r"""<p>是否开启上传任意文件检测</p>
        :rtype: int
        """
        return self._IsUploadAnyFileAnalysis

    @IsUploadAnyFileAnalysis.setter
    def IsUploadAnyFileAnalysis(self, IsUploadAnyFileAnalysis):
        self._IsUploadAnyFileAnalysis = IsUploadAnyFileAnalysis

    @property
    def IsIncludeAnyFileAnalysis(self):
        r"""<p>是否开启包含任意文件检测</p>
        :rtype: int
        """
        return self._IsIncludeAnyFileAnalysis

    @IsIncludeAnyFileAnalysis.setter
    def IsIncludeAnyFileAnalysis(self, IsIncludeAnyFileAnalysis):
        self._IsIncludeAnyFileAnalysis = IsIncludeAnyFileAnalysis

    @property
    def IsDirectoryTraversalAnalysis(self):
        r"""<p>是否开启目录遍历检测</p>
        :rtype: int
        """
        return self._IsDirectoryTraversalAnalysis

    @IsDirectoryTraversalAnalysis.setter
    def IsDirectoryTraversalAnalysis(self, IsDirectoryTraversalAnalysis):
        self._IsDirectoryTraversalAnalysis = IsDirectoryTraversalAnalysis

    @property
    def IsTemplateEngineInjectionAnalysis(self):
        r"""<p>是否开启模板引擎注入检测</p>
        :rtype: int
        """
        return self._IsTemplateEngineInjectionAnalysis

    @IsTemplateEngineInjectionAnalysis.setter
    def IsTemplateEngineInjectionAnalysis(self, IsTemplateEngineInjectionAnalysis):
        self._IsTemplateEngineInjectionAnalysis = IsTemplateEngineInjectionAnalysis

    @property
    def IsScriptEngineInjectionAnalysis(self):
        r"""<p>是否开启脚本引擎注入检测</p>
        :rtype: int
        """
        return self._IsScriptEngineInjectionAnalysis

    @IsScriptEngineInjectionAnalysis.setter
    def IsScriptEngineInjectionAnalysis(self, IsScriptEngineInjectionAnalysis):
        self._IsScriptEngineInjectionAnalysis = IsScriptEngineInjectionAnalysis

    @property
    def IsExpressionInjectionAnalysis(self):
        r"""<p>是否开启表达式注入检测</p>
        :rtype: int
        """
        return self._IsExpressionInjectionAnalysis

    @IsExpressionInjectionAnalysis.setter
    def IsExpressionInjectionAnalysis(self, IsExpressionInjectionAnalysis):
        self._IsExpressionInjectionAnalysis = IsExpressionInjectionAnalysis

    @property
    def IsJndiInjectionAnalysis(self):
        warnings.warn("parameter `IsJndiInjectionAnalysis` is deprecated", DeprecationWarning) 

        r"""<p>是否开启JNDI注入检测</p>
        :rtype: int
        """
        return self._IsJndiInjectionAnalysis

    @IsJndiInjectionAnalysis.setter
    def IsJndiInjectionAnalysis(self, IsJndiInjectionAnalysis):
        warnings.warn("parameter `IsJndiInjectionAnalysis` is deprecated", DeprecationWarning) 

        self._IsJndiInjectionAnalysis = IsJndiInjectionAnalysis

    @property
    def IsJniInjectionAnalysis(self):
        warnings.warn("parameter `IsJniInjectionAnalysis` is deprecated", DeprecationWarning) 

        r"""<p>是否开启JNI注入检测</p>
        :rtype: int
        """
        return self._IsJniInjectionAnalysis

    @IsJniInjectionAnalysis.setter
    def IsJniInjectionAnalysis(self, IsJniInjectionAnalysis):
        warnings.warn("parameter `IsJniInjectionAnalysis` is deprecated", DeprecationWarning) 

        self._IsJniInjectionAnalysis = IsJniInjectionAnalysis

    @property
    def IsWebshellBackdoorAnalysis(self):
        r"""<p>是否开启Webshell后门检测</p>
        :rtype: int
        """
        return self._IsWebshellBackdoorAnalysis

    @IsWebshellBackdoorAnalysis.setter
    def IsWebshellBackdoorAnalysis(self, IsWebshellBackdoorAnalysis):
        self._IsWebshellBackdoorAnalysis = IsWebshellBackdoorAnalysis

    @property
    def IsDeserializationAnalysis(self):
        r"""<p>是否开启反序列化检测</p>
        :rtype: int
        """
        return self._IsDeserializationAnalysis

    @IsDeserializationAnalysis.setter
    def IsDeserializationAnalysis(self, IsDeserializationAnalysis):
        self._IsDeserializationAnalysis = IsDeserializationAnalysis

    @property
    def EnableDashboardConfig(self):
        r"""<p>是否开启控制台开关</p>
        :rtype: bool
        """
        return self._EnableDashboardConfig

    @EnableDashboardConfig.setter
    def EnableDashboardConfig(self, EnableDashboardConfig):
        self._EnableDashboardConfig = EnableDashboardConfig

    @property
    def IsRelatedDashboard(self):
        r"""<p>是否关联Dashboard</p>
        :rtype: int
        """
        return self._IsRelatedDashboard

    @IsRelatedDashboard.setter
    def IsRelatedDashboard(self, IsRelatedDashboard):
        self._IsRelatedDashboard = IsRelatedDashboard

    @property
    def DashboardTopicID(self):
        r"""<p>Dashboard topic</p>
        :rtype: str
        """
        return self._DashboardTopicID

    @DashboardTopicID.setter
    def DashboardTopicID(self, DashboardTopicID):
        self._DashboardTopicID = DashboardTopicID

    @property
    def DisableMemoryUsed(self):
        r"""<p>探针熔断内存阈值</p>
        :rtype: int
        """
        return self._DisableMemoryUsed

    @DisableMemoryUsed.setter
    def DisableMemoryUsed(self, DisableMemoryUsed):
        self._DisableMemoryUsed = DisableMemoryUsed

    @property
    def DisableCpuUsed(self):
        r"""<p>探针熔断CPU阈值</p>
        :rtype: int
        """
        return self._DisableCpuUsed

    @DisableCpuUsed.setter
    def DisableCpuUsed(self, DisableCpuUsed):
        self._DisableCpuUsed = DisableCpuUsed

    @property
    def DbStatementParametersEnabled(self):
        r"""<p>是否开启SQL参数获取</p>
        :rtype: bool
        """
        return self._DbStatementParametersEnabled

    @DbStatementParametersEnabled.setter
    def DbStatementParametersEnabled(self, DbStatementParametersEnabled):
        self._DbStatementParametersEnabled = DbStatementParametersEnabled

    @property
    def SlowSQLThresholds(self):
        r"""<p>慢SQL阈值</p>
        :rtype: list of ApmTag
        """
        return self._SlowSQLThresholds

    @SlowSQLThresholds.setter
    def SlowSQLThresholds(self, SlowSQLThresholds):
        self._SlowSQLThresholds = SlowSQLThresholds

    @property
    def EnableDesensitizationRule(self):
        r"""<p>是否开启脱敏规则</p>
        :rtype: int
        """
        return self._EnableDesensitizationRule

    @EnableDesensitizationRule.setter
    def EnableDesensitizationRule(self, EnableDesensitizationRule):
        self._EnableDesensitizationRule = EnableDesensitizationRule

    @property
    def DesensitizationRule(self):
        r"""<p>脱敏规则</p>
        :rtype: str
        """
        return self._DesensitizationRule

    @DesensitizationRule.setter
    def DesensitizationRule(self, DesensitizationRule):
        self._DesensitizationRule = DesensitizationRule

    @property
    def AutoProfilingConfig(self):
        r"""<p>自动性能剖析任务配置</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.AutoProfilingConfig`
        """
        return self._AutoProfilingConfig

    @AutoProfilingConfig.setter
    def AutoProfilingConfig(self, AutoProfilingConfig):
        self._AutoProfilingConfig = AutoProfilingConfig

    @property
    def EnableThresholdConfig(self):
        r"""<p>阈值配置开关</p>
        :rtype: bool
        """
        return self._EnableThresholdConfig

    @EnableThresholdConfig.setter
    def EnableThresholdConfig(self, EnableThresholdConfig):
        self._EnableThresholdConfig = EnableThresholdConfig

    @property
    def ErrRateThreshold(self):
        r"""<p>错误率阈值</p><p>单位：%</p>
        :rtype: int
        """
        return self._ErrRateThreshold

    @ErrRateThreshold.setter
    def ErrRateThreshold(self, ErrRateThreshold):
        self._ErrRateThreshold = ErrRateThreshold

    @property
    def ResponseDurationWarningThreshold(self):
        r"""<p>响应时间预警阈值</p><p>单位：ms</p>
        :rtype: int
        """
        return self._ResponseDurationWarningThreshold

    @ResponseDurationWarningThreshold.setter
    def ResponseDurationWarningThreshold(self, ResponseDurationWarningThreshold):
        self._ResponseDurationWarningThreshold = ResponseDurationWarningThreshold

    @property
    def UseDefaultFuseConfig(self):
        r"""<p>是否使用探针默认熔断阈值</p>
        :rtype: bool
        """
        return self._UseDefaultFuseConfig

    @UseDefaultFuseConfig.setter
    def UseDefaultFuseConfig(self, UseDefaultFuseConfig):
        self._UseDefaultFuseConfig = UseDefaultFuseConfig

    @property
    def IsJNDIInjectionAnalysis(self):
        r"""<p>是否开启JNDI注入检测</p>
        :rtype: str
        """
        return self._IsJNDIInjectionAnalysis

    @IsJNDIInjectionAnalysis.setter
    def IsJNDIInjectionAnalysis(self, IsJNDIInjectionAnalysis):
        self._IsJNDIInjectionAnalysis = IsJNDIInjectionAnalysis

    @property
    def IsJNIInjectionAnalysis(self):
        r"""<p>是否开启JNI注入检测</p>
        :rtype: str
        """
        return self._IsJNIInjectionAnalysis

    @IsJNIInjectionAnalysis.setter
    def IsJNIInjectionAnalysis(self, IsJNIInjectionAnalysis):
        self._IsJNIInjectionAnalysis = IsJNIInjectionAnalysis


    def _deserialize(self, params):
        self._InstanceKey = params.get("InstanceKey")
        self._ServiceName = params.get("ServiceName")
        self._OperationNameFilter = params.get("OperationNameFilter")
        self._ExceptionFilter = params.get("ExceptionFilter")
        self._ErrorCodeFilter = params.get("ErrorCodeFilter")
        self._EventEnable = params.get("EventEnable")
        self._UrlConvergenceSwitch = params.get("UrlConvergenceSwitch")
        self._UrlConvergenceThreshold = params.get("UrlConvergenceThreshold")
        self._UrlConvergence = params.get("UrlConvergence")
        self._UrlExclude = params.get("UrlExclude")
        self._IsRelatedLog = params.get("IsRelatedLog")
        self._LogSource = params.get("LogSource")
        self._LogSet = params.get("LogSet")
        self._LogTopicID = params.get("LogTopicID")
        self._SnapshotEnable = params.get("SnapshotEnable")
        self._SnapshotTimeout = params.get("SnapshotTimeout")
        self._AgentEnable = params.get("AgentEnable")
        if params.get("InstrumentList") is not None:
            self._InstrumentList = []
            for item in params.get("InstrumentList"):
                obj = Instrument()
                obj._deserialize(item)
                self._InstrumentList.append(obj)
        self._TraceSquash = params.get("TraceSquash")
        self._AgentIgnoreOperation = params.get("AgentIgnoreOperation")
        self._EnableSecurityConfig = params.get("EnableSecurityConfig")
        self._IsSqlInjectionAnalysis = params.get("IsSqlInjectionAnalysis")
        self._IsInstrumentationVulnerabilityScan = params.get("IsInstrumentationVulnerabilityScan")
        self._IsRemoteCommandExecutionAnalysis = params.get("IsRemoteCommandExecutionAnalysis")
        self._IsMemoryHijackingAnalysis = params.get("IsMemoryHijackingAnalysis")
        self._IsDeleteAnyFileAnalysis = params.get("IsDeleteAnyFileAnalysis")
        self._IsReadAnyFileAnalysis = params.get("IsReadAnyFileAnalysis")
        self._IsUploadAnyFileAnalysis = params.get("IsUploadAnyFileAnalysis")
        self._IsIncludeAnyFileAnalysis = params.get("IsIncludeAnyFileAnalysis")
        self._IsDirectoryTraversalAnalysis = params.get("IsDirectoryTraversalAnalysis")
        self._IsTemplateEngineInjectionAnalysis = params.get("IsTemplateEngineInjectionAnalysis")
        self._IsScriptEngineInjectionAnalysis = params.get("IsScriptEngineInjectionAnalysis")
        self._IsExpressionInjectionAnalysis = params.get("IsExpressionInjectionAnalysis")
        self._IsJndiInjectionAnalysis = params.get("IsJndiInjectionAnalysis")
        self._IsJniInjectionAnalysis = params.get("IsJniInjectionAnalysis")
        self._IsWebshellBackdoorAnalysis = params.get("IsWebshellBackdoorAnalysis")
        self._IsDeserializationAnalysis = params.get("IsDeserializationAnalysis")
        self._EnableDashboardConfig = params.get("EnableDashboardConfig")
        self._IsRelatedDashboard = params.get("IsRelatedDashboard")
        self._DashboardTopicID = params.get("DashboardTopicID")
        self._DisableMemoryUsed = params.get("DisableMemoryUsed")
        self._DisableCpuUsed = params.get("DisableCpuUsed")
        self._DbStatementParametersEnabled = params.get("DbStatementParametersEnabled")
        if params.get("SlowSQLThresholds") is not None:
            self._SlowSQLThresholds = []
            for item in params.get("SlowSQLThresholds"):
                obj = ApmTag()
                obj._deserialize(item)
                self._SlowSQLThresholds.append(obj)
        self._EnableDesensitizationRule = params.get("EnableDesensitizationRule")
        self._DesensitizationRule = params.get("DesensitizationRule")
        if params.get("AutoProfilingConfig") is not None:
            self._AutoProfilingConfig = AutoProfilingConfig()
            self._AutoProfilingConfig._deserialize(params.get("AutoProfilingConfig"))
        self._EnableThresholdConfig = params.get("EnableThresholdConfig")
        self._ErrRateThreshold = params.get("ErrRateThreshold")
        self._ResponseDurationWarningThreshold = params.get("ResponseDurationWarningThreshold")
        self._UseDefaultFuseConfig = params.get("UseDefaultFuseConfig")
        self._IsJNDIInjectionAnalysis = params.get("IsJNDIInjectionAnalysis")
        self._IsJNIInjectionAnalysis = params.get("IsJNIInjectionAnalysis")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmAssociation(AbstractModel):
    r"""展示apm业务系统与其他云产品关联关系返回体

    """

    def __init__(self):
        r"""
        :param _PeerId: <p>关联产品的实例ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type PeerId: str
        :param _Status: <p>关联关系状态：1（启用）、2（不启用）、3（已失效）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _Topic: <p>CKafka消息主题</p>
        :type Topic: str
        :param _MetricTopic: <p>Ckafka消费主题</p><p>用于Kafka指标投递</p>
        :type MetricTopic: str
        """
        self._PeerId = None
        self._Status = None
        self._Topic = None
        self._MetricTopic = None

    @property
    def PeerId(self):
        r"""<p>关联产品的实例ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PeerId

    @PeerId.setter
    def PeerId(self, PeerId):
        self._PeerId = PeerId

    @property
    def Status(self):
        r"""<p>关联关系状态：1（启用）、2（不启用）、3（已失效）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Topic(self):
        r"""<p>CKafka消息主题</p>
        :rtype: str
        """
        return self._Topic

    @Topic.setter
    def Topic(self, Topic):
        self._Topic = Topic

    @property
    def MetricTopic(self):
        r"""<p>Ckafka消费主题</p><p>用于Kafka指标投递</p>
        :rtype: str
        """
        return self._MetricTopic

    @MetricTopic.setter
    def MetricTopic(self, MetricTopic):
        self._MetricTopic = MetricTopic


    def _deserialize(self, params):
        self._PeerId = params.get("PeerId")
        self._Status = params.get("Status")
        self._Topic = params.get("Topic")
        self._MetricTopic = params.get("MetricTopic")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmField(AbstractModel):
    r"""指标维度信息

    """

    def __init__(self):
        r"""
        :param _Key: 指标名
        :type Key: str
        :param _Value: 指标数值
        :type Value: float
        :param _Unit: 指标所对应的单位
        :type Unit: str
        :param _CompareVals: 同比结果数组，推荐使用
注意：此字段可能返回 null，表示取不到有效值。
        :type CompareVals: list of APMKVItem
        :param _LastPeriodValue: 同比上一个周期的具体指标数值
注意：此字段可能返回 null，表示取不到有效值。
        :type LastPeriodValue: list of APMKV
        :param _CompareVal: 同比指标值，已弃用，不建议使用
        :type CompareVal: str
        :param _NameCN: 指标中文名
        :type NameCN: str
        :param _NameEN: 指标英文名
        :type NameEN: str
        """
        self._Key = None
        self._Value = None
        self._Unit = None
        self._CompareVals = None
        self._LastPeriodValue = None
        self._CompareVal = None
        self._NameCN = None
        self._NameEN = None

    @property
    def Key(self):
        r"""指标名
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""指标数值
        :rtype: float
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Unit(self):
        r"""指标所对应的单位
        :rtype: str
        """
        return self._Unit

    @Unit.setter
    def Unit(self, Unit):
        self._Unit = Unit

    @property
    def CompareVals(self):
        r"""同比结果数组，推荐使用
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of APMKVItem
        """
        return self._CompareVals

    @CompareVals.setter
    def CompareVals(self, CompareVals):
        self._CompareVals = CompareVals

    @property
    def LastPeriodValue(self):
        r"""同比上一个周期的具体指标数值
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of APMKV
        """
        return self._LastPeriodValue

    @LastPeriodValue.setter
    def LastPeriodValue(self, LastPeriodValue):
        self._LastPeriodValue = LastPeriodValue

    @property
    def CompareVal(self):
        r"""同比指标值，已弃用，不建议使用
        :rtype: str
        """
        return self._CompareVal

    @CompareVal.setter
    def CompareVal(self, CompareVal):
        self._CompareVal = CompareVal

    @property
    def NameCN(self):
        r"""指标中文名
        :rtype: str
        """
        return self._NameCN

    @NameCN.setter
    def NameCN(self, NameCN):
        self._NameCN = NameCN

    @property
    def NameEN(self):
        r"""指标英文名
        :rtype: str
        """
        return self._NameEN

    @NameEN.setter
    def NameEN(self, NameEN):
        self._NameEN = NameEN


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._Unit = params.get("Unit")
        if params.get("CompareVals") is not None:
            self._CompareVals = []
            for item in params.get("CompareVals"):
                obj = APMKVItem()
                obj._deserialize(item)
                self._CompareVals.append(obj)
        if params.get("LastPeriodValue") is not None:
            self._LastPeriodValue = []
            for item in params.get("LastPeriodValue"):
                obj = APMKV()
                obj._deserialize(item)
                self._LastPeriodValue.append(obj)
        self._CompareVal = params.get("CompareVal")
        self._NameCN = params.get("NameCN")
        self._NameEN = params.get("NameEN")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmInstanceDetail(AbstractModel):
    r"""APM 业务系统信息

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>业务系统 ID</p>
        :type InstanceId: str
        :param _Name: <p>业务系统名</p>
        :type Name: str
        :param _Description: <p>业务系统描述信息</p>
        :type Description: str
        :param _Status: <p>业务系统状态。{<br>1: 初始化中; 2: 运行中; 4: 限流}</p>
        :type Status: int
        :param _Region: <p>业务系统所属地域</p>
        :type Region: str
        :param _Tags: <p>业务系统 Tag 列表</p>
        :type Tags: list of ApmTag
        :param _AppId: <p>AppID 信息</p>
        :type AppId: int
        :param _CreateUin: <p>创建人 Uin</p>
        :type CreateUin: str
        :param _AmountOfUsedStorage: <p>存储使用量(单位：MB)</p>
        :type AmountOfUsedStorage: float
        :param _ServiceCount: <p>该业务系统服务端应用数量</p>
        :type ServiceCount: int
        :param _CountOfReportSpanPerDay: <p>日均上报 Span 数</p>
        :type CountOfReportSpanPerDay: int
        :param _TraceDuration: <p>Trace 数据保存时长（单位：天）</p>
        :type TraceDuration: int
        :param _SpanDailyCounters: <p>业务系统上报额度</p>
        :type SpanDailyCounters: int
        :param _BillingInstance: <p>业务系统是否已开通计费（0=未开通，1=已开通）</p>
        :type BillingInstance: int
        :param _ErrRateThreshold: <p>错误警示线（单位：%）</p>
        :type ErrRateThreshold: int
        :param _SampleRate: <p>采样率（单位：%）</p>
        :type SampleRate: int
        :param _ErrorSample: <p>是否开启错误采样（0=关, 1=开）</p>
        :type ErrorSample: int
        :param _SlowRequestSavedThreshold: <p>采样慢调用保存阈值（单位：ms）</p>
        :type SlowRequestSavedThreshold: int
        :param _LogRegion: <p>CLS 日志所在地域</p>
        :type LogRegion: str
        :param _LogSource: <p>日志源</p>
        :type LogSource: str
        :param _IsRelatedLog: <p>日志功能开关（0=关， 1=开）</p>
        :type IsRelatedLog: int
        :param _LogTopicID: <p>日志主题 ID</p>
        :type LogTopicID: str
        :param _ClientCount: <p>该业务系统客户端应用数量</p>
        :type ClientCount: int
        :param _TotalCount: <p>该业务系统最近2天活跃应用数量</p>
        :type TotalCount: int
        :param _LogSet: <p>CLS 日志集</p>
        :type LogSet: str
        :param _MetricDuration: <p>Metric 数据保存时长（单位：天）</p>
        :type MetricDuration: int
        :param _CustomShowTags: <p>用户自定义展示标签列表</p>
        :type CustomShowTags: list of str
        :param _PayMode: <p>业务系统计费模式（1为预付费，0为按量付费）</p>
        :type PayMode: int
        :param _PayModeEffective: <p>业务系统计费模式是否生效</p>
        :type PayModeEffective: bool
        :param _ResponseDurationWarningThreshold: <p>响应时间警示线（单位：ms）</p>
        :type ResponseDurationWarningThreshold: int
        :param _Free: <p>是否免费（0=否，1=限额免费，2=完全免费），默认0</p>
        :type Free: int
        :param _DefaultTSF: <p>是否 TSF 默认业务系统（0=否，1=是）</p>
        :type DefaultTSF: int
        :param _IsRelatedDashboard: <p>是否关联 Dashboard（0=关, 1=开）</p>
        :type IsRelatedDashboard: int
        :param _DashboardTopicID: <p>关联的 Dashboard ID</p>
        :type DashboardTopicID: str
        :param _IsInstrumentationVulnerabilityScan: <p>是否开启组件漏洞检测（0=关， 1=开）</p>
        :type IsInstrumentationVulnerabilityScan: int
        :param _IsSqlInjectionAnalysis: <p>是否开启 SQL 注入分析（0=关， 1=开）</p>
        :type IsSqlInjectionAnalysis: int
        :param _StopReason: <p>限流原因。{<br>1: 正式版限额;<br>2: 试用版限额;<br>4: 试用版到期;<br>8: 账号欠费<br>}</p>
        :type StopReason: int
        :param _IsRemoteCommandExecutionAnalysis: <p>是否开远程命令执行检测（0=关， 1=开）</p>
        :type IsRemoteCommandExecutionAnalysis: int
        :param _IsMemoryHijackingAnalysis: <p>是否开内存马执行检测（0=关， 1=开）</p>
        :type IsMemoryHijackingAnalysis: int
        :param _LogIndexType: <p>CLS索引类型(0=全文索引，1=键值索引)</p>
        :type LogIndexType: int
        :param _LogTraceIdKey: <p>traceId的索引key: 当CLS索引类型为键值索引时生效</p>
        :type LogTraceIdKey: str
        :param _IsDeleteAnyFileAnalysis: <p>是否开启删除任意文件检测（0-关闭，1-开启）</p>
        :type IsDeleteAnyFileAnalysis: int
        :param _IsReadAnyFileAnalysis: <p>是否开启读取任意文件检测（0-关闭，1-开启）</p>
        :type IsReadAnyFileAnalysis: int
        :param _IsUploadAnyFileAnalysis: <p>是否开启上传任意文件检测（0-关闭，1-开启）</p>
        :type IsUploadAnyFileAnalysis: int
        :param _IsIncludeAnyFileAnalysis: <p>是否开启包含任意文件检测（0-关闭，1-开启）</p>
        :type IsIncludeAnyFileAnalysis: int
        :param _IsDirectoryTraversalAnalysis: <p>是否开启目录遍历检测（0-关闭，1-开启）</p>
        :type IsDirectoryTraversalAnalysis: int
        :param _IsTemplateEngineInjectionAnalysis: <p>是否开启模板引擎注入检测（0-关闭，1-开启）</p>
        :type IsTemplateEngineInjectionAnalysis: int
        :param _IsScriptEngineInjectionAnalysis: <p>是否开启脚本引擎注入检测（0-关闭，1-开启）</p>
        :type IsScriptEngineInjectionAnalysis: int
        :param _IsExpressionInjectionAnalysis: <p>是否开启表达式注入检测（0-关闭，1-开启）</p>
        :type IsExpressionInjectionAnalysis: int
        :param _IsJNDIInjectionAnalysis: <p>是否开启JNDI注入检测（0-关闭，1-开启）</p>
        :type IsJNDIInjectionAnalysis: int
        :param _IsJNIInjectionAnalysis: <p>是否开启JNI注入检测（0-关闭，1-开启）</p>
        :type IsJNIInjectionAnalysis: int
        :param _IsWebshellBackdoorAnalysis: <p>是否开启Webshell后门检测（0-关闭，1-开启）</p>
        :type IsWebshellBackdoorAnalysis: int
        :param _IsDeserializationAnalysis: <p>是否开启反序列化检测（0-关闭，1-开启）</p>
        :type IsDeserializationAnalysis: int
        :param _Token: <p>业务系统鉴权 token</p>
        :type Token: str
        :param _UrlLongSegmentThreshold: <p>URL长分段收敛阈值</p>
        :type UrlLongSegmentThreshold: int
        :param _UrlNumberSegmentThreshold: <p>URL数字分段收敛阈值</p>
        :type UrlNumberSegmentThreshold: int
        :param _LogSpanIdKey: <p>spanId的索引key: 当CLS索引类型为键值索引时生效</p>
        :type LogSpanIdKey: str
        :param _DisableAiAbility: <p>是否禁用 AI 能力</p><p>单位：无</p>
        :type DisableAiAbility: int
        :param _CrossAccountStatus: <p>是否为跨账号</p><p>枚举值：</p><ul><li>0： 否</li><li>1： 是</li></ul>
        :type CrossAccountStatus: int
        :param _CrossAccountPeerId: <p>跨账号关联ID</p>
        :type CrossAccountPeerId: str
        :param _TokenDisplayProtection: <p>开启Token展示安全保护</p><p>单位：是、否</p>
        :type TokenDisplayProtection: int
        :param _SpanStatusConfig: <p>自定义 Span 状态配置</p>
        :type SpanStatusConfig: :class:`tencentcloud.apm.v20210622.models.SpanStatusConfig`
        """
        self._InstanceId = None
        self._Name = None
        self._Description = None
        self._Status = None
        self._Region = None
        self._Tags = None
        self._AppId = None
        self._CreateUin = None
        self._AmountOfUsedStorage = None
        self._ServiceCount = None
        self._CountOfReportSpanPerDay = None
        self._TraceDuration = None
        self._SpanDailyCounters = None
        self._BillingInstance = None
        self._ErrRateThreshold = None
        self._SampleRate = None
        self._ErrorSample = None
        self._SlowRequestSavedThreshold = None
        self._LogRegion = None
        self._LogSource = None
        self._IsRelatedLog = None
        self._LogTopicID = None
        self._ClientCount = None
        self._TotalCount = None
        self._LogSet = None
        self._MetricDuration = None
        self._CustomShowTags = None
        self._PayMode = None
        self._PayModeEffective = None
        self._ResponseDurationWarningThreshold = None
        self._Free = None
        self._DefaultTSF = None
        self._IsRelatedDashboard = None
        self._DashboardTopicID = None
        self._IsInstrumentationVulnerabilityScan = None
        self._IsSqlInjectionAnalysis = None
        self._StopReason = None
        self._IsRemoteCommandExecutionAnalysis = None
        self._IsMemoryHijackingAnalysis = None
        self._LogIndexType = None
        self._LogTraceIdKey = None
        self._IsDeleteAnyFileAnalysis = None
        self._IsReadAnyFileAnalysis = None
        self._IsUploadAnyFileAnalysis = None
        self._IsIncludeAnyFileAnalysis = None
        self._IsDirectoryTraversalAnalysis = None
        self._IsTemplateEngineInjectionAnalysis = None
        self._IsScriptEngineInjectionAnalysis = None
        self._IsExpressionInjectionAnalysis = None
        self._IsJNDIInjectionAnalysis = None
        self._IsJNIInjectionAnalysis = None
        self._IsWebshellBackdoorAnalysis = None
        self._IsDeserializationAnalysis = None
        self._Token = None
        self._UrlLongSegmentThreshold = None
        self._UrlNumberSegmentThreshold = None
        self._LogSpanIdKey = None
        self._DisableAiAbility = None
        self._CrossAccountStatus = None
        self._CrossAccountPeerId = None
        self._TokenDisplayProtection = None
        self._SpanStatusConfig = None

    @property
    def InstanceId(self):
        r"""<p>业务系统 ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Name(self):
        r"""<p>业务系统名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>业务系统描述信息</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Status(self):
        r"""<p>业务系统状态。{<br>1: 初始化中; 2: 运行中; 4: 限流}</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Region(self):
        r"""<p>业务系统所属地域</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Tags(self):
        r"""<p>业务系统 Tag 列表</p>
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def AppId(self):
        r"""<p>AppID 信息</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def CreateUin(self):
        r"""<p>创建人 Uin</p>
        :rtype: str
        """
        return self._CreateUin

    @CreateUin.setter
    def CreateUin(self, CreateUin):
        self._CreateUin = CreateUin

    @property
    def AmountOfUsedStorage(self):
        r"""<p>存储使用量(单位：MB)</p>
        :rtype: float
        """
        return self._AmountOfUsedStorage

    @AmountOfUsedStorage.setter
    def AmountOfUsedStorage(self, AmountOfUsedStorage):
        self._AmountOfUsedStorage = AmountOfUsedStorage

    @property
    def ServiceCount(self):
        r"""<p>该业务系统服务端应用数量</p>
        :rtype: int
        """
        return self._ServiceCount

    @ServiceCount.setter
    def ServiceCount(self, ServiceCount):
        self._ServiceCount = ServiceCount

    @property
    def CountOfReportSpanPerDay(self):
        r"""<p>日均上报 Span 数</p>
        :rtype: int
        """
        return self._CountOfReportSpanPerDay

    @CountOfReportSpanPerDay.setter
    def CountOfReportSpanPerDay(self, CountOfReportSpanPerDay):
        self._CountOfReportSpanPerDay = CountOfReportSpanPerDay

    @property
    def TraceDuration(self):
        r"""<p>Trace 数据保存时长（单位：天）</p>
        :rtype: int
        """
        return self._TraceDuration

    @TraceDuration.setter
    def TraceDuration(self, TraceDuration):
        self._TraceDuration = TraceDuration

    @property
    def SpanDailyCounters(self):
        r"""<p>业务系统上报额度</p>
        :rtype: int
        """
        return self._SpanDailyCounters

    @SpanDailyCounters.setter
    def SpanDailyCounters(self, SpanDailyCounters):
        self._SpanDailyCounters = SpanDailyCounters

    @property
    def BillingInstance(self):
        r"""<p>业务系统是否已开通计费（0=未开通，1=已开通）</p>
        :rtype: int
        """
        return self._BillingInstance

    @BillingInstance.setter
    def BillingInstance(self, BillingInstance):
        self._BillingInstance = BillingInstance

    @property
    def ErrRateThreshold(self):
        r"""<p>错误警示线（单位：%）</p>
        :rtype: int
        """
        return self._ErrRateThreshold

    @ErrRateThreshold.setter
    def ErrRateThreshold(self, ErrRateThreshold):
        self._ErrRateThreshold = ErrRateThreshold

    @property
    def SampleRate(self):
        r"""<p>采样率（单位：%）</p>
        :rtype: int
        """
        return self._SampleRate

    @SampleRate.setter
    def SampleRate(self, SampleRate):
        self._SampleRate = SampleRate

    @property
    def ErrorSample(self):
        r"""<p>是否开启错误采样（0=关, 1=开）</p>
        :rtype: int
        """
        return self._ErrorSample

    @ErrorSample.setter
    def ErrorSample(self, ErrorSample):
        self._ErrorSample = ErrorSample

    @property
    def SlowRequestSavedThreshold(self):
        r"""<p>采样慢调用保存阈值（单位：ms）</p>
        :rtype: int
        """
        return self._SlowRequestSavedThreshold

    @SlowRequestSavedThreshold.setter
    def SlowRequestSavedThreshold(self, SlowRequestSavedThreshold):
        self._SlowRequestSavedThreshold = SlowRequestSavedThreshold

    @property
    def LogRegion(self):
        r"""<p>CLS 日志所在地域</p>
        :rtype: str
        """
        return self._LogRegion

    @LogRegion.setter
    def LogRegion(self, LogRegion):
        self._LogRegion = LogRegion

    @property
    def LogSource(self):
        r"""<p>日志源</p>
        :rtype: str
        """
        return self._LogSource

    @LogSource.setter
    def LogSource(self, LogSource):
        self._LogSource = LogSource

    @property
    def IsRelatedLog(self):
        r"""<p>日志功能开关（0=关， 1=开）</p>
        :rtype: int
        """
        return self._IsRelatedLog

    @IsRelatedLog.setter
    def IsRelatedLog(self, IsRelatedLog):
        self._IsRelatedLog = IsRelatedLog

    @property
    def LogTopicID(self):
        r"""<p>日志主题 ID</p>
        :rtype: str
        """
        return self._LogTopicID

    @LogTopicID.setter
    def LogTopicID(self, LogTopicID):
        self._LogTopicID = LogTopicID

    @property
    def ClientCount(self):
        r"""<p>该业务系统客户端应用数量</p>
        :rtype: int
        """
        return self._ClientCount

    @ClientCount.setter
    def ClientCount(self, ClientCount):
        self._ClientCount = ClientCount

    @property
    def TotalCount(self):
        r"""<p>该业务系统最近2天活跃应用数量</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def LogSet(self):
        r"""<p>CLS 日志集</p>
        :rtype: str
        """
        return self._LogSet

    @LogSet.setter
    def LogSet(self, LogSet):
        self._LogSet = LogSet

    @property
    def MetricDuration(self):
        r"""<p>Metric 数据保存时长（单位：天）</p>
        :rtype: int
        """
        return self._MetricDuration

    @MetricDuration.setter
    def MetricDuration(self, MetricDuration):
        self._MetricDuration = MetricDuration

    @property
    def CustomShowTags(self):
        r"""<p>用户自定义展示标签列表</p>
        :rtype: list of str
        """
        return self._CustomShowTags

    @CustomShowTags.setter
    def CustomShowTags(self, CustomShowTags):
        self._CustomShowTags = CustomShowTags

    @property
    def PayMode(self):
        r"""<p>业务系统计费模式（1为预付费，0为按量付费）</p>
        :rtype: int
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def PayModeEffective(self):
        r"""<p>业务系统计费模式是否生效</p>
        :rtype: bool
        """
        return self._PayModeEffective

    @PayModeEffective.setter
    def PayModeEffective(self, PayModeEffective):
        self._PayModeEffective = PayModeEffective

    @property
    def ResponseDurationWarningThreshold(self):
        r"""<p>响应时间警示线（单位：ms）</p>
        :rtype: int
        """
        return self._ResponseDurationWarningThreshold

    @ResponseDurationWarningThreshold.setter
    def ResponseDurationWarningThreshold(self, ResponseDurationWarningThreshold):
        self._ResponseDurationWarningThreshold = ResponseDurationWarningThreshold

    @property
    def Free(self):
        r"""<p>是否免费（0=否，1=限额免费，2=完全免费），默认0</p>
        :rtype: int
        """
        return self._Free

    @Free.setter
    def Free(self, Free):
        self._Free = Free

    @property
    def DefaultTSF(self):
        r"""<p>是否 TSF 默认业务系统（0=否，1=是）</p>
        :rtype: int
        """
        return self._DefaultTSF

    @DefaultTSF.setter
    def DefaultTSF(self, DefaultTSF):
        self._DefaultTSF = DefaultTSF

    @property
    def IsRelatedDashboard(self):
        r"""<p>是否关联 Dashboard（0=关, 1=开）</p>
        :rtype: int
        """
        return self._IsRelatedDashboard

    @IsRelatedDashboard.setter
    def IsRelatedDashboard(self, IsRelatedDashboard):
        self._IsRelatedDashboard = IsRelatedDashboard

    @property
    def DashboardTopicID(self):
        r"""<p>关联的 Dashboard ID</p>
        :rtype: str
        """
        return self._DashboardTopicID

    @DashboardTopicID.setter
    def DashboardTopicID(self, DashboardTopicID):
        self._DashboardTopicID = DashboardTopicID

    @property
    def IsInstrumentationVulnerabilityScan(self):
        r"""<p>是否开启组件漏洞检测（0=关， 1=开）</p>
        :rtype: int
        """
        return self._IsInstrumentationVulnerabilityScan

    @IsInstrumentationVulnerabilityScan.setter
    def IsInstrumentationVulnerabilityScan(self, IsInstrumentationVulnerabilityScan):
        self._IsInstrumentationVulnerabilityScan = IsInstrumentationVulnerabilityScan

    @property
    def IsSqlInjectionAnalysis(self):
        r"""<p>是否开启 SQL 注入分析（0=关， 1=开）</p>
        :rtype: int
        """
        return self._IsSqlInjectionAnalysis

    @IsSqlInjectionAnalysis.setter
    def IsSqlInjectionAnalysis(self, IsSqlInjectionAnalysis):
        self._IsSqlInjectionAnalysis = IsSqlInjectionAnalysis

    @property
    def StopReason(self):
        r"""<p>限流原因。{<br>1: 正式版限额;<br>2: 试用版限额;<br>4: 试用版到期;<br>8: 账号欠费<br>}</p>
        :rtype: int
        """
        return self._StopReason

    @StopReason.setter
    def StopReason(self, StopReason):
        self._StopReason = StopReason

    @property
    def IsRemoteCommandExecutionAnalysis(self):
        r"""<p>是否开远程命令执行检测（0=关， 1=开）</p>
        :rtype: int
        """
        return self._IsRemoteCommandExecutionAnalysis

    @IsRemoteCommandExecutionAnalysis.setter
    def IsRemoteCommandExecutionAnalysis(self, IsRemoteCommandExecutionAnalysis):
        self._IsRemoteCommandExecutionAnalysis = IsRemoteCommandExecutionAnalysis

    @property
    def IsMemoryHijackingAnalysis(self):
        r"""<p>是否开内存马执行检测（0=关， 1=开）</p>
        :rtype: int
        """
        return self._IsMemoryHijackingAnalysis

    @IsMemoryHijackingAnalysis.setter
    def IsMemoryHijackingAnalysis(self, IsMemoryHijackingAnalysis):
        self._IsMemoryHijackingAnalysis = IsMemoryHijackingAnalysis

    @property
    def LogIndexType(self):
        r"""<p>CLS索引类型(0=全文索引，1=键值索引)</p>
        :rtype: int
        """
        return self._LogIndexType

    @LogIndexType.setter
    def LogIndexType(self, LogIndexType):
        self._LogIndexType = LogIndexType

    @property
    def LogTraceIdKey(self):
        r"""<p>traceId的索引key: 当CLS索引类型为键值索引时生效</p>
        :rtype: str
        """
        return self._LogTraceIdKey

    @LogTraceIdKey.setter
    def LogTraceIdKey(self, LogTraceIdKey):
        self._LogTraceIdKey = LogTraceIdKey

    @property
    def IsDeleteAnyFileAnalysis(self):
        r"""<p>是否开启删除任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsDeleteAnyFileAnalysis

    @IsDeleteAnyFileAnalysis.setter
    def IsDeleteAnyFileAnalysis(self, IsDeleteAnyFileAnalysis):
        self._IsDeleteAnyFileAnalysis = IsDeleteAnyFileAnalysis

    @property
    def IsReadAnyFileAnalysis(self):
        r"""<p>是否开启读取任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsReadAnyFileAnalysis

    @IsReadAnyFileAnalysis.setter
    def IsReadAnyFileAnalysis(self, IsReadAnyFileAnalysis):
        self._IsReadAnyFileAnalysis = IsReadAnyFileAnalysis

    @property
    def IsUploadAnyFileAnalysis(self):
        r"""<p>是否开启上传任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsUploadAnyFileAnalysis

    @IsUploadAnyFileAnalysis.setter
    def IsUploadAnyFileAnalysis(self, IsUploadAnyFileAnalysis):
        self._IsUploadAnyFileAnalysis = IsUploadAnyFileAnalysis

    @property
    def IsIncludeAnyFileAnalysis(self):
        r"""<p>是否开启包含任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsIncludeAnyFileAnalysis

    @IsIncludeAnyFileAnalysis.setter
    def IsIncludeAnyFileAnalysis(self, IsIncludeAnyFileAnalysis):
        self._IsIncludeAnyFileAnalysis = IsIncludeAnyFileAnalysis

    @property
    def IsDirectoryTraversalAnalysis(self):
        r"""<p>是否开启目录遍历检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsDirectoryTraversalAnalysis

    @IsDirectoryTraversalAnalysis.setter
    def IsDirectoryTraversalAnalysis(self, IsDirectoryTraversalAnalysis):
        self._IsDirectoryTraversalAnalysis = IsDirectoryTraversalAnalysis

    @property
    def IsTemplateEngineInjectionAnalysis(self):
        r"""<p>是否开启模板引擎注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsTemplateEngineInjectionAnalysis

    @IsTemplateEngineInjectionAnalysis.setter
    def IsTemplateEngineInjectionAnalysis(self, IsTemplateEngineInjectionAnalysis):
        self._IsTemplateEngineInjectionAnalysis = IsTemplateEngineInjectionAnalysis

    @property
    def IsScriptEngineInjectionAnalysis(self):
        r"""<p>是否开启脚本引擎注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsScriptEngineInjectionAnalysis

    @IsScriptEngineInjectionAnalysis.setter
    def IsScriptEngineInjectionAnalysis(self, IsScriptEngineInjectionAnalysis):
        self._IsScriptEngineInjectionAnalysis = IsScriptEngineInjectionAnalysis

    @property
    def IsExpressionInjectionAnalysis(self):
        r"""<p>是否开启表达式注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsExpressionInjectionAnalysis

    @IsExpressionInjectionAnalysis.setter
    def IsExpressionInjectionAnalysis(self, IsExpressionInjectionAnalysis):
        self._IsExpressionInjectionAnalysis = IsExpressionInjectionAnalysis

    @property
    def IsJNDIInjectionAnalysis(self):
        r"""<p>是否开启JNDI注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsJNDIInjectionAnalysis

    @IsJNDIInjectionAnalysis.setter
    def IsJNDIInjectionAnalysis(self, IsJNDIInjectionAnalysis):
        self._IsJNDIInjectionAnalysis = IsJNDIInjectionAnalysis

    @property
    def IsJNIInjectionAnalysis(self):
        r"""<p>是否开启JNI注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsJNIInjectionAnalysis

    @IsJNIInjectionAnalysis.setter
    def IsJNIInjectionAnalysis(self, IsJNIInjectionAnalysis):
        self._IsJNIInjectionAnalysis = IsJNIInjectionAnalysis

    @property
    def IsWebshellBackdoorAnalysis(self):
        r"""<p>是否开启Webshell后门检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsWebshellBackdoorAnalysis

    @IsWebshellBackdoorAnalysis.setter
    def IsWebshellBackdoorAnalysis(self, IsWebshellBackdoorAnalysis):
        self._IsWebshellBackdoorAnalysis = IsWebshellBackdoorAnalysis

    @property
    def IsDeserializationAnalysis(self):
        r"""<p>是否开启反序列化检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsDeserializationAnalysis

    @IsDeserializationAnalysis.setter
    def IsDeserializationAnalysis(self, IsDeserializationAnalysis):
        self._IsDeserializationAnalysis = IsDeserializationAnalysis

    @property
    def Token(self):
        r"""<p>业务系统鉴权 token</p>
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token

    @property
    def UrlLongSegmentThreshold(self):
        r"""<p>URL长分段收敛阈值</p>
        :rtype: int
        """
        return self._UrlLongSegmentThreshold

    @UrlLongSegmentThreshold.setter
    def UrlLongSegmentThreshold(self, UrlLongSegmentThreshold):
        self._UrlLongSegmentThreshold = UrlLongSegmentThreshold

    @property
    def UrlNumberSegmentThreshold(self):
        r"""<p>URL数字分段收敛阈值</p>
        :rtype: int
        """
        return self._UrlNumberSegmentThreshold

    @UrlNumberSegmentThreshold.setter
    def UrlNumberSegmentThreshold(self, UrlNumberSegmentThreshold):
        self._UrlNumberSegmentThreshold = UrlNumberSegmentThreshold

    @property
    def LogSpanIdKey(self):
        r"""<p>spanId的索引key: 当CLS索引类型为键值索引时生效</p>
        :rtype: str
        """
        return self._LogSpanIdKey

    @LogSpanIdKey.setter
    def LogSpanIdKey(self, LogSpanIdKey):
        self._LogSpanIdKey = LogSpanIdKey

    @property
    def DisableAiAbility(self):
        r"""<p>是否禁用 AI 能力</p><p>单位：无</p>
        :rtype: int
        """
        return self._DisableAiAbility

    @DisableAiAbility.setter
    def DisableAiAbility(self, DisableAiAbility):
        self._DisableAiAbility = DisableAiAbility

    @property
    def CrossAccountStatus(self):
        r"""<p>是否为跨账号</p><p>枚举值：</p><ul><li>0： 否</li><li>1： 是</li></ul>
        :rtype: int
        """
        return self._CrossAccountStatus

    @CrossAccountStatus.setter
    def CrossAccountStatus(self, CrossAccountStatus):
        self._CrossAccountStatus = CrossAccountStatus

    @property
    def CrossAccountPeerId(self):
        r"""<p>跨账号关联ID</p>
        :rtype: str
        """
        return self._CrossAccountPeerId

    @CrossAccountPeerId.setter
    def CrossAccountPeerId(self, CrossAccountPeerId):
        self._CrossAccountPeerId = CrossAccountPeerId

    @property
    def TokenDisplayProtection(self):
        r"""<p>开启Token展示安全保护</p><p>单位：是、否</p>
        :rtype: int
        """
        return self._TokenDisplayProtection

    @TokenDisplayProtection.setter
    def TokenDisplayProtection(self, TokenDisplayProtection):
        self._TokenDisplayProtection = TokenDisplayProtection

    @property
    def SpanStatusConfig(self):
        r"""<p>自定义 Span 状态配置</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.SpanStatusConfig`
        """
        return self._SpanStatusConfig

    @SpanStatusConfig.setter
    def SpanStatusConfig(self, SpanStatusConfig):
        self._SpanStatusConfig = SpanStatusConfig


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._Status = params.get("Status")
        self._Region = params.get("Region")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._AppId = params.get("AppId")
        self._CreateUin = params.get("CreateUin")
        self._AmountOfUsedStorage = params.get("AmountOfUsedStorage")
        self._ServiceCount = params.get("ServiceCount")
        self._CountOfReportSpanPerDay = params.get("CountOfReportSpanPerDay")
        self._TraceDuration = params.get("TraceDuration")
        self._SpanDailyCounters = params.get("SpanDailyCounters")
        self._BillingInstance = params.get("BillingInstance")
        self._ErrRateThreshold = params.get("ErrRateThreshold")
        self._SampleRate = params.get("SampleRate")
        self._ErrorSample = params.get("ErrorSample")
        self._SlowRequestSavedThreshold = params.get("SlowRequestSavedThreshold")
        self._LogRegion = params.get("LogRegion")
        self._LogSource = params.get("LogSource")
        self._IsRelatedLog = params.get("IsRelatedLog")
        self._LogTopicID = params.get("LogTopicID")
        self._ClientCount = params.get("ClientCount")
        self._TotalCount = params.get("TotalCount")
        self._LogSet = params.get("LogSet")
        self._MetricDuration = params.get("MetricDuration")
        self._CustomShowTags = params.get("CustomShowTags")
        self._PayMode = params.get("PayMode")
        self._PayModeEffective = params.get("PayModeEffective")
        self._ResponseDurationWarningThreshold = params.get("ResponseDurationWarningThreshold")
        self._Free = params.get("Free")
        self._DefaultTSF = params.get("DefaultTSF")
        self._IsRelatedDashboard = params.get("IsRelatedDashboard")
        self._DashboardTopicID = params.get("DashboardTopicID")
        self._IsInstrumentationVulnerabilityScan = params.get("IsInstrumentationVulnerabilityScan")
        self._IsSqlInjectionAnalysis = params.get("IsSqlInjectionAnalysis")
        self._StopReason = params.get("StopReason")
        self._IsRemoteCommandExecutionAnalysis = params.get("IsRemoteCommandExecutionAnalysis")
        self._IsMemoryHijackingAnalysis = params.get("IsMemoryHijackingAnalysis")
        self._LogIndexType = params.get("LogIndexType")
        self._LogTraceIdKey = params.get("LogTraceIdKey")
        self._IsDeleteAnyFileAnalysis = params.get("IsDeleteAnyFileAnalysis")
        self._IsReadAnyFileAnalysis = params.get("IsReadAnyFileAnalysis")
        self._IsUploadAnyFileAnalysis = params.get("IsUploadAnyFileAnalysis")
        self._IsIncludeAnyFileAnalysis = params.get("IsIncludeAnyFileAnalysis")
        self._IsDirectoryTraversalAnalysis = params.get("IsDirectoryTraversalAnalysis")
        self._IsTemplateEngineInjectionAnalysis = params.get("IsTemplateEngineInjectionAnalysis")
        self._IsScriptEngineInjectionAnalysis = params.get("IsScriptEngineInjectionAnalysis")
        self._IsExpressionInjectionAnalysis = params.get("IsExpressionInjectionAnalysis")
        self._IsJNDIInjectionAnalysis = params.get("IsJNDIInjectionAnalysis")
        self._IsJNIInjectionAnalysis = params.get("IsJNIInjectionAnalysis")
        self._IsWebshellBackdoorAnalysis = params.get("IsWebshellBackdoorAnalysis")
        self._IsDeserializationAnalysis = params.get("IsDeserializationAnalysis")
        self._Token = params.get("Token")
        self._UrlLongSegmentThreshold = params.get("UrlLongSegmentThreshold")
        self._UrlNumberSegmentThreshold = params.get("UrlNumberSegmentThreshold")
        self._LogSpanIdKey = params.get("LogSpanIdKey")
        self._DisableAiAbility = params.get("DisableAiAbility")
        self._CrossAccountStatus = params.get("CrossAccountStatus")
        self._CrossAccountPeerId = params.get("CrossAccountPeerId")
        self._TokenDisplayProtection = params.get("TokenDisplayProtection")
        if params.get("SpanStatusConfig") is not None:
            self._SpanStatusConfig = SpanStatusConfig()
            self._SpanStatusConfig._deserialize(params.get("SpanStatusConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmMetricRecord(AbstractModel):
    r"""指标列表单元

    """

    def __init__(self):
        r"""
        :param _Fields: field数组，用于指标的查询结果
        :type Fields: list of ApmField
        :param _Tags: tag数组，用于区分 Groupby 的对象
        :type Tags: list of ApmTag
        """
        self._Fields = None
        self._Tags = None

    @property
    def Fields(self):
        r"""field数组，用于指标的查询结果
        :rtype: list of ApmField
        """
        return self._Fields

    @Fields.setter
    def Fields(self, Fields):
        self._Fields = Fields

    @property
    def Tags(self):
        r"""tag数组，用于区分 Groupby 的对象
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        if params.get("Fields") is not None:
            self._Fields = []
            for item in params.get("Fields"):
                obj = ApmField()
                obj._deserialize(item)
                self._Fields.append(obj)
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmPrometheusRules(AbstractModel):
    r"""展示apm业务系统关联prometheus关系返回体

    """

    def __init__(self):
        r"""
        :param _Id: <p>指标匹配规则ID</p>
        :type Id: int
        :param _Name: <p>指标匹配规则名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _ServiceName: <p>规则生效的应用。生效于全部应用就传空字符串</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceName: str
        :param _Status: <p>指标匹配规则状态：1(启用)、2（不启用）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _MetricNameRule: <p>指标匹配规则</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MetricNameRule: str
        :param _MetricMatchType: <p>匹配类型：0精准匹配，1前缀匹配，2后缀匹配</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MetricMatchType: int
        :param _AppendResourceAttributes: <p>是否追加资源属性</p>
        :type AppendResourceAttributes: bool
        :param _AssociationId: 实际生效的关联记录 ID（存量 0 解析为默认关联）
注意：此字段可能返回 null，表示取不到有效值。
        :type AssociationId: int
        """
        self._Id = None
        self._Name = None
        self._ServiceName = None
        self._Status = None
        self._MetricNameRule = None
        self._MetricMatchType = None
        self._AppendResourceAttributes = None
        self._AssociationId = None

    @property
    def Id(self):
        r"""<p>指标匹配规则ID</p>
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Name(self):
        r"""<p>指标匹配规则名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ServiceName(self):
        r"""<p>规则生效的应用。生效于全部应用就传空字符串</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def Status(self):
        r"""<p>指标匹配规则状态：1(启用)、2（不启用）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def MetricNameRule(self):
        r"""<p>指标匹配规则</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._MetricNameRule

    @MetricNameRule.setter
    def MetricNameRule(self, MetricNameRule):
        self._MetricNameRule = MetricNameRule

    @property
    def MetricMatchType(self):
        r"""<p>匹配类型：0精准匹配，1前缀匹配，2后缀匹配</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MetricMatchType

    @MetricMatchType.setter
    def MetricMatchType(self, MetricMatchType):
        self._MetricMatchType = MetricMatchType

    @property
    def AppendResourceAttributes(self):
        r"""<p>是否追加资源属性</p>
        :rtype: bool
        """
        return self._AppendResourceAttributes

    @AppendResourceAttributes.setter
    def AppendResourceAttributes(self, AppendResourceAttributes):
        self._AppendResourceAttributes = AppendResourceAttributes

    @property
    def AssociationId(self):
        r"""实际生效的关联记录 ID（存量 0 解析为默认关联）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AssociationId

    @AssociationId.setter
    def AssociationId(self, AssociationId):
        self._AssociationId = AssociationId


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Name = params.get("Name")
        self._ServiceName = params.get("ServiceName")
        self._Status = params.get("Status")
        self._MetricNameRule = params.get("MetricNameRule")
        self._MetricMatchType = params.get("MetricMatchType")
        self._AppendResourceAttributes = params.get("AppendResourceAttributes")
        self._AssociationId = params.get("AssociationId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmSampleConfig(AbstractModel):
    r"""采样配置信息

    """

    def __init__(self):
        r"""
        :param _InstanceKey: 实例ID
        :type InstanceKey: str
        :param _ServiceName: 服务名
        :type ServiceName: str
        :param _SampleName: 采样名字
        :type SampleName: str
        :param _OperationName: 接口名
        :type OperationName: str
        :param _SpanNum: 采样的span数
        :type SpanNum: int
        :param _Status: 采样配置开关 0 关 1 开
        :type Status: int
        :param _Tags: tags数组
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of APMKVItem
        :param _SampleRate: 采样率
        :type SampleRate: int
        :param _OperationType: 0=精确匹配（默认）；1=前缀匹配；2=后缀匹配
注意：此字段可能返回 null，表示取不到有效值。
        :type OperationType: int
        :param _Id: 配置Id
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: int
        """
        self._InstanceKey = None
        self._ServiceName = None
        self._SampleName = None
        self._OperationName = None
        self._SpanNum = None
        self._Status = None
        self._Tags = None
        self._SampleRate = None
        self._OperationType = None
        self._Id = None

    @property
    def InstanceKey(self):
        r"""实例ID
        :rtype: str
        """
        return self._InstanceKey

    @InstanceKey.setter
    def InstanceKey(self, InstanceKey):
        self._InstanceKey = InstanceKey

    @property
    def ServiceName(self):
        r"""服务名
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def SampleName(self):
        r"""采样名字
        :rtype: str
        """
        return self._SampleName

    @SampleName.setter
    def SampleName(self, SampleName):
        self._SampleName = SampleName

    @property
    def OperationName(self):
        r"""接口名
        :rtype: str
        """
        return self._OperationName

    @OperationName.setter
    def OperationName(self, OperationName):
        self._OperationName = OperationName

    @property
    def SpanNum(self):
        r"""采样的span数
        :rtype: int
        """
        return self._SpanNum

    @SpanNum.setter
    def SpanNum(self, SpanNum):
        self._SpanNum = SpanNum

    @property
    def Status(self):
        r"""采样配置开关 0 关 1 开
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Tags(self):
        r"""tags数组
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of APMKVItem
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def SampleRate(self):
        r"""采样率
        :rtype: int
        """
        return self._SampleRate

    @SampleRate.setter
    def SampleRate(self, SampleRate):
        self._SampleRate = SampleRate

    @property
    def OperationType(self):
        r"""0=精确匹配（默认）；1=前缀匹配；2=后缀匹配
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._OperationType

    @OperationType.setter
    def OperationType(self, OperationType):
        self._OperationType = OperationType

    @property
    def Id(self):
        r"""配置Id
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id


    def _deserialize(self, params):
        self._InstanceKey = params.get("InstanceKey")
        self._ServiceName = params.get("ServiceName")
        self._SampleName = params.get("SampleName")
        self._OperationName = params.get("OperationName")
        self._SpanNum = params.get("SpanNum")
        self._Status = params.get("Status")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = APMKVItem()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._SampleRate = params.get("SampleRate")
        self._OperationType = params.get("OperationType")
        self._Id = params.get("Id")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmServiceMetric(AbstractModel):
    r"""apm应用指标信息

    """

    def __init__(self):
        r"""
        :param _Fields: filed数组
注意：此字段可能返回 null，表示取不到有效值。
        :type Fields: list of ApmField
        :param _Tags: tag数组
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of ApmTag
        :param _ServiceDetail: 应用信息
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceDetail: :class:`tencentcloud.apm.v20210622.models.ServiceDetail`
        """
        self._Fields = None
        self._Tags = None
        self._ServiceDetail = None

    @property
    def Fields(self):
        r"""filed数组
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ApmField
        """
        return self._Fields

    @Fields.setter
    def Fields(self, Fields):
        self._Fields = Fields

    @property
    def Tags(self):
        r"""tag数组
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ServiceDetail(self):
        r"""应用信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.ServiceDetail`
        """
        return self._ServiceDetail

    @ServiceDetail.setter
    def ServiceDetail(self, ServiceDetail):
        self._ServiceDetail = ServiceDetail


    def _deserialize(self, params):
        if params.get("Fields") is not None:
            self._Fields = []
            for item in params.get("Fields"):
                obj = ApmField()
                obj._deserialize(item)
                self._Fields.append(obj)
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        if params.get("ServiceDetail") is not None:
            self._ServiceDetail = ServiceDetail()
            self._ServiceDetail._deserialize(params.get("ServiceDetail"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApmTag(AbstractModel):
    r"""维度（标签）对象

    """

    def __init__(self):
        r"""
        :param _Key: 维度Key(列名，标签Key)
        :type Key: str
        :param _Value: 维度值（标签值）
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""维度Key(列名，标签Key)
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""维度值（标签值）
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
        


class ApmVulnerabilityServiceDetail(AbstractModel):
    r"""APM应用实例漏洞相关信息

    """

    def __init__(self):
        r"""
        :param _ServiceInstance: 应用实例
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceInstance: str
        :param _Path: 漏洞所在jar包路径
注意：此字段可能返回 null，表示取不到有效值。
        :type Path: str
        :param _LastOccurTime: 最近发生时间
注意：此字段可能返回 null，表示取不到有效值。
        :type LastOccurTime: int
        """
        self._ServiceInstance = None
        self._Path = None
        self._LastOccurTime = None

    @property
    def ServiceInstance(self):
        r"""应用实例
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ServiceInstance

    @ServiceInstance.setter
    def ServiceInstance(self, ServiceInstance):
        self._ServiceInstance = ServiceInstance

    @property
    def Path(self):
        r"""漏洞所在jar包路径
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path

    @property
    def LastOccurTime(self):
        r"""最近发生时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._LastOccurTime

    @LastOccurTime.setter
    def LastOccurTime(self, LastOccurTime):
        self._LastOccurTime = LastOccurTime


    def _deserialize(self, params):
        self._ServiceInstance = params.get("ServiceInstance")
        self._Path = params.get("Path")
        self._LastOccurTime = params.get("LastOccurTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AutoProfilingConfig(AbstractModel):
    r"""自动性能剖析配置

    """

    def __init__(self):
        r"""
        :param _CpuProfilingEnable: 自动CPU剖析任务开关
        :type CpuProfilingEnable: bool
        :param _MemoryProfilingEnable: 自动内存剖析任务开关
        :type MemoryProfilingEnable: bool
        :param _CpuProfilingThreshold: 自动CPU剖析任务阈值
        :type CpuProfilingThreshold: int
        :param _MemoryProfilingThreshold: 自动内存剖析任务阈值
        :type MemoryProfilingThreshold: int
        :param _CpuProfilingDuration: CPU自动剖析任务时长
        :type CpuProfilingDuration: int
        :param _MemoryProfilingDuration: 内存自动剖析任务时长
        :type MemoryProfilingDuration: int
        """
        self._CpuProfilingEnable = None
        self._MemoryProfilingEnable = None
        self._CpuProfilingThreshold = None
        self._MemoryProfilingThreshold = None
        self._CpuProfilingDuration = None
        self._MemoryProfilingDuration = None

    @property
    def CpuProfilingEnable(self):
        r"""自动CPU剖析任务开关
        :rtype: bool
        """
        return self._CpuProfilingEnable

    @CpuProfilingEnable.setter
    def CpuProfilingEnable(self, CpuProfilingEnable):
        self._CpuProfilingEnable = CpuProfilingEnable

    @property
    def MemoryProfilingEnable(self):
        r"""自动内存剖析任务开关
        :rtype: bool
        """
        return self._MemoryProfilingEnable

    @MemoryProfilingEnable.setter
    def MemoryProfilingEnable(self, MemoryProfilingEnable):
        self._MemoryProfilingEnable = MemoryProfilingEnable

    @property
    def CpuProfilingThreshold(self):
        r"""自动CPU剖析任务阈值
        :rtype: int
        """
        return self._CpuProfilingThreshold

    @CpuProfilingThreshold.setter
    def CpuProfilingThreshold(self, CpuProfilingThreshold):
        self._CpuProfilingThreshold = CpuProfilingThreshold

    @property
    def MemoryProfilingThreshold(self):
        r"""自动内存剖析任务阈值
        :rtype: int
        """
        return self._MemoryProfilingThreshold

    @MemoryProfilingThreshold.setter
    def MemoryProfilingThreshold(self, MemoryProfilingThreshold):
        self._MemoryProfilingThreshold = MemoryProfilingThreshold

    @property
    def CpuProfilingDuration(self):
        r"""CPU自动剖析任务时长
        :rtype: int
        """
        return self._CpuProfilingDuration

    @CpuProfilingDuration.setter
    def CpuProfilingDuration(self, CpuProfilingDuration):
        self._CpuProfilingDuration = CpuProfilingDuration

    @property
    def MemoryProfilingDuration(self):
        r"""内存自动剖析任务时长
        :rtype: int
        """
        return self._MemoryProfilingDuration

    @MemoryProfilingDuration.setter
    def MemoryProfilingDuration(self, MemoryProfilingDuration):
        self._MemoryProfilingDuration = MemoryProfilingDuration


    def _deserialize(self, params):
        self._CpuProfilingEnable = params.get("CpuProfilingEnable")
        self._MemoryProfilingEnable = params.get("MemoryProfilingEnable")
        self._CpuProfilingThreshold = params.get("CpuProfilingThreshold")
        self._MemoryProfilingThreshold = params.get("MemoryProfilingThreshold")
        self._CpuProfilingDuration = params.get("CpuProfilingDuration")
        self._MemoryProfilingDuration = params.get("MemoryProfilingDuration")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CVMMeta(AbstractModel):
    r"""CVM元数据

    """

    def __init__(self):
        r"""
        :param _Region: <p>地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _InstanceID: <p>业务系统ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InstanceID: str
        :param _InstanceId: <p>业务系统ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InstanceId: str
        """
        self._Region = None
        self._InstanceID = None
        self._InstanceId = None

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
    def InstanceID(self):
        warnings.warn("parameter `InstanceID` is deprecated", DeprecationWarning) 

        r"""<p>业务系统ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InstanceID

    @InstanceID.setter
    def InstanceID(self, InstanceID):
        warnings.warn("parameter `InstanceID` is deprecated", DeprecationWarning) 

        self._InstanceID = InstanceID

    @property
    def InstanceId(self):
        r"""<p>业务系统ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._Region = params.get("Region")
        self._InstanceID = params.get("InstanceID")
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ChartData(AbstractModel):
    r"""接口参数列表

    """

    def __init__(self):
        r"""
        :param _Series: <p>接口参数id列表</p>
        :type Series: list of Series
        :param _YAxis: <p>接口参数列表</p>
        :type YAxis: list of YAxis
        """
        self._Series = None
        self._YAxis = None

    @property
    def Series(self):
        r"""<p>接口参数id列表</p>
        :rtype: list of Series
        """
        return self._Series

    @Series.setter
    def Series(self, Series):
        self._Series = Series

    @property
    def YAxis(self):
        warnings.warn("parameter `YAxis` is deprecated", DeprecationWarning) 

        r"""<p>接口参数列表</p>
        :rtype: list of YAxis
        """
        return self._YAxis

    @YAxis.setter
    def YAxis(self, YAxis):
        warnings.warn("parameter `YAxis` is deprecated", DeprecationWarning) 

        self._YAxis = YAxis


    def _deserialize(self, params):
        if params.get("Series") is not None:
            self._Series = []
            for item in params.get("Series"):
                obj = Series()
                obj._deserialize(item)
                self._Series.append(obj)
        if params.get("YAxis") is not None:
            self._YAxis = []
            for item in params.get("YAxis"):
                obj = YAxis()
                obj._deserialize(item)
                self._YAxis.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ComponentTopologyView(AbstractModel):
    r"""包含了视图中节点组件类型的数量

    """

    def __init__(self):
        r"""
        :param _Service: 服务纬度的节点数量
注意：此字段可能返回 null，表示取不到有效值。
        :type Service: int
        :param _Database: 数据库节点数量
注意：此字段可能返回 null，表示取不到有效值。
        :type Database: int
        :param _MQ: 消息队列节点数量
注意：此字段可能返回 null，表示取不到有效值。
        :type MQ: int
        """
        self._Service = None
        self._Database = None
        self._MQ = None

    @property
    def Service(self):
        r"""服务纬度的节点数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Service

    @Service.setter
    def Service(self, Service):
        self._Service = Service

    @property
    def Database(self):
        r"""数据库节点数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Database

    @Database.setter
    def Database(self, Database):
        self._Database = Database

    @property
    def MQ(self):
        r"""消息队列节点数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MQ

    @MQ.setter
    def MQ(self, MQ):
        self._MQ = MQ


    def _deserialize(self, params):
        self._Service = params.get("Service")
        self._Database = params.get("Database")
        self._MQ = params.get("MQ")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateApmInstanceRequest(AbstractModel):
    r"""CreateApmInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: 业务系统名
        :type Name: str
        :param _Description: 业务系统描述信息
        :type Description: str
        :param _TraceDuration: Trace 数据保存时长（单位：天，默认存储时长为3天）
        :type TraceDuration: int
        :param _Tags: 业务系统 Tag 列表
        :type Tags: list of ApmTag
        :param _SpanDailyCounters: 业务系统上报额度值，默认赋值为0表示不限制上报额度，已废弃
        :type SpanDailyCounters: int
        :param _PayMode: 业务系统的计费模式（0=按量付费，1=预付费）
        :type PayMode: int
        :param _Free: 是否为免费版业务系统（0=付费版；1=TSF 受限免费版；2=免费版）
        :type Free: int
        """
        self._Name = None
        self._Description = None
        self._TraceDuration = None
        self._Tags = None
        self._SpanDailyCounters = None
        self._PayMode = None
        self._Free = None

    @property
    def Name(self):
        r"""业务系统名
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""业务系统描述信息
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def TraceDuration(self):
        r"""Trace 数据保存时长（单位：天，默认存储时长为3天）
        :rtype: int
        """
        return self._TraceDuration

    @TraceDuration.setter
    def TraceDuration(self, TraceDuration):
        self._TraceDuration = TraceDuration

    @property
    def Tags(self):
        r"""业务系统 Tag 列表
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def SpanDailyCounters(self):
        warnings.warn("parameter `SpanDailyCounters` is deprecated", DeprecationWarning) 

        r"""业务系统上报额度值，默认赋值为0表示不限制上报额度，已废弃
        :rtype: int
        """
        return self._SpanDailyCounters

    @SpanDailyCounters.setter
    def SpanDailyCounters(self, SpanDailyCounters):
        warnings.warn("parameter `SpanDailyCounters` is deprecated", DeprecationWarning) 

        self._SpanDailyCounters = SpanDailyCounters

    @property
    def PayMode(self):
        r"""业务系统的计费模式（0=按量付费，1=预付费）
        :rtype: int
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def Free(self):
        r"""是否为免费版业务系统（0=付费版；1=TSF 受限免费版；2=免费版）
        :rtype: int
        """
        return self._Free

    @Free.setter
    def Free(self, Free):
        self._Free = Free


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._TraceDuration = params.get("TraceDuration")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._SpanDailyCounters = params.get("SpanDailyCounters")
        self._PayMode = params.get("PayMode")
        self._Free = params.get("Free")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateApmInstanceResponse(AbstractModel):
    r"""CreateApmInstance返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统 ID
        :type InstanceId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""业务系统 ID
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


class CreateApmPrometheusRuleRequest(AbstractModel):
    r"""CreateApmPrometheusRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>指标匹配规则名</p>
        :type Name: str
        :param _ServiceName: <p>规则生效的应用。作用全部应用就传空字符串</p>
        :type ServiceName: str
        :param _MetricMatchType: <p>指标匹配类型：0精准匹配，1前缀匹配，2后缀匹配</p>
        :type MetricMatchType: int
        :param _MetricNameRule: <p>客户定义的命中指标名规则。</p>
        :type MetricNameRule: str
        :param _InstanceId: <p>业务系统ID</p>
        :type InstanceId: str
        :param _AppendResourceAttributes: <p>是否追加资源属性</p>
        :type AppendResourceAttributes: bool
        :param _AssociationId: 归属的关联记录 ID，0 或不传表示跟随默认关联
        :type AssociationId: int
        """
        self._Name = None
        self._ServiceName = None
        self._MetricMatchType = None
        self._MetricNameRule = None
        self._InstanceId = None
        self._AppendResourceAttributes = None
        self._AssociationId = None

    @property
    def Name(self):
        r"""<p>指标匹配规则名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ServiceName(self):
        r"""<p>规则生效的应用。作用全部应用就传空字符串</p>
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def MetricMatchType(self):
        r"""<p>指标匹配类型：0精准匹配，1前缀匹配，2后缀匹配</p>
        :rtype: int
        """
        return self._MetricMatchType

    @MetricMatchType.setter
    def MetricMatchType(self, MetricMatchType):
        self._MetricMatchType = MetricMatchType

    @property
    def MetricNameRule(self):
        r"""<p>客户定义的命中指标名规则。</p>
        :rtype: str
        """
        return self._MetricNameRule

    @MetricNameRule.setter
    def MetricNameRule(self, MetricNameRule):
        self._MetricNameRule = MetricNameRule

    @property
    def InstanceId(self):
        r"""<p>业务系统ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def AppendResourceAttributes(self):
        r"""<p>是否追加资源属性</p>
        :rtype: bool
        """
        return self._AppendResourceAttributes

    @AppendResourceAttributes.setter
    def AppendResourceAttributes(self, AppendResourceAttributes):
        self._AppendResourceAttributes = AppendResourceAttributes

    @property
    def AssociationId(self):
        r"""归属的关联记录 ID，0 或不传表示跟随默认关联
        :rtype: int
        """
        return self._AssociationId

    @AssociationId.setter
    def AssociationId(self, AssociationId):
        self._AssociationId = AssociationId


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._ServiceName = params.get("ServiceName")
        self._MetricMatchType = params.get("MetricMatchType")
        self._MetricNameRule = params.get("MetricNameRule")
        self._InstanceId = params.get("InstanceId")
        self._AppendResourceAttributes = params.get("AppendResourceAttributes")
        self._AssociationId = params.get("AssociationId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateApmPrometheusRuleResponse(AbstractModel):
    r"""CreateApmPrometheusRule返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RuleId: <p>指标匹配规则的ID</p>
        :type RuleId: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RuleId = None
        self._RequestId = None

    @property
    def RuleId(self):
        r"""<p>指标匹配规则的ID</p>
        :rtype: int
        """
        return self._RuleId

    @RuleId.setter
    def RuleId(self, RuleId):
        self._RuleId = RuleId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RuleId = params.get("RuleId")
        self._RequestId = params.get("RequestId")


class CreateApmSampleConfigRequest(AbstractModel):
    r"""CreateApmSampleConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统ID
        :type InstanceId: str
        :param _SampleRate: 采样率
        :type SampleRate: int
        :param _ServiceName: 应用名
        :type ServiceName: str
        :param _SampleName: 采样规则名
        :type SampleName: str
        :param _Tags: 采样Tags
        :type Tags: list of APMKVItem
        :param _OperationName: 接口名
        :type OperationName: str
        :param _OperationType: 0=精确匹配（默认）；1=前缀匹配；2=后缀匹配
        :type OperationType: int
        """
        self._InstanceId = None
        self._SampleRate = None
        self._ServiceName = None
        self._SampleName = None
        self._Tags = None
        self._OperationName = None
        self._OperationType = None

    @property
    def InstanceId(self):
        r"""业务系统ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def SampleRate(self):
        r"""采样率
        :rtype: int
        """
        return self._SampleRate

    @SampleRate.setter
    def SampleRate(self, SampleRate):
        self._SampleRate = SampleRate

    @property
    def ServiceName(self):
        r"""应用名
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def SampleName(self):
        r"""采样规则名
        :rtype: str
        """
        return self._SampleName

    @SampleName.setter
    def SampleName(self, SampleName):
        self._SampleName = SampleName

    @property
    def Tags(self):
        r"""采样Tags
        :rtype: list of APMKVItem
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def OperationName(self):
        r"""接口名
        :rtype: str
        """
        return self._OperationName

    @OperationName.setter
    def OperationName(self, OperationName):
        self._OperationName = OperationName

    @property
    def OperationType(self):
        r"""0=精确匹配（默认）；1=前缀匹配；2=后缀匹配
        :rtype: int
        """
        return self._OperationType

    @OperationType.setter
    def OperationType(self, OperationType):
        self._OperationType = OperationType


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._SampleRate = params.get("SampleRate")
        self._ServiceName = params.get("ServiceName")
        self._SampleName = params.get("SampleName")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = APMKVItem()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._OperationName = params.get("OperationName")
        self._OperationType = params.get("OperationType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateApmSampleConfigResponse(AbstractModel):
    r"""CreateApmSampleConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApmSampleConfig: 采样配置参数
        :type ApmSampleConfig: :class:`tencentcloud.apm.v20210622.models.ApmSampleConfig`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApmSampleConfig = None
        self._RequestId = None

    @property
    def ApmSampleConfig(self):
        r"""采样配置参数
        :rtype: :class:`tencentcloud.apm.v20210622.models.ApmSampleConfig`
        """
        return self._ApmSampleConfig

    @ApmSampleConfig.setter
    def ApmSampleConfig(self, ApmSampleConfig):
        self._ApmSampleConfig = ApmSampleConfig

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApmSampleConfig") is not None:
            self._ApmSampleConfig = ApmSampleConfig()
            self._ApmSampleConfig._deserialize(params.get("ApmSampleConfig"))
        self._RequestId = params.get("RequestId")


class CreateProfileTaskRequest(AbstractModel):
    r"""CreateProfileTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ServiceName: 应用名称
        :type ServiceName: str
        :param _InstanceId: APM业务系统ID
        :type InstanceId: str
        :param _ServiceInstance: 应用实例（在线）
        :type ServiceInstance: str
        :param _Event: 事件类型（cpu、alloc）
        :type Event: str
        :param _Duration: 任务持续时长(单位：毫秒)，范围限制在5~180秒
        :type Duration: int
        :param _AllTimes: 执行次数，范围限制在1~100次
        :type AllTimes: int
        :param _StartTime: 开始时间戳，0代表从当前开始(单位：秒)
        :type StartTime: int
        :param _TaskInterval: 任务执行间隔(单位：毫秒)，范围限制在10~600秒，不可小于1.5倍的Duration
        :type TaskInterval: int
        """
        self._ServiceName = None
        self._InstanceId = None
        self._ServiceInstance = None
        self._Event = None
        self._Duration = None
        self._AllTimes = None
        self._StartTime = None
        self._TaskInterval = None

    @property
    def ServiceName(self):
        r"""应用名称
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def InstanceId(self):
        r"""APM业务系统ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def ServiceInstance(self):
        r"""应用实例（在线）
        :rtype: str
        """
        return self._ServiceInstance

    @ServiceInstance.setter
    def ServiceInstance(self, ServiceInstance):
        self._ServiceInstance = ServiceInstance

    @property
    def Event(self):
        r"""事件类型（cpu、alloc）
        :rtype: str
        """
        return self._Event

    @Event.setter
    def Event(self, Event):
        self._Event = Event

    @property
    def Duration(self):
        r"""任务持续时长(单位：毫秒)，范围限制在5~180秒
        :rtype: int
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration

    @property
    def AllTimes(self):
        r"""执行次数，范围限制在1~100次
        :rtype: int
        """
        return self._AllTimes

    @AllTimes.setter
    def AllTimes(self, AllTimes):
        self._AllTimes = AllTimes

    @property
    def StartTime(self):
        r"""开始时间戳，0代表从当前开始(单位：秒)
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def TaskInterval(self):
        r"""任务执行间隔(单位：毫秒)，范围限制在10~600秒，不可小于1.5倍的Duration
        :rtype: int
        """
        return self._TaskInterval

    @TaskInterval.setter
    def TaskInterval(self, TaskInterval):
        self._TaskInterval = TaskInterval


    def _deserialize(self, params):
        self._ServiceName = params.get("ServiceName")
        self._InstanceId = params.get("InstanceId")
        self._ServiceInstance = params.get("ServiceInstance")
        self._Event = params.get("Event")
        self._Duration = params.get("Duration")
        self._AllTimes = params.get("AllTimes")
        self._StartTime = params.get("StartTime")
        self._TaskInterval = params.get("TaskInterval")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateProfileTaskResponse(AbstractModel):
    r"""CreateProfileTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID
        :type TaskId: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""任务ID
        :rtype: int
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


class DeleteApmSampleConfigRequest(AbstractModel):
    r"""DeleteApmSampleConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统ID
        :type InstanceId: str
        :param _SampleName: 采样规则名
        :type SampleName: str
        """
        self._InstanceId = None
        self._SampleName = None

    @property
    def InstanceId(self):
        r"""业务系统ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def SampleName(self):
        r"""采样规则名
        :rtype: str
        """
        return self._SampleName

    @SampleName.setter
    def SampleName(self, SampleName):
        self._SampleName = SampleName


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._SampleName = params.get("SampleName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteApmSampleConfigResponse(AbstractModel):
    r"""DeleteApmSampleConfig返回参数结构体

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


class DescribeApmAgentRequest(AbstractModel):
    r"""DescribeApmAgent请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统 ID
        :type InstanceId: str
        :param _AgentType: 接入方式，现支持 skywalking, ot, ebpf 方式接入上报，不填默认为 ot
        :type AgentType: str
        :param _NetworkMode: 上报环境，现支持 pl (内网上报), public (外网), inner (自研 VPC )环境上报，不传默认为 public
        :type NetworkMode: str
        :param _LanguageEnvironment: 语言，现支持 java, golang, php, python, dotNet, nodejs 语言上报，不传默认为 golang
        :type LanguageEnvironment: str
        :param _ReportMethod: 上报方式，已弃用
        :type ReportMethod: str
        """
        self._InstanceId = None
        self._AgentType = None
        self._NetworkMode = None
        self._LanguageEnvironment = None
        self._ReportMethod = None

    @property
    def InstanceId(self):
        r"""业务系统 ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def AgentType(self):
        r"""接入方式，现支持 skywalking, ot, ebpf 方式接入上报，不填默认为 ot
        :rtype: str
        """
        return self._AgentType

    @AgentType.setter
    def AgentType(self, AgentType):
        self._AgentType = AgentType

    @property
    def NetworkMode(self):
        r"""上报环境，现支持 pl (内网上报), public (外网), inner (自研 VPC )环境上报，不传默认为 public
        :rtype: str
        """
        return self._NetworkMode

    @NetworkMode.setter
    def NetworkMode(self, NetworkMode):
        self._NetworkMode = NetworkMode

    @property
    def LanguageEnvironment(self):
        r"""语言，现支持 java, golang, php, python, dotNet, nodejs 语言上报，不传默认为 golang
        :rtype: str
        """
        return self._LanguageEnvironment

    @LanguageEnvironment.setter
    def LanguageEnvironment(self, LanguageEnvironment):
        self._LanguageEnvironment = LanguageEnvironment

    @property
    def ReportMethod(self):
        warnings.warn("parameter `ReportMethod` is deprecated", DeprecationWarning) 

        r"""上报方式，已弃用
        :rtype: str
        """
        return self._ReportMethod

    @ReportMethod.setter
    def ReportMethod(self, ReportMethod):
        warnings.warn("parameter `ReportMethod` is deprecated", DeprecationWarning) 

        self._ReportMethod = ReportMethod


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._AgentType = params.get("AgentType")
        self._NetworkMode = params.get("NetworkMode")
        self._LanguageEnvironment = params.get("LanguageEnvironment")
        self._ReportMethod = params.get("ReportMethod")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApmAgentResponse(AbstractModel):
    r"""DescribeApmAgent返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApmAgent: Agent 信息
        :type ApmAgent: :class:`tencentcloud.apm.v20210622.models.ApmAgentInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApmAgent = None
        self._RequestId = None

    @property
    def ApmAgent(self):
        r"""Agent 信息
        :rtype: :class:`tencentcloud.apm.v20210622.models.ApmAgentInfo`
        """
        return self._ApmAgent

    @ApmAgent.setter
    def ApmAgent(self, ApmAgent):
        self._ApmAgent = ApmAgent

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApmAgent") is not None:
            self._ApmAgent = ApmAgentInfo()
            self._ApmAgent._deserialize(params.get("ApmAgent"))
        self._RequestId = params.get("RequestId")


class DescribeApmAllVulCountRequest(AbstractModel):
    r"""DescribeApmAllVulCount请求参数结构体

    """

    def __init__(self):
        r"""
        :param _StartTime: 秒级时间戳
        :type StartTime: int
        :param _EndTime: 秒级时间戳
        :type EndTime: int
        """
        self._StartTime = None
        self._EndTime = None

    @property
    def StartTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime


    def _deserialize(self, params):
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApmAllVulCountResponse(AbstractModel):
    r"""DescribeApmAllVulCount返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VulnerabilityList: 包含漏洞指标以及业务系统个数	
        :type VulnerabilityList: list of ApmMetricRecord
        :param _VulnerabilityCount: 总漏洞个数
        :type VulnerabilityCount: int
        :param _ImportantVulnerabilityCount: 严重漏洞个数
        :type ImportantVulnerabilityCount: int
        :param _CriticalVulnerabilityCount: 高危漏洞个数
        :type CriticalVulnerabilityCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VulnerabilityList = None
        self._VulnerabilityCount = None
        self._ImportantVulnerabilityCount = None
        self._CriticalVulnerabilityCount = None
        self._RequestId = None

    @property
    def VulnerabilityList(self):
        r"""包含漏洞指标以及业务系统个数	
        :rtype: list of ApmMetricRecord
        """
        return self._VulnerabilityList

    @VulnerabilityList.setter
    def VulnerabilityList(self, VulnerabilityList):
        self._VulnerabilityList = VulnerabilityList

    @property
    def VulnerabilityCount(self):
        r"""总漏洞个数
        :rtype: int
        """
        return self._VulnerabilityCount

    @VulnerabilityCount.setter
    def VulnerabilityCount(self, VulnerabilityCount):
        self._VulnerabilityCount = VulnerabilityCount

    @property
    def ImportantVulnerabilityCount(self):
        r"""严重漏洞个数
        :rtype: int
        """
        return self._ImportantVulnerabilityCount

    @ImportantVulnerabilityCount.setter
    def ImportantVulnerabilityCount(self, ImportantVulnerabilityCount):
        self._ImportantVulnerabilityCount = ImportantVulnerabilityCount

    @property
    def CriticalVulnerabilityCount(self):
        r"""高危漏洞个数
        :rtype: int
        """
        return self._CriticalVulnerabilityCount

    @CriticalVulnerabilityCount.setter
    def CriticalVulnerabilityCount(self, CriticalVulnerabilityCount):
        self._CriticalVulnerabilityCount = CriticalVulnerabilityCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("VulnerabilityList") is not None:
            self._VulnerabilityList = []
            for item in params.get("VulnerabilityList"):
                obj = ApmMetricRecord()
                obj._deserialize(item)
                self._VulnerabilityList.append(obj)
        self._VulnerabilityCount = params.get("VulnerabilityCount")
        self._ImportantVulnerabilityCount = params.get("ImportantVulnerabilityCount")
        self._CriticalVulnerabilityCount = params.get("CriticalVulnerabilityCount")
        self._RequestId = params.get("RequestId")


class DescribeApmApplicationConfigRequest(AbstractModel):
    r"""DescribeApmApplicationConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 实例ID
        :type InstanceId: str
        :param _ServiceName: 服务名称
        :type ServiceName: str
        """
        self._InstanceId = None
        self._ServiceName = None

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
    def ServiceName(self):
        r"""服务名称
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._ServiceName = params.get("ServiceName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApmApplicationConfigResponse(AbstractModel):
    r"""DescribeApmApplicationConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApmAppConfig: Apm应用配置
注意：此字段可能返回 null，表示取不到有效值。
        :type ApmAppConfig: :class:`tencentcloud.apm.v20210622.models.ApmAppConfig`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApmAppConfig = None
        self._RequestId = None

    @property
    def ApmAppConfig(self):
        r"""Apm应用配置
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.ApmAppConfig`
        """
        return self._ApmAppConfig

    @ApmAppConfig.setter
    def ApmAppConfig(self, ApmAppConfig):
        self._ApmAppConfig = ApmAppConfig

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApmAppConfig") is not None:
            self._ApmAppConfig = ApmAppConfig()
            self._ApmAppConfig._deserialize(params.get("ApmAppConfig"))
        self._RequestId = params.get("RequestId")


class DescribeApmAssociationRequest(AbstractModel):
    r"""DescribeApmAssociation请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ProductName: 关联的产品名，当前只支持Prometheus
        :type ProductName: str
        :param _InstanceId: 业务系统名
        :type InstanceId: str
        """
        self._ProductName = None
        self._InstanceId = None

    @property
    def ProductName(self):
        r"""关联的产品名，当前只支持Prometheus
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def InstanceId(self):
        r"""业务系统名
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._ProductName = params.get("ProductName")
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApmAssociationResponse(AbstractModel):
    r"""DescribeApmAssociation返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApmAssociation: 关联的产品实例ID
        :type ApmAssociation: :class:`tencentcloud.apm.v20210622.models.ApmAssociation`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApmAssociation = None
        self._RequestId = None

    @property
    def ApmAssociation(self):
        r"""关联的产品实例ID
        :rtype: :class:`tencentcloud.apm.v20210622.models.ApmAssociation`
        """
        return self._ApmAssociation

    @ApmAssociation.setter
    def ApmAssociation(self, ApmAssociation):
        self._ApmAssociation = ApmAssociation

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApmAssociation") is not None:
            self._ApmAssociation = ApmAssociation()
            self._ApmAssociation._deserialize(params.get("ApmAssociation"))
        self._RequestId = params.get("RequestId")


class DescribeApmInstancesRequest(AbstractModel):
    r"""DescribeApmInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Tags: <p>Tag 列表</p>
        :type Tags: list of ApmTag
        :param _InstanceName: <p>按业务系统名过滤，支持模糊检索</p>
        :type InstanceName: str
        :param _InstanceId: <p>按业务系统 ID 过滤，支持模糊检索</p>
        :type InstanceId: str
        :param _InstanceIds: <p>按业务系统 ID 过滤</p>
        :type InstanceIds: list of str
        :param _DemoInstanceFlag: <p>是否查询官方 Demo 业务系统（0=非 Demo 业务系统，1=Demo 业务系统，默认为0）</p>
        :type DemoInstanceFlag: int
        :param _AllRegionsFlag: <p>是否查询全地域业务系统（0=不查询全地域，1=查询全地域，默认为0）</p>
        :type AllRegionsFlag: int
        :param _PageIndex: <p>页码，从1开始</p><p>单位：页</p>
        :type PageIndex: int
        :param _PageSize: <p>每页数量，默认20，最大100</p><p>单位：个</p>
        :type PageSize: int
        :param _Keyword: <p>搜索参数（OR 匹配 Name / InstanceKey）</p>
        :type Keyword: str
        :param _OrderDirection: <p>排序类型：ASC | DESC</p>
        :type OrderDirection: str
        :param _OrderBy: <p>排序字段：ServiceCount / TotalCount</p>
        :type OrderBy: str
        """
        self._Tags = None
        self._InstanceName = None
        self._InstanceId = None
        self._InstanceIds = None
        self._DemoInstanceFlag = None
        self._AllRegionsFlag = None
        self._PageIndex = None
        self._PageSize = None
        self._Keyword = None
        self._OrderDirection = None
        self._OrderBy = None

    @property
    def Tags(self):
        r"""<p>Tag 列表</p>
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def InstanceName(self):
        r"""<p>按业务系统名过滤，支持模糊检索</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def InstanceId(self):
        r"""<p>按业务系统 ID 过滤，支持模糊检索</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceIds(self):
        r"""<p>按业务系统 ID 过滤</p>
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds

    @property
    def DemoInstanceFlag(self):
        r"""<p>是否查询官方 Demo 业务系统（0=非 Demo 业务系统，1=Demo 业务系统，默认为0）</p>
        :rtype: int
        """
        return self._DemoInstanceFlag

    @DemoInstanceFlag.setter
    def DemoInstanceFlag(self, DemoInstanceFlag):
        self._DemoInstanceFlag = DemoInstanceFlag

    @property
    def AllRegionsFlag(self):
        r"""<p>是否查询全地域业务系统（0=不查询全地域，1=查询全地域，默认为0）</p>
        :rtype: int
        """
        return self._AllRegionsFlag

    @AllRegionsFlag.setter
    def AllRegionsFlag(self, AllRegionsFlag):
        self._AllRegionsFlag = AllRegionsFlag

    @property
    def PageIndex(self):
        r"""<p>页码，从1开始</p><p>单位：页</p>
        :rtype: int
        """
        return self._PageIndex

    @PageIndex.setter
    def PageIndex(self, PageIndex):
        self._PageIndex = PageIndex

    @property
    def PageSize(self):
        r"""<p>每页数量，默认20，最大100</p><p>单位：个</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Keyword(self):
        r"""<p>搜索参数（OR 匹配 Name / InstanceKey）</p>
        :rtype: str
        """
        return self._Keyword

    @Keyword.setter
    def Keyword(self, Keyword):
        self._Keyword = Keyword

    @property
    def OrderDirection(self):
        r"""<p>排序类型：ASC | DESC</p>
        :rtype: str
        """
        return self._OrderDirection

    @OrderDirection.setter
    def OrderDirection(self, OrderDirection):
        self._OrderDirection = OrderDirection

    @property
    def OrderBy(self):
        r"""<p>排序字段：ServiceCount / TotalCount</p>
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy


    def _deserialize(self, params):
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._InstanceName = params.get("InstanceName")
        self._InstanceId = params.get("InstanceId")
        self._InstanceIds = params.get("InstanceIds")
        self._DemoInstanceFlag = params.get("DemoInstanceFlag")
        self._AllRegionsFlag = params.get("AllRegionsFlag")
        self._PageIndex = params.get("PageIndex")
        self._PageSize = params.get("PageSize")
        self._Keyword = params.get("Keyword")
        self._OrderDirection = params.get("OrderDirection")
        self._OrderBy = params.get("OrderBy")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApmInstancesResponse(AbstractModel):
    r"""DescribeApmInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Instances: <p>APM 业务系统列表</p>
        :type Instances: list of ApmInstanceDetail
        :param _TotalCount: <p>总数</p><p>单位：个</p>
        :type TotalCount: int
        :param _PageIndex: <p>页码，从1开始 </p><p>单位：页</p>
        :type PageIndex: int
        :param _PageSize: <p>每页数量，默认20，最大100</p><p>单位：个</p>
        :type PageSize: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Instances = None
        self._TotalCount = None
        self._PageIndex = None
        self._PageSize = None
        self._RequestId = None

    @property
    def Instances(self):
        r"""<p>APM 业务系统列表</p>
        :rtype: list of ApmInstanceDetail
        """
        return self._Instances

    @Instances.setter
    def Instances(self, Instances):
        self._Instances = Instances

    @property
    def TotalCount(self):
        r"""<p>总数</p><p>单位：个</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def PageIndex(self):
        r"""<p>页码，从1开始 </p><p>单位：页</p>
        :rtype: int
        """
        return self._PageIndex

    @PageIndex.setter
    def PageIndex(self, PageIndex):
        self._PageIndex = PageIndex

    @property
    def PageSize(self):
        r"""<p>每页数量，默认20，最大100</p><p>单位：个</p>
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
        if params.get("Instances") is not None:
            self._Instances = []
            for item in params.get("Instances"):
                obj = ApmInstanceDetail()
                obj._deserialize(item)
                self._Instances.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._PageIndex = params.get("PageIndex")
        self._PageSize = params.get("PageSize")
        self._RequestId = params.get("RequestId")


class DescribeApmPrometheusRuleRequest(AbstractModel):
    r"""DescribeApmPrometheusRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统ID
        :type InstanceId: str
        :param _AssociationId: 按有效关联过滤，0 或不传表示不过滤
        :type AssociationId: int
        """
        self._InstanceId = None
        self._AssociationId = None

    @property
    def InstanceId(self):
        r"""业务系统ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def AssociationId(self):
        r"""按有效关联过滤，0 或不传表示不过滤
        :rtype: int
        """
        return self._AssociationId

    @AssociationId.setter
    def AssociationId(self, AssociationId):
        self._AssociationId = AssociationId


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._AssociationId = params.get("AssociationId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApmPrometheusRuleResponse(AbstractModel):
    r"""DescribeApmPrometheusRule返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApmPrometheusRules: 指标匹配规则
        :type ApmPrometheusRules: list of ApmPrometheusRules
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApmPrometheusRules = None
        self._RequestId = None

    @property
    def ApmPrometheusRules(self):
        r"""指标匹配规则
        :rtype: list of ApmPrometheusRules
        """
        return self._ApmPrometheusRules

    @ApmPrometheusRules.setter
    def ApmPrometheusRules(self, ApmPrometheusRules):
        self._ApmPrometheusRules = ApmPrometheusRules

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApmPrometheusRules") is not None:
            self._ApmPrometheusRules = []
            for item in params.get("ApmPrometheusRules"):
                obj = ApmPrometheusRules()
                obj._deserialize(item)
                self._ApmPrometheusRules.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeApmSQLInjectionDetailRequest(AbstractModel):
    r"""DescribeApmSQLInjectionDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统 ID
        :type InstanceId: str
        :param _Limit: 限制
        :type Limit: int
        :param _Offset: 偏移量
        :type Offset: int
        :param _StartTime: 秒级时间戳
        :type StartTime: int
        :param _EndTime: 秒级时间戳
        :type EndTime: int
        :param _OrderBy: 排序
        :type OrderBy: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        :param _Filters: 查询过滤条件
        :type Filters: list of Filter
        :param _GroupBy: 聚合维度
        :type GroupBy: list of str
        :param _Metrics: 指标列表
        :type Metrics: list of QueryMetricItem
        """
        self._InstanceId = None
        self._Limit = None
        self._Offset = None
        self._StartTime = None
        self._EndTime = None
        self._OrderBy = None
        self._Filters = None
        self._GroupBy = None
        self._Metrics = None

    @property
    def InstanceId(self):
        r"""业务系统 ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Limit(self):
        r"""限制
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""偏移量
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def StartTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def OrderBy(self):
        r"""排序
        :rtype: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def Filters(self):
        r"""查询过滤条件
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def GroupBy(self):
        r"""聚合维度
        :rtype: list of str
        """
        return self._GroupBy

    @GroupBy.setter
    def GroupBy(self, GroupBy):
        self._GroupBy = GroupBy

    @property
    def Metrics(self):
        r"""指标列表
        :rtype: list of QueryMetricItem
        """
        return self._Metrics

    @Metrics.setter
    def Metrics(self, Metrics):
        self._Metrics = Metrics


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("OrderBy") is not None:
            self._OrderBy = OrderBy()
            self._OrderBy._deserialize(params.get("OrderBy"))
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._GroupBy = params.get("GroupBy")
        if params.get("Metrics") is not None:
            self._Metrics = []
            for item in params.get("Metrics"):
                obj = QueryMetricItem()
                obj._deserialize(item)
                self._Metrics.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApmSQLInjectionDetailResponse(AbstractModel):
    r"""DescribeApmSQLInjectionDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Tags: SQL相关维度信息
        :type Tags: list of ApmTag
        :param _Records: 链路相关信息
        :type Records: list of ApmMetricRecord
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Tags = None
        self._Records = None
        self._RequestId = None

    @property
    def Tags(self):
        r"""SQL相关维度信息
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Records(self):
        r"""链路相关信息
        :rtype: list of ApmMetricRecord
        """
        return self._Records

    @Records.setter
    def Records(self, Records):
        self._Records = Records

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        if params.get("Records") is not None:
            self._Records = []
            for item in params.get("Records"):
                obj = ApmMetricRecord()
                obj._deserialize(item)
                self._Records.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeApmSampleConfigRequest(AbstractModel):
    r"""DescribeApmSampleConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统ID
        :type InstanceId: str
        :param _SampleName: 采样规则名
        :type SampleName: str
        """
        self._InstanceId = None
        self._SampleName = None

    @property
    def InstanceId(self):
        r"""业务系统ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def SampleName(self):
        r"""采样规则名
        :rtype: str
        """
        return self._SampleName

    @SampleName.setter
    def SampleName(self, SampleName):
        self._SampleName = SampleName


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._SampleName = params.get("SampleName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApmSampleConfigResponse(AbstractModel):
    r"""DescribeApmSampleConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApmSampleConfigs: 采样配置列表
注意：此字段可能返回 null，表示取不到有效值。
        :type ApmSampleConfigs: list of ApmSampleConfig
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApmSampleConfigs = None
        self._RequestId = None

    @property
    def ApmSampleConfigs(self):
        r"""采样配置列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ApmSampleConfig
        """
        return self._ApmSampleConfigs

    @ApmSampleConfigs.setter
    def ApmSampleConfigs(self, ApmSampleConfigs):
        self._ApmSampleConfigs = ApmSampleConfigs

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApmSampleConfigs") is not None:
            self._ApmSampleConfigs = []
            for item in params.get("ApmSampleConfigs"):
                obj = ApmSampleConfig()
                obj._deserialize(item)
                self._ApmSampleConfigs.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeApmServiceMetricRequest(AbstractModel):
    r"""DescribeApmServiceMetric请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统ID
        :type InstanceId: str
        :param _ServiceName: 应用名
        :type ServiceName: str
        :param _ServiceID: 应用ID
        :type ServiceID: str
        :param _StartTime: 开始时间
        :type StartTime: int
        :param _EndTime: 结束时间
        :type EndTime: int
        :param _OrderBy: 排序
        :type OrderBy: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        :param _Demo: 是否demo模式
        :type Demo: bool
        :param _ServiceStatus: 应用状态筛选，可枚举的值为：health、warning、error。如果选中多个状态用逗号隔开，例如："warning,error"
        :type ServiceStatus: str
        :param _Tags: 标签列表
        :type Tags: list of ApmTag
        :param _Page: 页码
        :type Page: int
        :param _PageSize: 页大小
        :type PageSize: int
        :param _Filters: 过滤条件
        :type Filters: list of Filter
        """
        self._InstanceId = None
        self._ServiceName = None
        self._ServiceID = None
        self._StartTime = None
        self._EndTime = None
        self._OrderBy = None
        self._Demo = None
        self._ServiceStatus = None
        self._Tags = None
        self._Page = None
        self._PageSize = None
        self._Filters = None

    @property
    def InstanceId(self):
        r"""业务系统ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def ServiceName(self):
        r"""应用名
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def ServiceID(self):
        r"""应用ID
        :rtype: str
        """
        return self._ServiceID

    @ServiceID.setter
    def ServiceID(self, ServiceID):
        self._ServiceID = ServiceID

    @property
    def StartTime(self):
        r"""开始时间
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""结束时间
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def OrderBy(self):
        r"""排序
        :rtype: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def Demo(self):
        r"""是否demo模式
        :rtype: bool
        """
        return self._Demo

    @Demo.setter
    def Demo(self, Demo):
        self._Demo = Demo

    @property
    def ServiceStatus(self):
        r"""应用状态筛选，可枚举的值为：health、warning、error。如果选中多个状态用逗号隔开，例如："warning,error"
        :rtype: str
        """
        return self._ServiceStatus

    @ServiceStatus.setter
    def ServiceStatus(self, ServiceStatus):
        self._ServiceStatus = ServiceStatus

    @property
    def Tags(self):
        r"""标签列表
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Page(self):
        r"""页码
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""页大小
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Filters(self):
        r"""过滤条件
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._ServiceName = params.get("ServiceName")
        self._ServiceID = params.get("ServiceID")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("OrderBy") is not None:
            self._OrderBy = OrderBy()
            self._OrderBy._deserialize(params.get("OrderBy"))
        self._Demo = params.get("Demo")
        self._ServiceStatus = params.get("ServiceStatus")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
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
        


class DescribeApmServiceMetricResponse(AbstractModel):
    r"""DescribeApmServiceMetric返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ServiceMetricList: 应用指标列表
        :type ServiceMetricList: list of ApmServiceMetric
        :param _TotalCount: 符合筛选条件的应用数
        :type TotalCount: int
        :param _WarningErrorCount: 警示异常应用数
        :type WarningErrorCount: int
        :param _ApplicationCount: 应用总数
        :type ApplicationCount: int
        :param _Page: 页码
        :type Page: int
        :param _PageSize: 页大小
        :type PageSize: int
        :param _ErrorCount: 异常应用数
        :type ErrorCount: int
        :param _WarningCount: 警示应用数
        :type WarningCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ServiceMetricList = None
        self._TotalCount = None
        self._WarningErrorCount = None
        self._ApplicationCount = None
        self._Page = None
        self._PageSize = None
        self._ErrorCount = None
        self._WarningCount = None
        self._RequestId = None

    @property
    def ServiceMetricList(self):
        r"""应用指标列表
        :rtype: list of ApmServiceMetric
        """
        return self._ServiceMetricList

    @ServiceMetricList.setter
    def ServiceMetricList(self, ServiceMetricList):
        self._ServiceMetricList = ServiceMetricList

    @property
    def TotalCount(self):
        r"""符合筛选条件的应用数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def WarningErrorCount(self):
        r"""警示异常应用数
        :rtype: int
        """
        return self._WarningErrorCount

    @WarningErrorCount.setter
    def WarningErrorCount(self, WarningErrorCount):
        self._WarningErrorCount = WarningErrorCount

    @property
    def ApplicationCount(self):
        r"""应用总数
        :rtype: int
        """
        return self._ApplicationCount

    @ApplicationCount.setter
    def ApplicationCount(self, ApplicationCount):
        self._ApplicationCount = ApplicationCount

    @property
    def Page(self):
        r"""页码
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""页大小
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def ErrorCount(self):
        r"""异常应用数
        :rtype: int
        """
        return self._ErrorCount

    @ErrorCount.setter
    def ErrorCount(self, ErrorCount):
        self._ErrorCount = ErrorCount

    @property
    def WarningCount(self):
        r"""警示应用数
        :rtype: int
        """
        return self._WarningCount

    @WarningCount.setter
    def WarningCount(self, WarningCount):
        self._WarningCount = WarningCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ServiceMetricList") is not None:
            self._ServiceMetricList = []
            for item in params.get("ServiceMetricList"):
                obj = ApmServiceMetric()
                obj._deserialize(item)
                self._ServiceMetricList.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._WarningErrorCount = params.get("WarningErrorCount")
        self._ApplicationCount = params.get("ApplicationCount")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._ErrorCount = params.get("ErrorCount")
        self._WarningCount = params.get("WarningCount")
        self._RequestId = params.get("RequestId")


class DescribeApmVulnerabilityCountRequest(AbstractModel):
    r"""DescribeApmVulnerabilityCount请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: APM业务系统ID
        :type InstanceId: str
        :param _ServiceName: APM应用名称
        :type ServiceName: str
        :param _StartTime: 秒级时间戳
        :type StartTime: int
        :param _EndTime: 秒级时间戳
        :type EndTime: int
        :param _Type: 查询的数据类型，攻击检测为“attack_detect”
        :type Type: str
        """
        self._InstanceId = None
        self._ServiceName = None
        self._StartTime = None
        self._EndTime = None
        self._Type = None

    @property
    def InstanceId(self):
        r"""APM业务系统ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def ServiceName(self):
        r"""APM应用名称
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def StartTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Type(self):
        r"""查询的数据类型，攻击检测为“attack_detect”
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._ServiceName = params.get("ServiceName")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeApmVulnerabilityCountResponse(AbstractModel):
    r"""DescribeApmVulnerabilityCount返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VulnerabilityList: 包含漏洞指标以及业务系统个数
        :type VulnerabilityList: list of ApmMetricRecord
        :param _VulnerabilityCount: 总漏洞个数
        :type VulnerabilityCount: int
        :param _ImportantVulnerabilityCount: 严重漏洞个数
        :type ImportantVulnerabilityCount: int
        :param _CriticalVulnerabilityCount: 高危漏洞个数
        :type CriticalVulnerabilityCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VulnerabilityList = None
        self._VulnerabilityCount = None
        self._ImportantVulnerabilityCount = None
        self._CriticalVulnerabilityCount = None
        self._RequestId = None

    @property
    def VulnerabilityList(self):
        r"""包含漏洞指标以及业务系统个数
        :rtype: list of ApmMetricRecord
        """
        return self._VulnerabilityList

    @VulnerabilityList.setter
    def VulnerabilityList(self, VulnerabilityList):
        self._VulnerabilityList = VulnerabilityList

    @property
    def VulnerabilityCount(self):
        r"""总漏洞个数
        :rtype: int
        """
        return self._VulnerabilityCount

    @VulnerabilityCount.setter
    def VulnerabilityCount(self, VulnerabilityCount):
        self._VulnerabilityCount = VulnerabilityCount

    @property
    def ImportantVulnerabilityCount(self):
        r"""严重漏洞个数
        :rtype: int
        """
        return self._ImportantVulnerabilityCount

    @ImportantVulnerabilityCount.setter
    def ImportantVulnerabilityCount(self, ImportantVulnerabilityCount):
        self._ImportantVulnerabilityCount = ImportantVulnerabilityCount

    @property
    def CriticalVulnerabilityCount(self):
        r"""高危漏洞个数
        :rtype: int
        """
        return self._CriticalVulnerabilityCount

    @CriticalVulnerabilityCount.setter
    def CriticalVulnerabilityCount(self, CriticalVulnerabilityCount):
        self._CriticalVulnerabilityCount = CriticalVulnerabilityCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("VulnerabilityList") is not None:
            self._VulnerabilityList = []
            for item in params.get("VulnerabilityList"):
                obj = ApmMetricRecord()
                obj._deserialize(item)
                self._VulnerabilityList.append(obj)
        self._VulnerabilityCount = params.get("VulnerabilityCount")
        self._ImportantVulnerabilityCount = params.get("ImportantVulnerabilityCount")
        self._CriticalVulnerabilityCount = params.get("CriticalVulnerabilityCount")
        self._RequestId = params.get("RequestId")


class DescribeApmVulnerabilityDetailRequest(AbstractModel):
    r"""DescribeApmVulnerabilityDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _StartTime: 秒级时间戳
        :type StartTime: int
        :param _EndTime: 秒级时间戳
        :type EndTime: int
        :param _InstanceId: APM业务系统ID
        :type InstanceId: str
        :param _Filters: 条件过滤，必填service.name, instrumentation.name, version, vul.id
        :type Filters: list of Filter
        """
        self._StartTime = None
        self._EndTime = None
        self._InstanceId = None
        self._Filters = None

    @property
    def StartTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def InstanceId(self):
        r"""APM业务系统ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Filters(self):
        r"""条件过滤，必填service.name, instrumentation.name, version, vul.id
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._InstanceId = params.get("InstanceId")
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
        


class DescribeApmVulnerabilityDetailResponse(AbstractModel):
    r"""DescribeApmVulnerabilityDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Tags: 漏洞详情
        :type Tags: list of ApmTag
        :param _ServiceInstanceList: 漏洞相关业务系统列表
        :type ServiceInstanceList: list of ApmVulnerabilityServiceDetail
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Tags = None
        self._ServiceInstanceList = None
        self._RequestId = None

    @property
    def Tags(self):
        r"""漏洞详情
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ServiceInstanceList(self):
        r"""漏洞相关业务系统列表
        :rtype: list of ApmVulnerabilityServiceDetail
        """
        return self._ServiceInstanceList

    @ServiceInstanceList.setter
    def ServiceInstanceList(self, ServiceInstanceList):
        self._ServiceInstanceList = ServiceInstanceList

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        if params.get("ServiceInstanceList") is not None:
            self._ServiceInstanceList = []
            for item in params.get("ServiceInstanceList"):
                obj = ApmVulnerabilityServiceDetail()
                obj._deserialize(item)
                self._ServiceInstanceList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeGeneralApmApplicationConfigRequest(AbstractModel):
    r"""DescribeGeneralApmApplicationConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ServiceName: <p>应用名</p>
        :type ServiceName: str
        :param _InstanceId: <p>业务系统ID</p>
        :type InstanceId: str
        """
        self._ServiceName = None
        self._InstanceId = None

    @property
    def ServiceName(self):
        r"""<p>应用名</p>
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def InstanceId(self):
        r"""<p>业务系统ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._ServiceName = params.get("ServiceName")
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGeneralApmApplicationConfigResponse(AbstractModel):
    r"""DescribeGeneralApmApplicationConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ApmApplicationConfigView: <p>应用配置项</p>
        :type ApmApplicationConfigView: :class:`tencentcloud.apm.v20210622.models.ApmApplicationConfigView`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ApmApplicationConfigView = None
        self._RequestId = None

    @property
    def ApmApplicationConfigView(self):
        r"""<p>应用配置项</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.ApmApplicationConfigView`
        """
        return self._ApmApplicationConfigView

    @ApmApplicationConfigView.setter
    def ApmApplicationConfigView(self, ApmApplicationConfigView):
        self._ApmApplicationConfigView = ApmApplicationConfigView

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("ApmApplicationConfigView") is not None:
            self._ApmApplicationConfigView = ApmApplicationConfigView()
            self._ApmApplicationConfigView._deserialize(params.get("ApmApplicationConfigView"))
        self._RequestId = params.get("RequestId")


class DescribeGeneralMetricDataRequest(AbstractModel):
    r"""DescribeGeneralMetricData请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Metrics: 需要查询的指标名称，不可自定义输入，[详情请见。](https://cloud.tencent.com/document/product/248/101681)
        :type Metrics: list of str
        :param _InstanceId: 业务系统 ID
        :type InstanceId: str
        :param _ViewName: 视图名称，不可自定义输入。[详情请见。](https://cloud.tencent.com/document/product/248/101681)
        :type ViewName: str
        :param _Filters: 要过滤的维度信息，不同视图有对应的指标维度，[详情请见。](https://cloud.tencent.com/document/product/248/101681)
        :type Filters: list of GeneralFilter
        :param _GroupBy: 聚合维度，不同视图有对应的指标维度，[详情请见。](https://cloud.tencent.com/document/product/248/101681)
        :type GroupBy: list of str
        :param _StartTime: 起始时间的时间戳，支持查询30天内的指标数据。（单位：秒）
        :type StartTime: int
        :param _EndTime: 结束时间的时间戳，支持查询30天内的指标数据。（单位：秒）
        :type EndTime: int
        :param _Period: 是否按固定时间跨度聚合，填入1及大于1的值按1处理，不填按0处理。
- 填入0，则计算开始时间到截止时间的指标数据。
- 填入1，则会按照开始时间到截止时间的时间跨度选择聚合粒度：
 - 时间跨度 (0,12) 小时，则按一分钟粒度聚合。
 - 时间跨度 [12,48] 小时，则按五分钟粒度聚合。
 - 时间跨度 (48, +∞) 小时，则按一小时粒度聚合。
        :type Period: int
        :param _OrderBy: 对查询指标进行排序：
Key 填写云 API 指标名称，[详情请见。](https://cloud.tencent.com/document/product/248/101681)
Value 填写排序方式：     
- asc：对查询指标进行升序排序
- desc：对查询指标进行降序排序
        :type OrderBy: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        :param _PageSize: 查询指标的限制条数，目前最多展示50条数据，PageSize取值为1-50，上送PageSize则根据PageSize的值展示限制条数。
        :type PageSize: int
        """
        self._Metrics = None
        self._InstanceId = None
        self._ViewName = None
        self._Filters = None
        self._GroupBy = None
        self._StartTime = None
        self._EndTime = None
        self._Period = None
        self._OrderBy = None
        self._PageSize = None

    @property
    def Metrics(self):
        r"""需要查询的指标名称，不可自定义输入，[详情请见。](https://cloud.tencent.com/document/product/248/101681)
        :rtype: list of str
        """
        return self._Metrics

    @Metrics.setter
    def Metrics(self, Metrics):
        self._Metrics = Metrics

    @property
    def InstanceId(self):
        r"""业务系统 ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def ViewName(self):
        r"""视图名称，不可自定义输入。[详情请见。](https://cloud.tencent.com/document/product/248/101681)
        :rtype: str
        """
        return self._ViewName

    @ViewName.setter
    def ViewName(self, ViewName):
        self._ViewName = ViewName

    @property
    def Filters(self):
        r"""要过滤的维度信息，不同视图有对应的指标维度，[详情请见。](https://cloud.tencent.com/document/product/248/101681)
        :rtype: list of GeneralFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def GroupBy(self):
        r"""聚合维度，不同视图有对应的指标维度，[详情请见。](https://cloud.tencent.com/document/product/248/101681)
        :rtype: list of str
        """
        return self._GroupBy

    @GroupBy.setter
    def GroupBy(self, GroupBy):
        self._GroupBy = GroupBy

    @property
    def StartTime(self):
        r"""起始时间的时间戳，支持查询30天内的指标数据。（单位：秒）
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""结束时间的时间戳，支持查询30天内的指标数据。（单位：秒）
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Period(self):
        r"""是否按固定时间跨度聚合，填入1及大于1的值按1处理，不填按0处理。
- 填入0，则计算开始时间到截止时间的指标数据。
- 填入1，则会按照开始时间到截止时间的时间跨度选择聚合粒度：
 - 时间跨度 (0,12) 小时，则按一分钟粒度聚合。
 - 时间跨度 [12,48] 小时，则按五分钟粒度聚合。
 - 时间跨度 (48, +∞) 小时，则按一小时粒度聚合。
        :rtype: int
        """
        return self._Period

    @Period.setter
    def Period(self, Period):
        self._Period = Period

    @property
    def OrderBy(self):
        r"""对查询指标进行排序：
Key 填写云 API 指标名称，[详情请见。](https://cloud.tencent.com/document/product/248/101681)
Value 填写排序方式：     
- asc：对查询指标进行升序排序
- desc：对查询指标进行降序排序
        :rtype: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def PageSize(self):
        r"""查询指标的限制条数，目前最多展示50条数据，PageSize取值为1-50，上送PageSize则根据PageSize的值展示限制条数。
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._Metrics = params.get("Metrics")
        self._InstanceId = params.get("InstanceId")
        self._ViewName = params.get("ViewName")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = GeneralFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._GroupBy = params.get("GroupBy")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Period = params.get("Period")
        if params.get("OrderBy") is not None:
            self._OrderBy = OrderBy()
            self._OrderBy._deserialize(params.get("OrderBy"))
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGeneralMetricDataResponse(AbstractModel):
    r"""DescribeGeneralMetricData返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Records: 指标结果集
        :type Records: list of Line
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Records = None
        self._RequestId = None

    @property
    def Records(self):
        r"""指标结果集
        :rtype: list of Line
        """
        return self._Records

    @Records.setter
    def Records(self, Records):
        self._Records = Records

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Records") is not None:
            self._Records = []
            for item in params.get("Records"):
                obj = Line()
                obj._deserialize(item)
                self._Records.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeGeneralOTSpanListRequest(AbstractModel):
    r"""DescribeGeneralOTSpanList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>业务系统 ID</p>
        :type InstanceId: str
        :param _StartTime: <p>Span 查询开始时间戳（单位：秒）</p>
        :type StartTime: int
        :param _EndTime: <p>Span 查询结束时间戳（单位：秒）</p>
        :type EndTime: int
        :param _Filters: <p>通用过滤参数 支持的过滤key如service.name</p>
        :type Filters: list of Filter
        :param _OrderBy: <p>排序<br>现支持的 Key 有：</p><ul><li>startTime(开始时间)</li><li>endTime(结束时间)</li><li>duration(响应时间)</li></ul><p>现支持的 Value 有：</p><ul><li>desc(降序排序)</li><li>asc(升序排序)</li></ul>
        :type OrderBy: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        :param _BusinessName: <p>业务自身服务名，控制台用户请填写taw</p>
        :type BusinessName: str
        :param _Limit: <p>单页项目个数，默认为10000，合法取值范围为0～10000</p>
        :type Limit: int
        :param _Offset: <p>分页</p>
        :type Offset: int
        """
        self._InstanceId = None
        self._StartTime = None
        self._EndTime = None
        self._Filters = None
        self._OrderBy = None
        self._BusinessName = None
        self._Limit = None
        self._Offset = None

    @property
    def InstanceId(self):
        r"""<p>业务系统 ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StartTime(self):
        r"""<p>Span 查询开始时间戳（单位：秒）</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>Span 查询结束时间戳（单位：秒）</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Filters(self):
        r"""<p>通用过滤参数 支持的过滤key如service.name</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def OrderBy(self):
        r"""<p>排序<br>现支持的 Key 有：</p><ul><li>startTime(开始时间)</li><li>endTime(结束时间)</li><li>duration(响应时间)</li></ul><p>现支持的 Value 有：</p><ul><li>desc(降序排序)</li><li>asc(升序排序)</li></ul>
        :rtype: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def BusinessName(self):
        r"""<p>业务自身服务名，控制台用户请填写taw</p>
        :rtype: str
        """
        return self._BusinessName

    @BusinessName.setter
    def BusinessName(self, BusinessName):
        self._BusinessName = BusinessName

    @property
    def Limit(self):
        r"""<p>单页项目个数，默认为10000，合法取值范围为0～10000</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>分页</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("OrderBy") is not None:
            self._OrderBy = OrderBy()
            self._OrderBy._deserialize(params.get("OrderBy"))
        self._BusinessName = params.get("BusinessName")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGeneralOTSpanListResponse(AbstractModel):
    r"""DescribeGeneralOTSpanList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数量</p>
        :type TotalCount: int
        :param _Spans: <p>Spans字段中包含了链路数据的全部内容，由于数据经过了压缩，需要对结果进行如下三步转换，以还原始的文本。</p><ol><li>将Spans字段中的文本进行 Base64 解码，得到经过压缩后字节数组。</li><li>使用 gzip 对压缩后的字节数组进行解压，得到压缩前的字节数组。</li><li>使用 UTF-8 字符集，将压缩前的字节数组转换为文本。</li></ol>
        :type Spans: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Spans = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>总数量</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Spans(self):
        r"""<p>Spans字段中包含了链路数据的全部内容，由于数据经过了压缩，需要对结果进行如下三步转换，以还原始的文本。</p><ol><li>将Spans字段中的文本进行 Base64 解码，得到经过压缩后字节数组。</li><li>使用 gzip 对压缩后的字节数组进行解压，得到压缩前的字节数组。</li><li>使用 UTF-8 字符集，将压缩前的字节数组转换为文本。</li></ol>
        :rtype: str
        """
        return self._Spans

    @Spans.setter
    def Spans(self, Spans):
        self._Spans = Spans

    @property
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
        self._Spans = params.get("Spans")
        self._RequestId = params.get("RequestId")


class DescribeGeneralSpanListRequest(AbstractModel):
    r"""DescribeGeneralSpanList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>业务系统 ID</p>
        :type InstanceId: str
        :param _StartTime: <p>Span 查询开始时间戳（单位：秒）</p>
        :type StartTime: int
        :param _EndTime: <p>Span 查询结束时间戳（单位：秒）</p>
        :type EndTime: int
        :param _Filters: <p>通用过滤参数 支持的过滤key如service.name</p>
        :type Filters: list of Filter
        :param _OrderBy: <p>排序<br>现支持的 Key 有：</p><ul><li>startTime(开始时间)</li><li>endTime(结束时间)</li><li>duration(响应时间)</li></ul><p>现支持的 Value 有：</p><ul><li>desc(降序排序)</li><li>asc(升序排序)</li></ul>
        :type OrderBy: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        :param _BusinessName: <p>业务自身服务名，控制台用户请填写taw</p>
        :type BusinessName: str
        :param _Limit: <p>单页项目个数，默认为1000，合法取值范围为1～1000</p>
        :type Limit: int
        :param _Offset: <p>分页</p>
        :type Offset: int
        """
        self._InstanceId = None
        self._StartTime = None
        self._EndTime = None
        self._Filters = None
        self._OrderBy = None
        self._BusinessName = None
        self._Limit = None
        self._Offset = None

    @property
    def InstanceId(self):
        r"""<p>业务系统 ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StartTime(self):
        r"""<p>Span 查询开始时间戳（单位：秒）</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>Span 查询结束时间戳（单位：秒）</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Filters(self):
        r"""<p>通用过滤参数 支持的过滤key如service.name</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def OrderBy(self):
        r"""<p>排序<br>现支持的 Key 有：</p><ul><li>startTime(开始时间)</li><li>endTime(结束时间)</li><li>duration(响应时间)</li></ul><p>现支持的 Value 有：</p><ul><li>desc(降序排序)</li><li>asc(升序排序)</li></ul>
        :rtype: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def BusinessName(self):
        r"""<p>业务自身服务名，控制台用户请填写taw</p>
        :rtype: str
        """
        return self._BusinessName

    @BusinessName.setter
    def BusinessName(self, BusinessName):
        self._BusinessName = BusinessName

    @property
    def Limit(self):
        r"""<p>单页项目个数，默认为1000，合法取值范围为1～1000</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>分页</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("OrderBy") is not None:
            self._OrderBy = OrderBy()
            self._OrderBy._deserialize(params.get("OrderBy"))
        self._BusinessName = params.get("BusinessName")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGeneralSpanListResponse(AbstractModel):
    r"""DescribeGeneralSpanList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数量</p>
        :type TotalCount: int
        :param _Spans: <p>Span 分页列表</p>
        :type Spans: list of Span
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Spans = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>总数量</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Spans(self):
        r"""<p>Span 分页列表</p>
        :rtype: list of Span
        """
        return self._Spans

    @Spans.setter
    def Spans(self, Spans):
        self._Spans = Spans

    @property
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
        if params.get("Spans") is not None:
            self._Spans = []
            for item in params.get("Spans"):
                obj = Span()
                obj._deserialize(item)
                self._Spans.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeMetricRecordsRequest(AbstractModel):
    r"""DescribeMetricRecords请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>业务系统 ID</p>
        :type InstanceId: str
        :param _Metrics: <p>指标列表</p>
        :type Metrics: list of QueryMetricItem
        :param _StartTime: <p>开始时间（单位为秒）</p>
        :type StartTime: int
        :param _EndTime: <p>结束时间（单位为秒）</p>
        :type EndTime: int
        :param _GroupBy: <p>聚合维度</p>
        :type GroupBy: list of str
        :param _Filters: <p>过滤条件</p>
        :type Filters: list of Filter
        :param _OrFilters: <p>Or 过滤条件</p>
        :type OrFilters: list of Filter
        :param _OrderBy: <p>排序<br>现支持的 Key 有：</p><ul><li>startTime(开始时间)</li><li>endTime(结束时间)</li><li>duration(响应时间)</li></ul><p>现支持的 Value 有：</p><ul><li>desc(降序排序)</li><li>asc(升序排序)</li></ul>
        :type OrderBy: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        :param _BusinessName: <p>业务名称，控制台用户请填写taw。</p>
        :type BusinessName: str
        :param _Type: <p>特殊处理查询结果</p>
        :type Type: str
        :param _Limit: <p>每页大小，默认为1000，合法取值范围为0~1000</p>
        :type Limit: int
        :param _Offset: <p>分页起始点</p>
        :type Offset: int
        :param _PageIndex: <p>页码</p>
        :type PageIndex: int
        :param _PageSize: <p>页长</p>
        :type PageSize: int
        :param _ServiceID: <p>应用Id</p>
        :type ServiceID: str
        """
        self._InstanceId = None
        self._Metrics = None
        self._StartTime = None
        self._EndTime = None
        self._GroupBy = None
        self._Filters = None
        self._OrFilters = None
        self._OrderBy = None
        self._BusinessName = None
        self._Type = None
        self._Limit = None
        self._Offset = None
        self._PageIndex = None
        self._PageSize = None
        self._ServiceID = None

    @property
    def InstanceId(self):
        r"""<p>业务系统 ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Metrics(self):
        r"""<p>指标列表</p>
        :rtype: list of QueryMetricItem
        """
        return self._Metrics

    @Metrics.setter
    def Metrics(self, Metrics):
        self._Metrics = Metrics

    @property
    def StartTime(self):
        r"""<p>开始时间（单位为秒）</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间（单位为秒）</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def GroupBy(self):
        r"""<p>聚合维度</p>
        :rtype: list of str
        """
        return self._GroupBy

    @GroupBy.setter
    def GroupBy(self, GroupBy):
        self._GroupBy = GroupBy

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
    def OrFilters(self):
        r"""<p>Or 过滤条件</p>
        :rtype: list of Filter
        """
        return self._OrFilters

    @OrFilters.setter
    def OrFilters(self, OrFilters):
        self._OrFilters = OrFilters

    @property
    def OrderBy(self):
        r"""<p>排序<br>现支持的 Key 有：</p><ul><li>startTime(开始时间)</li><li>endTime(结束时间)</li><li>duration(响应时间)</li></ul><p>现支持的 Value 有：</p><ul><li>desc(降序排序)</li><li>asc(升序排序)</li></ul>
        :rtype: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def BusinessName(self):
        r"""<p>业务名称，控制台用户请填写taw。</p>
        :rtype: str
        """
        return self._BusinessName

    @BusinessName.setter
    def BusinessName(self, BusinessName):
        self._BusinessName = BusinessName

    @property
    def Type(self):
        r"""<p>特殊处理查询结果</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Limit(self):
        r"""<p>每页大小，默认为1000，合法取值范围为0~1000</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>分页起始点</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def PageIndex(self):
        r"""<p>页码</p>
        :rtype: int
        """
        return self._PageIndex

    @PageIndex.setter
    def PageIndex(self, PageIndex):
        self._PageIndex = PageIndex

    @property
    def PageSize(self):
        r"""<p>页长</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def ServiceID(self):
        r"""<p>应用Id</p>
        :rtype: str
        """
        return self._ServiceID

    @ServiceID.setter
    def ServiceID(self, ServiceID):
        self._ServiceID = ServiceID


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        if params.get("Metrics") is not None:
            self._Metrics = []
            for item in params.get("Metrics"):
                obj = QueryMetricItem()
                obj._deserialize(item)
                self._Metrics.append(obj)
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._GroupBy = params.get("GroupBy")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("OrFilters") is not None:
            self._OrFilters = []
            for item in params.get("OrFilters"):
                obj = Filter()
                obj._deserialize(item)
                self._OrFilters.append(obj)
        if params.get("OrderBy") is not None:
            self._OrderBy = OrderBy()
            self._OrderBy._deserialize(params.get("OrderBy"))
        self._BusinessName = params.get("BusinessName")
        self._Type = params.get("Type")
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        self._PageIndex = params.get("PageIndex")
        self._PageSize = params.get("PageSize")
        self._ServiceID = params.get("ServiceID")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeMetricRecordsResponse(AbstractModel):
    r"""DescribeMetricRecords返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Records: <p>指标结果集</p>
        :type Records: list of ApmMetricRecord
        :param _TotalCount: <p>查询指标结果集条数</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Records = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Records(self):
        r"""<p>指标结果集</p>
        :rtype: list of ApmMetricRecord
        """
        return self._Records

    @Records.setter
    def Records(self, Records):
        self._Records = Records

    @property
    def TotalCount(self):
        r"""<p>查询指标结果集条数</p>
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
        if params.get("Records") is not None:
            self._Records = []
            for item in params.get("Records"):
                obj = ApmMetricRecord()
                obj._deserialize(item)
                self._Records.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeOPRAllVulCountRequest(AbstractModel):
    r"""DescribeOPRAllVulCount请求参数结构体

    """

    def __init__(self):
        r"""
        :param _StartTime: 秒级时间戳
        :type StartTime: int
        :param _EndTime: 秒级时间戳
        :type EndTime: int
        """
        self._StartTime = None
        self._EndTime = None

    @property
    def StartTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""秒级时间戳
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime


    def _deserialize(self, params):
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeOPRAllVulCountResponse(AbstractModel):
    r"""DescribeOPRAllVulCount返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VulnerabilityList: 包含漏洞指标以及业务系统个数	
        :type VulnerabilityList: list of ApmMetricRecord
        :param _VulnerabilityCount: 总漏洞个数
        :type VulnerabilityCount: int
        :param _ImportantVulnerabilityCount: 严重漏洞个数
        :type ImportantVulnerabilityCount: int
        :param _CriticalVulnerabilityCount: 高危漏洞个数
        :type CriticalVulnerabilityCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VulnerabilityList = None
        self._VulnerabilityCount = None
        self._ImportantVulnerabilityCount = None
        self._CriticalVulnerabilityCount = None
        self._RequestId = None

    @property
    def VulnerabilityList(self):
        r"""包含漏洞指标以及业务系统个数	
        :rtype: list of ApmMetricRecord
        """
        return self._VulnerabilityList

    @VulnerabilityList.setter
    def VulnerabilityList(self, VulnerabilityList):
        self._VulnerabilityList = VulnerabilityList

    @property
    def VulnerabilityCount(self):
        r"""总漏洞个数
        :rtype: int
        """
        return self._VulnerabilityCount

    @VulnerabilityCount.setter
    def VulnerabilityCount(self, VulnerabilityCount):
        self._VulnerabilityCount = VulnerabilityCount

    @property
    def ImportantVulnerabilityCount(self):
        r"""严重漏洞个数
        :rtype: int
        """
        return self._ImportantVulnerabilityCount

    @ImportantVulnerabilityCount.setter
    def ImportantVulnerabilityCount(self, ImportantVulnerabilityCount):
        self._ImportantVulnerabilityCount = ImportantVulnerabilityCount

    @property
    def CriticalVulnerabilityCount(self):
        r"""高危漏洞个数
        :rtype: int
        """
        return self._CriticalVulnerabilityCount

    @CriticalVulnerabilityCount.setter
    def CriticalVulnerabilityCount(self, CriticalVulnerabilityCount):
        self._CriticalVulnerabilityCount = CriticalVulnerabilityCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("VulnerabilityList") is not None:
            self._VulnerabilityList = []
            for item in params.get("VulnerabilityList"):
                obj = ApmMetricRecord()
                obj._deserialize(item)
                self._VulnerabilityList.append(obj)
        self._VulnerabilityCount = params.get("VulnerabilityCount")
        self._ImportantVulnerabilityCount = params.get("ImportantVulnerabilityCount")
        self._CriticalVulnerabilityCount = params.get("CriticalVulnerabilityCount")
        self._RequestId = params.get("RequestId")


class DescribeRelatedServicesOnTraceRequest(AbstractModel):
    r"""DescribeRelatedServicesOnTrace请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统 ID
        :type InstanceId: str
        :param _StartTime: 查询开始时间
        :type StartTime: int
        :param _EndTime: 查询结束时间
        :type EndTime: int
        :param _ServiceName: 应用名
        :type ServiceName: str
        :param _IsServiceTopology: 是否为应用拓扑查询
        :type IsServiceTopology: bool
        """
        self._InstanceId = None
        self._StartTime = None
        self._EndTime = None
        self._ServiceName = None
        self._IsServiceTopology = None

    @property
    def InstanceId(self):
        r"""业务系统 ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StartTime(self):
        r"""查询开始时间
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""查询结束时间
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def ServiceName(self):
        r"""应用名
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def IsServiceTopology(self):
        r"""是否为应用拓扑查询
        :rtype: bool
        """
        return self._IsServiceTopology

    @IsServiceTopology.setter
    def IsServiceTopology(self, IsServiceTopology):
        self._IsServiceTopology = IsServiceTopology


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._ServiceName = params.get("ServiceName")
        self._IsServiceTopology = params.get("IsServiceTopology")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRelatedServicesOnTraceResponse(AbstractModel):
    r"""DescribeRelatedServicesOnTrace返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalTraces: 查询的总链路数
        :type TotalTraces: int
        :param _TotalServices: 查询到的应用的数量
        :type TotalServices: int
        :param _SelectedTraces: 挑选的链路数量
        :type SelectedTraces: int
        :param _ServiceRelations: 相关的服务/应用名列表
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceRelations: list of ServiceRelation
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalTraces = None
        self._TotalServices = None
        self._SelectedTraces = None
        self._ServiceRelations = None
        self._RequestId = None

    @property
    def TotalTraces(self):
        r"""查询的总链路数
        :rtype: int
        """
        return self._TotalTraces

    @TotalTraces.setter
    def TotalTraces(self, TotalTraces):
        self._TotalTraces = TotalTraces

    @property
    def TotalServices(self):
        r"""查询到的应用的数量
        :rtype: int
        """
        return self._TotalServices

    @TotalServices.setter
    def TotalServices(self, TotalServices):
        self._TotalServices = TotalServices

    @property
    def SelectedTraces(self):
        r"""挑选的链路数量
        :rtype: int
        """
        return self._SelectedTraces

    @SelectedTraces.setter
    def SelectedTraces(self, SelectedTraces):
        self._SelectedTraces = SelectedTraces

    @property
    def ServiceRelations(self):
        r"""相关的服务/应用名列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ServiceRelation
        """
        return self._ServiceRelations

    @ServiceRelations.setter
    def ServiceRelations(self, ServiceRelations):
        self._ServiceRelations = ServiceRelations

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalTraces = params.get("TotalTraces")
        self._TotalServices = params.get("TotalServices")
        self._SelectedTraces = params.get("SelectedTraces")
        if params.get("ServiceRelations") is not None:
            self._ServiceRelations = []
            for item in params.get("ServiceRelations"):
                obj = ServiceRelation()
                obj._deserialize(item)
                self._ServiceRelations.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeServiceOverviewRequest(AbstractModel):
    r"""DescribeServiceOverview请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统 ID
        :type InstanceId: str
        :param _Metrics: 指标列表
        :type Metrics: list of QueryMetricItem
        :param _StartTime: 开始时间（单位：秒）
        :type StartTime: int
        :param _EndTime: 结束时间（单位：秒）
        :type EndTime: int
        :param _GroupBy: 聚合维度
        :type GroupBy: list of str
        :param _Filters: 过滤条件
        :type Filters: list of Filter
        :param _OrderBy: 排序方式
Value 填写：
- asc：对查询指标进行升序排序
- desc：对查询指标进行降序排序
        :type OrderBy: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        :param _Limit: 每页大小
        :type Limit: int
        :param _Offset: 分页起始点
        :type Offset: int
        """
        self._InstanceId = None
        self._Metrics = None
        self._StartTime = None
        self._EndTime = None
        self._GroupBy = None
        self._Filters = None
        self._OrderBy = None
        self._Limit = None
        self._Offset = None

    @property
    def InstanceId(self):
        r"""业务系统 ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Metrics(self):
        r"""指标列表
        :rtype: list of QueryMetricItem
        """
        return self._Metrics

    @Metrics.setter
    def Metrics(self, Metrics):
        self._Metrics = Metrics

    @property
    def StartTime(self):
        r"""开始时间（单位：秒）
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""结束时间（单位：秒）
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def GroupBy(self):
        r"""聚合维度
        :rtype: list of str
        """
        return self._GroupBy

    @GroupBy.setter
    def GroupBy(self, GroupBy):
        self._GroupBy = GroupBy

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
    def OrderBy(self):
        r"""排序方式
Value 填写：
- asc：对查询指标进行升序排序
- desc：对查询指标进行降序排序
        :rtype: :class:`tencentcloud.apm.v20210622.models.OrderBy`
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def Limit(self):
        r"""每页大小
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""分页起始点
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        if params.get("Metrics") is not None:
            self._Metrics = []
            for item in params.get("Metrics"):
                obj = QueryMetricItem()
                obj._deserialize(item)
                self._Metrics.append(obj)
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._GroupBy = params.get("GroupBy")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("OrderBy") is not None:
            self._OrderBy = OrderBy()
            self._OrderBy._deserialize(params.get("OrderBy"))
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeServiceOverviewResponse(AbstractModel):
    r"""DescribeServiceOverview返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Records: 指标结果集
        :type Records: list of ApmMetricRecord
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Records = None
        self._RequestId = None

    @property
    def Records(self):
        r"""指标结果集
        :rtype: list of ApmMetricRecord
        """
        return self._Records

    @Records.setter
    def Records(self, Records):
        self._Records = Records

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Records") is not None:
            self._Records = []
            for item in params.get("Records"):
                obj = ApmMetricRecord()
                obj._deserialize(item)
                self._Records.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeSpanTreeByIDRequest(AbstractModel):
    r"""DescribeSpanTreeByID请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>业务系统 ID</p>
        :type InstanceId: str
        :param _Filters: <p>TraceID</p>
        :type Filters: list of Filter
        :param _StartTime: <p>Span查询开始时间戳（单位:秒）</p>
        :type StartTime: int
        :param _EndTime: <p>Span查询结束时间戳（单位:秒）</p>
        :type EndTime: int
        :param _IsFold: <p>代表请求的是否为完整瀑布图</p>
        :type IsFold: bool
        :param _EntrySpanSelected: <p>开启关键调用视图</p>
        :type EntrySpanSelected: bool
        :param _FocusSpanId: <p>关注的SpanId</p>
        :type FocusSpanId: str
        :param _FilterViewTagKeyList: <p>过滤视图的Tag列表</p>
        :type FilterViewTagKeyList: list of str
        :param _EnableResourceLink: <p>是否开启云资源关联</p>
        :type EnableResourceLink: bool
        :param _FilterTagKeys: <p>字符串数组，tagstag里面的key</p>
        :type FilterTagKeys: list of str
        """
        self._InstanceId = None
        self._Filters = None
        self._StartTime = None
        self._EndTime = None
        self._IsFold = None
        self._EntrySpanSelected = None
        self._FocusSpanId = None
        self._FilterViewTagKeyList = None
        self._EnableResourceLink = None
        self._FilterTagKeys = None

    @property
    def InstanceId(self):
        r"""<p>业务系统 ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Filters(self):
        r"""<p>TraceID</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def StartTime(self):
        r"""<p>Span查询开始时间戳（单位:秒）</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>Span查询结束时间戳（单位:秒）</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def IsFold(self):
        r"""<p>代表请求的是否为完整瀑布图</p>
        :rtype: bool
        """
        return self._IsFold

    @IsFold.setter
    def IsFold(self, IsFold):
        self._IsFold = IsFold

    @property
    def EntrySpanSelected(self):
        r"""<p>开启关键调用视图</p>
        :rtype: bool
        """
        return self._EntrySpanSelected

    @EntrySpanSelected.setter
    def EntrySpanSelected(self, EntrySpanSelected):
        self._EntrySpanSelected = EntrySpanSelected

    @property
    def FocusSpanId(self):
        r"""<p>关注的SpanId</p>
        :rtype: str
        """
        return self._FocusSpanId

    @FocusSpanId.setter
    def FocusSpanId(self, FocusSpanId):
        self._FocusSpanId = FocusSpanId

    @property
    def FilterViewTagKeyList(self):
        r"""<p>过滤视图的Tag列表</p>
        :rtype: list of str
        """
        return self._FilterViewTagKeyList

    @FilterViewTagKeyList.setter
    def FilterViewTagKeyList(self, FilterViewTagKeyList):
        self._FilterViewTagKeyList = FilterViewTagKeyList

    @property
    def EnableResourceLink(self):
        r"""<p>是否开启云资源关联</p>
        :rtype: bool
        """
        return self._EnableResourceLink

    @EnableResourceLink.setter
    def EnableResourceLink(self, EnableResourceLink):
        self._EnableResourceLink = EnableResourceLink

    @property
    def FilterTagKeys(self):
        r"""<p>字符串数组，tagstag里面的key</p>
        :rtype: list of str
        """
        return self._FilterTagKeys

    @FilterTagKeys.setter
    def FilterTagKeys(self, FilterTagKeys):
        self._FilterTagKeys = FilterTagKeys


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._IsFold = params.get("IsFold")
        self._EntrySpanSelected = params.get("EntrySpanSelected")
        self._FocusSpanId = params.get("FocusSpanId")
        self._FilterViewTagKeyList = params.get("FilterViewTagKeyList")
        self._EnableResourceLink = params.get("EnableResourceLink")
        self._FilterTagKeys = params.get("FilterTagKeys")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSpanTreeByIDResponse(AbstractModel):
    r"""DescribeSpanTreeByID返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SpanTreeView: <p>树形图</p>
        :type SpanTreeView: :class:`tencentcloud.apm.v20210622.models.SpanTreeView`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SpanTreeView = None
        self._RequestId = None

    @property
    def SpanTreeView(self):
        r"""<p>树形图</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.SpanTreeView`
        """
        return self._SpanTreeView

    @SpanTreeView.setter
    def SpanTreeView(self, SpanTreeView):
        self._SpanTreeView = SpanTreeView

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("SpanTreeView") is not None:
            self._SpanTreeView = SpanTreeView()
            self._SpanTreeView._deserialize(params.get("SpanTreeView"))
        self._RequestId = params.get("RequestId")


class DescribeTagValuesRequest(AbstractModel):
    r"""DescribeTagValues请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统 ID
        :type InstanceId: str
        :param _TagKey: 维度名
        :type TagKey: str
        :param _StartTime: 开始时间（单位为秒）
        :type StartTime: int
        :param _EndTime: 结束时间（单位为秒）
        :type EndTime: int
        :param _Filters: 过滤条件
        :type Filters: list of Filter
        :param _OrFilters: Or 过滤条件
        :type OrFilters: list of Filter
        :param _Type: 使用类型
        :type Type: str
        """
        self._InstanceId = None
        self._TagKey = None
        self._StartTime = None
        self._EndTime = None
        self._Filters = None
        self._OrFilters = None
        self._Type = None

    @property
    def InstanceId(self):
        r"""业务系统 ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def TagKey(self):
        r"""维度名
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def StartTime(self):
        r"""开始时间（单位为秒）
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""结束时间（单位为秒）
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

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
    def OrFilters(self):
        r"""Or 过滤条件
        :rtype: list of Filter
        """
        return self._OrFilters

    @OrFilters.setter
    def OrFilters(self, OrFilters):
        self._OrFilters = OrFilters

    @property
    def Type(self):
        r"""使用类型
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._TagKey = params.get("TagKey")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        if params.get("OrFilters") is not None:
            self._OrFilters = []
            for item in params.get("OrFilters"):
                obj = Filter()
                obj._deserialize(item)
                self._OrFilters.append(obj)
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTagValuesResponse(AbstractModel):
    r"""DescribeTagValues返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Values: 维度值列表
        :type Values: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Values = None
        self._RequestId = None

    @property
    def Values(self):
        r"""维度值列表
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Values = params.get("Values")
        self._RequestId = params.get("RequestId")


class DescribeTopologyNewRequest(AbstractModel):
    r"""DescribeTopologyNew请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>业务系统 ID</p>
        :type InstanceId: str
        :param _StartTime: <p>查询开始时间</p>
        :type StartTime: int
        :param _EndTime: <p>查询结束时间</p>
        :type EndTime: int
        :param _ServiceName: <p>应用名</p>
        :type ServiceName: str
        :param _UpLevel: <p>上游层级</p>
        :type UpLevel: int
        :param _ServiceInstance: <p>应用实例信息</p>
        :type ServiceInstance: str
        :param _DownLevel: <p>下游层级</p>
        :type DownLevel: int
        :param _View: <p>视角</p>
        :type View: str
        :param _Filters: <p>过滤器</p>
        :type Filters: list of Filter
        :param _Topic: <p>表示Topic（MQ拓扑图用）</p>
        :type Topic: str
        :param _Selectors: <p>视图筛选列表</p>
        :type Selectors: :class:`tencentcloud.apm.v20210622.models.Selectors`
        :param _Id: <p>视图ID</p>
        :type Id: str
        :param _TraceID: <p>TraceID</p>
        :type TraceID: str
        :param _IsSlowTopFive: <p>查询top5慢响应节点</p>
        :type IsSlowTopFive: bool
        :param _GetResource: <p>是否获取资源层信息</p>
        :type GetResource: bool
        :param _Tags: <p>根据应用标签过滤</p>
        :type Tags: list of ApmTag
        :param _Hidden: <p>不显示的节点类型</p>
        :type Hidden: :class:`tencentcloud.apm.v20210622.models.Selectors`
        :param _EnableResourceLink: <p>是否开启云资源关联</p>
        :type EnableResourceLink: bool
        """
        self._InstanceId = None
        self._StartTime = None
        self._EndTime = None
        self._ServiceName = None
        self._UpLevel = None
        self._ServiceInstance = None
        self._DownLevel = None
        self._View = None
        self._Filters = None
        self._Topic = None
        self._Selectors = None
        self._Id = None
        self._TraceID = None
        self._IsSlowTopFive = None
        self._GetResource = None
        self._Tags = None
        self._Hidden = None
        self._EnableResourceLink = None

    @property
    def InstanceId(self):
        r"""<p>业务系统 ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def StartTime(self):
        r"""<p>查询开始时间</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>查询结束时间</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def ServiceName(self):
        r"""<p>应用名</p>
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def UpLevel(self):
        r"""<p>上游层级</p>
        :rtype: int
        """
        return self._UpLevel

    @UpLevel.setter
    def UpLevel(self, UpLevel):
        self._UpLevel = UpLevel

    @property
    def ServiceInstance(self):
        r"""<p>应用实例信息</p>
        :rtype: str
        """
        return self._ServiceInstance

    @ServiceInstance.setter
    def ServiceInstance(self, ServiceInstance):
        self._ServiceInstance = ServiceInstance

    @property
    def DownLevel(self):
        r"""<p>下游层级</p>
        :rtype: int
        """
        return self._DownLevel

    @DownLevel.setter
    def DownLevel(self, DownLevel):
        self._DownLevel = DownLevel

    @property
    def View(self):
        r"""<p>视角</p>
        :rtype: str
        """
        return self._View

    @View.setter
    def View(self, View):
        self._View = View

    @property
    def Filters(self):
        r"""<p>过滤器</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Topic(self):
        r"""<p>表示Topic（MQ拓扑图用）</p>
        :rtype: str
        """
        return self._Topic

    @Topic.setter
    def Topic(self, Topic):
        self._Topic = Topic

    @property
    def Selectors(self):
        r"""<p>视图筛选列表</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.Selectors`
        """
        return self._Selectors

    @Selectors.setter
    def Selectors(self, Selectors):
        self._Selectors = Selectors

    @property
    def Id(self):
        r"""<p>视图ID</p>
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def TraceID(self):
        r"""<p>TraceID</p>
        :rtype: str
        """
        return self._TraceID

    @TraceID.setter
    def TraceID(self, TraceID):
        self._TraceID = TraceID

    @property
    def IsSlowTopFive(self):
        r"""<p>查询top5慢响应节点</p>
        :rtype: bool
        """
        return self._IsSlowTopFive

    @IsSlowTopFive.setter
    def IsSlowTopFive(self, IsSlowTopFive):
        self._IsSlowTopFive = IsSlowTopFive

    @property
    def GetResource(self):
        r"""<p>是否获取资源层信息</p>
        :rtype: bool
        """
        return self._GetResource

    @GetResource.setter
    def GetResource(self, GetResource):
        self._GetResource = GetResource

    @property
    def Tags(self):
        r"""<p>根据应用标签过滤</p>
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Hidden(self):
        r"""<p>不显示的节点类型</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.Selectors`
        """
        return self._Hidden

    @Hidden.setter
    def Hidden(self, Hidden):
        self._Hidden = Hidden

    @property
    def EnableResourceLink(self):
        r"""<p>是否开启云资源关联</p>
        :rtype: bool
        """
        return self._EnableResourceLink

    @EnableResourceLink.setter
    def EnableResourceLink(self, EnableResourceLink):
        self._EnableResourceLink = EnableResourceLink


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._ServiceName = params.get("ServiceName")
        self._UpLevel = params.get("UpLevel")
        self._ServiceInstance = params.get("ServiceInstance")
        self._DownLevel = params.get("DownLevel")
        self._View = params.get("View")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Topic = params.get("Topic")
        if params.get("Selectors") is not None:
            self._Selectors = Selectors()
            self._Selectors._deserialize(params.get("Selectors"))
        self._Id = params.get("Id")
        self._TraceID = params.get("TraceID")
        self._IsSlowTopFive = params.get("IsSlowTopFive")
        self._GetResource = params.get("GetResource")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        if params.get("Hidden") is not None:
            self._Hidden = Selectors()
            self._Hidden._deserialize(params.get("Hidden"))
        self._EnableResourceLink = params.get("EnableResourceLink")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTopologyNewResponse(AbstractModel):
    r"""DescribeTopologyNew返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Nodes: <p>节点集合</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Nodes: list of TopologyNode
        :param _Edges: <p>边集合</p>
        :type Edges: list of TopologyEdgeNew
        :param _TopologyModifyFlag: <p>拓扑图是否有修改</p><p>枚举值：</p><ul><li>0： 拓扑图未修改</li><li>1： 拓扑图已修改</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type TopologyModifyFlag: int
        :param _Selectors: <p>节点数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Selectors: :class:`tencentcloud.apm.v20210622.models.SelectorView`
        :param _OverviewStats: <p>节点状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OverviewStats: :class:`tencentcloud.apm.v20210622.models.OverviewStats`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Nodes = None
        self._Edges = None
        self._TopologyModifyFlag = None
        self._Selectors = None
        self._OverviewStats = None
        self._RequestId = None

    @property
    def Nodes(self):
        r"""<p>节点集合</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of TopologyNode
        """
        return self._Nodes

    @Nodes.setter
    def Nodes(self, Nodes):
        self._Nodes = Nodes

    @property
    def Edges(self):
        r"""<p>边集合</p>
        :rtype: list of TopologyEdgeNew
        """
        return self._Edges

    @Edges.setter
    def Edges(self, Edges):
        self._Edges = Edges

    @property
    def TopologyModifyFlag(self):
        r"""<p>拓扑图是否有修改</p><p>枚举值：</p><ul><li>0： 拓扑图未修改</li><li>1： 拓扑图已修改</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TopologyModifyFlag

    @TopologyModifyFlag.setter
    def TopologyModifyFlag(self, TopologyModifyFlag):
        self._TopologyModifyFlag = TopologyModifyFlag

    @property
    def Selectors(self):
        r"""<p>节点数量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.SelectorView`
        """
        return self._Selectors

    @Selectors.setter
    def Selectors(self, Selectors):
        self._Selectors = Selectors

    @property
    def OverviewStats(self):
        r"""<p>节点状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.OverviewStats`
        """
        return self._OverviewStats

    @OverviewStats.setter
    def OverviewStats(self, OverviewStats):
        self._OverviewStats = OverviewStats

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Nodes") is not None:
            self._Nodes = []
            for item in params.get("Nodes"):
                obj = TopologyNode()
                obj._deserialize(item)
                self._Nodes.append(obj)
        if params.get("Edges") is not None:
            self._Edges = []
            for item in params.get("Edges"):
                obj = TopologyEdgeNew()
                obj._deserialize(item)
                self._Edges.append(obj)
        self._TopologyModifyFlag = params.get("TopologyModifyFlag")
        if params.get("Selectors") is not None:
            self._Selectors = SelectorView()
            self._Selectors._deserialize(params.get("Selectors"))
        if params.get("OverviewStats") is not None:
            self._OverviewStats = OverviewStats()
            self._OverviewStats._deserialize(params.get("OverviewStats"))
        self._RequestId = params.get("RequestId")


class ErrorSpan(AbstractModel):
    r"""错误Span的数据项

    """

    def __init__(self):
        r"""
        :param _SpanID: <p>异常SpanId</p>
        :type SpanID: str
        :param _ErrorMessage: <p>异常信息</p>
        :type ErrorMessage: str
        """
        self._SpanID = None
        self._ErrorMessage = None

    @property
    def SpanID(self):
        r"""<p>异常SpanId</p>
        :rtype: str
        """
        return self._SpanID

    @SpanID.setter
    def SpanID(self, SpanID):
        self._SpanID = SpanID

    @property
    def ErrorMessage(self):
        r"""<p>异常信息</p>
        :rtype: str
        """
        return self._ErrorMessage

    @ErrorMessage.setter
    def ErrorMessage(self, ErrorMessage):
        self._ErrorMessage = ErrorMessage


    def _deserialize(self, params):
        self._SpanID = params.get("SpanID")
        self._ErrorMessage = params.get("ErrorMessage")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ErrorSpanConf(AbstractModel):
    r"""具体单个配置

    """

    def __init__(self):
        r"""
        :param _ErrorObjectPatterns: <p>错误类型匹配规则列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorObjectPatterns: list of str
        :param _ErrorCodes: <p>错误码匹配规则列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorCodes: list of str
        """
        self._ErrorObjectPatterns = None
        self._ErrorCodes = None

    @property
    def ErrorObjectPatterns(self):
        r"""<p>错误类型匹配规则列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._ErrorObjectPatterns

    @ErrorObjectPatterns.setter
    def ErrorObjectPatterns(self, ErrorObjectPatterns):
        self._ErrorObjectPatterns = ErrorObjectPatterns

    @property
    def ErrorCodes(self):
        r"""<p>错误码匹配规则列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._ErrorCodes

    @ErrorCodes.setter
    def ErrorCodes(self, ErrorCodes):
        self._ErrorCodes = ErrorCodes


    def _deserialize(self, params):
        self._ErrorObjectPatterns = params.get("ErrorObjectPatterns")
        self._ErrorCodes = params.get("ErrorCodes")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Filter(AbstractModel):
    r"""查询过滤参数

    """

    def __init__(self):
        r"""
        :param _Type: <p>过滤方式（=, !=, in）</p>
        :type Type: str
        :param _Key: <p>过滤维度名</p><p>详情参考实际接口字段描述</p>
        :type Key: str
        :param _Value: <p>过滤值，in过滤方式用逗号分割多个值</p>
        :type Value: str
        """
        self._Type = None
        self._Key = None
        self._Value = None

    @property
    def Type(self):
        r"""<p>过滤方式（=, !=, in）</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Key(self):
        r"""<p>过滤维度名</p><p>详情参考实际接口字段描述</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>过滤值，in过滤方式用逗号分割多个值</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GeneralFilter(AbstractModel):
    r"""查询过滤参数

    """

    def __init__(self):
        r"""
        :param _Key: 过滤维度名
        :type Key: str
        :param _Value: 过滤值
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""过滤维度名
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""过滤值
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
        


class Instrument(AbstractModel):
    r"""组件

    """

    def __init__(self):
        r"""
        :param _Name: 组件名称
        :type Name: str
        :param _Enable: 组件开关
        :type Enable: bool
        """
        self._Name = None
        self._Enable = None

    @property
    def Name(self):
        r"""组件名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Enable(self):
        r"""组件开关
        :rtype: bool
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Enable = params.get("Enable")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Line(AbstractModel):
    r"""指标曲线数据

    """

    def __init__(self):
        r"""
        :param _MetricName: 指标名
        :type MetricName: str
        :param _MetricNameCN: 指标中文名
        :type MetricNameCN: str
        :param _TimeSerial: 时间序列
        :type TimeSerial: list of int
        :param _DataSerial: 数据序列
        :type DataSerial: list of float
        :param _Tags: 维度列表
        :type Tags: list of ApmTag
        :param _MetricUnit: 指标数据单位
        :type MetricUnit: str
        """
        self._MetricName = None
        self._MetricNameCN = None
        self._TimeSerial = None
        self._DataSerial = None
        self._Tags = None
        self._MetricUnit = None

    @property
    def MetricName(self):
        r"""指标名
        :rtype: str
        """
        return self._MetricName

    @MetricName.setter
    def MetricName(self, MetricName):
        self._MetricName = MetricName

    @property
    def MetricNameCN(self):
        r"""指标中文名
        :rtype: str
        """
        return self._MetricNameCN

    @MetricNameCN.setter
    def MetricNameCN(self, MetricNameCN):
        self._MetricNameCN = MetricNameCN

    @property
    def TimeSerial(self):
        r"""时间序列
        :rtype: list of int
        """
        return self._TimeSerial

    @TimeSerial.setter
    def TimeSerial(self, TimeSerial):
        self._TimeSerial = TimeSerial

    @property
    def DataSerial(self):
        r"""数据序列
        :rtype: list of float
        """
        return self._DataSerial

    @DataSerial.setter
    def DataSerial(self, DataSerial):
        self._DataSerial = DataSerial

    @property
    def Tags(self):
        r"""维度列表
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def MetricUnit(self):
        r"""指标数据单位
        :rtype: str
        """
        return self._MetricUnit

    @MetricUnit.setter
    def MetricUnit(self, MetricUnit):
        self._MetricUnit = MetricUnit


    def _deserialize(self, params):
        self._MetricName = params.get("MetricName")
        self._MetricNameCN = params.get("MetricNameCN")
        self._TimeSerial = params.get("TimeSerial")
        self._DataSerial = params.get("DataSerial")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._MetricUnit = params.get("MetricUnit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApmApplicationConfigRequest(AbstractModel):
    r"""ModifyApmApplicationConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>业务系统 ID</p>
        :type InstanceId: str
        :param _ServiceName: <p>应用名</p>
        :type ServiceName: str
        :param _UrlConvergenceSwitch: <p>URL收敛开关,0 关 | 1 开</p>
        :type UrlConvergenceSwitch: int
        :param _UrlConvergenceThreshold: <p>URL收敛阈值</p>
        :type UrlConvergenceThreshold: int
        :param _ExceptionFilter: <p>异常过滤正则规则，逗号分隔</p>
        :type ExceptionFilter: str
        :param _UrlConvergence: <p>URL收敛正则规则，逗号分隔</p>
        :type UrlConvergence: str
        :param _ErrorCodeFilter: <p>错误码过滤，逗号分隔</p>
        :type ErrorCodeFilter: str
        :param _UrlExclude: <p>URL排除正则规则，逗号分隔</p>
        :type UrlExclude: str
        :param _IsRelatedLog: <p>日志开关 0 关 1 开</p>
        :type IsRelatedLog: int
        :param _LogRegion: <p>日志地域</p>
        :type LogRegion: str
        :param _LogTopicID: <p>日志主题ID</p>
        :type LogTopicID: str
        :param _LogSet: <p>CLS 日志集 | ES 集群ID</p>
        :type LogSet: str
        :param _LogSource: <p>日志来源 CLS | ES</p>
        :type LogSource: str
        :param _IgnoreOperationName: <p>需过滤的接口</p>
        :type IgnoreOperationName: str
        :param _EnableSnapshot: <p>是否开启线程剖析</p>
        :type EnableSnapshot: bool
        :param _SnapshotTimeout: <p>线程剖析超时阈值</p>
        :type SnapshotTimeout: int
        :param _AgentEnable: <p>是否开启agent</p>
        :type AgentEnable: bool
        :param _TraceSquash: <p>是否开启链路压缩</p>
        :type TraceSquash: bool
        :param _EventEnable: <p>是否开启应用诊断的开关</p>
        :type EventEnable: bool
        :param _InstrumentList: <p>组件列表</p>
        :type InstrumentList: list of Instrument
        :param _AgentOperationConfigView: <p>探针接口相关配置</p>
        :type AgentOperationConfigView: :class:`tencentcloud.apm.v20210622.models.AgentOperationConfigView`
        :param _EnableLogConfig: <p>是否开启应用日志配置</p>
        :type EnableLogConfig: bool
        :param _EnableDashboardConfig: <p>应用是否开启dashboard配置： false 关（与业务系统保持一致）/true 开（应用级配置）</p>
        :type EnableDashboardConfig: bool
        :param _IsRelatedDashboard: <p>是否关联dashboard： 0 关 1 开</p>
        :type IsRelatedDashboard: int
        :param _DashboardTopicID: <p>dashboard ID</p>
        :type DashboardTopicID: str
        :param _LogIndexType: <p>CLS索引类型(0=全文索引，1=键值索引)</p>
        :type LogIndexType: int
        :param _LogTraceIdKey: <p>traceId的索引key: 当CLS索引类型为键值索引时生效</p>
        :type LogTraceIdKey: str
        :param _EnableSecurityConfig: <p>是否开启应用安全配置</p>
        :type EnableSecurityConfig: bool
        :param _IsSqlInjectionAnalysis: <p>是否开启SQL注入分析</p>
        :type IsSqlInjectionAnalysis: int
        :param _IsInstrumentationVulnerabilityScan: <p>是否开启组件漏洞检测</p>
        :type IsInstrumentationVulnerabilityScan: int
        :param _IsRemoteCommandExecutionAnalysis: <p>是否开启远程命令检测</p>
        :type IsRemoteCommandExecutionAnalysis: int
        :param _IsMemoryHijackingAnalysis: <p>是否开启内存马检测</p>
        :type IsMemoryHijackingAnalysis: int
        :param _IsDeleteAnyFileAnalysis: <p>是否开启删除任意文件检测（0-关闭，1-开启）</p>
        :type IsDeleteAnyFileAnalysis: int
        :param _IsReadAnyFileAnalysis: <p>是否开启读取任意文件检测（0-关闭，1-开启）</p>
        :type IsReadAnyFileAnalysis: int
        :param _IsUploadAnyFileAnalysis: <p>是否开启上传任意文件检测（0-关闭，1-开启）</p>
        :type IsUploadAnyFileAnalysis: int
        :param _IsIncludeAnyFileAnalysis: <p>是否开启包含任意文件检测（0-关闭，1-开启）</p>
        :type IsIncludeAnyFileAnalysis: int
        :param _IsDirectoryTraversalAnalysis: <p>是否开启目录遍历检测（0-关闭，1-开启）</p>
        :type IsDirectoryTraversalAnalysis: int
        :param _IsTemplateEngineInjectionAnalysis: <p>是否开启模板引擎注入检测（0-关闭，1-开启）</p>
        :type IsTemplateEngineInjectionAnalysis: int
        :param _IsScriptEngineInjectionAnalysis: <p>是否开启脚本引擎注入检测（0-关闭，1-开启）</p>
        :type IsScriptEngineInjectionAnalysis: int
        :param _IsExpressionInjectionAnalysis: <p>是否开启表达式注入检测（0-关闭，1-开启）</p>
        :type IsExpressionInjectionAnalysis: int
        :param _IsJNDIInjectionAnalysis: <p>是否开启JNDI注入检测（0-关闭，1-开启）</p>
        :type IsJNDIInjectionAnalysis: int
        :param _IsJNIInjectionAnalysis: <p>是否开启JNI注入检测（0-关闭，1-开启）</p>
        :type IsJNIInjectionAnalysis: int
        :param _IsWebshellBackdoorAnalysis: <p>是否开启Webshell后门检测（0-关闭，1-开启）</p>
        :type IsWebshellBackdoorAnalysis: int
        :param _IsDeserializationAnalysis: <p>是否开启反序列化检测（0-关闭，1-开启）</p>
        :type IsDeserializationAnalysis: int
        :param _UrlAutoConvergenceEnable: <p>接口自动收敛开关,0 关 | 1 开</p>
        :type UrlAutoConvergenceEnable: bool
        :param _UrlLongSegmentThreshold: <p>URL长分段收敛阈值</p>
        :type UrlLongSegmentThreshold: int
        :param _UrlNumberSegmentThreshold: <p>URL数字分段收敛阈值</p>
        :type UrlNumberSegmentThreshold: int
        :param _DisableMemoryUsed: <p>探针熔断内存阈值</p>
        :type DisableMemoryUsed: int
        :param _DisableCpuUsed: <p>探针熔断CPU阈值</p>
        :type DisableCpuUsed: int
        :param _DbStatementParametersEnabled: <p>是否开启SQL参数获取</p>
        :type DbStatementParametersEnabled: bool
        :param _SlowSQLThresholds: <p>慢SQL阈值</p>
        :type SlowSQLThresholds: list of ApmTag
        :param _EnableDesensitizationRule: <p>是否开启脱敏规则</p>
        :type EnableDesensitizationRule: int
        :param _DesensitizationRule: <p>脱敏规则</p>
        :type DesensitizationRule: str
        :param _LogSpanIdKey: <p>spanId的索引key: 当CLS索引类型为键值索引时生效</p>
        :type LogSpanIdKey: str
        :param _AutoProfilingConfig: <p>自动性能剖析任务配置</p>
        :type AutoProfilingConfig: :class:`tencentcloud.apm.v20210622.models.AutoProfilingConfig`
        :param _EnableThresholdConfig: <p>阈值配置开关。true 表示使用应用级阈值；false 表示使用业务系统级阈值</p>
        :type EnableThresholdConfig: bool
        :param _ErrRateThreshold: <p>错误率阈值（%），用于判断应用健康状态为&quot;红色&quot;</p>
        :type ErrRateThreshold: int
        :param _ResponseDurationWarningThreshold: <p>响应时间预警阈值（ms），用于判断应用健康状态为&quot;黄色&quot;</p>
        :type ResponseDurationWarningThreshold: int
        :param _UseDefaultFuseConfig: <p>是否使用探针默认熔断阈值</p>
        :type UseDefaultFuseConfig: bool
        :param _EnableHeadSampler: <p>是否开启探针头采样</p><p>（受限）</p>
        :type EnableHeadSampler: bool
        :param _HeadSamplerType: <p>头采样类型</p><p>枚举值：</p><ul><li>parentbased_traceidratio： 跟随parent</li></ul><p>（受限）</p>
        :type HeadSamplerType: str
        :param _HeadSamplerArg: <p>采样率</p><p>取值范围：[0, 100]</p><p>默认值：100</p><p>（受限）</p>
        :type HeadSamplerArg: int
        :param _CrossAccountStatus: <p>是否为跨账号</p><p>枚举值：</p><ul><li>0： 否</li><li>1： 是</li></ul>
        :type CrossAccountStatus: int
        :param _CrossAccountPeerId: <p>跨账号关联ID</p>
        :type CrossAccountPeerId: str
        :param _EnableSpanStatusConfig: <p>应用级自定义 Span 状态开关</p>
        :type EnableSpanStatusConfig: bool
        :param _SpanStatusConfig: <p>自定义 Span 状态配置</p>
        :type SpanStatusConfig: :class:`tencentcloud.apm.v20210622.models.SpanStatusConfig`
        """
        self._InstanceId = None
        self._ServiceName = None
        self._UrlConvergenceSwitch = None
        self._UrlConvergenceThreshold = None
        self._ExceptionFilter = None
        self._UrlConvergence = None
        self._ErrorCodeFilter = None
        self._UrlExclude = None
        self._IsRelatedLog = None
        self._LogRegion = None
        self._LogTopicID = None
        self._LogSet = None
        self._LogSource = None
        self._IgnoreOperationName = None
        self._EnableSnapshot = None
        self._SnapshotTimeout = None
        self._AgentEnable = None
        self._TraceSquash = None
        self._EventEnable = None
        self._InstrumentList = None
        self._AgentOperationConfigView = None
        self._EnableLogConfig = None
        self._EnableDashboardConfig = None
        self._IsRelatedDashboard = None
        self._DashboardTopicID = None
        self._LogIndexType = None
        self._LogTraceIdKey = None
        self._EnableSecurityConfig = None
        self._IsSqlInjectionAnalysis = None
        self._IsInstrumentationVulnerabilityScan = None
        self._IsRemoteCommandExecutionAnalysis = None
        self._IsMemoryHijackingAnalysis = None
        self._IsDeleteAnyFileAnalysis = None
        self._IsReadAnyFileAnalysis = None
        self._IsUploadAnyFileAnalysis = None
        self._IsIncludeAnyFileAnalysis = None
        self._IsDirectoryTraversalAnalysis = None
        self._IsTemplateEngineInjectionAnalysis = None
        self._IsScriptEngineInjectionAnalysis = None
        self._IsExpressionInjectionAnalysis = None
        self._IsJNDIInjectionAnalysis = None
        self._IsJNIInjectionAnalysis = None
        self._IsWebshellBackdoorAnalysis = None
        self._IsDeserializationAnalysis = None
        self._UrlAutoConvergenceEnable = None
        self._UrlLongSegmentThreshold = None
        self._UrlNumberSegmentThreshold = None
        self._DisableMemoryUsed = None
        self._DisableCpuUsed = None
        self._DbStatementParametersEnabled = None
        self._SlowSQLThresholds = None
        self._EnableDesensitizationRule = None
        self._DesensitizationRule = None
        self._LogSpanIdKey = None
        self._AutoProfilingConfig = None
        self._EnableThresholdConfig = None
        self._ErrRateThreshold = None
        self._ResponseDurationWarningThreshold = None
        self._UseDefaultFuseConfig = None
        self._EnableHeadSampler = None
        self._HeadSamplerType = None
        self._HeadSamplerArg = None
        self._CrossAccountStatus = None
        self._CrossAccountPeerId = None
        self._EnableSpanStatusConfig = None
        self._SpanStatusConfig = None

    @property
    def InstanceId(self):
        r"""<p>业务系统 ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def ServiceName(self):
        r"""<p>应用名</p>
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def UrlConvergenceSwitch(self):
        r"""<p>URL收敛开关,0 关 | 1 开</p>
        :rtype: int
        """
        return self._UrlConvergenceSwitch

    @UrlConvergenceSwitch.setter
    def UrlConvergenceSwitch(self, UrlConvergenceSwitch):
        self._UrlConvergenceSwitch = UrlConvergenceSwitch

    @property
    def UrlConvergenceThreshold(self):
        r"""<p>URL收敛阈值</p>
        :rtype: int
        """
        return self._UrlConvergenceThreshold

    @UrlConvergenceThreshold.setter
    def UrlConvergenceThreshold(self, UrlConvergenceThreshold):
        self._UrlConvergenceThreshold = UrlConvergenceThreshold

    @property
    def ExceptionFilter(self):
        r"""<p>异常过滤正则规则，逗号分隔</p>
        :rtype: str
        """
        return self._ExceptionFilter

    @ExceptionFilter.setter
    def ExceptionFilter(self, ExceptionFilter):
        self._ExceptionFilter = ExceptionFilter

    @property
    def UrlConvergence(self):
        r"""<p>URL收敛正则规则，逗号分隔</p>
        :rtype: str
        """
        return self._UrlConvergence

    @UrlConvergence.setter
    def UrlConvergence(self, UrlConvergence):
        self._UrlConvergence = UrlConvergence

    @property
    def ErrorCodeFilter(self):
        r"""<p>错误码过滤，逗号分隔</p>
        :rtype: str
        """
        return self._ErrorCodeFilter

    @ErrorCodeFilter.setter
    def ErrorCodeFilter(self, ErrorCodeFilter):
        self._ErrorCodeFilter = ErrorCodeFilter

    @property
    def UrlExclude(self):
        r"""<p>URL排除正则规则，逗号分隔</p>
        :rtype: str
        """
        return self._UrlExclude

    @UrlExclude.setter
    def UrlExclude(self, UrlExclude):
        self._UrlExclude = UrlExclude

    @property
    def IsRelatedLog(self):
        r"""<p>日志开关 0 关 1 开</p>
        :rtype: int
        """
        return self._IsRelatedLog

    @IsRelatedLog.setter
    def IsRelatedLog(self, IsRelatedLog):
        self._IsRelatedLog = IsRelatedLog

    @property
    def LogRegion(self):
        r"""<p>日志地域</p>
        :rtype: str
        """
        return self._LogRegion

    @LogRegion.setter
    def LogRegion(self, LogRegion):
        self._LogRegion = LogRegion

    @property
    def LogTopicID(self):
        r"""<p>日志主题ID</p>
        :rtype: str
        """
        return self._LogTopicID

    @LogTopicID.setter
    def LogTopicID(self, LogTopicID):
        self._LogTopicID = LogTopicID

    @property
    def LogSet(self):
        r"""<p>CLS 日志集 | ES 集群ID</p>
        :rtype: str
        """
        return self._LogSet

    @LogSet.setter
    def LogSet(self, LogSet):
        self._LogSet = LogSet

    @property
    def LogSource(self):
        r"""<p>日志来源 CLS | ES</p>
        :rtype: str
        """
        return self._LogSource

    @LogSource.setter
    def LogSource(self, LogSource):
        self._LogSource = LogSource

    @property
    def IgnoreOperationName(self):
        r"""<p>需过滤的接口</p>
        :rtype: str
        """
        return self._IgnoreOperationName

    @IgnoreOperationName.setter
    def IgnoreOperationName(self, IgnoreOperationName):
        self._IgnoreOperationName = IgnoreOperationName

    @property
    def EnableSnapshot(self):
        r"""<p>是否开启线程剖析</p>
        :rtype: bool
        """
        return self._EnableSnapshot

    @EnableSnapshot.setter
    def EnableSnapshot(self, EnableSnapshot):
        self._EnableSnapshot = EnableSnapshot

    @property
    def SnapshotTimeout(self):
        r"""<p>线程剖析超时阈值</p>
        :rtype: int
        """
        return self._SnapshotTimeout

    @SnapshotTimeout.setter
    def SnapshotTimeout(self, SnapshotTimeout):
        self._SnapshotTimeout = SnapshotTimeout

    @property
    def AgentEnable(self):
        r"""<p>是否开启agent</p>
        :rtype: bool
        """
        return self._AgentEnable

    @AgentEnable.setter
    def AgentEnable(self, AgentEnable):
        self._AgentEnable = AgentEnable

    @property
    def TraceSquash(self):
        r"""<p>是否开启链路压缩</p>
        :rtype: bool
        """
        return self._TraceSquash

    @TraceSquash.setter
    def TraceSquash(self, TraceSquash):
        self._TraceSquash = TraceSquash

    @property
    def EventEnable(self):
        r"""<p>是否开启应用诊断的开关</p>
        :rtype: bool
        """
        return self._EventEnable

    @EventEnable.setter
    def EventEnable(self, EventEnable):
        self._EventEnable = EventEnable

    @property
    def InstrumentList(self):
        r"""<p>组件列表</p>
        :rtype: list of Instrument
        """
        return self._InstrumentList

    @InstrumentList.setter
    def InstrumentList(self, InstrumentList):
        self._InstrumentList = InstrumentList

    @property
    def AgentOperationConfigView(self):
        r"""<p>探针接口相关配置</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.AgentOperationConfigView`
        """
        return self._AgentOperationConfigView

    @AgentOperationConfigView.setter
    def AgentOperationConfigView(self, AgentOperationConfigView):
        self._AgentOperationConfigView = AgentOperationConfigView

    @property
    def EnableLogConfig(self):
        r"""<p>是否开启应用日志配置</p>
        :rtype: bool
        """
        return self._EnableLogConfig

    @EnableLogConfig.setter
    def EnableLogConfig(self, EnableLogConfig):
        self._EnableLogConfig = EnableLogConfig

    @property
    def EnableDashboardConfig(self):
        r"""<p>应用是否开启dashboard配置： false 关（与业务系统保持一致）/true 开（应用级配置）</p>
        :rtype: bool
        """
        return self._EnableDashboardConfig

    @EnableDashboardConfig.setter
    def EnableDashboardConfig(self, EnableDashboardConfig):
        self._EnableDashboardConfig = EnableDashboardConfig

    @property
    def IsRelatedDashboard(self):
        r"""<p>是否关联dashboard： 0 关 1 开</p>
        :rtype: int
        """
        return self._IsRelatedDashboard

    @IsRelatedDashboard.setter
    def IsRelatedDashboard(self, IsRelatedDashboard):
        self._IsRelatedDashboard = IsRelatedDashboard

    @property
    def DashboardTopicID(self):
        r"""<p>dashboard ID</p>
        :rtype: str
        """
        return self._DashboardTopicID

    @DashboardTopicID.setter
    def DashboardTopicID(self, DashboardTopicID):
        self._DashboardTopicID = DashboardTopicID

    @property
    def LogIndexType(self):
        r"""<p>CLS索引类型(0=全文索引，1=键值索引)</p>
        :rtype: int
        """
        return self._LogIndexType

    @LogIndexType.setter
    def LogIndexType(self, LogIndexType):
        self._LogIndexType = LogIndexType

    @property
    def LogTraceIdKey(self):
        r"""<p>traceId的索引key: 当CLS索引类型为键值索引时生效</p>
        :rtype: str
        """
        return self._LogTraceIdKey

    @LogTraceIdKey.setter
    def LogTraceIdKey(self, LogTraceIdKey):
        self._LogTraceIdKey = LogTraceIdKey

    @property
    def EnableSecurityConfig(self):
        r"""<p>是否开启应用安全配置</p>
        :rtype: bool
        """
        return self._EnableSecurityConfig

    @EnableSecurityConfig.setter
    def EnableSecurityConfig(self, EnableSecurityConfig):
        self._EnableSecurityConfig = EnableSecurityConfig

    @property
    def IsSqlInjectionAnalysis(self):
        r"""<p>是否开启SQL注入分析</p>
        :rtype: int
        """
        return self._IsSqlInjectionAnalysis

    @IsSqlInjectionAnalysis.setter
    def IsSqlInjectionAnalysis(self, IsSqlInjectionAnalysis):
        self._IsSqlInjectionAnalysis = IsSqlInjectionAnalysis

    @property
    def IsInstrumentationVulnerabilityScan(self):
        r"""<p>是否开启组件漏洞检测</p>
        :rtype: int
        """
        return self._IsInstrumentationVulnerabilityScan

    @IsInstrumentationVulnerabilityScan.setter
    def IsInstrumentationVulnerabilityScan(self, IsInstrumentationVulnerabilityScan):
        self._IsInstrumentationVulnerabilityScan = IsInstrumentationVulnerabilityScan

    @property
    def IsRemoteCommandExecutionAnalysis(self):
        r"""<p>是否开启远程命令检测</p>
        :rtype: int
        """
        return self._IsRemoteCommandExecutionAnalysis

    @IsRemoteCommandExecutionAnalysis.setter
    def IsRemoteCommandExecutionAnalysis(self, IsRemoteCommandExecutionAnalysis):
        self._IsRemoteCommandExecutionAnalysis = IsRemoteCommandExecutionAnalysis

    @property
    def IsMemoryHijackingAnalysis(self):
        r"""<p>是否开启内存马检测</p>
        :rtype: int
        """
        return self._IsMemoryHijackingAnalysis

    @IsMemoryHijackingAnalysis.setter
    def IsMemoryHijackingAnalysis(self, IsMemoryHijackingAnalysis):
        self._IsMemoryHijackingAnalysis = IsMemoryHijackingAnalysis

    @property
    def IsDeleteAnyFileAnalysis(self):
        r"""<p>是否开启删除任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsDeleteAnyFileAnalysis

    @IsDeleteAnyFileAnalysis.setter
    def IsDeleteAnyFileAnalysis(self, IsDeleteAnyFileAnalysis):
        self._IsDeleteAnyFileAnalysis = IsDeleteAnyFileAnalysis

    @property
    def IsReadAnyFileAnalysis(self):
        r"""<p>是否开启读取任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsReadAnyFileAnalysis

    @IsReadAnyFileAnalysis.setter
    def IsReadAnyFileAnalysis(self, IsReadAnyFileAnalysis):
        self._IsReadAnyFileAnalysis = IsReadAnyFileAnalysis

    @property
    def IsUploadAnyFileAnalysis(self):
        r"""<p>是否开启上传任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsUploadAnyFileAnalysis

    @IsUploadAnyFileAnalysis.setter
    def IsUploadAnyFileAnalysis(self, IsUploadAnyFileAnalysis):
        self._IsUploadAnyFileAnalysis = IsUploadAnyFileAnalysis

    @property
    def IsIncludeAnyFileAnalysis(self):
        r"""<p>是否开启包含任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsIncludeAnyFileAnalysis

    @IsIncludeAnyFileAnalysis.setter
    def IsIncludeAnyFileAnalysis(self, IsIncludeAnyFileAnalysis):
        self._IsIncludeAnyFileAnalysis = IsIncludeAnyFileAnalysis

    @property
    def IsDirectoryTraversalAnalysis(self):
        r"""<p>是否开启目录遍历检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsDirectoryTraversalAnalysis

    @IsDirectoryTraversalAnalysis.setter
    def IsDirectoryTraversalAnalysis(self, IsDirectoryTraversalAnalysis):
        self._IsDirectoryTraversalAnalysis = IsDirectoryTraversalAnalysis

    @property
    def IsTemplateEngineInjectionAnalysis(self):
        r"""<p>是否开启模板引擎注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsTemplateEngineInjectionAnalysis

    @IsTemplateEngineInjectionAnalysis.setter
    def IsTemplateEngineInjectionAnalysis(self, IsTemplateEngineInjectionAnalysis):
        self._IsTemplateEngineInjectionAnalysis = IsTemplateEngineInjectionAnalysis

    @property
    def IsScriptEngineInjectionAnalysis(self):
        r"""<p>是否开启脚本引擎注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsScriptEngineInjectionAnalysis

    @IsScriptEngineInjectionAnalysis.setter
    def IsScriptEngineInjectionAnalysis(self, IsScriptEngineInjectionAnalysis):
        self._IsScriptEngineInjectionAnalysis = IsScriptEngineInjectionAnalysis

    @property
    def IsExpressionInjectionAnalysis(self):
        r"""<p>是否开启表达式注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsExpressionInjectionAnalysis

    @IsExpressionInjectionAnalysis.setter
    def IsExpressionInjectionAnalysis(self, IsExpressionInjectionAnalysis):
        self._IsExpressionInjectionAnalysis = IsExpressionInjectionAnalysis

    @property
    def IsJNDIInjectionAnalysis(self):
        r"""<p>是否开启JNDI注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsJNDIInjectionAnalysis

    @IsJNDIInjectionAnalysis.setter
    def IsJNDIInjectionAnalysis(self, IsJNDIInjectionAnalysis):
        self._IsJNDIInjectionAnalysis = IsJNDIInjectionAnalysis

    @property
    def IsJNIInjectionAnalysis(self):
        r"""<p>是否开启JNI注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsJNIInjectionAnalysis

    @IsJNIInjectionAnalysis.setter
    def IsJNIInjectionAnalysis(self, IsJNIInjectionAnalysis):
        self._IsJNIInjectionAnalysis = IsJNIInjectionAnalysis

    @property
    def IsWebshellBackdoorAnalysis(self):
        r"""<p>是否开启Webshell后门检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsWebshellBackdoorAnalysis

    @IsWebshellBackdoorAnalysis.setter
    def IsWebshellBackdoorAnalysis(self, IsWebshellBackdoorAnalysis):
        self._IsWebshellBackdoorAnalysis = IsWebshellBackdoorAnalysis

    @property
    def IsDeserializationAnalysis(self):
        r"""<p>是否开启反序列化检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsDeserializationAnalysis

    @IsDeserializationAnalysis.setter
    def IsDeserializationAnalysis(self, IsDeserializationAnalysis):
        self._IsDeserializationAnalysis = IsDeserializationAnalysis

    @property
    def UrlAutoConvergenceEnable(self):
        r"""<p>接口自动收敛开关,0 关 | 1 开</p>
        :rtype: bool
        """
        return self._UrlAutoConvergenceEnable

    @UrlAutoConvergenceEnable.setter
    def UrlAutoConvergenceEnable(self, UrlAutoConvergenceEnable):
        self._UrlAutoConvergenceEnable = UrlAutoConvergenceEnable

    @property
    def UrlLongSegmentThreshold(self):
        r"""<p>URL长分段收敛阈值</p>
        :rtype: int
        """
        return self._UrlLongSegmentThreshold

    @UrlLongSegmentThreshold.setter
    def UrlLongSegmentThreshold(self, UrlLongSegmentThreshold):
        self._UrlLongSegmentThreshold = UrlLongSegmentThreshold

    @property
    def UrlNumberSegmentThreshold(self):
        r"""<p>URL数字分段收敛阈值</p>
        :rtype: int
        """
        return self._UrlNumberSegmentThreshold

    @UrlNumberSegmentThreshold.setter
    def UrlNumberSegmentThreshold(self, UrlNumberSegmentThreshold):
        self._UrlNumberSegmentThreshold = UrlNumberSegmentThreshold

    @property
    def DisableMemoryUsed(self):
        r"""<p>探针熔断内存阈值</p>
        :rtype: int
        """
        return self._DisableMemoryUsed

    @DisableMemoryUsed.setter
    def DisableMemoryUsed(self, DisableMemoryUsed):
        self._DisableMemoryUsed = DisableMemoryUsed

    @property
    def DisableCpuUsed(self):
        r"""<p>探针熔断CPU阈值</p>
        :rtype: int
        """
        return self._DisableCpuUsed

    @DisableCpuUsed.setter
    def DisableCpuUsed(self, DisableCpuUsed):
        self._DisableCpuUsed = DisableCpuUsed

    @property
    def DbStatementParametersEnabled(self):
        r"""<p>是否开启SQL参数获取</p>
        :rtype: bool
        """
        return self._DbStatementParametersEnabled

    @DbStatementParametersEnabled.setter
    def DbStatementParametersEnabled(self, DbStatementParametersEnabled):
        self._DbStatementParametersEnabled = DbStatementParametersEnabled

    @property
    def SlowSQLThresholds(self):
        r"""<p>慢SQL阈值</p>
        :rtype: list of ApmTag
        """
        return self._SlowSQLThresholds

    @SlowSQLThresholds.setter
    def SlowSQLThresholds(self, SlowSQLThresholds):
        self._SlowSQLThresholds = SlowSQLThresholds

    @property
    def EnableDesensitizationRule(self):
        r"""<p>是否开启脱敏规则</p>
        :rtype: int
        """
        return self._EnableDesensitizationRule

    @EnableDesensitizationRule.setter
    def EnableDesensitizationRule(self, EnableDesensitizationRule):
        self._EnableDesensitizationRule = EnableDesensitizationRule

    @property
    def DesensitizationRule(self):
        r"""<p>脱敏规则</p>
        :rtype: str
        """
        return self._DesensitizationRule

    @DesensitizationRule.setter
    def DesensitizationRule(self, DesensitizationRule):
        self._DesensitizationRule = DesensitizationRule

    @property
    def LogSpanIdKey(self):
        r"""<p>spanId的索引key: 当CLS索引类型为键值索引时生效</p>
        :rtype: str
        """
        return self._LogSpanIdKey

    @LogSpanIdKey.setter
    def LogSpanIdKey(self, LogSpanIdKey):
        self._LogSpanIdKey = LogSpanIdKey

    @property
    def AutoProfilingConfig(self):
        r"""<p>自动性能剖析任务配置</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.AutoProfilingConfig`
        """
        return self._AutoProfilingConfig

    @AutoProfilingConfig.setter
    def AutoProfilingConfig(self, AutoProfilingConfig):
        self._AutoProfilingConfig = AutoProfilingConfig

    @property
    def EnableThresholdConfig(self):
        r"""<p>阈值配置开关。true 表示使用应用级阈值；false 表示使用业务系统级阈值</p>
        :rtype: bool
        """
        return self._EnableThresholdConfig

    @EnableThresholdConfig.setter
    def EnableThresholdConfig(self, EnableThresholdConfig):
        self._EnableThresholdConfig = EnableThresholdConfig

    @property
    def ErrRateThreshold(self):
        r"""<p>错误率阈值（%），用于判断应用健康状态为&quot;红色&quot;</p>
        :rtype: int
        """
        return self._ErrRateThreshold

    @ErrRateThreshold.setter
    def ErrRateThreshold(self, ErrRateThreshold):
        self._ErrRateThreshold = ErrRateThreshold

    @property
    def ResponseDurationWarningThreshold(self):
        r"""<p>响应时间预警阈值（ms），用于判断应用健康状态为&quot;黄色&quot;</p>
        :rtype: int
        """
        return self._ResponseDurationWarningThreshold

    @ResponseDurationWarningThreshold.setter
    def ResponseDurationWarningThreshold(self, ResponseDurationWarningThreshold):
        self._ResponseDurationWarningThreshold = ResponseDurationWarningThreshold

    @property
    def UseDefaultFuseConfig(self):
        r"""<p>是否使用探针默认熔断阈值</p>
        :rtype: bool
        """
        return self._UseDefaultFuseConfig

    @UseDefaultFuseConfig.setter
    def UseDefaultFuseConfig(self, UseDefaultFuseConfig):
        self._UseDefaultFuseConfig = UseDefaultFuseConfig

    @property
    def EnableHeadSampler(self):
        r"""<p>是否开启探针头采样</p><p>（受限）</p>
        :rtype: bool
        """
        return self._EnableHeadSampler

    @EnableHeadSampler.setter
    def EnableHeadSampler(self, EnableHeadSampler):
        self._EnableHeadSampler = EnableHeadSampler

    @property
    def HeadSamplerType(self):
        r"""<p>头采样类型</p><p>枚举值：</p><ul><li>parentbased_traceidratio： 跟随parent</li></ul><p>（受限）</p>
        :rtype: str
        """
        return self._HeadSamplerType

    @HeadSamplerType.setter
    def HeadSamplerType(self, HeadSamplerType):
        self._HeadSamplerType = HeadSamplerType

    @property
    def HeadSamplerArg(self):
        r"""<p>采样率</p><p>取值范围：[0, 100]</p><p>默认值：100</p><p>（受限）</p>
        :rtype: int
        """
        return self._HeadSamplerArg

    @HeadSamplerArg.setter
    def HeadSamplerArg(self, HeadSamplerArg):
        self._HeadSamplerArg = HeadSamplerArg

    @property
    def CrossAccountStatus(self):
        r"""<p>是否为跨账号</p><p>枚举值：</p><ul><li>0： 否</li><li>1： 是</li></ul>
        :rtype: int
        """
        return self._CrossAccountStatus

    @CrossAccountStatus.setter
    def CrossAccountStatus(self, CrossAccountStatus):
        self._CrossAccountStatus = CrossAccountStatus

    @property
    def CrossAccountPeerId(self):
        r"""<p>跨账号关联ID</p>
        :rtype: str
        """
        return self._CrossAccountPeerId

    @CrossAccountPeerId.setter
    def CrossAccountPeerId(self, CrossAccountPeerId):
        self._CrossAccountPeerId = CrossAccountPeerId

    @property
    def EnableSpanStatusConfig(self):
        r"""<p>应用级自定义 Span 状态开关</p>
        :rtype: bool
        """
        return self._EnableSpanStatusConfig

    @EnableSpanStatusConfig.setter
    def EnableSpanStatusConfig(self, EnableSpanStatusConfig):
        self._EnableSpanStatusConfig = EnableSpanStatusConfig

    @property
    def SpanStatusConfig(self):
        r"""<p>自定义 Span 状态配置</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.SpanStatusConfig`
        """
        return self._SpanStatusConfig

    @SpanStatusConfig.setter
    def SpanStatusConfig(self, SpanStatusConfig):
        self._SpanStatusConfig = SpanStatusConfig


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._ServiceName = params.get("ServiceName")
        self._UrlConvergenceSwitch = params.get("UrlConvergenceSwitch")
        self._UrlConvergenceThreshold = params.get("UrlConvergenceThreshold")
        self._ExceptionFilter = params.get("ExceptionFilter")
        self._UrlConvergence = params.get("UrlConvergence")
        self._ErrorCodeFilter = params.get("ErrorCodeFilter")
        self._UrlExclude = params.get("UrlExclude")
        self._IsRelatedLog = params.get("IsRelatedLog")
        self._LogRegion = params.get("LogRegion")
        self._LogTopicID = params.get("LogTopicID")
        self._LogSet = params.get("LogSet")
        self._LogSource = params.get("LogSource")
        self._IgnoreOperationName = params.get("IgnoreOperationName")
        self._EnableSnapshot = params.get("EnableSnapshot")
        self._SnapshotTimeout = params.get("SnapshotTimeout")
        self._AgentEnable = params.get("AgentEnable")
        self._TraceSquash = params.get("TraceSquash")
        self._EventEnable = params.get("EventEnable")
        if params.get("InstrumentList") is not None:
            self._InstrumentList = []
            for item in params.get("InstrumentList"):
                obj = Instrument()
                obj._deserialize(item)
                self._InstrumentList.append(obj)
        if params.get("AgentOperationConfigView") is not None:
            self._AgentOperationConfigView = AgentOperationConfigView()
            self._AgentOperationConfigView._deserialize(params.get("AgentOperationConfigView"))
        self._EnableLogConfig = params.get("EnableLogConfig")
        self._EnableDashboardConfig = params.get("EnableDashboardConfig")
        self._IsRelatedDashboard = params.get("IsRelatedDashboard")
        self._DashboardTopicID = params.get("DashboardTopicID")
        self._LogIndexType = params.get("LogIndexType")
        self._LogTraceIdKey = params.get("LogTraceIdKey")
        self._EnableSecurityConfig = params.get("EnableSecurityConfig")
        self._IsSqlInjectionAnalysis = params.get("IsSqlInjectionAnalysis")
        self._IsInstrumentationVulnerabilityScan = params.get("IsInstrumentationVulnerabilityScan")
        self._IsRemoteCommandExecutionAnalysis = params.get("IsRemoteCommandExecutionAnalysis")
        self._IsMemoryHijackingAnalysis = params.get("IsMemoryHijackingAnalysis")
        self._IsDeleteAnyFileAnalysis = params.get("IsDeleteAnyFileAnalysis")
        self._IsReadAnyFileAnalysis = params.get("IsReadAnyFileAnalysis")
        self._IsUploadAnyFileAnalysis = params.get("IsUploadAnyFileAnalysis")
        self._IsIncludeAnyFileAnalysis = params.get("IsIncludeAnyFileAnalysis")
        self._IsDirectoryTraversalAnalysis = params.get("IsDirectoryTraversalAnalysis")
        self._IsTemplateEngineInjectionAnalysis = params.get("IsTemplateEngineInjectionAnalysis")
        self._IsScriptEngineInjectionAnalysis = params.get("IsScriptEngineInjectionAnalysis")
        self._IsExpressionInjectionAnalysis = params.get("IsExpressionInjectionAnalysis")
        self._IsJNDIInjectionAnalysis = params.get("IsJNDIInjectionAnalysis")
        self._IsJNIInjectionAnalysis = params.get("IsJNIInjectionAnalysis")
        self._IsWebshellBackdoorAnalysis = params.get("IsWebshellBackdoorAnalysis")
        self._IsDeserializationAnalysis = params.get("IsDeserializationAnalysis")
        self._UrlAutoConvergenceEnable = params.get("UrlAutoConvergenceEnable")
        self._UrlLongSegmentThreshold = params.get("UrlLongSegmentThreshold")
        self._UrlNumberSegmentThreshold = params.get("UrlNumberSegmentThreshold")
        self._DisableMemoryUsed = params.get("DisableMemoryUsed")
        self._DisableCpuUsed = params.get("DisableCpuUsed")
        self._DbStatementParametersEnabled = params.get("DbStatementParametersEnabled")
        if params.get("SlowSQLThresholds") is not None:
            self._SlowSQLThresholds = []
            for item in params.get("SlowSQLThresholds"):
                obj = ApmTag()
                obj._deserialize(item)
                self._SlowSQLThresholds.append(obj)
        self._EnableDesensitizationRule = params.get("EnableDesensitizationRule")
        self._DesensitizationRule = params.get("DesensitizationRule")
        self._LogSpanIdKey = params.get("LogSpanIdKey")
        if params.get("AutoProfilingConfig") is not None:
            self._AutoProfilingConfig = AutoProfilingConfig()
            self._AutoProfilingConfig._deserialize(params.get("AutoProfilingConfig"))
        self._EnableThresholdConfig = params.get("EnableThresholdConfig")
        self._ErrRateThreshold = params.get("ErrRateThreshold")
        self._ResponseDurationWarningThreshold = params.get("ResponseDurationWarningThreshold")
        self._UseDefaultFuseConfig = params.get("UseDefaultFuseConfig")
        self._EnableHeadSampler = params.get("EnableHeadSampler")
        self._HeadSamplerType = params.get("HeadSamplerType")
        self._HeadSamplerArg = params.get("HeadSamplerArg")
        self._CrossAccountStatus = params.get("CrossAccountStatus")
        self._CrossAccountPeerId = params.get("CrossAccountPeerId")
        self._EnableSpanStatusConfig = params.get("EnableSpanStatusConfig")
        if params.get("SpanStatusConfig") is not None:
            self._SpanStatusConfig = SpanStatusConfig()
            self._SpanStatusConfig._deserialize(params.get("SpanStatusConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApmApplicationConfigResponse(AbstractModel):
    r"""ModifyApmApplicationConfig返回参数结构体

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


class ModifyApmAssociationRequest(AbstractModel):
    r"""ModifyApmAssociation请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ProductName: <p>关联的产品名，当前只支持Prometheus、CKafka</p>
        :type ProductName: str
        :param _Status: <p>关联关系的状态：// 关联关系状态：1（启用）、2（不启用）</p>
        :type Status: int
        :param _InstanceId: <p>业务系统ID</p>
        :type InstanceId: str
        :param _PeerId: <p>关联的产品实例ID</p>
        :type PeerId: str
        :param _PeerRegion: <p>关联产品所在地域，如 TDEM 业务系统所在地域（例如 ap-shanghai）。该值写入关联记录，并决定 APM 回查该关联产品时请求的地域；为空时取公共参数 Region。ProductName 为 TDEM 时必填</p>
        :type PeerRegion: str
        :param _Topic: <p>CKafka消息主题</p>
        :type Topic: str
        :param _MetricTopic: <p>Ckafka消息主题</p>
        :type MetricTopic: str
        """
        self._ProductName = None
        self._Status = None
        self._InstanceId = None
        self._PeerId = None
        self._PeerRegion = None
        self._Topic = None
        self._MetricTopic = None

    @property
    def ProductName(self):
        r"""<p>关联的产品名，当前只支持Prometheus、CKafka</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def Status(self):
        r"""<p>关联关系的状态：// 关联关系状态：1（启用）、2（不启用）</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def InstanceId(self):
        r"""<p>业务系统ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def PeerId(self):
        r"""<p>关联的产品实例ID</p>
        :rtype: str
        """
        return self._PeerId

    @PeerId.setter
    def PeerId(self, PeerId):
        self._PeerId = PeerId

    @property
    def PeerRegion(self):
        r"""<p>关联产品所在地域，如 TDEM 业务系统所在地域（例如 ap-shanghai）。该值写入关联记录，并决定 APM 回查该关联产品时请求的地域；为空时取公共参数 Region。ProductName 为 TDEM 时必填</p>
        :rtype: str
        """
        return self._PeerRegion

    @PeerRegion.setter
    def PeerRegion(self, PeerRegion):
        self._PeerRegion = PeerRegion

    @property
    def Topic(self):
        r"""<p>CKafka消息主题</p>
        :rtype: str
        """
        return self._Topic

    @Topic.setter
    def Topic(self, Topic):
        self._Topic = Topic

    @property
    def MetricTopic(self):
        r"""<p>Ckafka消息主题</p>
        :rtype: str
        """
        return self._MetricTopic

    @MetricTopic.setter
    def MetricTopic(self, MetricTopic):
        self._MetricTopic = MetricTopic


    def _deserialize(self, params):
        self._ProductName = params.get("ProductName")
        self._Status = params.get("Status")
        self._InstanceId = params.get("InstanceId")
        self._PeerId = params.get("PeerId")
        self._PeerRegion = params.get("PeerRegion")
        self._Topic = params.get("Topic")
        self._MetricTopic = params.get("MetricTopic")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApmAssociationResponse(AbstractModel):
    r"""ModifyApmAssociation返回参数结构体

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


class ModifyApmInstanceRequest(AbstractModel):
    r"""ModifyApmInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>业务系统 ID</p>
        :type InstanceId: str
        :param _Name: <p>业务系统名</p>
        :type Name: str
        :param _Tags: <p>Tag 列表</p>
        :type Tags: list of ApmTag
        :param _Description: <p>业务系统描述</p>
        :type Description: str
        :param _TraceDuration: <p>Trace 数据保存时长（单位：天）</p>
        :type TraceDuration: int
        :param _OpenBilling: <p>是否开启计费</p>
        :type OpenBilling: bool
        :param _SpanDailyCounters: <p>业务系统上报额度</p>
        :type SpanDailyCounters: int
        :param _ErrRateThreshold: <p>错误率警示线，当应用的平均错误率超出该阈值时，系统会给出异常提示。</p>
        :type ErrRateThreshold: int
        :param _SampleRate: <p>采样率（单位：%）</p>
        :type SampleRate: int
        :param _ErrorSample: <p>是否开启错误采样（0=关, 1=开）</p>
        :type ErrorSample: int
        :param _SlowRequestSavedThreshold: <p>采样慢调用保存阈值（单位：ms）</p>
        :type SlowRequestSavedThreshold: int
        :param _IsRelatedLog: <p>是否开启日志功能（0=关, 1=开）</p>
        :type IsRelatedLog: int
        :param _LogRegion: <p>日志地域，开启日志功能后才会生效</p>
        :type LogRegion: str
        :param _LogTopicID: <p>CLS 日志主题 ID，开启日志功能后才会生效</p>
        :type LogTopicID: str
        :param _LogSet: <p>日志集，开启日志功能后才会生效</p>
        :type LogSet: str
        :param _LogSource: <p>日志源，开启日志功能后才会生效</p>
        :type LogSource: str
        :param _CustomShowTags: <p>用户自定义展示标签列表</p>
        :type CustomShowTags: list of str
        :param _PayMode: <p>修改计费模式（1为预付费，0为按量付费）</p>
        :type PayMode: int
        :param _ResponseDurationWarningThreshold: <p>响应时间警示线</p>
        :type ResponseDurationWarningThreshold: int
        :param _Free: <p>是否免费（0=付费版；1=TSF 受限免费版；2=免费版），默认0</p>
        :type Free: int
        :param _IsRelatedDashboard: <p>是否关联 Dashboard（0=关,1=开）</p>
        :type IsRelatedDashboard: int
        :param _DashboardTopicID: <p>关联的 Dashboard ID，开启关联 Dashboard 后才会生效</p>
        :type DashboardTopicID: str
        :param _IsSqlInjectionAnalysis: <p>是否开启 SQL 注入检测（0=关,1=开）</p>
        :type IsSqlInjectionAnalysis: int
        :param _IsInstrumentationVulnerabilityScan: <p>是否开启组件漏洞检测（0=关,1=开）</p>
        :type IsInstrumentationVulnerabilityScan: int
        :param _IsRemoteCommandExecutionAnalysis: <p>是否开启远程命令攻击检测</p>
        :type IsRemoteCommandExecutionAnalysis: int
        :param _IsMemoryHijackingAnalysis: <p>是否开启内存马检测</p>
        :type IsMemoryHijackingAnalysis: int
        :param _LogIndexType: <p>CLS索引类型(0=全文索引，1=键值索引)</p>
        :type LogIndexType: int
        :param _LogTraceIdKey: <p>traceId的索引key: 当CLS索引类型为键值索引时生效</p>
        :type LogTraceIdKey: str
        :param _IsDeleteAnyFileAnalysis: <p>是否开启删除任意文件检测（0-关闭，1-开启）</p>
        :type IsDeleteAnyFileAnalysis: int
        :param _IsReadAnyFileAnalysis: <p>是否开启读取任意文件检测（0-关闭，1-开启）</p>
        :type IsReadAnyFileAnalysis: int
        :param _IsUploadAnyFileAnalysis: <p>是否开启上传任意文件检测（0-关闭，1-开启）</p>
        :type IsUploadAnyFileAnalysis: int
        :param _IsIncludeAnyFileAnalysis: <p>是否开启包含任意文件检测（0-关闭，1-开启）</p>
        :type IsIncludeAnyFileAnalysis: int
        :param _IsDirectoryTraversalAnalysis: <p>是否开启目录遍历检测（0-关闭，1-开启）</p>
        :type IsDirectoryTraversalAnalysis: int
        :param _IsTemplateEngineInjectionAnalysis: <p>是否开启模板引擎注入检测（0-关闭，1-开启）</p>
        :type IsTemplateEngineInjectionAnalysis: int
        :param _IsScriptEngineInjectionAnalysis: <p>是否开启脚本引擎注入检测（0-关闭，1-开启）</p>
        :type IsScriptEngineInjectionAnalysis: int
        :param _IsExpressionInjectionAnalysis: <p>是否开启表达式注入检测（0-关闭，1-开启）</p>
        :type IsExpressionInjectionAnalysis: int
        :param _IsJNDIInjectionAnalysis: <p>是否开启JNDI注入检测（0-关闭，1-开启）</p>
        :type IsJNDIInjectionAnalysis: int
        :param _IsJNIInjectionAnalysis: <p>是否开启JNI注入检测（0-关闭，1-开启）</p>
        :type IsJNIInjectionAnalysis: int
        :param _IsWebshellBackdoorAnalysis: <p>是否开启Webshell后门检测（0-关闭，1-开启）</p>
        :type IsWebshellBackdoorAnalysis: int
        :param _IsDeserializationAnalysis: <p>是否开启反序列化检测（0-关闭，1-开启）</p>
        :type IsDeserializationAnalysis: int
        :param _UrlLongSegmentThreshold: <p>URL长分段收敛阈值</p>
        :type UrlLongSegmentThreshold: int
        :param _UrlNumberSegmentThreshold: <p>URL数字分段收敛阈值</p>
        :type UrlNumberSegmentThreshold: int
        :param _LogSpanIdKey: <p>spanId的索引key: 当CLS索引类型为键值索引时生效</p>
        :type LogSpanIdKey: str
        :param _EnableHeadSampler: <p>是否开启探针头采样</p><p>（受限）</p>
        :type EnableHeadSampler: bool
        :param _HeadSamplerType: <p>头采类型</p><p>枚举值：</p><ul><li>parentbased_traceidratio： 默认</li></ul><p>（受限）</p>
        :type HeadSamplerType: str
        :param _HeadSamplerArg: <p>头采采样率</p><p>取值范围：[0, 100]</p><p>（受限）</p>
        :type HeadSamplerArg: int
        :param _DisableAiAbility: <p>是否禁用 AI 能力</p><p>单位：无</p>
        :type DisableAiAbility: int
        :param _CrossAccountStatus: <p>是否为跨账号</p><p>枚举值：</p><ul><li>0： 否</li><li>1： 是</li></ul>
        :type CrossAccountStatus: int
        :param _CrossAccountPeerId: <p>跨账号关联ID</p>
        :type CrossAccountPeerId: str
        :param _TokenDisplayProtection: <p>是否开启Token 展示安全保护</p><p>单位：0：不开启，1：开启</p><p>默认值：0</p>
        :type TokenDisplayProtection: int
        :param _SpanStatusConfig: <p>自定义 Span 状态配置</p>
        :type SpanStatusConfig: :class:`tencentcloud.apm.v20210622.models.SpanStatusConfig`
        """
        self._InstanceId = None
        self._Name = None
        self._Tags = None
        self._Description = None
        self._TraceDuration = None
        self._OpenBilling = None
        self._SpanDailyCounters = None
        self._ErrRateThreshold = None
        self._SampleRate = None
        self._ErrorSample = None
        self._SlowRequestSavedThreshold = None
        self._IsRelatedLog = None
        self._LogRegion = None
        self._LogTopicID = None
        self._LogSet = None
        self._LogSource = None
        self._CustomShowTags = None
        self._PayMode = None
        self._ResponseDurationWarningThreshold = None
        self._Free = None
        self._IsRelatedDashboard = None
        self._DashboardTopicID = None
        self._IsSqlInjectionAnalysis = None
        self._IsInstrumentationVulnerabilityScan = None
        self._IsRemoteCommandExecutionAnalysis = None
        self._IsMemoryHijackingAnalysis = None
        self._LogIndexType = None
        self._LogTraceIdKey = None
        self._IsDeleteAnyFileAnalysis = None
        self._IsReadAnyFileAnalysis = None
        self._IsUploadAnyFileAnalysis = None
        self._IsIncludeAnyFileAnalysis = None
        self._IsDirectoryTraversalAnalysis = None
        self._IsTemplateEngineInjectionAnalysis = None
        self._IsScriptEngineInjectionAnalysis = None
        self._IsExpressionInjectionAnalysis = None
        self._IsJNDIInjectionAnalysis = None
        self._IsJNIInjectionAnalysis = None
        self._IsWebshellBackdoorAnalysis = None
        self._IsDeserializationAnalysis = None
        self._UrlLongSegmentThreshold = None
        self._UrlNumberSegmentThreshold = None
        self._LogSpanIdKey = None
        self._EnableHeadSampler = None
        self._HeadSamplerType = None
        self._HeadSamplerArg = None
        self._DisableAiAbility = None
        self._CrossAccountStatus = None
        self._CrossAccountPeerId = None
        self._TokenDisplayProtection = None
        self._SpanStatusConfig = None

    @property
    def InstanceId(self):
        r"""<p>业务系统 ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Name(self):
        r"""<p>业务系统名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Tags(self):
        r"""<p>Tag 列表</p>
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Description(self):
        r"""<p>业务系统描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def TraceDuration(self):
        r"""<p>Trace 数据保存时长（单位：天）</p>
        :rtype: int
        """
        return self._TraceDuration

    @TraceDuration.setter
    def TraceDuration(self, TraceDuration):
        self._TraceDuration = TraceDuration

    @property
    def OpenBilling(self):
        r"""<p>是否开启计费</p>
        :rtype: bool
        """
        return self._OpenBilling

    @OpenBilling.setter
    def OpenBilling(self, OpenBilling):
        self._OpenBilling = OpenBilling

    @property
    def SpanDailyCounters(self):
        r"""<p>业务系统上报额度</p>
        :rtype: int
        """
        return self._SpanDailyCounters

    @SpanDailyCounters.setter
    def SpanDailyCounters(self, SpanDailyCounters):
        self._SpanDailyCounters = SpanDailyCounters

    @property
    def ErrRateThreshold(self):
        r"""<p>错误率警示线，当应用的平均错误率超出该阈值时，系统会给出异常提示。</p>
        :rtype: int
        """
        return self._ErrRateThreshold

    @ErrRateThreshold.setter
    def ErrRateThreshold(self, ErrRateThreshold):
        self._ErrRateThreshold = ErrRateThreshold

    @property
    def SampleRate(self):
        r"""<p>采样率（单位：%）</p>
        :rtype: int
        """
        return self._SampleRate

    @SampleRate.setter
    def SampleRate(self, SampleRate):
        self._SampleRate = SampleRate

    @property
    def ErrorSample(self):
        r"""<p>是否开启错误采样（0=关, 1=开）</p>
        :rtype: int
        """
        return self._ErrorSample

    @ErrorSample.setter
    def ErrorSample(self, ErrorSample):
        self._ErrorSample = ErrorSample

    @property
    def SlowRequestSavedThreshold(self):
        r"""<p>采样慢调用保存阈值（单位：ms）</p>
        :rtype: int
        """
        return self._SlowRequestSavedThreshold

    @SlowRequestSavedThreshold.setter
    def SlowRequestSavedThreshold(self, SlowRequestSavedThreshold):
        self._SlowRequestSavedThreshold = SlowRequestSavedThreshold

    @property
    def IsRelatedLog(self):
        r"""<p>是否开启日志功能（0=关, 1=开）</p>
        :rtype: int
        """
        return self._IsRelatedLog

    @IsRelatedLog.setter
    def IsRelatedLog(self, IsRelatedLog):
        self._IsRelatedLog = IsRelatedLog

    @property
    def LogRegion(self):
        r"""<p>日志地域，开启日志功能后才会生效</p>
        :rtype: str
        """
        return self._LogRegion

    @LogRegion.setter
    def LogRegion(self, LogRegion):
        self._LogRegion = LogRegion

    @property
    def LogTopicID(self):
        r"""<p>CLS 日志主题 ID，开启日志功能后才会生效</p>
        :rtype: str
        """
        return self._LogTopicID

    @LogTopicID.setter
    def LogTopicID(self, LogTopicID):
        self._LogTopicID = LogTopicID

    @property
    def LogSet(self):
        r"""<p>日志集，开启日志功能后才会生效</p>
        :rtype: str
        """
        return self._LogSet

    @LogSet.setter
    def LogSet(self, LogSet):
        self._LogSet = LogSet

    @property
    def LogSource(self):
        r"""<p>日志源，开启日志功能后才会生效</p>
        :rtype: str
        """
        return self._LogSource

    @LogSource.setter
    def LogSource(self, LogSource):
        self._LogSource = LogSource

    @property
    def CustomShowTags(self):
        r"""<p>用户自定义展示标签列表</p>
        :rtype: list of str
        """
        return self._CustomShowTags

    @CustomShowTags.setter
    def CustomShowTags(self, CustomShowTags):
        self._CustomShowTags = CustomShowTags

    @property
    def PayMode(self):
        r"""<p>修改计费模式（1为预付费，0为按量付费）</p>
        :rtype: int
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def ResponseDurationWarningThreshold(self):
        r"""<p>响应时间警示线</p>
        :rtype: int
        """
        return self._ResponseDurationWarningThreshold

    @ResponseDurationWarningThreshold.setter
    def ResponseDurationWarningThreshold(self, ResponseDurationWarningThreshold):
        self._ResponseDurationWarningThreshold = ResponseDurationWarningThreshold

    @property
    def Free(self):
        r"""<p>是否免费（0=付费版；1=TSF 受限免费版；2=免费版），默认0</p>
        :rtype: int
        """
        return self._Free

    @Free.setter
    def Free(self, Free):
        self._Free = Free

    @property
    def IsRelatedDashboard(self):
        r"""<p>是否关联 Dashboard（0=关,1=开）</p>
        :rtype: int
        """
        return self._IsRelatedDashboard

    @IsRelatedDashboard.setter
    def IsRelatedDashboard(self, IsRelatedDashboard):
        self._IsRelatedDashboard = IsRelatedDashboard

    @property
    def DashboardTopicID(self):
        r"""<p>关联的 Dashboard ID，开启关联 Dashboard 后才会生效</p>
        :rtype: str
        """
        return self._DashboardTopicID

    @DashboardTopicID.setter
    def DashboardTopicID(self, DashboardTopicID):
        self._DashboardTopicID = DashboardTopicID

    @property
    def IsSqlInjectionAnalysis(self):
        r"""<p>是否开启 SQL 注入检测（0=关,1=开）</p>
        :rtype: int
        """
        return self._IsSqlInjectionAnalysis

    @IsSqlInjectionAnalysis.setter
    def IsSqlInjectionAnalysis(self, IsSqlInjectionAnalysis):
        self._IsSqlInjectionAnalysis = IsSqlInjectionAnalysis

    @property
    def IsInstrumentationVulnerabilityScan(self):
        r"""<p>是否开启组件漏洞检测（0=关,1=开）</p>
        :rtype: int
        """
        return self._IsInstrumentationVulnerabilityScan

    @IsInstrumentationVulnerabilityScan.setter
    def IsInstrumentationVulnerabilityScan(self, IsInstrumentationVulnerabilityScan):
        self._IsInstrumentationVulnerabilityScan = IsInstrumentationVulnerabilityScan

    @property
    def IsRemoteCommandExecutionAnalysis(self):
        r"""<p>是否开启远程命令攻击检测</p>
        :rtype: int
        """
        return self._IsRemoteCommandExecutionAnalysis

    @IsRemoteCommandExecutionAnalysis.setter
    def IsRemoteCommandExecutionAnalysis(self, IsRemoteCommandExecutionAnalysis):
        self._IsRemoteCommandExecutionAnalysis = IsRemoteCommandExecutionAnalysis

    @property
    def IsMemoryHijackingAnalysis(self):
        r"""<p>是否开启内存马检测</p>
        :rtype: int
        """
        return self._IsMemoryHijackingAnalysis

    @IsMemoryHijackingAnalysis.setter
    def IsMemoryHijackingAnalysis(self, IsMemoryHijackingAnalysis):
        self._IsMemoryHijackingAnalysis = IsMemoryHijackingAnalysis

    @property
    def LogIndexType(self):
        r"""<p>CLS索引类型(0=全文索引，1=键值索引)</p>
        :rtype: int
        """
        return self._LogIndexType

    @LogIndexType.setter
    def LogIndexType(self, LogIndexType):
        self._LogIndexType = LogIndexType

    @property
    def LogTraceIdKey(self):
        r"""<p>traceId的索引key: 当CLS索引类型为键值索引时生效</p>
        :rtype: str
        """
        return self._LogTraceIdKey

    @LogTraceIdKey.setter
    def LogTraceIdKey(self, LogTraceIdKey):
        self._LogTraceIdKey = LogTraceIdKey

    @property
    def IsDeleteAnyFileAnalysis(self):
        r"""<p>是否开启删除任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsDeleteAnyFileAnalysis

    @IsDeleteAnyFileAnalysis.setter
    def IsDeleteAnyFileAnalysis(self, IsDeleteAnyFileAnalysis):
        self._IsDeleteAnyFileAnalysis = IsDeleteAnyFileAnalysis

    @property
    def IsReadAnyFileAnalysis(self):
        r"""<p>是否开启读取任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsReadAnyFileAnalysis

    @IsReadAnyFileAnalysis.setter
    def IsReadAnyFileAnalysis(self, IsReadAnyFileAnalysis):
        self._IsReadAnyFileAnalysis = IsReadAnyFileAnalysis

    @property
    def IsUploadAnyFileAnalysis(self):
        r"""<p>是否开启上传任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsUploadAnyFileAnalysis

    @IsUploadAnyFileAnalysis.setter
    def IsUploadAnyFileAnalysis(self, IsUploadAnyFileAnalysis):
        self._IsUploadAnyFileAnalysis = IsUploadAnyFileAnalysis

    @property
    def IsIncludeAnyFileAnalysis(self):
        r"""<p>是否开启包含任意文件检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsIncludeAnyFileAnalysis

    @IsIncludeAnyFileAnalysis.setter
    def IsIncludeAnyFileAnalysis(self, IsIncludeAnyFileAnalysis):
        self._IsIncludeAnyFileAnalysis = IsIncludeAnyFileAnalysis

    @property
    def IsDirectoryTraversalAnalysis(self):
        r"""<p>是否开启目录遍历检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsDirectoryTraversalAnalysis

    @IsDirectoryTraversalAnalysis.setter
    def IsDirectoryTraversalAnalysis(self, IsDirectoryTraversalAnalysis):
        self._IsDirectoryTraversalAnalysis = IsDirectoryTraversalAnalysis

    @property
    def IsTemplateEngineInjectionAnalysis(self):
        r"""<p>是否开启模板引擎注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsTemplateEngineInjectionAnalysis

    @IsTemplateEngineInjectionAnalysis.setter
    def IsTemplateEngineInjectionAnalysis(self, IsTemplateEngineInjectionAnalysis):
        self._IsTemplateEngineInjectionAnalysis = IsTemplateEngineInjectionAnalysis

    @property
    def IsScriptEngineInjectionAnalysis(self):
        r"""<p>是否开启脚本引擎注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsScriptEngineInjectionAnalysis

    @IsScriptEngineInjectionAnalysis.setter
    def IsScriptEngineInjectionAnalysis(self, IsScriptEngineInjectionAnalysis):
        self._IsScriptEngineInjectionAnalysis = IsScriptEngineInjectionAnalysis

    @property
    def IsExpressionInjectionAnalysis(self):
        r"""<p>是否开启表达式注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsExpressionInjectionAnalysis

    @IsExpressionInjectionAnalysis.setter
    def IsExpressionInjectionAnalysis(self, IsExpressionInjectionAnalysis):
        self._IsExpressionInjectionAnalysis = IsExpressionInjectionAnalysis

    @property
    def IsJNDIInjectionAnalysis(self):
        r"""<p>是否开启JNDI注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsJNDIInjectionAnalysis

    @IsJNDIInjectionAnalysis.setter
    def IsJNDIInjectionAnalysis(self, IsJNDIInjectionAnalysis):
        self._IsJNDIInjectionAnalysis = IsJNDIInjectionAnalysis

    @property
    def IsJNIInjectionAnalysis(self):
        r"""<p>是否开启JNI注入检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsJNIInjectionAnalysis

    @IsJNIInjectionAnalysis.setter
    def IsJNIInjectionAnalysis(self, IsJNIInjectionAnalysis):
        self._IsJNIInjectionAnalysis = IsJNIInjectionAnalysis

    @property
    def IsWebshellBackdoorAnalysis(self):
        r"""<p>是否开启Webshell后门检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsWebshellBackdoorAnalysis

    @IsWebshellBackdoorAnalysis.setter
    def IsWebshellBackdoorAnalysis(self, IsWebshellBackdoorAnalysis):
        self._IsWebshellBackdoorAnalysis = IsWebshellBackdoorAnalysis

    @property
    def IsDeserializationAnalysis(self):
        r"""<p>是否开启反序列化检测（0-关闭，1-开启）</p>
        :rtype: int
        """
        return self._IsDeserializationAnalysis

    @IsDeserializationAnalysis.setter
    def IsDeserializationAnalysis(self, IsDeserializationAnalysis):
        self._IsDeserializationAnalysis = IsDeserializationAnalysis

    @property
    def UrlLongSegmentThreshold(self):
        r"""<p>URL长分段收敛阈值</p>
        :rtype: int
        """
        return self._UrlLongSegmentThreshold

    @UrlLongSegmentThreshold.setter
    def UrlLongSegmentThreshold(self, UrlLongSegmentThreshold):
        self._UrlLongSegmentThreshold = UrlLongSegmentThreshold

    @property
    def UrlNumberSegmentThreshold(self):
        r"""<p>URL数字分段收敛阈值</p>
        :rtype: int
        """
        return self._UrlNumberSegmentThreshold

    @UrlNumberSegmentThreshold.setter
    def UrlNumberSegmentThreshold(self, UrlNumberSegmentThreshold):
        self._UrlNumberSegmentThreshold = UrlNumberSegmentThreshold

    @property
    def LogSpanIdKey(self):
        r"""<p>spanId的索引key: 当CLS索引类型为键值索引时生效</p>
        :rtype: str
        """
        return self._LogSpanIdKey

    @LogSpanIdKey.setter
    def LogSpanIdKey(self, LogSpanIdKey):
        self._LogSpanIdKey = LogSpanIdKey

    @property
    def EnableHeadSampler(self):
        r"""<p>是否开启探针头采样</p><p>（受限）</p>
        :rtype: bool
        """
        return self._EnableHeadSampler

    @EnableHeadSampler.setter
    def EnableHeadSampler(self, EnableHeadSampler):
        self._EnableHeadSampler = EnableHeadSampler

    @property
    def HeadSamplerType(self):
        r"""<p>头采类型</p><p>枚举值：</p><ul><li>parentbased_traceidratio： 默认</li></ul><p>（受限）</p>
        :rtype: str
        """
        return self._HeadSamplerType

    @HeadSamplerType.setter
    def HeadSamplerType(self, HeadSamplerType):
        self._HeadSamplerType = HeadSamplerType

    @property
    def HeadSamplerArg(self):
        r"""<p>头采采样率</p><p>取值范围：[0, 100]</p><p>（受限）</p>
        :rtype: int
        """
        return self._HeadSamplerArg

    @HeadSamplerArg.setter
    def HeadSamplerArg(self, HeadSamplerArg):
        self._HeadSamplerArg = HeadSamplerArg

    @property
    def DisableAiAbility(self):
        r"""<p>是否禁用 AI 能力</p><p>单位：无</p>
        :rtype: int
        """
        return self._DisableAiAbility

    @DisableAiAbility.setter
    def DisableAiAbility(self, DisableAiAbility):
        self._DisableAiAbility = DisableAiAbility

    @property
    def CrossAccountStatus(self):
        r"""<p>是否为跨账号</p><p>枚举值：</p><ul><li>0： 否</li><li>1： 是</li></ul>
        :rtype: int
        """
        return self._CrossAccountStatus

    @CrossAccountStatus.setter
    def CrossAccountStatus(self, CrossAccountStatus):
        self._CrossAccountStatus = CrossAccountStatus

    @property
    def CrossAccountPeerId(self):
        r"""<p>跨账号关联ID</p>
        :rtype: str
        """
        return self._CrossAccountPeerId

    @CrossAccountPeerId.setter
    def CrossAccountPeerId(self, CrossAccountPeerId):
        self._CrossAccountPeerId = CrossAccountPeerId

    @property
    def TokenDisplayProtection(self):
        r"""<p>是否开启Token 展示安全保护</p><p>单位：0：不开启，1：开启</p><p>默认值：0</p>
        :rtype: int
        """
        return self._TokenDisplayProtection

    @TokenDisplayProtection.setter
    def TokenDisplayProtection(self, TokenDisplayProtection):
        self._TokenDisplayProtection = TokenDisplayProtection

    @property
    def SpanStatusConfig(self):
        r"""<p>自定义 Span 状态配置</p>
        :rtype: :class:`tencentcloud.apm.v20210622.models.SpanStatusConfig`
        """
        return self._SpanStatusConfig

    @SpanStatusConfig.setter
    def SpanStatusConfig(self, SpanStatusConfig):
        self._SpanStatusConfig = SpanStatusConfig


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Name = params.get("Name")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._Description = params.get("Description")
        self._TraceDuration = params.get("TraceDuration")
        self._OpenBilling = params.get("OpenBilling")
        self._SpanDailyCounters = params.get("SpanDailyCounters")
        self._ErrRateThreshold = params.get("ErrRateThreshold")
        self._SampleRate = params.get("SampleRate")
        self._ErrorSample = params.get("ErrorSample")
        self._SlowRequestSavedThreshold = params.get("SlowRequestSavedThreshold")
        self._IsRelatedLog = params.get("IsRelatedLog")
        self._LogRegion = params.get("LogRegion")
        self._LogTopicID = params.get("LogTopicID")
        self._LogSet = params.get("LogSet")
        self._LogSource = params.get("LogSource")
        self._CustomShowTags = params.get("CustomShowTags")
        self._PayMode = params.get("PayMode")
        self._ResponseDurationWarningThreshold = params.get("ResponseDurationWarningThreshold")
        self._Free = params.get("Free")
        self._IsRelatedDashboard = params.get("IsRelatedDashboard")
        self._DashboardTopicID = params.get("DashboardTopicID")
        self._IsSqlInjectionAnalysis = params.get("IsSqlInjectionAnalysis")
        self._IsInstrumentationVulnerabilityScan = params.get("IsInstrumentationVulnerabilityScan")
        self._IsRemoteCommandExecutionAnalysis = params.get("IsRemoteCommandExecutionAnalysis")
        self._IsMemoryHijackingAnalysis = params.get("IsMemoryHijackingAnalysis")
        self._LogIndexType = params.get("LogIndexType")
        self._LogTraceIdKey = params.get("LogTraceIdKey")
        self._IsDeleteAnyFileAnalysis = params.get("IsDeleteAnyFileAnalysis")
        self._IsReadAnyFileAnalysis = params.get("IsReadAnyFileAnalysis")
        self._IsUploadAnyFileAnalysis = params.get("IsUploadAnyFileAnalysis")
        self._IsIncludeAnyFileAnalysis = params.get("IsIncludeAnyFileAnalysis")
        self._IsDirectoryTraversalAnalysis = params.get("IsDirectoryTraversalAnalysis")
        self._IsTemplateEngineInjectionAnalysis = params.get("IsTemplateEngineInjectionAnalysis")
        self._IsScriptEngineInjectionAnalysis = params.get("IsScriptEngineInjectionAnalysis")
        self._IsExpressionInjectionAnalysis = params.get("IsExpressionInjectionAnalysis")
        self._IsJNDIInjectionAnalysis = params.get("IsJNDIInjectionAnalysis")
        self._IsJNIInjectionAnalysis = params.get("IsJNIInjectionAnalysis")
        self._IsWebshellBackdoorAnalysis = params.get("IsWebshellBackdoorAnalysis")
        self._IsDeserializationAnalysis = params.get("IsDeserializationAnalysis")
        self._UrlLongSegmentThreshold = params.get("UrlLongSegmentThreshold")
        self._UrlNumberSegmentThreshold = params.get("UrlNumberSegmentThreshold")
        self._LogSpanIdKey = params.get("LogSpanIdKey")
        self._EnableHeadSampler = params.get("EnableHeadSampler")
        self._HeadSamplerType = params.get("HeadSamplerType")
        self._HeadSamplerArg = params.get("HeadSamplerArg")
        self._DisableAiAbility = params.get("DisableAiAbility")
        self._CrossAccountStatus = params.get("CrossAccountStatus")
        self._CrossAccountPeerId = params.get("CrossAccountPeerId")
        self._TokenDisplayProtection = params.get("TokenDisplayProtection")
        if params.get("SpanStatusConfig") is not None:
            self._SpanStatusConfig = SpanStatusConfig()
            self._SpanStatusConfig._deserialize(params.get("SpanStatusConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApmInstanceResponse(AbstractModel):
    r"""ModifyApmInstance返回参数结构体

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


class ModifyApmPrometheusRuleRequest(AbstractModel):
    r"""ModifyApmPrometheusRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Id: <p>规则ID</p>
        :type Id: int
        :param _InstanceId: <p>业务系统ID</p>
        :type InstanceId: str
        :param _Name: <p>所要修改的规则名</p>
        :type Name: str
        :param _Status: <p>规则状态：1(启用)、2（不启用）、3（删除）</p>
        :type Status: int
        :param _ServiceName: <p>规则生效的应用。生效于全部应用就传空（这个如果不修改也要传旧的规则）</p>
        :type ServiceName: str
        :param _MetricMatchType: <p>匹配类型：0精准匹配，1前缀匹配，2后缀匹配（这个如果不修改也要传旧的规则）</p>
        :type MetricMatchType: int
        :param _MetricNameRule: <p>客户定义的命中指标名规则。</p>
        :type MetricNameRule: str
        :param _AppendResourceAttributes: <p>是否追加资源属性</p>
        :type AppendResourceAttributes: bool
        :param _AssociationId: 修改归属目标 ID，0 或不传表示不改变原归属
        :type AssociationId: int
        """
        self._Id = None
        self._InstanceId = None
        self._Name = None
        self._Status = None
        self._ServiceName = None
        self._MetricMatchType = None
        self._MetricNameRule = None
        self._AppendResourceAttributes = None
        self._AssociationId = None

    @property
    def Id(self):
        r"""<p>规则ID</p>
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def InstanceId(self):
        r"""<p>业务系统ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Name(self):
        r"""<p>所要修改的规则名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Status(self):
        r"""<p>规则状态：1(启用)、2（不启用）、3（删除）</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ServiceName(self):
        r"""<p>规则生效的应用。生效于全部应用就传空（这个如果不修改也要传旧的规则）</p>
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def MetricMatchType(self):
        r"""<p>匹配类型：0精准匹配，1前缀匹配，2后缀匹配（这个如果不修改也要传旧的规则）</p>
        :rtype: int
        """
        return self._MetricMatchType

    @MetricMatchType.setter
    def MetricMatchType(self, MetricMatchType):
        self._MetricMatchType = MetricMatchType

    @property
    def MetricNameRule(self):
        r"""<p>客户定义的命中指标名规则。</p>
        :rtype: str
        """
        return self._MetricNameRule

    @MetricNameRule.setter
    def MetricNameRule(self, MetricNameRule):
        self._MetricNameRule = MetricNameRule

    @property
    def AppendResourceAttributes(self):
        r"""<p>是否追加资源属性</p>
        :rtype: bool
        """
        return self._AppendResourceAttributes

    @AppendResourceAttributes.setter
    def AppendResourceAttributes(self, AppendResourceAttributes):
        self._AppendResourceAttributes = AppendResourceAttributes

    @property
    def AssociationId(self):
        r"""修改归属目标 ID，0 或不传表示不改变原归属
        :rtype: int
        """
        return self._AssociationId

    @AssociationId.setter
    def AssociationId(self, AssociationId):
        self._AssociationId = AssociationId


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._InstanceId = params.get("InstanceId")
        self._Name = params.get("Name")
        self._Status = params.get("Status")
        self._ServiceName = params.get("ServiceName")
        self._MetricMatchType = params.get("MetricMatchType")
        self._MetricNameRule = params.get("MetricNameRule")
        self._AppendResourceAttributes = params.get("AppendResourceAttributes")
        self._AssociationId = params.get("AssociationId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApmPrometheusRuleResponse(AbstractModel):
    r"""ModifyApmPrometheusRule返回参数结构体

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


class ModifyApmSampleConfigRequest(AbstractModel):
    r"""ModifyApmSampleConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统ID
        :type InstanceId: str
        :param _SampleName: 采样规则名
        :type SampleName: str
        :param _SampleRate: 采样率
        :type SampleRate: int
        :param _ServiceName: 应用名，生效于所有应用则填空
        :type ServiceName: str
        :param _OperationName: 接口名
        :type OperationName: str
        :param _Tags: 采样tag
        :type Tags: list of APMKVItem
        :param _Status: 采样开关 0关 1开 2删除
        :type Status: int
        :param _Id: 配置Id
        :type Id: int
        :param _OperationType: 0=精确匹配（默认）；1=前缀匹配；2=后缀匹配
        :type OperationType: int
        """
        self._InstanceId = None
        self._SampleName = None
        self._SampleRate = None
        self._ServiceName = None
        self._OperationName = None
        self._Tags = None
        self._Status = None
        self._Id = None
        self._OperationType = None

    @property
    def InstanceId(self):
        r"""业务系统ID
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def SampleName(self):
        r"""采样规则名
        :rtype: str
        """
        return self._SampleName

    @SampleName.setter
    def SampleName(self, SampleName):
        self._SampleName = SampleName

    @property
    def SampleRate(self):
        r"""采样率
        :rtype: int
        """
        return self._SampleRate

    @SampleRate.setter
    def SampleRate(self, SampleRate):
        self._SampleRate = SampleRate

    @property
    def ServiceName(self):
        r"""应用名，生效于所有应用则填空
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def OperationName(self):
        r"""接口名
        :rtype: str
        """
        return self._OperationName

    @OperationName.setter
    def OperationName(self, OperationName):
        self._OperationName = OperationName

    @property
    def Tags(self):
        r"""采样tag
        :rtype: list of APMKVItem
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Status(self):
        r"""采样开关 0关 1开 2删除
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Id(self):
        r"""配置Id
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def OperationType(self):
        r"""0=精确匹配（默认）；1=前缀匹配；2=后缀匹配
        :rtype: int
        """
        return self._OperationType

    @OperationType.setter
    def OperationType(self, OperationType):
        self._OperationType = OperationType


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._SampleName = params.get("SampleName")
        self._SampleRate = params.get("SampleRate")
        self._ServiceName = params.get("ServiceName")
        self._OperationName = params.get("OperationName")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = APMKVItem()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._Status = params.get("Status")
        self._Id = params.get("Id")
        self._OperationType = params.get("OperationType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApmSampleConfigResponse(AbstractModel):
    r"""ModifyApmSampleConfig返回参数结构体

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


class ModifyApmServiceRequest(AbstractModel):
    r"""ModifyApmService请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ServiceID: <p>应用ID</p>
        :type ServiceID: str
        :param _ServiceDescription: <p>应用描述</p>
        :type ServiceDescription: str
        :param _Tags: <p>标签列表</p>
        :type Tags: list of ApmTag
        """
        self._ServiceID = None
        self._ServiceDescription = None
        self._Tags = None

    @property
    def ServiceID(self):
        r"""<p>应用ID</p>
        :rtype: str
        """
        return self._ServiceID

    @ServiceID.setter
    def ServiceID(self, ServiceID):
        self._ServiceID = ServiceID

    @property
    def ServiceDescription(self):
        r"""<p>应用描述</p>
        :rtype: str
        """
        return self._ServiceDescription

    @ServiceDescription.setter
    def ServiceDescription(self, ServiceDescription):
        self._ServiceDescription = ServiceDescription

    @property
    def Tags(self):
        r"""<p>标签列表</p>
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._ServiceID = params.get("ServiceID")
        self._ServiceDescription = params.get("ServiceDescription")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyApmServiceResponse(AbstractModel):
    r"""ModifyApmService返回参数结构体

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


class ModifyGeneralApmApplicationConfigRequest(AbstractModel):
    r"""ModifyGeneralApmApplicationConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统Id
        :type InstanceId: str
        :param _Tags: 需要修改的字段key value分别指定字段名、字段值
[具体字段请见](https://cloud.tencent.com/document/product/248/111241)
        :type Tags: list of ApmTag
        :param _ServiceNames: 需要修改配置的应用列表名称	
        :type ServiceNames: list of str
        """
        self._InstanceId = None
        self._Tags = None
        self._ServiceNames = None

    @property
    def InstanceId(self):
        r"""业务系统Id
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Tags(self):
        r"""需要修改的字段key value分别指定字段名、字段值
[具体字段请见](https://cloud.tencent.com/document/product/248/111241)
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ServiceNames(self):
        r"""需要修改配置的应用列表名称	
        :rtype: list of str
        """
        return self._ServiceNames

    @ServiceNames.setter
    def ServiceNames(self, ServiceNames):
        self._ServiceNames = ServiceNames


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._ServiceNames = params.get("ServiceNames")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyGeneralApmApplicationConfigResponse(AbstractModel):
    r"""ModifyGeneralApmApplicationConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Message: 返回值描述
        :type Message: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Message = None
        self._RequestId = None

    @property
    def Message(self):
        r"""返回值描述
        :rtype: str
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Message = params.get("Message")
        self._RequestId = params.get("RequestId")


class OpenApmPaidVersionRequest(AbstractModel):
    r"""OpenApmPaidVersion请求参数结构体

    """


class OpenApmPaidVersionResponse(AbstractModel):
    r"""OpenApmPaidVersion返回参数结构体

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


class OrderBy(AbstractModel):
    r"""排序字段

    """

    def __init__(self):
        r"""
        :param _Key: 需要排序的字段，现支持 startTIme, endTime, duration
        :type Key: str
        :param _Value: asc 顺序排序 / desc 倒序排序
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""需要排序的字段，现支持 startTIme, endTime, duration
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""asc 顺序排序 / desc 倒序排序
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
        


class OverviewStats(AbstractModel):
    r"""拓扑图节点状态

    """

    def __init__(self):
        r"""
        :param _ServiceStats: 应用节点状态
        :type ServiceStats: :class:`tencentcloud.apm.v20210622.models.TopologyNodeStats`
        :param _DatabaseStats: 数据库节点状态
        :type DatabaseStats: :class:`tencentcloud.apm.v20210622.models.TopologyNodeStats`
        :param _MQStats: 消息队列节点状态
        :type MQStats: :class:`tencentcloud.apm.v20210622.models.TopologyNodeStats`
        :param _TotalNodes: 节点总数
        :type TotalNodes: int
        :param _HealthyNodes: 健康节点总数
        :type HealthyNodes: int
        :param _WarningNodes: 警告节点总数
        :type WarningNodes: int
        :param _ErrorNodes: 错误节点总数
        :type ErrorNodes: int
        """
        self._ServiceStats = None
        self._DatabaseStats = None
        self._MQStats = None
        self._TotalNodes = None
        self._HealthyNodes = None
        self._WarningNodes = None
        self._ErrorNodes = None

    @property
    def ServiceStats(self):
        r"""应用节点状态
        :rtype: :class:`tencentcloud.apm.v20210622.models.TopologyNodeStats`
        """
        return self._ServiceStats

    @ServiceStats.setter
    def ServiceStats(self, ServiceStats):
        self._ServiceStats = ServiceStats

    @property
    def DatabaseStats(self):
        r"""数据库节点状态
        :rtype: :class:`tencentcloud.apm.v20210622.models.TopologyNodeStats`
        """
        return self._DatabaseStats

    @DatabaseStats.setter
    def DatabaseStats(self, DatabaseStats):
        self._DatabaseStats = DatabaseStats

    @property
    def MQStats(self):
        r"""消息队列节点状态
        :rtype: :class:`tencentcloud.apm.v20210622.models.TopologyNodeStats`
        """
        return self._MQStats

    @MQStats.setter
    def MQStats(self, MQStats):
        self._MQStats = MQStats

    @property
    def TotalNodes(self):
        r"""节点总数
        :rtype: int
        """
        return self._TotalNodes

    @TotalNodes.setter
    def TotalNodes(self, TotalNodes):
        self._TotalNodes = TotalNodes

    @property
    def HealthyNodes(self):
        r"""健康节点总数
        :rtype: int
        """
        return self._HealthyNodes

    @HealthyNodes.setter
    def HealthyNodes(self, HealthyNodes):
        self._HealthyNodes = HealthyNodes

    @property
    def WarningNodes(self):
        r"""警告节点总数
        :rtype: int
        """
        return self._WarningNodes

    @WarningNodes.setter
    def WarningNodes(self, WarningNodes):
        self._WarningNodes = WarningNodes

    @property
    def ErrorNodes(self):
        r"""错误节点总数
        :rtype: int
        """
        return self._ErrorNodes

    @ErrorNodes.setter
    def ErrorNodes(self, ErrorNodes):
        self._ErrorNodes = ErrorNodes


    def _deserialize(self, params):
        if params.get("ServiceStats") is not None:
            self._ServiceStats = TopologyNodeStats()
            self._ServiceStats._deserialize(params.get("ServiceStats"))
        if params.get("DatabaseStats") is not None:
            self._DatabaseStats = TopologyNodeStats()
            self._DatabaseStats._deserialize(params.get("DatabaseStats"))
        if params.get("MQStats") is not None:
            self._MQStats = TopologyNodeStats()
            self._MQStats._deserialize(params.get("MQStats"))
        self._TotalNodes = params.get("TotalNodes")
        self._HealthyNodes = params.get("HealthyNodes")
        self._WarningNodes = params.get("WarningNodes")
        self._ErrorNodes = params.get("ErrorNodes")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Position(AbstractModel):
    r"""节点位置信息

    """

    def __init__(self):
        r"""
        :param _X: 节点位置横坐标
注意：此字段可能返回 null，表示取不到有效值。
        :type X: float
        :param _Y: 节点位置纵坐标
注意：此字段可能返回 null，表示取不到有效值。
        :type Y: float
        """
        self._X = None
        self._Y = None

    @property
    def X(self):
        r"""节点位置横坐标
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._X

    @X.setter
    def X(self, X):
        self._X = X

    @property
    def Y(self):
        r"""节点位置纵坐标
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Y

    @Y.setter
    def Y(self, Y):
        self._Y = Y


    def _deserialize(self, params):
        self._X = params.get("X")
        self._Y = params.get("Y")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryMetricItem(AbstractModel):
    r"""查询

    """

    def __init__(self):
        r"""
        :param _MetricName: <p>指标名</p>
        :type MetricName: str
        :param _Compares: <p>同比，现支持 CompareByYesterday (与昨天相比)和CompareByLastWeek (与上周相比)</p>
        :type Compares: list of str
        :param _Compare: <p>同比，已弃用，不建议使用</p>
        :type Compare: str
        """
        self._MetricName = None
        self._Compares = None
        self._Compare = None

    @property
    def MetricName(self):
        r"""<p>指标名</p>
        :rtype: str
        """
        return self._MetricName

    @MetricName.setter
    def MetricName(self, MetricName):
        self._MetricName = MetricName

    @property
    def Compares(self):
        r"""<p>同比，现支持 CompareByYesterday (与昨天相比)和CompareByLastWeek (与上周相比)</p>
        :rtype: list of str
        """
        return self._Compares

    @Compares.setter
    def Compares(self, Compares):
        self._Compares = Compares

    @property
    def Compare(self):
        r"""<p>同比，已弃用，不建议使用</p>
        :rtype: str
        """
        return self._Compare

    @Compare.setter
    def Compare(self, Compare):
        self._Compare = Compare


    def _deserialize(self, params):
        self._MetricName = params.get("MetricName")
        self._Compares = params.get("Compares")
        self._Compare = params.get("Compare")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Resource(AbstractModel):
    r"""资源层信息

    """

    def __init__(self):
        r"""
        :param _Type: 资源类型
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: list of str
        :param _TKEMeta: tke资源层信息
        :type TKEMeta: list of TkeMeta
        :param _CVMMeta: cvm资源信息
注意：此字段可能返回 null，表示取不到有效值。
        :type CVMMeta: list of CVMMeta
        """
        self._Type = None
        self._TKEMeta = None
        self._CVMMeta = None

    @property
    def Type(self):
        r"""资源类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def TKEMeta(self):
        r"""tke资源层信息
        :rtype: list of TkeMeta
        """
        return self._TKEMeta

    @TKEMeta.setter
    def TKEMeta(self, TKEMeta):
        self._TKEMeta = TKEMeta

    @property
    def CVMMeta(self):
        r"""cvm资源信息
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of CVMMeta
        """
        return self._CVMMeta

    @CVMMeta.setter
    def CVMMeta(self, CVMMeta):
        self._CVMMeta = CVMMeta


    def _deserialize(self, params):
        self._Type = params.get("Type")
        if params.get("TKEMeta") is not None:
            self._TKEMeta = []
            for item in params.get("TKEMeta"):
                obj = TkeMeta()
                obj._deserialize(item)
                self._TKEMeta.append(obj)
        if params.get("CVMMeta") is not None:
            self._CVMMeta = []
            for item in params.get("CVMMeta"):
                obj = CVMMeta()
                obj._deserialize(item)
                self._CVMMeta.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SelectorView(AbstractModel):
    r"""包含了节点的组件数量和健康度数量

    """

    def __init__(self):
        r"""
        :param _Component: 组件数量
注意：此字段可能返回 null，表示取不到有效值。
        :type Component: :class:`tencentcloud.apm.v20210622.models.ComponentTopologyView`
        """
        self._Component = None

    @property
    def Component(self):
        r"""组件数量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.ComponentTopologyView`
        """
        return self._Component

    @Component.setter
    def Component(self, Component):
        self._Component = Component


    def _deserialize(self, params):
        if params.get("Component") is not None:
            self._Component = ComponentTopologyView()
            self._Component._deserialize(params.get("Component"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Selectors(AbstractModel):
    r"""视图方案勾选情况

    """

    def __init__(self):
        r"""
        :param _Component: <p>组件勾选情况</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Component: list of str
        """
        self._Component = None

    @property
    def Component(self):
        r"""<p>组件勾选情况</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Component

    @Component.setter
    def Component(self, Component):
        self._Component = Component


    def _deserialize(self, params):
        self._Component = params.get("Component")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Series(AbstractModel):
    r"""耗时消耗时间

    """

    def __init__(self):
        r"""
        :param _Data: 耗时列表信息
        :type Data: list of int
        :param _Stack: 描述
        :type Stack: str
        :param _Name: 字段名
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        """
        self._Data = None
        self._Stack = None
        self._Name = None

    @property
    def Data(self):
        r"""耗时列表信息
        :rtype: list of int
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def Stack(self):
        r"""描述
        :rtype: str
        """
        return self._Stack

    @Stack.setter
    def Stack(self, Stack):
        self._Stack = Stack

    @property
    def Name(self):
        r"""字段名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._Data = params.get("Data")
        self._Stack = params.get("Stack")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ServiceDetail(AbstractModel):
    r"""应用详细信息

    """

    def __init__(self):
        r"""
        :param _ServiceID: <p>应用ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceID: str
        :param _InstanceKey: <p>业务系统ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InstanceKey: str
        :param _AppID: <p>用户appid</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AppID: int
        :param _CreateUIN: <p>主账号uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreateUIN: str
        :param _ServiceName: <p>应用名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceName: str
        :param _ServiceDescription: <p>应用描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceDescription: str
        :param _Region: <p>地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Region: str
        :param _Tags: <p>标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of ApmTag
        :param _InstanceName: <p>业务系统名称</p>
        :type InstanceName: str
        :param _EnableThresholdConfig: <p>阈值配置开关。true 表示使用应用级阈值；false 表示使用业务系统级阈值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableThresholdConfig: bool
        :param _ErrRateThreshold: <p>错误率阈值（%），用于判断应用健康状态为&quot;红色&quot;</p><p>单位：%</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrRateThreshold: int
        :param _ResponseDurationWarningThreshold: <p>响应时间预警阈值（ms），用于判断应用健康状态为&quot;黄色&quot;</p><p>单位：ms</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ResponseDurationWarningThreshold: int
        :param _AppId: <p>用户appid</p>
        :type AppId: str
        :param _CreateUin: <p>主账号uin</p>
        :type CreateUin: str
        """
        self._ServiceID = None
        self._InstanceKey = None
        self._AppID = None
        self._CreateUIN = None
        self._ServiceName = None
        self._ServiceDescription = None
        self._Region = None
        self._Tags = None
        self._InstanceName = None
        self._EnableThresholdConfig = None
        self._ErrRateThreshold = None
        self._ResponseDurationWarningThreshold = None
        self._AppId = None
        self._CreateUin = None

    @property
    def ServiceID(self):
        r"""<p>应用ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ServiceID

    @ServiceID.setter
    def ServiceID(self, ServiceID):
        self._ServiceID = ServiceID

    @property
    def InstanceKey(self):
        r"""<p>业务系统ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InstanceKey

    @InstanceKey.setter
    def InstanceKey(self, InstanceKey):
        self._InstanceKey = InstanceKey

    @property
    def AppID(self):
        warnings.warn("parameter `AppID` is deprecated", DeprecationWarning) 

        r"""<p>用户appid</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AppID

    @AppID.setter
    def AppID(self, AppID):
        warnings.warn("parameter `AppID` is deprecated", DeprecationWarning) 

        self._AppID = AppID

    @property
    def CreateUIN(self):
        warnings.warn("parameter `CreateUIN` is deprecated", DeprecationWarning) 

        r"""<p>主账号uin</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreateUIN

    @CreateUIN.setter
    def CreateUIN(self, CreateUIN):
        warnings.warn("parameter `CreateUIN` is deprecated", DeprecationWarning) 

        self._CreateUIN = CreateUIN

    @property
    def ServiceName(self):
        r"""<p>应用名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def ServiceDescription(self):
        r"""<p>应用描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ServiceDescription

    @ServiceDescription.setter
    def ServiceDescription(self, ServiceDescription):
        self._ServiceDescription = ServiceDescription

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
    def Tags(self):
        r"""<p>标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def InstanceName(self):
        r"""<p>业务系统名称</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def EnableThresholdConfig(self):
        r"""<p>阈值配置开关。true 表示使用应用级阈值；false 表示使用业务系统级阈值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._EnableThresholdConfig

    @EnableThresholdConfig.setter
    def EnableThresholdConfig(self, EnableThresholdConfig):
        self._EnableThresholdConfig = EnableThresholdConfig

    @property
    def ErrRateThreshold(self):
        r"""<p>错误率阈值（%），用于判断应用健康状态为&quot;红色&quot;</p><p>单位：%</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ErrRateThreshold

    @ErrRateThreshold.setter
    def ErrRateThreshold(self, ErrRateThreshold):
        self._ErrRateThreshold = ErrRateThreshold

    @property
    def ResponseDurationWarningThreshold(self):
        r"""<p>响应时间预警阈值（ms），用于判断应用健康状态为&quot;黄色&quot;</p><p>单位：ms</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ResponseDurationWarningThreshold

    @ResponseDurationWarningThreshold.setter
    def ResponseDurationWarningThreshold(self, ResponseDurationWarningThreshold):
        self._ResponseDurationWarningThreshold = ResponseDurationWarningThreshold

    @property
    def AppId(self):
        r"""<p>用户appid</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def CreateUin(self):
        r"""<p>主账号uin</p>
        :rtype: str
        """
        return self._CreateUin

    @CreateUin.setter
    def CreateUin(self, CreateUin):
        self._CreateUin = CreateUin


    def _deserialize(self, params):
        self._ServiceID = params.get("ServiceID")
        self._InstanceKey = params.get("InstanceKey")
        self._AppID = params.get("AppID")
        self._CreateUIN = params.get("CreateUIN")
        self._ServiceName = params.get("ServiceName")
        self._ServiceDescription = params.get("ServiceDescription")
        self._Region = params.get("Region")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._InstanceName = params.get("InstanceName")
        self._EnableThresholdConfig = params.get("EnableThresholdConfig")
        self._ErrRateThreshold = params.get("ErrRateThreshold")
        self._ResponseDurationWarningThreshold = params.get("ResponseDurationWarningThreshold")
        self._AppId = params.get("AppId")
        self._CreateUin = params.get("CreateUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ServiceRelation(AbstractModel):
    r"""应用对应的链路上下游应用集合

    """

    def __init__(self):
        r"""
        :param _ServiceName: 应用名
        :type ServiceName: str
        :param _UpstreamServices: 上游应用集合
        :type UpstreamServices: list of str
        :param _DownstreamServices: 下游应用集合
        :type DownstreamServices: list of str
        """
        self._ServiceName = None
        self._UpstreamServices = None
        self._DownstreamServices = None

    @property
    def ServiceName(self):
        r"""应用名
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def UpstreamServices(self):
        r"""上游应用集合
        :rtype: list of str
        """
        return self._UpstreamServices

    @UpstreamServices.setter
    def UpstreamServices(self, UpstreamServices):
        self._UpstreamServices = UpstreamServices

    @property
    def DownstreamServices(self):
        r"""下游应用集合
        :rtype: list of str
        """
        return self._DownstreamServices

    @DownstreamServices.setter
    def DownstreamServices(self, DownstreamServices):
        self._DownstreamServices = DownstreamServices


    def _deserialize(self, params):
        self._ServiceName = params.get("ServiceName")
        self._UpstreamServices = params.get("UpstreamServices")
        self._DownstreamServices = params.get("DownstreamServices")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Span(AbstractModel):
    r"""Span 对象

    """

    def __init__(self):
        r"""
        :param _TraceID: Trace ID
        :type TraceID: str
        :param _Logs: 日志
        :type Logs: list of SpanLog
        :param _Tags: 标签
        :type Tags: list of SpanTag
        :param _Process: 上报应用服务信息
        :type Process: :class:`tencentcloud.apm.v20210622.models.SpanProcess`
        :param _Timestamp: 产生时间戳(毫秒)
        :type Timestamp: int
        :param _OperationName: Span 名称
        :type OperationName: str
        :param _References: 关联关系
        :type References: list of SpanReference
        :param _StartTime: 产生时间戳(微秒)
        :type StartTime: int
        :param _Duration: 持续耗时(微妙)
        :type Duration: int
        :param _SpanID: Span ID
        :type SpanID: str
        :param _StartTimeMillis: 产生时间戳(毫秒)
        :type StartTimeMillis: int
        :param _ParentSpanID: Parent Span ID
        :type ParentSpanID: str
        """
        self._TraceID = None
        self._Logs = None
        self._Tags = None
        self._Process = None
        self._Timestamp = None
        self._OperationName = None
        self._References = None
        self._StartTime = None
        self._Duration = None
        self._SpanID = None
        self._StartTimeMillis = None
        self._ParentSpanID = None

    @property
    def TraceID(self):
        r"""Trace ID
        :rtype: str
        """
        return self._TraceID

    @TraceID.setter
    def TraceID(self, TraceID):
        self._TraceID = TraceID

    @property
    def Logs(self):
        r"""日志
        :rtype: list of SpanLog
        """
        return self._Logs

    @Logs.setter
    def Logs(self, Logs):
        self._Logs = Logs

    @property
    def Tags(self):
        r"""标签
        :rtype: list of SpanTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Process(self):
        r"""上报应用服务信息
        :rtype: :class:`tencentcloud.apm.v20210622.models.SpanProcess`
        """
        return self._Process

    @Process.setter
    def Process(self, Process):
        self._Process = Process

    @property
    def Timestamp(self):
        r"""产生时间戳(毫秒)
        :rtype: int
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp

    @property
    def OperationName(self):
        r"""Span 名称
        :rtype: str
        """
        return self._OperationName

    @OperationName.setter
    def OperationName(self, OperationName):
        self._OperationName = OperationName

    @property
    def References(self):
        r"""关联关系
        :rtype: list of SpanReference
        """
        return self._References

    @References.setter
    def References(self, References):
        self._References = References

    @property
    def StartTime(self):
        r"""产生时间戳(微秒)
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def Duration(self):
        r"""持续耗时(微妙)
        :rtype: int
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration

    @property
    def SpanID(self):
        r"""Span ID
        :rtype: str
        """
        return self._SpanID

    @SpanID.setter
    def SpanID(self, SpanID):
        self._SpanID = SpanID

    @property
    def StartTimeMillis(self):
        r"""产生时间戳(毫秒)
        :rtype: int
        """
        return self._StartTimeMillis

    @StartTimeMillis.setter
    def StartTimeMillis(self, StartTimeMillis):
        self._StartTimeMillis = StartTimeMillis

    @property
    def ParentSpanID(self):
        r"""Parent Span ID
        :rtype: str
        """
        return self._ParentSpanID

    @ParentSpanID.setter
    def ParentSpanID(self, ParentSpanID):
        self._ParentSpanID = ParentSpanID


    def _deserialize(self, params):
        self._TraceID = params.get("TraceID")
        if params.get("Logs") is not None:
            self._Logs = []
            for item in params.get("Logs"):
                obj = SpanLog()
                obj._deserialize(item)
                self._Logs.append(obj)
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = SpanTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        if params.get("Process") is not None:
            self._Process = SpanProcess()
            self._Process._deserialize(params.get("Process"))
        self._Timestamp = params.get("Timestamp")
        self._OperationName = params.get("OperationName")
        if params.get("References") is not None:
            self._References = []
            for item in params.get("References"):
                obj = SpanReference()
                obj._deserialize(item)
                self._References.append(obj)
        self._StartTime = params.get("StartTime")
        self._Duration = params.get("Duration")
        self._SpanID = params.get("SpanID")
        self._StartTimeMillis = params.get("StartTimeMillis")
        self._ParentSpanID = params.get("ParentSpanID")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SpanLog(AbstractModel):
    r"""Span日志部分


    """

    def __init__(self):
        r"""
        :param _Timestamp: 日志时间戳
        :type Timestamp: int
        :param _Fields: 标签
        :type Fields: list of SpanTag
        """
        self._Timestamp = None
        self._Fields = None

    @property
    def Timestamp(self):
        r"""日志时间戳
        :rtype: int
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp

    @property
    def Fields(self):
        r"""标签
        :rtype: list of SpanTag
        """
        return self._Fields

    @Fields.setter
    def Fields(self, Fields):
        self._Fields = Fields


    def _deserialize(self, params):
        self._Timestamp = params.get("Timestamp")
        if params.get("Fields") is not None:
            self._Fields = []
            for item in params.get("Fields"):
                obj = SpanTag()
                obj._deserialize(item)
                self._Fields.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SpanProcess(AbstractModel):
    r"""服务相关信息

    """

    def __init__(self):
        r"""
        :param _ServiceName: 应用服务名称
        :type ServiceName: str
        :param _Tags: Tags 标签数组
        :type Tags: list of SpanTag
        """
        self._ServiceName = None
        self._Tags = None

    @property
    def ServiceName(self):
        r"""应用服务名称
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def Tags(self):
        r"""Tags 标签数组
        :rtype: list of SpanTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._ServiceName = params.get("ServiceName")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = SpanTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SpanReference(AbstractModel):
    r"""Span上下游关联关系

    """

    def __init__(self):
        r"""
        :param _RefType: 关联关系类型
        :type RefType: str
        :param _SpanID: Span ID
        :type SpanID: str
        :param _TraceID: Trace ID
        :type TraceID: str
        """
        self._RefType = None
        self._SpanID = None
        self._TraceID = None

    @property
    def RefType(self):
        r"""关联关系类型
        :rtype: str
        """
        return self._RefType

    @RefType.setter
    def RefType(self, RefType):
        self._RefType = RefType

    @property
    def SpanID(self):
        r"""Span ID
        :rtype: str
        """
        return self._SpanID

    @SpanID.setter
    def SpanID(self, SpanID):
        self._SpanID = SpanID

    @property
    def TraceID(self):
        r"""Trace ID
        :rtype: str
        """
        return self._TraceID

    @TraceID.setter
    def TraceID(self, TraceID):
        self._TraceID = TraceID


    def _deserialize(self, params):
        self._RefType = params.get("RefType")
        self._SpanID = params.get("SpanID")
        self._TraceID = params.get("TraceID")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SpanStatusConfig(AbstractModel):
    r"""https://iwiki.woa.com/p/4035597532
    自定义 Span 状态

    """

    def __init__(self):
        r"""
        :param _MarkAsError: <p>标记为错误规则组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MarkAsError: :class:`tencentcloud.apm.v20210622.models.ErrorSpanConf`
        :param _MarkAsOk: <p>标记为正常规则组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MarkAsOk: :class:`tencentcloud.apm.v20210622.models.ErrorSpanConf`
        """
        self._MarkAsError = None
        self._MarkAsOk = None

    @property
    def MarkAsError(self):
        r"""<p>标记为错误规则组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.ErrorSpanConf`
        """
        return self._MarkAsError

    @MarkAsError.setter
    def MarkAsError(self, MarkAsError):
        self._MarkAsError = MarkAsError

    @property
    def MarkAsOk(self):
        r"""<p>标记为正常规则组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.ErrorSpanConf`
        """
        return self._MarkAsOk

    @MarkAsOk.setter
    def MarkAsOk(self, MarkAsOk):
        self._MarkAsOk = MarkAsOk


    def _deserialize(self, params):
        if params.get("MarkAsError") is not None:
            self._MarkAsError = ErrorSpanConf()
            self._MarkAsError._deserialize(params.get("MarkAsError"))
        if params.get("MarkAsOk") is not None:
            self._MarkAsOk = ErrorSpanConf()
            self._MarkAsOk._deserialize(params.get("MarkAsOk"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SpanTag(AbstractModel):
    r"""标签

    """

    def __init__(self):
        r"""
        :param _Type: 标签类型
        :type Type: str
        :param _Key: 标签Key
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: 标签值
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        """
        self._Type = None
        self._Key = None
        self._Value = None

    @property
    def Type(self):
        r"""标签类型
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Key(self):
        r"""标签Key
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""标签值
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SpanTreeView(AbstractModel):
    r"""树形结构

    """

    def __init__(self):
        r"""
        :param _TreeData: 树结构json串
        :type TreeData: str
        :param _ChartData: 列表
        :type ChartData: :class:`tencentcloud.apm.v20210622.models.ChartData`
        :param _TraceOverview: Trace概览信息
        :type TraceOverview: :class:`tencentcloud.apm.v20210622.models.TraceOverview`
        :param _CompressedTreeData: 压缩编码后的树结构json串
        :type CompressedTreeData: str
        :param _CntExceeded: 整条链路的 span 数量是否超过限制
        :type CntExceeded: bool
        :param _QueryTimeout: 是否有内部查询超时
        :type QueryTimeout: bool
        :param _SpanTotalCnt: 链路中 span 总数量
        :type SpanTotalCnt: int
        :param _FilterViewTagValues: 过滤视图的标签值列表
        :type FilterViewTagValues: list of TagValues
        """
        self._TreeData = None
        self._ChartData = None
        self._TraceOverview = None
        self._CompressedTreeData = None
        self._CntExceeded = None
        self._QueryTimeout = None
        self._SpanTotalCnt = None
        self._FilterViewTagValues = None

    @property
    def TreeData(self):
        r"""树结构json串
        :rtype: str
        """
        return self._TreeData

    @TreeData.setter
    def TreeData(self, TreeData):
        self._TreeData = TreeData

    @property
    def ChartData(self):
        r"""列表
        :rtype: :class:`tencentcloud.apm.v20210622.models.ChartData`
        """
        return self._ChartData

    @ChartData.setter
    def ChartData(self, ChartData):
        self._ChartData = ChartData

    @property
    def TraceOverview(self):
        r"""Trace概览信息
        :rtype: :class:`tencentcloud.apm.v20210622.models.TraceOverview`
        """
        return self._TraceOverview

    @TraceOverview.setter
    def TraceOverview(self, TraceOverview):
        self._TraceOverview = TraceOverview

    @property
    def CompressedTreeData(self):
        r"""压缩编码后的树结构json串
        :rtype: str
        """
        return self._CompressedTreeData

    @CompressedTreeData.setter
    def CompressedTreeData(self, CompressedTreeData):
        self._CompressedTreeData = CompressedTreeData

    @property
    def CntExceeded(self):
        r"""整条链路的 span 数量是否超过限制
        :rtype: bool
        """
        return self._CntExceeded

    @CntExceeded.setter
    def CntExceeded(self, CntExceeded):
        self._CntExceeded = CntExceeded

    @property
    def QueryTimeout(self):
        r"""是否有内部查询超时
        :rtype: bool
        """
        return self._QueryTimeout

    @QueryTimeout.setter
    def QueryTimeout(self, QueryTimeout):
        self._QueryTimeout = QueryTimeout

    @property
    def SpanTotalCnt(self):
        r"""链路中 span 总数量
        :rtype: int
        """
        return self._SpanTotalCnt

    @SpanTotalCnt.setter
    def SpanTotalCnt(self, SpanTotalCnt):
        self._SpanTotalCnt = SpanTotalCnt

    @property
    def FilterViewTagValues(self):
        r"""过滤视图的标签值列表
        :rtype: list of TagValues
        """
        return self._FilterViewTagValues

    @FilterViewTagValues.setter
    def FilterViewTagValues(self, FilterViewTagValues):
        self._FilterViewTagValues = FilterViewTagValues


    def _deserialize(self, params):
        self._TreeData = params.get("TreeData")
        if params.get("ChartData") is not None:
            self._ChartData = ChartData()
            self._ChartData._deserialize(params.get("ChartData"))
        if params.get("TraceOverview") is not None:
            self._TraceOverview = TraceOverview()
            self._TraceOverview._deserialize(params.get("TraceOverview"))
        self._CompressedTreeData = params.get("CompressedTreeData")
        self._CntExceeded = params.get("CntExceeded")
        self._QueryTimeout = params.get("QueryTimeout")
        self._SpanTotalCnt = params.get("SpanTotalCnt")
        if params.get("FilterViewTagValues") is not None:
            self._FilterViewTagValues = []
            for item in params.get("FilterViewTagValues"):
                obj = TagValues()
                obj._deserialize(item)
                self._FilterViewTagValues.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TagValues(AbstractModel):
    r"""维度值（值为List）

    """

    def __init__(self):
        r"""
        :param _Key: 维度键
        :type Key: str
        :param _Values: 维度值
        :type Values: list of str
        """
        self._Key = None
        self._Values = None

    @property
    def Key(self):
        r"""维度键
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Values(self):
        r"""维度值
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Values = params.get("Values")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TerminateApmInstanceRequest(AbstractModel):
    r"""TerminateApmInstance请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: 业务系统ID
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""业务系统ID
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
        


class TerminateApmInstanceResponse(AbstractModel):
    r"""TerminateApmInstance返回参数结构体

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


class TkeMeta(AbstractModel):
    r"""tke资源元数据

    """

    def __init__(self):
        r"""
        :param _Region: <p>地域</p>
        :type Region: str
        :param _ClusterID: <p>集群ID</p>
        :type ClusterID: str
        :param _PodName: <p>pod name</p>
        :type PodName: str
        :param _Namespace: <p>命名空间</p>
        :type Namespace: str
        :param _Deployment: <p>工作负载</p>
        :type Deployment: str
        :param _PodIP: <p>pod ip</p>
        :type PodIP: str
        :param _NodeIP: <p>node ip</p>
        :type NodeIP: str
        """
        self._Region = None
        self._ClusterID = None
        self._PodName = None
        self._Namespace = None
        self._Deployment = None
        self._PodIP = None
        self._NodeIP = None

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
    def ClusterID(self):
        r"""<p>集群ID</p>
        :rtype: str
        """
        return self._ClusterID

    @ClusterID.setter
    def ClusterID(self, ClusterID):
        self._ClusterID = ClusterID

    @property
    def PodName(self):
        r"""<p>pod name</p>
        :rtype: str
        """
        return self._PodName

    @PodName.setter
    def PodName(self, PodName):
        self._PodName = PodName

    @property
    def Namespace(self):
        r"""<p>命名空间</p>
        :rtype: str
        """
        return self._Namespace

    @Namespace.setter
    def Namespace(self, Namespace):
        self._Namespace = Namespace

    @property
    def Deployment(self):
        r"""<p>工作负载</p>
        :rtype: str
        """
        return self._Deployment

    @Deployment.setter
    def Deployment(self, Deployment):
        self._Deployment = Deployment

    @property
    def PodIP(self):
        r"""<p>pod ip</p>
        :rtype: str
        """
        return self._PodIP

    @PodIP.setter
    def PodIP(self, PodIP):
        self._PodIP = PodIP

    @property
    def NodeIP(self):
        r"""<p>node ip</p>
        :rtype: str
        """
        return self._NodeIP

    @NodeIP.setter
    def NodeIP(self, NodeIP):
        self._NodeIP = NodeIP


    def _deserialize(self, params):
        self._Region = params.get("Region")
        self._ClusterID = params.get("ClusterID")
        self._PodName = params.get("PodName")
        self._Namespace = params.get("Namespace")
        self._Deployment = params.get("Deployment")
        self._PodIP = params.get("PodIP")
        self._NodeIP = params.get("NodeIP")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TopologyEdgeNew(AbstractModel):
    r"""拓扑图边定义

    """

    def __init__(self):
        r"""
        :param _Source: 源节点
        :type Source: str
        :param _Id: 边ID
        :type Id: str
        :param _Weight: 边权重
注意：此字段可能返回 null，表示取不到有效值。
        :type Weight: float
        :param _Target: 目标节点
        :type Target: str
        :param _Duration: 响应时间
注意：此字段可能返回 null，表示取不到有效值。
        :type Duration: float
        :param _ErrRate: 错误率
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrRate: float
        :param _Qps: 吞吐量
注意：此字段可能返回 null，表示取不到有效值。
        :type Qps: float
        :param _Type: 边类型
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Color: 边颜色
注意：此字段可能返回 null，表示取不到有效值。
        :type Color: str
        :param _SqlRequestCount: Sql调用数
注意：此字段可能返回 null，表示取不到有效值。
        :type SqlRequestCount: float
        :param _SqlErrorRequestCount: Sql调用错误数
注意：此字段可能返回 null，表示取不到有效值。
        :type SqlErrorRequestCount: float
        :param _SourceComp: 边上源节点类型 应用/MQ/DB
        :type SourceComp: str
        :param _TargetComp: 边上目标节点类型 应用/MQ/DB
        :type TargetComp: str
        :param _ReqCnt: 组件间调用次数
        :type ReqCnt: int
        """
        self._Source = None
        self._Id = None
        self._Weight = None
        self._Target = None
        self._Duration = None
        self._ErrRate = None
        self._Qps = None
        self._Type = None
        self._Color = None
        self._SqlRequestCount = None
        self._SqlErrorRequestCount = None
        self._SourceComp = None
        self._TargetComp = None
        self._ReqCnt = None

    @property
    def Source(self):
        r"""源节点
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Id(self):
        r"""边ID
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Weight(self):
        r"""边权重
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Weight

    @Weight.setter
    def Weight(self, Weight):
        self._Weight = Weight

    @property
    def Target(self):
        r"""目标节点
        :rtype: str
        """
        return self._Target

    @Target.setter
    def Target(self, Target):
        self._Target = Target

    @property
    def Duration(self):
        r"""响应时间
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration

    @property
    def ErrRate(self):
        r"""错误率
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._ErrRate

    @ErrRate.setter
    def ErrRate(self, ErrRate):
        self._ErrRate = ErrRate

    @property
    def Qps(self):
        r"""吞吐量
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Qps

    @Qps.setter
    def Qps(self, Qps):
        self._Qps = Qps

    @property
    def Type(self):
        r"""边类型
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Color(self):
        r"""边颜色
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Color

    @Color.setter
    def Color(self, Color):
        self._Color = Color

    @property
    def SqlRequestCount(self):
        r"""Sql调用数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._SqlRequestCount

    @SqlRequestCount.setter
    def SqlRequestCount(self, SqlRequestCount):
        self._SqlRequestCount = SqlRequestCount

    @property
    def SqlErrorRequestCount(self):
        r"""Sql调用错误数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._SqlErrorRequestCount

    @SqlErrorRequestCount.setter
    def SqlErrorRequestCount(self, SqlErrorRequestCount):
        self._SqlErrorRequestCount = SqlErrorRequestCount

    @property
    def SourceComp(self):
        r"""边上源节点类型 应用/MQ/DB
        :rtype: str
        """
        return self._SourceComp

    @SourceComp.setter
    def SourceComp(self, SourceComp):
        self._SourceComp = SourceComp

    @property
    def TargetComp(self):
        r"""边上目标节点类型 应用/MQ/DB
        :rtype: str
        """
        return self._TargetComp

    @TargetComp.setter
    def TargetComp(self, TargetComp):
        self._TargetComp = TargetComp

    @property
    def ReqCnt(self):
        r"""组件间调用次数
        :rtype: int
        """
        return self._ReqCnt

    @ReqCnt.setter
    def ReqCnt(self, ReqCnt):
        self._ReqCnt = ReqCnt


    def _deserialize(self, params):
        self._Source = params.get("Source")
        self._Id = params.get("Id")
        self._Weight = params.get("Weight")
        self._Target = params.get("Target")
        self._Duration = params.get("Duration")
        self._ErrRate = params.get("ErrRate")
        self._Qps = params.get("Qps")
        self._Type = params.get("Type")
        self._Color = params.get("Color")
        self._SqlRequestCount = params.get("SqlRequestCount")
        self._SqlErrorRequestCount = params.get("SqlErrorRequestCount")
        self._SourceComp = params.get("SourceComp")
        self._TargetComp = params.get("TargetComp")
        self._ReqCnt = params.get("ReqCnt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TopologyNode(AbstractModel):
    r"""拓扑图边节点

    """

    def __init__(self):
        r"""
        :param _ErrRate: <p>错误率</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrRate: float
        :param _Kind: <p>节点类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Kind: str
        :param _Name: <p>节点名</p>
        :type Name: str
        :param _Weight: <p>节点权重</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Weight: float
        :param _Color: <p>节点颜色</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Color: str
        :param _Duration: <p>响应时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Duration: float
        :param _Qps: <p>吞吐量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Qps: float
        :param _Type: <p>节点类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Id: <p>节点ID</p>
        :type Id: str
        :param _Size: <p>节点大小</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Size: str
        :param _IsModule: <p>节点是否为组件类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsModule: bool
        :param _Position: <p>节点位置信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Position: :class:`tencentcloud.apm.v20210622.models.Position`
        :param _Tags: <p>节点标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of ApmTag
        :param _CanDrillDown: <p>节点是否可以下钻</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CanDrillDown: bool
        :param _Resource: <p>资源层信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Resource: :class:`tencentcloud.apm.v20210622.models.Resource`
        :param _NodeView: <p>拓扑节点视图名字</p>
        :type NodeView: str
        :param _ConsumerDuration: <p>MQ 消费者视角的响应时间 ms</p>
        :type ConsumerDuration: float
        :param _ConsumerErrRate: <p>MQ 消费者视角的错误率 %</p>
        :type ConsumerErrRate: float
        :param _ConsumerQps: <p>MQ 消费者视角的吞吐量</p>
        :type ConsumerQps: float
        :param _ServiceId: <p>应用 ID</p>
        :type ServiceId: str
        :param _ReqCnt: <p>调用次数</p>
        :type ReqCnt: int
        :param _ConsumerReqCnt: <p>消息队列消费者视角的调用次数</p>
        :type ConsumerReqCnt: int
        :param _ServiceID: <p>应用 ID</p>
        :type ServiceID: str
        """
        self._ErrRate = None
        self._Kind = None
        self._Name = None
        self._Weight = None
        self._Color = None
        self._Duration = None
        self._Qps = None
        self._Type = None
        self._Id = None
        self._Size = None
        self._IsModule = None
        self._Position = None
        self._Tags = None
        self._CanDrillDown = None
        self._Resource = None
        self._NodeView = None
        self._ConsumerDuration = None
        self._ConsumerErrRate = None
        self._ConsumerQps = None
        self._ServiceId = None
        self._ReqCnt = None
        self._ConsumerReqCnt = None
        self._ServiceID = None

    @property
    def ErrRate(self):
        r"""<p>错误率</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._ErrRate

    @ErrRate.setter
    def ErrRate(self, ErrRate):
        self._ErrRate = ErrRate

    @property
    def Kind(self):
        r"""<p>节点类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Kind

    @Kind.setter
    def Kind(self, Kind):
        self._Kind = Kind

    @property
    def Name(self):
        r"""<p>节点名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Weight(self):
        r"""<p>节点权重</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Weight

    @Weight.setter
    def Weight(self, Weight):
        self._Weight = Weight

    @property
    def Color(self):
        r"""<p>节点颜色</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Color

    @Color.setter
    def Color(self, Color):
        self._Color = Color

    @property
    def Duration(self):
        r"""<p>响应时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration

    @property
    def Qps(self):
        r"""<p>吞吐量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Qps

    @Qps.setter
    def Qps(self, Qps):
        self._Qps = Qps

    @property
    def Type(self):
        r"""<p>节点类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Id(self):
        r"""<p>节点ID</p>
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Size(self):
        r"""<p>节点大小</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Size

    @Size.setter
    def Size(self, Size):
        self._Size = Size

    @property
    def IsModule(self):
        r"""<p>节点是否为组件类型</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._IsModule

    @IsModule.setter
    def IsModule(self, IsModule):
        self._IsModule = IsModule

    @property
    def Position(self):
        r"""<p>节点位置信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.Position`
        """
        return self._Position

    @Position.setter
    def Position(self, Position):
        self._Position = Position

    @property
    def Tags(self):
        r"""<p>节点标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ApmTag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def CanDrillDown(self):
        r"""<p>节点是否可以下钻</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._CanDrillDown

    @CanDrillDown.setter
    def CanDrillDown(self, CanDrillDown):
        self._CanDrillDown = CanDrillDown

    @property
    def Resource(self):
        r"""<p>资源层信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.apm.v20210622.models.Resource`
        """
        return self._Resource

    @Resource.setter
    def Resource(self, Resource):
        self._Resource = Resource

    @property
    def NodeView(self):
        r"""<p>拓扑节点视图名字</p>
        :rtype: str
        """
        return self._NodeView

    @NodeView.setter
    def NodeView(self, NodeView):
        self._NodeView = NodeView

    @property
    def ConsumerDuration(self):
        r"""<p>MQ 消费者视角的响应时间 ms</p>
        :rtype: float
        """
        return self._ConsumerDuration

    @ConsumerDuration.setter
    def ConsumerDuration(self, ConsumerDuration):
        self._ConsumerDuration = ConsumerDuration

    @property
    def ConsumerErrRate(self):
        r"""<p>MQ 消费者视角的错误率 %</p>
        :rtype: float
        """
        return self._ConsumerErrRate

    @ConsumerErrRate.setter
    def ConsumerErrRate(self, ConsumerErrRate):
        self._ConsumerErrRate = ConsumerErrRate

    @property
    def ConsumerQps(self):
        r"""<p>MQ 消费者视角的吞吐量</p>
        :rtype: float
        """
        return self._ConsumerQps

    @ConsumerQps.setter
    def ConsumerQps(self, ConsumerQps):
        self._ConsumerQps = ConsumerQps

    @property
    def ServiceId(self):
        warnings.warn("parameter `ServiceId` is deprecated", DeprecationWarning) 

        r"""<p>应用 ID</p>
        :rtype: str
        """
        return self._ServiceId

    @ServiceId.setter
    def ServiceId(self, ServiceId):
        warnings.warn("parameter `ServiceId` is deprecated", DeprecationWarning) 

        self._ServiceId = ServiceId

    @property
    def ReqCnt(self):
        r"""<p>调用次数</p>
        :rtype: int
        """
        return self._ReqCnt

    @ReqCnt.setter
    def ReqCnt(self, ReqCnt):
        self._ReqCnt = ReqCnt

    @property
    def ConsumerReqCnt(self):
        r"""<p>消息队列消费者视角的调用次数</p>
        :rtype: int
        """
        return self._ConsumerReqCnt

    @ConsumerReqCnt.setter
    def ConsumerReqCnt(self, ConsumerReqCnt):
        self._ConsumerReqCnt = ConsumerReqCnt

    @property
    def ServiceID(self):
        r"""<p>应用 ID</p>
        :rtype: str
        """
        return self._ServiceID

    @ServiceID.setter
    def ServiceID(self, ServiceID):
        self._ServiceID = ServiceID


    def _deserialize(self, params):
        self._ErrRate = params.get("ErrRate")
        self._Kind = params.get("Kind")
        self._Name = params.get("Name")
        self._Weight = params.get("Weight")
        self._Color = params.get("Color")
        self._Duration = params.get("Duration")
        self._Qps = params.get("Qps")
        self._Type = params.get("Type")
        self._Id = params.get("Id")
        self._Size = params.get("Size")
        self._IsModule = params.get("IsModule")
        if params.get("Position") is not None:
            self._Position = Position()
            self._Position._deserialize(params.get("Position"))
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = ApmTag()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._CanDrillDown = params.get("CanDrillDown")
        if params.get("Resource") is not None:
            self._Resource = Resource()
            self._Resource._deserialize(params.get("Resource"))
        self._NodeView = params.get("NodeView")
        self._ConsumerDuration = params.get("ConsumerDuration")
        self._ConsumerErrRate = params.get("ConsumerErrRate")
        self._ConsumerQps = params.get("ConsumerQps")
        self._ServiceId = params.get("ServiceId")
        self._ReqCnt = params.get("ReqCnt")
        self._ConsumerReqCnt = params.get("ConsumerReqCnt")
        self._ServiceID = params.get("ServiceID")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TopologyNodeStats(AbstractModel):
    r"""拓扑图应用节点状态

    """

    def __init__(self):
        r"""
        :param _Total: 节点总数
        :type Total: int
        :param _Healthy: 健康节点数量
        :type Healthy: int
        :param _Warning: 警告节点数量
        :type Warning: int
        :param _Error: 异常节点数量
        :type Error: int
        """
        self._Total = None
        self._Healthy = None
        self._Warning = None
        self._Error = None

    @property
    def Total(self):
        r"""节点总数
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Healthy(self):
        r"""健康节点数量
        :rtype: int
        """
        return self._Healthy

    @Healthy.setter
    def Healthy(self, Healthy):
        self._Healthy = Healthy

    @property
    def Warning(self):
        r"""警告节点数量
        :rtype: int
        """
        return self._Warning

    @Warning.setter
    def Warning(self, Warning):
        self._Warning = Warning

    @property
    def Error(self):
        r"""异常节点数量
        :rtype: int
        """
        return self._Error

    @Error.setter
    def Error(self, Error):
        self._Error = Error


    def _deserialize(self, params):
        self._Total = params.get("Total")
        self._Healthy = params.get("Healthy")
        self._Warning = params.get("Warning")
        self._Error = params.get("Error")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TraceOverview(AbstractModel):
    r"""Trace概览查询

    """

    def __init__(self):
        r"""
        :param _Status: <p>traceID调用状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: int
        :param _TraceID: <p>TraceId查询</p>
        :type TraceID: str
        :param _ErrorMsg: <p>错误信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorMsg: str
        :param _ServiceName: <p>服务名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceName: str
        :param _Duration: <p>耗时</p>
        :type Duration: int
        :param _Operation: <p>接口名</p>
        :type Operation: str
        :param _StartTime: <p>开始时间（微秒）</p>
        :type StartTime: int
        :param _ApplicationCount: <p>应用数</p>
        :type ApplicationCount: int
        :param _ErrorSpans: <p>异常Span列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorSpans: list of ErrorSpan
        """
        self._Status = None
        self._TraceID = None
        self._ErrorMsg = None
        self._ServiceName = None
        self._Duration = None
        self._Operation = None
        self._StartTime = None
        self._ApplicationCount = None
        self._ErrorSpans = None

    @property
    def Status(self):
        r"""<p>traceID调用状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def TraceID(self):
        r"""<p>TraceId查询</p>
        :rtype: str
        """
        return self._TraceID

    @TraceID.setter
    def TraceID(self, TraceID):
        self._TraceID = TraceID

    @property
    def ErrorMsg(self):
        r"""<p>错误信息</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ErrorMsg

    @ErrorMsg.setter
    def ErrorMsg(self, ErrorMsg):
        self._ErrorMsg = ErrorMsg

    @property
    def ServiceName(self):
        r"""<p>服务名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ServiceName

    @ServiceName.setter
    def ServiceName(self, ServiceName):
        self._ServiceName = ServiceName

    @property
    def Duration(self):
        r"""<p>耗时</p>
        :rtype: int
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration

    @property
    def Operation(self):
        r"""<p>接口名</p>
        :rtype: str
        """
        return self._Operation

    @Operation.setter
    def Operation(self, Operation):
        self._Operation = Operation

    @property
    def StartTime(self):
        r"""<p>开始时间（微秒）</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def ApplicationCount(self):
        r"""<p>应用数</p>
        :rtype: int
        """
        return self._ApplicationCount

    @ApplicationCount.setter
    def ApplicationCount(self, ApplicationCount):
        self._ApplicationCount = ApplicationCount

    @property
    def ErrorSpans(self):
        r"""<p>异常Span列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ErrorSpan
        """
        return self._ErrorSpans

    @ErrorSpans.setter
    def ErrorSpans(self, ErrorSpans):
        self._ErrorSpans = ErrorSpans


    def _deserialize(self, params):
        self._Status = params.get("Status")
        self._TraceID = params.get("TraceID")
        self._ErrorMsg = params.get("ErrorMsg")
        self._ServiceName = params.get("ServiceName")
        self._Duration = params.get("Duration")
        self._Operation = params.get("Operation")
        self._StartTime = params.get("StartTime")
        self._ApplicationCount = params.get("ApplicationCount")
        if params.get("ErrorSpans") is not None:
            self._ErrorSpans = []
            for item in params.get("ErrorSpans"):
                obj = ErrorSpan()
                obj._deserialize(item)
                self._ErrorSpans.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class YAxis(AbstractModel):
    r"""接口列表

    """

    def __init__(self):
        r"""
        :param _Keys: <p>接口列表</p>
        :type Keys: list of str
        :param _Data: <p>接口列表</p>
        :type Data: list of str
        """
        self._Keys = None
        self._Data = None

    @property
    def Keys(self):
        r"""<p>接口列表</p>
        :rtype: list of str
        """
        return self._Keys

    @Keys.setter
    def Keys(self, Keys):
        self._Keys = Keys

    @property
    def Data(self):
        r"""<p>接口列表</p>
        :rtype: list of str
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data


    def _deserialize(self, params):
        self._Keys = params.get("Keys")
        self._Data = params.get("Data")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        