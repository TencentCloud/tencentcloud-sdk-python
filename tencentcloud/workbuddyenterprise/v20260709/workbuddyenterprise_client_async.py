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
from tencentcloud.workbuddyenterprise.v20260709 import models
from typing import Dict


class WorkbuddyenterpriseClient(AbstractClient):
    _apiVersion = '2026-07-09'
    _endpoint = 'workbuddyenterprise.tencentcloudapi.com'
    _service = 'workbuddyenterprise'

    async def BindExternalAgent(
            self,
            request: models.BindExternalAgentRequest,
            opts: Dict = None,
    ) -> models.BindExternalAgentResponse:
        """
        把外部 agent 绑定到某 managed agent
        """
        
        kwargs = {}
        kwargs["action"] = "BindExternalAgent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindExternalAgentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAgent(
            self,
            request: models.CreateAgentRequest,
            opts: Dict = None,
    ) -> models.CreateAgentResponse:
        """
        创建一个新的 Managed Agent，同时自动生成 default 版本。配置采用 Manifest v2.0。

        Manifest v2.0结构见数据结构 AgentManifest，字段明细与校验规则见[《Agent Manifest 字段说明》](https://cloud.tencent.com/document/product/1831/139534)。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAgent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAgentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAgentMemoryEdit(
            self,
            request: models.CreateAgentMemoryEditRequest,
            opts: Dict = None,
    ) -> models.CreateAgentMemoryEditResponse:
        """
        按 Scope 提交一条自然语言修改指令，立即返回受理状态，最终结果通过 DescribeAgentMemorySummary 的 LatestEdit 查看。Scope=AGENT 仅创建人与管理员；Scope=USER 修改调用者本人的个人记忆，本人尚无记忆时直接返回 NO_CHANGE 且不创建 Space。同一 Space 的修改串行排队。记忆已关闭的 Agent 不接受修改。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAgentMemoryEdit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAgentMemoryEditResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAgentMemoryEvolutionReview(
            self,
            request: models.CreateAgentMemoryEvolutionReviewRequest,
            opts: Dict = None,
    ) -> models.CreateAgentMemoryEvolutionReviewResponse:
        """
        整轮批准或驳回，仅 Agent 创建人与管理员可调用。批准发布所有未被单条驳回的变更，整轮驳回全部不发布。提交时实时校验：这一轮必须仍在待审；批准时重新拉取变更，确认没有未确认的冲突组（整轮驳回不受限）。批准不等于已写入：受理时 Status 恒为 SUBMITTING，后台跟踪到 SUCCEEDED 才算生效。同一轮的修正与审批按序处理；ClientToken 防止重复点击产生两次审批。记忆已关闭的 Agent 不接受审批。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAgentMemoryEvolutionReview"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAgentMemoryEvolutionReviewResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAgentMemoryImport(
            self,
            request: models.CreateAgentMemoryImportRequest,
            opts: Dict = None,
    ) -> models.CreateAgentMemoryImportResponse:
        """
        按 Scope 导入文本：后端切分（每段不超过 9000 个字符）并按顺序逐段写入，立即返回受理结果，进度通过 DescribeAgentMemorySummary 的 LatestImport 查看。Content 最多 100000 个 Unicode 字符，切分后最多 50 段。同一 Space 上一次导入未结束时返回 ResourceInUse.MemoryImportRunning。重试：重新提交同一段文本即可，24 小时内已成功的段由平台去重复用，只重写失败的段。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAgentMemoryImport"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAgentMemoryImportResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAgentSession(
            self,
            request: models.CreateAgentSessionRequest,
            opts: Dict = None,
    ) -> models.CreateAgentSessionResponse:
        """
        为指定 Agent 创建新的会话，返回会话 ID 和聊天凭证。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAgentSession"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAgentSessionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAgentVersion(
            self,
            request: models.CreateAgentVersionRequest,
            opts: Dict = None,
    ) -> models.CreateAgentVersionResponse:
        """
        完全新建版本：外部准备完整 Manifest 后直接传入，不引用任何已有版本。
        Manifest v2.0结构见数据结构 AgentManifest，字段明细与校验规则见[《Agent Manifest 字段说明》](https://cloud.tencent.com/document/product/1831/139534)。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAgentVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAgentVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAgentVersionFromSource(
            self,
            request: models.CreateAgentVersionFromSourceRequest,
            opts: Dict = None,
    ) -> models.CreateAgentVersionFromSourceResponse:
        """
        基于源版本创建新版本：Manifest / Model / Description 传入即整体覆盖，未传则沿用源版本。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAgentVersionFromSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAgentVersionFromSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateScheduledTask(
            self,
            request: models.CreateScheduledTaskRequest,
            opts: Dict = None,
    ) -> models.CreateScheduledTaskResponse:
        """
        创建自动化任务。AgentConfig 由上游传入，managed-agent 仅做协议透传。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateScheduledTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateScheduledTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAgent(
            self,
            request: models.DeleteAgentRequest,
            opts: Dict = None,
    ) -> models.DeleteAgentResponse:
        """
        删除指定的 Agent 及其所有版本。删除后不可恢复。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAgent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAgentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteScheduledTask(
            self,
            request: models.DeleteScheduledTaskRequest,
            opts: Dict = None,
    ) -> models.DeleteScheduledTaskResponse:
        """
        删除指定的自动化任务。删除后不可恢复。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteScheduledTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteScheduledTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSessionArtifactList(
            self,
            request: models.DeleteSessionArtifactListRequest,
            opts: Dict = None,
    ) -> models.DeleteSessionArtifactListResponse:
        """
        删除指定的物料，删除后不可恢复。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSessionArtifactList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSessionArtifactListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgent(
            self,
            request: models.DescribeAgentRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentResponse:
        """
        查询单个 Agent 的详细信息，包括基础配置和路由配置。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentList(
            self,
            request: models.DescribeAgentListRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentListResponse:
        """
        查询当前企业的 Agent 列表，支持分页、过滤和排序。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentMemoryEvolution(
            self,
            request: models.DescribeAgentMemoryEvolutionRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentMemoryEvolutionResponse:
        """
        审批详情：变更列表、冲突组、单条驳回状态与审批历史，仅 Agent 创建人与管理员可调用。变更由服务端向 kinfra 拉全后在内存里分页（Offset / Limit 分页的是 ChangeSet），并顺带刷新计数。待审的记录读取变更失败时直接返回 ResourceUnavailable.MemoryBackend；已结束的记录读取失败时 ChangesUnavailable=true。来源只含脱敏后的 domain / topic，不返回来源 Space。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentMemoryEvolution"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentMemoryEvolutionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentMemoryEvolutionList(
            self,
            request: models.DescribeAgentMemoryEvolutionListRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentMemoryEvolutionListResponse:
        """
        该版本的进化记录，仅 Agent 创建人与管理员可调用。打开时服务端先立即向 kinfra 拉取一次（按 Space 限频，拉取失败不影响列表，返回已有数据）。Status=PENDING_REVIEW 时的 TotalCount 是“进化记录”页签红点的数据源。记忆关闭时仍可查看已有记录。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentMemoryEvolutionList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentMemoryEvolutionListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentMemorySummary(
            self,
            request: models.DescribeAgentMemorySummaryRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentMemorySummaryResponse:
        """
        一次返回该版本两级记忆的概览，以及最近一次对话修改与最近一次导入。Agent 级（AgentMemory）仅创建人与管理员可见，其他人只返回 Visible=false 且不含任何内容；个人级（UserMemory）恒为调用者本人，管理员也看不到他人的。只读平台已保存的概览，不触发重新生成，不创建 Space。记忆关闭时已有概览照常返回并带 MemoryEnabled=false。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentMemorySummary"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentMemorySummaryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentSession(
            self,
            request: models.DescribeAgentSessionRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentSessionResponse:
        """
        查询单个 Agent 会话详情：返回会话基础信息（会话名称 / Agent / 版本 / 状态 / 来源 / 发起人）与可用的聊天接入点列表（EndpointSet）。数据面鉴权走 DescribeUserAccessToken 的用户级访问令牌。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentSession"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentSessionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentSessionList(
            self,
            request: models.DescribeAgentSessionListRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentSessionListResponse:
        """
        分页查询企业下所有会话（跨 Agent）：支持按 SessionId / Status / AgentId / UserId 过滤，按创建 / 更新时间排序，返回会话摘要列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentSessionList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentSessionListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentVersion(
            self,
            request: models.DescribeAgentVersionRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentVersionResponse:
        """
        查询单个版本的详细信息，包括 Manifest、Model、状态等。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentVersionList(
            self,
            request: models.DescribeAgentVersionListRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentVersionListResponse:
        """
        查询指定 Agent 下的版本列表，支持分页和版本类型过滤。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentVersionList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentVersionListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBuiltinModelList(
            self,
            request: models.DescribeBuiltinModelListRequest,
            opts: Dict = None,
    ) -> models.DescribeBuiltinModelListResponse:
        """
        查询当前企业的内置模型列表，支持分页与过滤，内置模型由平台预置，企业可按需启用/停用。过滤字段支持：ModelId（模型ID，模糊）、Name（模型名称，模糊）、Vendor（供应商，模糊）、Status（状态，精确：enabled/disabled）。出参中的 SupportsThinking、ThinkingLevels、DefaultThinkingLevel、CanDisableThinking 描述模型的思考能力，用于配置 Agent 版本 Manifest 中的 thinking。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBuiltinModelList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBuiltinModelListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeConnectorList(
            self,
            request: models.DescribeConnectorListRequest,
            opts: Dict = None,
    ) -> models.DescribeConnectorListResponse:
        """
        查询指定企业下的连接器列表（PageNumber/PageSize 分页，支持名称模糊与状态、来源过滤）。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeConnectorList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeConnectorListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeExpertList(
            self,
            request: models.DescribeExpertListRequest,
            opts: Dict = None,
    ) -> models.DescribeExpertListResponse:
        """
        分页查询 Expert 列表，支持关键词、分类、发布状态过滤。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeExpertList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeExpertListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeExternalAgent(
            self,
            request: models.DescribeExternalAgentRequest,
            opts: Dict = None,
    ) -> models.DescribeExternalAgentResponse:
        """
        查询某 managed agent 绑定的单个外部 agent 详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeExternalAgent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeExternalAgentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeExternalAgentList(
            self,
            request: models.DescribeExternalAgentListRequest,
            opts: Dict = None,
    ) -> models.DescribeExternalAgentListResponse:
        """
        列某 managed agent 绑定的外部 agent 列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeExternalAgentList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeExternalAgentListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMemoryEvolutionReviewList(
            self,
            request: models.DescribeMemoryEvolutionReviewListRequest,
            opts: Dict = None,
    ) -> models.DescribeMemoryEvolutionReviewListResponse:
        """
        跨 Agent 的待审列表：调用者作为创建人或管理员、且已开启记忆的所有 Agent 下的进化记录，供管理台首页待办与侧栏角标使用。云下普通成员只看自己创建的 Agent，超管与云上调用者不收敛。数据来自 WMA 待办表，不实时查询 kinfra，最多滞后一个发现周期（默认 15 分钟加抖动）。角标取数传 Limit=1 只读 TotalCount（Limit=0 按默认 20 条处理）。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMemoryEvolutionReviewList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMemoryEvolutionReviewListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMessageEventList(
            self,
            request: models.DescribeMessageEventListRequest,
            opts: Dict = None,
    ) -> models.DescribeMessageEventListResponse:
        """
        按 Session 分页查询消息事件
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMessageEventList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMessageEventListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeScheduledTask(
            self,
            request: models.DescribeScheduledTaskRequest,
            opts: Dict = None,
    ) -> models.DescribeScheduledTaskResponse:
        """
        查询单个自动化任务的详细信息。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeScheduledTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeScheduledTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeScheduledTaskList(
            self,
            request: models.DescribeScheduledTaskListRequest,
            opts: Dict = None,
    ) -> models.DescribeScheduledTaskListResponse:
        """
        分页查询自动化任务列表，支持按任务名称、状态、Agent 过滤。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeScheduledTaskList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeScheduledTaskListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeScheduledTaskLog(
            self,
            request: models.DescribeScheduledTaskLogRequest,
            opts: Dict = None,
    ) -> models.DescribeScheduledTaskLogResponse:
        """
        查询单条自动化任务执行日志的详细信息。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeScheduledTaskLog"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeScheduledTaskLogResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeScheduledTaskLogList(
            self,
            request: models.DescribeScheduledTaskLogListRequest,
            opts: Dict = None,
    ) -> models.DescribeScheduledTaskLogListResponse:
        """
        分页查询自动化任务执行日志列表，支持状态和时间范围过滤，可选返回聚合统计。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeScheduledTaskLogList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeScheduledTaskLogListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSessionArtifactDownloadUrl(
            self,
            request: models.DescribeSessionArtifactDownloadUrlRequest,
            opts: Dict = None,
    ) -> models.DescribeSessionArtifactDownloadUrlResponse:
        """
        获取会话物料下载链接。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSessionArtifactDownloadUrl"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSessionArtifactDownloadUrlResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSessionArtifactList(
            self,
            request: models.DescribeSessionArtifactListRequest,
            opts: Dict = None,
    ) -> models.DescribeSessionArtifactListResponse:
        """
        分页查询会话物料列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSessionArtifactList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSessionArtifactListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSkillList(
            self,
            request: models.DescribeSkillListRequest,
            opts: Dict = None,
    ) -> models.DescribeSkillListResponse:
        """
        分页查询 Skill 列表，支持关键词、分类、发布状态过滤。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSkillList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSkillListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUserAccessToken(
            self,
            request: models.DescribeUserAccessTokenRequest,
            opts: Dict = None,
    ) -> models.DescribeUserAccessTokenResponse:
        """
        根据调用者的 Uin / SubAccountUin 调用 OneID 换取用户级 access_token。换取到的 token 是 OneID 用户身份的短期凭证，供调用方以用户身份访问 OneID 开平接口。默认开启 JIT，SubAccountUin 不存在时自动在目标企业下创建影子用户。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUserAccessToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUserAccessTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def MigrateAgentSession(
            self,
            request: models.MigrateAgentSessionRequest,
            opts: Dict = None,
    ) -> models.MigrateAgentSessionResponse:
        """
        将指定会话迁移到目标版本。SessionID / RuntimeID 保持不变，通过 AgentOS UpdateSession 在原沙箱上更新 manifest 到新版本；AgentId 必须与原 Session 一致（禁止跨 Agent 迁移）；ChatToken 复用旧值不轮转。
        """
        
        kwargs = {}
        kwargs["action"] = "MigrateAgentSession"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.MigrateAgentSessionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAgent(
            self,
            request: models.ModifyAgentRequest,
            opts: Dict = None,
    ) -> models.ModifyAgentResponse:
        """
        修改 Agent 基础信息（名称、描述、头像）。AgentName / Description / AvatarUrl 均为可选，仅传递需要更新的字段。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAgent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAgentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAgentA2AConfig(
            self,
            request: models.ModifyAgentA2AConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyAgentA2AConfigResponse:
        """
        修改 Agent 的 A2A 配置。A2AEnabled 是 Agent 级唯一开关，与具体版本和流量分发策略无关。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAgentA2AConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAgentA2AConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAgentMemoryEvolutionChange(
            self,
            request: models.ModifyAgentMemoryEvolutionChangeRequest,
            opts: Dict = None,
    ) -> models.ModifyAgentMemoryEvolutionChangeResponse:
        """
        修正一条待审变更：标题与正文、冲突选边、驳回或取消驳回本条，仅 Agent 创建人与管理员可调用。Title / Body / Rejected 未传即不改，至少要有一项改动；RejectReason 只在 Rejected=true 时使用。这一轮必须仍在待审。修正与审批按 Run 串行，另一个操作进行中时返回 ResourceInUse.MemoryEvolutionBusy。成功后返回修正后的该条变更与重新拉全计算的计数。不开放 Domain / Topic 编辑。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAgentMemoryEvolutionChange"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAgentMemoryEvolutionChangeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAgentRouting(
            self,
            request: models.ModifyAgentRoutingRequest,
            opts: Dict = None,
    ) -> models.ModifyAgentRoutingResponse:
        """
        覆盖式写入 Agent 路由配置（版本权重）。所有 VersionId 必须属于同一 Agent 且未弃用；允许空数组（下线 Agent 对外流量）；非空时权重总和须等于 1。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAgentRouting"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAgentRoutingResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAgentSession(
            self,
            request: models.ModifyAgentSessionRequest,
            opts: Dict = None,
    ) -> models.ModifyAgentSessionResponse:
        """
        修改会话名称、更新会话级配置，或两者同时进行。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAgentSession"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAgentSessionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAgentVersion(
            self,
            request: models.ModifyAgentVersionRequest,
            opts: Dict = None,
    ) -> models.ModifyAgentVersionResponse:
        """
        原地更新 default 或 test 版本的 Manifest / Model / Description / SandboxTemplateId / ConnectorSet，五个可选字段至少提供一个。ConnectorSet 为全量覆盖语义：缺省表示不改动连接器绑定；空数组表示解绑全部连接器。
        Manifest v2.0结构见数据结构 AgentManifest，字段明细与校验规则见[《Agent Manifest 字段说明》](https://cloud.tencent.com/document/product/1831/139534)。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAgentVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAgentVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyScheduledTask(
            self,
            request: models.ModifyScheduledTaskRequest,
            opts: Dict = None,
    ) -> models.ModifyScheduledTaskResponse:
        """
        部分更新自动化任务配置（Patch 语义：仅传递需要更新的字段），支持启停状态切换。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyScheduledTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyScheduledTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def TriggerScheduledTask(
            self,
            request: models.TriggerScheduledTaskRequest,
            opts: Dict = None,
    ) -> models.TriggerScheduledTaskResponse:
        """
        手动触发一次自动化任务执行，返回执行日志 ID。
        """
        
        kwargs = {}
        kwargs["action"] = "TriggerScheduledTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.TriggerScheduledTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindExternalAgent(
            self,
            request: models.UnbindExternalAgentRequest,
            opts: Dict = None,
    ) -> models.UnbindExternalAgentResponse:
        """
        解除外部 agent 与 managed agent 的绑定
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindExternalAgent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindExternalAgentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UploadSessionAttachment(
            self,
            request: models.UploadSessionAttachmentRequest,
            opts: Dict = None,
    ) -> models.UploadSessionAttachmentResponse:
        """
        向已有会话上传一份附件。调用方需要具备该会话的写入权限。文件内容使用标准 Base64 编码，保存成功后返回产物 ID，可在该会话的下一条消息中引用。
        """
        
        kwargs = {}
        kwargs["action"] = "UploadSessionAttachment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UploadSessionAttachmentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)