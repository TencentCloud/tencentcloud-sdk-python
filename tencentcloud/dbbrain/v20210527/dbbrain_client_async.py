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



from tencentcloud.common.abstract_client_async import AbstractClient
from tencentcloud.dbbrain.v20210527 import models
from typing import Dict


class DbbrainClient(AbstractClient):
    _apiVersion = '2021-05-27'
    _endpoint = 'dbbrain.tencentcloudapi.com'
    _service = 'dbbrain'

    async def AddUserContact(
            self,
            request: models.AddUserContactRequest,
            opts: Dict = None,
    ) -> models.AddUserContactResponse:
        """
        添加邮件接收联系人的姓名， 邮件地址，返回值为添加成功的联系人id。
        """
        
        kwargs = {}
        kwargs["action"] = "AddUserContact"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddUserContactResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CancelDBAutonomyAction(
            self,
            request: models.CancelDBAutonomyActionRequest,
            opts: Dict = None,
    ) -> models.CancelDBAutonomyActionResponse:
        """
        自治中心-终止自治任务（单次）
        """
        
        kwargs = {}
        kwargs["action"] = "CancelDBAutonomyAction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CancelDBAutonomyActionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CancelDBAutonomyEvent(
            self,
            request: models.CancelDBAutonomyEventRequest,
            opts: Dict = None,
    ) -> models.CancelDBAutonomyEventResponse:
        """
        自治中心-终止自治事件
        """
        
        kwargs = {}
        kwargs["action"] = "CancelDBAutonomyEvent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CancelDBAutonomyEventResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CancelKillTask(
            self,
            request: models.CancelKillTaskRequest,
            opts: Dict = None,
    ) -> models.CancelKillTaskResponse:
        """
        终止中断会话任务。
        """
        
        kwargs = {}
        kwargs["action"] = "CancelKillTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CancelKillTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CancelRedisBigKeyAnalysisTasks(
            self,
            request: models.CancelRedisBigKeyAnalysisTasksRequest,
            opts: Dict = None,
    ) -> models.CancelRedisBigKeyAnalysisTasksResponse:
        """
        自治中心-终止自治任务（单次）
        """
        
        kwargs = {}
        kwargs["action"] = "CancelRedisBigKeyAnalysisTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CancelRedisBigKeyAnalysisTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CloseAuditService(
            self,
            request: models.CloseAuditServiceRequest,
            opts: Dict = None,
    ) -> models.CloseAuditServiceResponse:
        """
        不用审计日志时，关闭数据库审计
        """
        
        kwargs = {}
        kwargs["action"] = "CloseAuditService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CloseAuditServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAuditLogFile(
            self,
            request: models.CreateAuditLogFileRequest,
            opts: Dict = None,
    ) -> models.CreateAuditLogFileResponse:
        """
        用于创建云数据库实例的审计日志文件，最多下载600w审计日志。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAuditLogFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAuditLogFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDBDiagReportTask(
            self,
            request: models.CreateDBDiagReportTaskRequest,
            opts: Dict = None,
    ) -> models.CreateDBDiagReportTaskResponse:
        """
        创建健康报告，并可以选择是否发送邮件。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDBDiagReportTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDBDiagReportTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDBDiagReportUrl(
            self,
            request: models.CreateDBDiagReportUrlRequest,
            opts: Dict = None,
    ) -> models.CreateDBDiagReportUrlResponse:
        """
        创建健康报告的浏览地址。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDBDiagReportUrl"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDBDiagReportUrlResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDBDiagReportUrls(
            self,
            request: models.CreateDBDiagReportUrlsRequest,
            opts: Dict = None,
    ) -> models.CreateDBDiagReportUrlsResponse:
        """
        批量创建健康报告的PDF下载链接，支持一次获取多个报告的下载地址。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDBDiagReportUrls"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDBDiagReportUrlsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateIgnoreDiagRecord(
            self,
            request: models.CreateIgnoreDiagRecordRequest,
            opts: Dict = None,
    ) -> models.CreateIgnoreDiagRecordResponse:
        """
        对实例的某个诊断项设置忽略或取消忽略状态。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateIgnoreDiagRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateIgnoreDiagRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateKillTask(
            self,
            request: models.CreateKillTaskRequest,
            opts: Dict = None,
    ) -> models.CreateKillTaskResponse:
        """
        创建中断会话的任务。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateKillTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateKillTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateMailProfile(
            self,
            request: models.CreateMailProfileRequest,
            opts: Dict = None,
    ) -> models.CreateMailProfileResponse:
        """
        创建邮件配置。其中入参ProfileType表示所创建配置的类型，ProfileType 取值包括：dbScan_mail_configuration（数据库巡检邮件配置）、scheduler_mail_configuration（定期生成健康报告的邮件发送配置）。Region统一选择广州，和实例所属地域无关。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateMailProfile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateMailProfileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateMongoDBKillTask(
            self,
            request: models.CreateMongoDBKillTaskRequest,
            opts: Dict = None,
    ) -> models.CreateMongoDBKillTaskResponse:
        """
        创建中断会话的任务。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateMongoDBKillTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateMongoDBKillTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateProxySessionKillTask(
            self,
            request: models.CreateProxySessionKillTaskRequest,
            opts: Dict = None,
    ) -> models.CreateProxySessionKillTaskResponse:
        """
        创建中止所有代理节点连接会话的异步任务。当前仅支持 Redis。得到的返回值为异步任务 id，可以作为参数传入接口 DescribeProxySessionKillTasks 查询kill会话任务执行状态。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateProxySessionKillTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateProxySessionKillTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateRedisBigKeyAnalysisTask(
            self,
            request: models.CreateRedisBigKeyAnalysisTaskRequest,
            opts: Dict = None,
    ) -> models.CreateRedisBigKeyAnalysisTaskResponse:
        """
        即时创建redis实例大key分析任务，限制正在运行的即时分析任务数量默认为5。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateRedisBigKeyAnalysisTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateRedisBigKeyAnalysisTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSchedulerMailProfile(
            self,
            request: models.CreateSchedulerMailProfileRequest,
            opts: Dict = None,
    ) -> models.CreateSchedulerMailProfileResponse:
        """
        该接口用于创建定期生成健康报告并邮件发送的配置，将健康报告的定期生成时间作为参数传入（周一至周日），用于设置健康报告的定期生成时间，同时保存相应的定期邮件发送的配置。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSchedulerMailProfile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSchedulerMailProfileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSecurityAuditLogExportTask(
            self,
            request: models.CreateSecurityAuditLogExportTaskRequest,
            opts: Dict = None,
    ) -> models.CreateSecurityAuditLogExportTaskResponse:
        """
        创建安全审计日志导出任务。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSecurityAuditLogExportTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSecurityAuditLogExportTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSqlFilter(
            self,
            request: models.CreateSqlFilterRequest,
            opts: Dict = None,
    ) -> models.CreateSqlFilterResponse:
        """
        创建实例SQL限流任务。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSqlFilter"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSqlFilterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateTableSpaceDataRefreshTaskV2(
            self,
            request: models.CreateTableSpaceDataRefreshTaskV2Request,
            opts: Dict = None,
    ) -> models.CreateTableSpaceDataRefreshTaskV2Response:
        """
        创建一个表空间数据刷新任务（扫描实例所有表空间信息，支持 MySQL 系列/MongoDB 等）。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateTableSpaceDataRefreshTaskV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateTableSpaceDataRefreshTaskV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateUserAutonomyProfile(
            self,
            request: models.CreateUserAutonomyProfileRequest,
            opts: Dict = None,
    ) -> models.CreateUserAutonomyProfileResponse:
        """
        自治中心-终止自治任务（单次）；注意：接口需要加白名单。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateUserAutonomyProfile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateUserAutonomyProfileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAuditLogFile(
            self,
            request: models.DeleteAuditLogFileRequest,
            opts: Dict = None,
    ) -> models.DeleteAuditLogFileResponse:
        """
        用于删除云数据库实例的审计日志文件。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAuditLogFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAuditLogFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteDBDiagReportTasks(
            self,
            request: models.DeleteDBDiagReportTasksRequest,
            opts: Dict = None,
    ) -> models.DeleteDBDiagReportTasksResponse:
        """
        根据任务id删除健康报告生成任务
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteDBDiagReportTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteDBDiagReportTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteRedisBigKeyAnalysisTasks(
            self,
            request: models.DeleteRedisBigKeyAnalysisTasksRequest,
            opts: Dict = None,
    ) -> models.DeleteRedisBigKeyAnalysisTasksResponse:
        """
        删除Redis实例的大key分析任务。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteRedisBigKeyAnalysisTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteRedisBigKeyAnalysisTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSecurityAuditLogExportTasks(
            self,
            request: models.DeleteSecurityAuditLogExportTasksRequest,
            opts: Dict = None,
    ) -> models.DeleteSecurityAuditLogExportTasksResponse:
        """
        删除安全审计日志导出任务。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSecurityAuditLogExportTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSecurityAuditLogExportTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSqlFilters(
            self,
            request: models.DeleteSqlFiltersRequest,
            opts: Dict = None,
    ) -> models.DeleteSqlFiltersResponse:
        """
        删除实例SQL限流任务。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSqlFilters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSqlFiltersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAlarmTemplate(
            self,
            request: models.DescribeAlarmTemplateRequest,
            opts: Dict = None,
    ) -> models.DescribeAlarmTemplateResponse:
        """
        通知模板查询
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAlarmTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAlarmTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAllUserContact(
            self,
            request: models.DescribeAllUserContactRequest,
            opts: Dict = None,
    ) -> models.DescribeAllUserContactResponse:
        """
        获取邮件发送中联系人的相关信息。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAllUserContact"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAllUserContactResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAllUserGroup(
            self,
            request: models.DescribeAllUserGroupRequest,
            opts: Dict = None,
    ) -> models.DescribeAllUserGroupResponse:
        """
        获取邮件发送联系组的相关信息。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAllUserGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAllUserGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAuditInstanceList(
            self,
            request: models.DescribeAuditInstanceListRequest,
            opts: Dict = None,
    ) -> models.DescribeAuditInstanceListResponse:
        """
        查询实例列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAuditInstanceList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAuditInstanceListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAuditLogFiles(
            self,
            request: models.DescribeAuditLogFilesRequest,
            opts: Dict = None,
    ) -> models.DescribeAuditLogFilesResponse:
        """
        用于创建云数据库实例的审计日志文件
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAuditLogFiles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAuditLogFilesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBlockingLockTree(
            self,
            request: models.DescribeBlockingLockTreeRequest,
            opts: Dict = None,
    ) -> models.DescribeBlockingLockTreeResponse:
        """
        根据指定快照 token 查询该快照时刻的完整阻塞树（多层嵌套，根节点为头 blocker，支持多叉/多层展开）。支持两种定位方式，任选其一：(1) 优先 MonitorLoop（精确，lock monitor 一次扫描快照的唯一标识），可从 DescribeBlockingTimeRange / DescribeBlockingLogs / DescribeBlockingTrend 返回获取；(2) 兑底 BlockingTime（近似，任意阻塞时间点），后端会在该时间点±1分钟范围内找到最接近的 MonitorLoop 再下钻其阻塞树。当 MonitorLoop 不为空时优先采用；为空时回退使用 BlockingTime；两者都为空则返回参数错误。一个 MonitorLoop 可包含多棵独立阻塞树（若该快照内存在多组互不相干的阻塞链路）。对标 dbaas-pfs 的 DescribeLockTree。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBlockingLockTree"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBlockingLockTreeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBlockingLogs(
            self,
            request: models.DescribeBlockingLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeBlockingLogsResponse:
        """
        查询指定实例在时间窗口内的阻塞日志扁平明细列表，不建阻塞树。每一条Item对应一次blocked_process_report（一条blocker→blocked边）在某一次monitorLoop内被lock monitor捕获的瞬时数据。支持按ReportTime / DurationMs / BlockedWaitTimeMs / BlockingWaitTimeMs升降序排序，并支持根因、数据库名、头SQL / 被阻塞SQL MD5、会话ID、登录名、客户端主机 / 应用、被阻塞锁模式、等待时长范围过滤与分页。适合普通表格展示与二次过滤；若需查看某个采集点的完整链路拓扑，请透传返回的MonitorLoop调用DescribeBlockingLockTree。注意：同一blocker→blocked会话对跨monitorLoop连续采集场景下会产生多条明细行，若需统计发生多少次阻塞请按(BlockingSessionId, BlockedSessionId, BlockedWaitResource)自行去重。时间字段按服务端时区UTC+8解析，建议单次查询跨度≤7天。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBlockingLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBlockingLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBlockingTrend(
            self,
            request: models.DescribeBlockingTrendRequest,
            opts: Dict = None,
    ) -> models.DescribeBlockingTrendResponse:
        """
        查询指定实例在时间窗口内按时间粒度聚合的阻塞计数时序，用于前端绘制阻塞趋势图。返回每个粒度 bucket 的 (StartTime, EndTime, LockCount, MonitorLoopCount)，实际聚合区间为前闭后开 [StartTime, EndTime)。为稠密时序：时间窗口内每个粒度 bucket 都返回一个点，无数据的 bucket 补零（LockCount=0, MonitorLoopCount=0），前端可直接绘制连续趋势图。粒度自动按时间跨度 deltaMs = EndTime - StartTime 决定（右开上界判定）：deltaMs≤5min→SECONDS(1s)，deltaMs≤1h→MINUTES(1min)，deltaMs≤3h→FIVE_MINUTES(5min)，deltaMs≤6h→TEN_MINUTES(10min)，deltaMs≤12h→FIFTEEN_MINUTES(15min)，deltaMs≤24h→THIRTY_MINUTES(30min)，deltaMs>24h→HOUR(1h)。底层走 Druid timeseries 原生聚合，服务端完成聚合，适合高频前端刷新。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBlockingTrend"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBlockingTrendResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBAuditLogTopSqls(
            self,
            request: models.DescribeDBAuditLogTopSqlsRequest,
            opts: Dict = None,
    ) -> models.DescribeDBAuditLogTopSqlsResponse:
        """
        按照Sql模板+schema的聚合方式，统计排序指定时间段内的top慢sql。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBAuditLogTopSqls"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBAuditLogTopSqlsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBAuditLogs(
            self,
            request: models.DescribeDBAuditLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeDBAuditLogsResponse:
        """
        查询指定实例在时间窗口内的审计日志明细，支持按 SQL 类型、执行耗时、错误码、关键词等多条件过滤。当前仅支持 dcdb、mariadb 产品（cdb、cynosdb 已切至中台）。注意 Filter.MultiSql 与 Filter.ExcludeMultiSql 需以 JSON 字符串形式传递二维数组内容，例如 [["a","b"]] 表示 (a OR b)，服务端会自动解析。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBAuditLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBAuditLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBAutonomyAction(
            self,
            request: models.DescribeDBAutonomyActionRequest,
            opts: Dict = None,
    ) -> models.DescribeDBAutonomyActionResponse:
        """
        自治中心-查询自治事件任务详情。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBAutonomyAction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBAutonomyActionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBAutonomyActions(
            self,
            request: models.DescribeDBAutonomyActionsRequest,
            opts: Dict = None,
    ) -> models.DescribeDBAutonomyActionsResponse:
        """
        自治中心-终止自治任务（单次）
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBAutonomyActions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBAutonomyActionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBAutonomyEvents(
            self,
            request: models.DescribeDBAutonomyEventsRequest,
            opts: Dict = None,
    ) -> models.DescribeDBAutonomyEventsResponse:
        """
        自治中心-终止自治任务（单次）
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBAutonomyEvents"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBAutonomyEventsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBDiagEvent(
            self,
            request: models.DescribeDBDiagEventRequest,
            opts: Dict = None,
    ) -> models.DescribeDBDiagEventResponse:
        """
        获取实例异常诊断事件的详情信息。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBDiagEvent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBDiagEventResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBDiagEvents(
            self,
            request: models.DescribeDBDiagEventsRequest,
            opts: Dict = None,
    ) -> models.DescribeDBDiagEventsResponse:
        """
        获取指定时间段内的诊断事件列表，支持依据风险等级、实例ID等条件过滤。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBDiagEvents"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBDiagEventsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBDiagHistory(
            self,
            request: models.DescribeDBDiagHistoryRequest,
            opts: Dict = None,
    ) -> models.DescribeDBDiagHistoryResponse:
        """
        获取实例诊断事件的列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBDiagHistory"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBDiagHistoryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBDiagReportContent(
            self,
            request: models.DescribeDBDiagReportContentRequest,
            opts: Dict = None,
    ) -> models.DescribeDBDiagReportContentResponse:
        """
        健康报告内容。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBDiagReportContent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBDiagReportContentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBDiagReportTasks(
            self,
            request: models.DescribeDBDiagReportTasksRequest,
            opts: Dict = None,
    ) -> models.DescribeDBDiagReportTasksResponse:
        """
        查询健康报告生成任务列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBDiagReportTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBDiagReportTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBInstances(
            self,
            request: models.DescribeDBInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeDBInstancesResponse:
        """
        根据实例ID列表查询数据库实例基本信息，支持跨产品查询（MySQL、CynosDB、MariaDB、DCDB、MongoDB、PostgreSQL、Redis、TDStore等）。不支持分页，通过InstanceIds限制查询数量（最多100条）。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBPerfTimeSeries(
            self,
            request: models.DescribeDBPerfTimeSeriesRequest,
            opts: Dict = None,
    ) -> models.DescribeDBPerfTimeSeriesResponse:
        """
        根据实例ID获取指定时间段的性能趋势。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBPerfTimeSeries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBPerfTimeSeriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBSpaceStatus(
            self,
            request: models.DescribeDBSpaceStatusRequest,
            opts: Dict = None,
    ) -> models.DescribeDBSpaceStatusResponse:
        """
        获取指定时间段内的实例空间使用概览，包括磁盘增长量(MB)、磁盘剩余(MB)、磁盘总量(MB)及预计可用天数。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBSpaceStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBSpaceStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseAutonomyStatus(
            self,
            request: models.DescribeDatabaseAutonomyStatusRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabaseAutonomyStatusResponse:
        """
        查询数据库自治功能的开关状态。当前支持 MongoDB 的索引推荐（AutoIndexAdvice）功能状态查询。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseAutonomyStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseAutonomyStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseObjectV2(
            self,
            request: models.DescribeDatabaseObjectV2Request,
            opts: Dict = None,
    ) -> models.DescribeDatabaseObjectV2Response:
        """
        查询指定 SELECT SQL 在实例上的执行计划，常用于慢 SQL 分析、SQL 优化等场景。仅支持 SELECT 类语句
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseObjectV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseObjectV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeadLockLogs(
            self,
            request: models.DescribeDeadLockLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeDeadLockLogsResponse:
        """
        查询实例的死锁事件列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeadLockLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeadLockLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDiagDBInstances(
            self,
            request: models.DescribeDiagDBInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeDiagDBInstancesResponse:
        """
        获取实例信息列表。Region统一选择广州。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDiagDBInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDiagDBInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeHealthScore(
            self,
            request: models.DescribeHealthScoreRequest,
            opts: Dict = None,
    ) -> models.DescribeHealthScoreResponse:
        """
        根据实例ID获取指定时间段（30分钟）的健康得分，以及异常扣分项。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeHealthScore"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeHealthScoreResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeHealthScoreTimeSeries(
            self,
            request: models.DescribeHealthScoreTimeSeriesRequest,
            opts: Dict = None,
    ) -> models.DescribeHealthScoreTimeSeriesResponse:
        """
        获取指定时间段内的健康得分趋势
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeHealthScoreTimeSeries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeHealthScoreTimeSeriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeIndexRecommendAggregationSlowLogs(
            self,
            request: models.DescribeIndexRecommendAggregationSlowLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeIndexRecommendAggregationSlowLogsResponse:
        """
        查询某张表的慢查模板概览，这个接口是对用户点击对应的推荐索引后，展示慢日志用的
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeIndexRecommendAggregationSlowLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeIndexRecommendAggregationSlowLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeIndexRecommendInfo(
            self,
            request: models.DescribeIndexRecommendInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeIndexRecommendInfoResponse:
        """
        查询实例的索引推荐信息，包括索引统计相关信息，推荐索引列表，无效索引列表等。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeIndexRecommendInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeIndexRecommendInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInterfaceEncryptKeyV2(
            self,
            request: models.DescribeInterfaceEncryptKeyV2Request,
            opts: Dict = None,
    ) -> models.DescribeInterfaceEncryptKeyV2Response:
        """
        查询接口加密 RSA 公钥，前端用于加密敏感数据。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInterfaceEncryptKeyV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInterfaceEncryptKeyV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMailProfile(
            self,
            request: models.DescribeMailProfileRequest,
            opts: Dict = None,
    ) -> models.DescribeMailProfileResponse:
        """
        获取发送邮件的配置， 包括数据库巡检的邮件配置以及定期生成健康报告的邮件发送配置。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMailProfile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMailProfileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMetricTopProxies(
            self,
            request: models.DescribeMetricTopProxiesRequest,
            opts: Dict = None,
    ) -> models.DescribeMetricTopProxiesResponse:
        """
        获取指定时间段内Redis Proxy 指标
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMetricTopProxies"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMetricTopProxiesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMongoDBProcessList(
            self,
            request: models.DescribeMongoDBProcessListRequest,
            opts: Dict = None,
    ) -> models.DescribeMongoDBProcessListResponse:
        """
        查询MongoDB实时会话列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMongoDBProcessList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMongoDBProcessListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMySqlProcessList(
            self,
            request: models.DescribeMySqlProcessListRequest,
            opts: Dict = None,
    ) -> models.DescribeMySqlProcessListResponse:
        """
        查询关系型数据库的实时线程列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMySqlProcessList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMySqlProcessListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeNoPrimaryKeyTables(
            self,
            request: models.DescribeNoPrimaryKeyTablesRequest,
            opts: Dict = None,
    ) -> models.DescribeNoPrimaryKeyTablesResponse:
        """
        查询实例无主键表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeNoPrimaryKeyTables"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeNoPrimaryKeyTablesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProcessListV2(
            self,
            request: models.DescribeProcessListV2Request,
            opts: Dict = None,
    ) -> models.DescribeProcessListV2Response:
        """
        实时会话查询（融合接口，多产品统一入口）。支持产品：mysql（云数据库 MySQL）、cynosdb（云原生数据库 CynosDB）、tdstore（TDSQL TDStore）、postgres（云数据库 PostgreSQL）、mongodb（云数据库 MongoDB）、redis（云数据库 Redis）、sqlserver（云数据库 SQL Server）。各产品特有参数通过产品隔离的嵌套结构（Mysql/Mongodb/Postgres/Redis/Sqlserver）传递；返回值根据产品类型只填充对应结果字段（MysqlResult/MongodbResult/PostgresResult/RedisResult/SqlserverResult）。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProcessListV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProcessListV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProxyProcessStatistics(
            self,
            request: models.DescribeProxyProcessStatisticsRequest,
            opts: Dict = None,
    ) -> models.DescribeProxyProcessStatisticsResponse:
        """
        获取当前实例下的单个proxy的会话统计详情信息， 返回数据为单个 proxy 的会话统计信息。【注意】该接口仅限部分环境调用。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProxyProcessStatistics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProxyProcessStatisticsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProxySessionKillTasks(
            self,
            request: models.DescribeProxySessionKillTasksRequest,
            opts: Dict = None,
    ) -> models.DescribeProxySessionKillTasksResponse:
        """
        用于查询 redis 执行 kill 会话任务后代理节点的执行结果，入参异步任务 ID 从接口 CreateProxySessionKillTask 调用成功后取得。当前 product 只支持：redis。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProxySessionKillTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProxySessionKillTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisBigKeyAnalysisTasks(
            self,
            request: models.DescribeRedisBigKeyAnalysisTasksRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisBigKeyAnalysisTasksResponse:
        """
        查询redis大key分析任务列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisBigKeyAnalysisTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisBigKeyAnalysisTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisCmdPerfTimeSeries(
            self,
            request: models.DescribeRedisCmdPerfTimeSeriesRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisCmdPerfTimeSeriesResponse:
        """
        延迟分析-命令字分析-查询命令延迟趋势
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisCmdPerfTimeSeries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisCmdPerfTimeSeriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisCommandCostStatistics(
            self,
            request: models.DescribeRedisCommandCostStatisticsRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisCommandCostStatisticsResponse:
        """
        延迟分析-查询命令延迟分布
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisCommandCostStatistics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisCommandCostStatisticsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisCommandOverview(
            self,
            request: models.DescribeRedisCommandOverviewRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisCommandOverviewResponse:
        """
        延迟分析-查询实例访问命令统计
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisCommandOverview"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisCommandOverviewResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisProcessList(
            self,
            request: models.DescribeRedisProcessListRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisProcessListResponse:
        """
        获取 Redis 实例所有 proxy 节点的实时会话详情列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisProcessList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisProcessListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisSlowLogTopSqls(
            self,
            request: models.DescribeRedisSlowLogTopSqlsRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisSlowLogTopSqlsResponse:
        """
        统计排序指定时间段内的top慢sql。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisSlowLogTopSqls"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisSlowLogTopSqlsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisTopBigKeys(
            self,
            request: models.DescribeRedisTopBigKeysRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisTopBigKeysResponse:
        """
        查询redis实例大key列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisTopBigKeys"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisTopBigKeysResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisTopCostCommands(
            self,
            request: models.DescribeRedisTopCostCommandsRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisTopCostCommandsResponse:
        """
        获取指定时间段内Redis 访问命令 cost top N
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisTopCostCommands"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisTopCostCommandsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisTopHotKeys(
            self,
            request: models.DescribeRedisTopHotKeysRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisTopHotKeysResponse:
        """
        热Key分析
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisTopHotKeys"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisTopHotKeysResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisTopKeyPrefixList(
            self,
            request: models.DescribeRedisTopKeyPrefixListRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisTopKeyPrefixListResponse:
        """
        查询redis实例top key前缀列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisTopKeyPrefixList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisTopKeyPrefixListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedisUnExpiredKeyStatistics(
            self,
            request: models.DescribeRedisUnExpiredKeyStatisticsRequest,
            opts: Dict = None,
    ) -> models.DescribeRedisUnExpiredKeyStatisticsResponse:
        """
        查询Redis全量Key的内存分布情况。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedisUnExpiredKeyStatistics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedisUnExpiredKeyStatisticsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSecurityAuditLogDownloadUrls(
            self,
            request: models.DescribeSecurityAuditLogDownloadUrlsRequest,
            opts: Dict = None,
    ) -> models.DescribeSecurityAuditLogDownloadUrlsResponse:
        """
        查询安全审计日志导出文件下载链接。目前日志文件下载仅提供腾讯云内网地址，请通过广州地域的腾讯云服务器进行下载。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSecurityAuditLogDownloadUrls"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSecurityAuditLogDownloadUrlsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSecurityAuditLogExportTasks(
            self,
            request: models.DescribeSecurityAuditLogExportTasksRequest,
            opts: Dict = None,
    ) -> models.DescribeSecurityAuditLogExportTasksResponse:
        """
        查询安全审计日志导出任务列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSecurityAuditLogExportTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSecurityAuditLogExportTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSlowLogQueryTimeStats(
            self,
            request: models.DescribeSlowLogQueryTimeStatsRequest,
            opts: Dict = None,
    ) -> models.DescribeSlowLogQueryTimeStatsResponse:
        """
        统计排序指定时间段内的top慢sql。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSlowLogQueryTimeStats"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSlowLogQueryTimeStatsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSlowLogTimeSeriesStats(
            self,
            request: models.DescribeSlowLogTimeSeriesStatsRequest,
            opts: Dict = None,
    ) -> models.DescribeSlowLogTimeSeriesStatsResponse:
        """
        获取慢日志统计柱状图。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSlowLogTimeSeriesStats"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSlowLogTimeSeriesStatsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSlowLogTopSqls(
            self,
            request: models.DescribeSlowLogTopSqlsRequest,
            opts: Dict = None,
    ) -> models.DescribeSlowLogTopSqlsResponse:
        """
        按照Sql模板+schema的聚合方式，统计排序指定时间段内的top慢sql。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSlowLogTopSqls"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSlowLogTopSqlsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSlowLogUserHostStats(
            self,
            request: models.DescribeSlowLogUserHostStatsRequest,
            opts: Dict = None,
    ) -> models.DescribeSlowLogUserHostStatsResponse:
        """
        获取慢日志来源地址统计分布图。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSlowLogUserHostStats"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSlowLogUserHostStatsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSlowLogs(
            self,
            request: models.DescribeSlowLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeSlowLogsResponse:
        """
        获取指定时间内某个sql模板的慢日志明细
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSlowLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSlowLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSqlExplainV2(
            self,
            request: models.DescribeSqlExplainV2Request,
            opts: Dict = None,
    ) -> models.DescribeSqlExplainV2Response:
        """
        查询指定 SELECT SQL 在实例上的执行计划，常用于慢 SQL 分析、SQL 优化等场景。仅支持 SELECT 类语句
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSqlExplainV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSqlExplainV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSqlFilters(
            self,
            request: models.DescribeSqlFiltersRequest,
            opts: Dict = None,
    ) -> models.DescribeSqlFiltersResponse:
        """
        查询实例SQL限流任务列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSqlFilters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSqlFiltersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSqlTemplate(
            self,
            request: models.DescribeSqlTemplateRequest,
            opts: Dict = None,
    ) -> models.DescribeSqlTemplateResponse:
        """
        查询SQL模板。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSqlTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSqlTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTableSpaceDataRefreshTasksV2(
            self,
            request: models.DescribeTableSpaceDataRefreshTasksV2Request,
            opts: Dict = None,
    ) -> models.DescribeTableSpaceDataRefreshTasksV2Response:
        """
        查询表空间数据刷新任务列表及状态。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTableSpaceDataRefreshTasksV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTableSpaceDataRefreshTasksV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTableSpaceDataV2(
            self,
            request: models.DescribeTableSpaceDataV2Request,
            opts: Dict = None,
    ) -> models.DescribeTableSpaceDataV2Response:
        """
        表空间数据查询（融合接口，多产品统一入口）。按入参 TableSchema + TableName（PG 系额外需 TableCatalog）定位单张表/集合，返回该表的空间使用明细。支持产品：mysql（云数据库 MySQL）、cynosdb（TDSQL-C MySQL 版）、mongodb（云数据库 MongoDB）、postgres（云数据库 PostgreSQL）、sqlserver（SQL Server）、dcdb（TDSQL MySQL 版）、tdsql（TDSQL）、mariadb（云数据库 MariaDB）。返回值按产品隔离：MySQL 系列返回 MysqlTableSpaceData；PostgreSQL 返回 PostgresTableSpaceData；MongoDB 返回 MongodbTableSpaceData（含集合明细列表 SpaceSchemas 和外层 Timestamp）；SQL Server 返回 SqlServerTableSpaceData。注意：只读实例（CDB RO / RO 组 / CynosDB RO / TDSQL-C 集群 RO）不支持空间分析，调用将直接报错。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTableSpaceDataV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTableSpaceDataV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTopSpaceSchemaTimeSeries(
            self,
            request: models.DescribeTopSpaceSchemaTimeSeriesRequest,
            opts: Dict = None,
    ) -> models.DescribeTopSpaceSchemaTimeSeriesResponse:
        """
        获取实例占用空间最大的前几个库在指定时间段内的每日由DBbrain定时采集的空间数据，默认返回按大小排序。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTopSpaceSchemaTimeSeries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTopSpaceSchemaTimeSeriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTopSpaceSchemas(
            self,
            request: models.DescribeTopSpaceSchemasRequest,
            opts: Dict = None,
    ) -> models.DescribeTopSpaceSchemasResponse:
        """
        获取实例Top库的实时空间统计信息，默认返回按大小排序。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTopSpaceSchemas"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTopSpaceSchemasResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTopSpaceSchemasV2(
            self,
            request: models.DescribeTopSpaceSchemasV2Request,
            opts: Dict = None,
    ) -> models.DescribeTopSpaceSchemasV2Response:
        """
        库级空间 Top 对象查询（融合接口，多产品统一入口），按 SortBy 指定的排序字段返回实例内空间占用 Top N 的数据库。支持产品：mysql（云数据库 MySQL）、cynosdb（TDSQL-C MySQL 版）、mongodb（云数据库 MongoDB）、postgres（云数据库 PostgreSQL）、dcdb（TDSQL MySQL 版）、tdsql（TDSQL）、mariadb（云数据库 MariaDB）、sqlserver（云数据库 SQL Server）。返回值根据产品类型返回对应字段：MySQL 系列返回 MysqlObjects（库级返回项中不包含 TableName/Engine 字段），PostgreSQL 返回 PostgresObjects（PG 的 relation/bloat 字段与 MySQL 语义不同），MongoDB 返回 MongodbObjects，SQL Server 返回 SqlServerObjects（库级额外返回 LogLength 日志空间）。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTopSpaceSchemasV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTopSpaceSchemasV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTopSpaceTableTimeSeries(
            self,
            request: models.DescribeTopSpaceTableTimeSeriesRequest,
            opts: Dict = None,
    ) -> models.DescribeTopSpaceTableTimeSeriesResponse:
        """
        获取实例占用空间最大的前几张表在指定时间段内的每日由DBbrain定时采集的空间数据，默认返回按大小排序。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTopSpaceTableTimeSeries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTopSpaceTableTimeSeriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTopSpaceTables(
            self,
            request: models.DescribeTopSpaceTablesRequest,
            opts: Dict = None,
    ) -> models.DescribeTopSpaceTablesResponse:
        """
        获取实例Top表的实时空间统计信息，默认返回按大小排序。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTopSpaceTables"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTopSpaceTablesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTopSpaceTablesV2(
            self,
            request: models.DescribeTopSpaceTablesV2Request,
            opts: Dict = None,
    ) -> models.DescribeTopSpaceTablesV2Response:
        """
        表级空间 Top 对象查询（融合接口，多产品统一入口），按 SortBy 指定的排序字段返回实例内空间占用 Top N 的表/集合。支持产品：mysql（云数据库 MySQL）、cynosdb（TDSQL-C MySQL 版）、mongodb（云数据库 MongoDB）、postgres（云数据库 PostgreSQL）、dcdb（TDSQL MySQL 版）、tdsql（TDSQL）、mariadb（云数据库 MariaDB）、sqlserver（云数据库 SQL Server）。返回值根据产品类型返回对应字段：MySQL 系列返回 MysqlObjects，PostgreSQL 返回 PostgresObjects（PG 的 relation/bloat 字段与 MySQL 语义不同），MongoDB 返回 MongodbObjects，SQL Server 返回 SqlServerObjects（TableName 为库内限定名 schema.table）。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTopSpaceTablesV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTopSpaceTablesV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUserAutonomyProfile(
            self,
            request: models.DescribeUserAutonomyProfileRequest,
            opts: Dict = None,
    ) -> models.DescribeUserAutonomyProfileResponse:
        """
        自治中心-终止自治任务（单次）；注意： 接口调用需要加白名单。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUserAutonomyProfile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUserAutonomyProfileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUserSqlAdvice(
            self,
            request: models.DescribeUserSqlAdviceRequest,
            opts: Dict = None,
    ) -> models.DescribeUserSqlAdviceResponse:
        """
        获取SQL优化建议。【产品用户回馈，此接口限免开放，后续将并入dbbrain专业版】
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUserSqlAdvice"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUserSqlAdviceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def KillMySqlThreads(
            self,
            request: models.KillMySqlThreadsRequest,
            opts: Dict = None,
    ) -> models.KillMySqlThreadsResponse:
        """
        根据会话ID中断当前会话，该接口分为两次提交：第一次为预提交阶段，Stage为"Prepare"，得到的返回值包含SqlExecId；第二次为确认提交， Stage为"Commit"， 将SqlExecId的值作为参数传入，最终终止会话进程。注意：Prepare请求与Commit请求的间隔不能超过10秒，否则Prepare阶段生成的执行凭证（SqlExecId）将过期失效，Commit操作不会执行任何kill动作。
        """
        
        kwargs = {}
        kwargs["action"] = "KillMySqlThreads"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.KillMySqlThreadsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAlarmPolicy(
            self,
            request: models.ModifyAlarmPolicyRequest,
            opts: Dict = None,
    ) -> models.ModifyAlarmPolicyResponse:
        """
        修改告警策略
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAlarmPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAlarmPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAuditService(
            self,
            request: models.ModifyAuditServiceRequest,
            opts: Dict = None,
    ) -> models.ModifyAuditServiceResponse:
        """
        修改审计配置相关信息，如高频存储时长等
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAuditService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAuditServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDiagDBInstanceConf(
            self,
            request: models.ModifyDiagDBInstanceConfRequest,
            opts: Dict = None,
    ) -> models.ModifyDiagDBInstanceConfResponse:
        """
        修改实例的配置信息。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDiagDBInstanceConf"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDiagDBInstanceConfResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySqlFilters(
            self,
            request: models.ModifySqlFiltersRequest,
            opts: Dict = None,
    ) -> models.ModifySqlFiltersResponse:
        """
        更改实例限流任务状态，目前仅用于终止限流。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySqlFilters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySqlFiltersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyUserAutonomyProfile(
            self,
            request: models.ModifyUserAutonomyProfileRequest,
            opts: Dict = None,
    ) -> models.ModifyUserAutonomyProfileResponse:
        """
        自治中心-终止自治任务（单次）；注意：接口需要加白名单。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyUserAutonomyProfile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyUserAutonomyProfileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenAuditService(
            self,
            request: models.OpenAuditServiceRequest,
            opts: Dict = None,
    ) -> models.OpenAuditServiceResponse:
        """
        开启数据库审计服务
        """
        
        kwargs = {}
        kwargs["action"] = "OpenAuditService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenAuditServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateAgentSwitch(
            self,
            request: models.UpdateAgentSwitchRequest,
            opts: Dict = None,
    ) -> models.UpdateAgentSwitchResponse:
        """
        更新agent状态（停止或重连Agent）
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateAgentSwitch"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateAgentSwitchResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateDatabaseAutonomyStatus(
            self,
            request: models.UpdateDatabaseAutonomyStatusRequest,
            opts: Dict = None,
    ) -> models.UpdateDatabaseAutonomyStatusResponse:
        """
        设置数据库自治功能的开关状态。当前支持 MongoDB 的索引推荐（AutoIndexAdvice）功能的开启或关闭。
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateDatabaseAutonomyStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateDatabaseAutonomyStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateMonitorSwitch(
            self,
            request: models.UpdateMonitorSwitchRequest,
            opts: Dict = None,
    ) -> models.UpdateMonitorSwitchResponse:
        """
        更新Agent实例状态（停止或重连实例）
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateMonitorSwitch"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateMonitorSwitchResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def VerifyUserAccount(
            self,
            request: models.VerifyUserAccountRequest,
            opts: Dict = None,
    ) -> models.VerifyUserAccountResponse:
        """
        验证用户数据库账号权限，获取会话token。
        """
        
        kwargs = {}
        kwargs["action"] = "VerifyUserAccount"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.VerifyUserAccountResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)