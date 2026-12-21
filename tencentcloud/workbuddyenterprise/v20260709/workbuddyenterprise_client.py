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

import json

from tencentcloud.common.exception.tencent_cloud_sdk_exception import TencentCloudSDKException
from tencentcloud.common.abstract_client import AbstractClient
from tencentcloud.workbuddyenterprise.v20260709 import models


class WorkbuddyenterpriseClient(AbstractClient):
    _apiVersion = '2026-07-09'
    _endpoint = 'workbuddyenterprise.tencentcloudapi.com'
    _service = 'workbuddyenterprise'


    def BindExternalAgent(self, request):
        r"""把外部 agent 绑定到某 managed agent

        :param request: Request instance for BindExternalAgent.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.BindExternalAgentRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.BindExternalAgentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BindExternalAgent", params, headers=headers)
            response = json.loads(body)
            model = models.BindExternalAgentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAgent(self, request):
        r"""创建一个新的 Managed Agent，同时自动生成 default 版本。配置采用 Manifest v2.0。

        Manifest v2.0结构见数据结构 AgentManifest，字段明细与校验规则见[《Agent Manifest 字段说明》](https://cloud.tencent.com/document/product/1831/139534)。

        :param request: Request instance for CreateAgent.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAgent", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAgentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAgentMemoryEdit(self, request):
        r"""按 Scope 提交一条自然语言修改指令，立即返回受理状态，最终结果通过 DescribeAgentMemorySummary 的 LatestEdit 查看。Scope=AGENT 仅创建人与管理员；Scope=USER 修改调用者本人的个人记忆，本人尚无记忆时直接返回 NO_CHANGE 且不创建 Space。同一 Space 的修改串行排队。记忆已关闭的 Agent 不接受修改。

        :param request: Request instance for CreateAgentMemoryEdit.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentMemoryEditRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentMemoryEditResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAgentMemoryEdit", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAgentMemoryEditResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAgentMemoryEvolutionReview(self, request):
        r"""整轮批准或驳回，仅 Agent 创建人与管理员可调用。批准发布所有未被单条驳回的变更，整轮驳回全部不发布。提交时实时校验：这一轮必须仍在待审；批准时重新拉取变更，确认没有未确认的冲突组（整轮驳回不受限）。批准不等于已写入：受理时 Status 恒为 SUBMITTING，后台跟踪到 SUCCEEDED 才算生效。同一轮的修正与审批按序处理；ClientToken 防止重复点击产生两次审批。记忆已关闭的 Agent 不接受审批。

        :param request: Request instance for CreateAgentMemoryEvolutionReview.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentMemoryEvolutionReviewRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentMemoryEvolutionReviewResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAgentMemoryEvolutionReview", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAgentMemoryEvolutionReviewResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAgentMemoryImport(self, request):
        r"""按 Scope 导入文本：后端切分（每段不超过 9000 个字符）并按顺序逐段写入，立即返回受理结果，进度通过 DescribeAgentMemorySummary 的 LatestImport 查看。Content 最多 100000 个 Unicode 字符，切分后最多 50 段。同一 Space 上一次导入未结束时返回 ResourceInUse.MemoryImportRunning。重试：重新提交同一段文本即可，24 小时内已成功的段由平台去重复用，只重写失败的段。

        :param request: Request instance for CreateAgentMemoryImport.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentMemoryImportRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentMemoryImportResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAgentMemoryImport", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAgentMemoryImportResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAgentSession(self, request):
        r"""为指定 Agent 创建新的会话，返回会话 ID 和聊天凭证。

        :param request: Request instance for CreateAgentSession.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentSessionRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentSessionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAgentSession", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAgentSessionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAgentVersion(self, request):
        r"""完全新建版本：外部准备完整 Manifest 后直接传入，不引用任何已有版本。
        Manifest v2.0结构见数据结构 AgentManifest，字段明细与校验规则见[《Agent Manifest 字段说明》](https://cloud.tencent.com/document/product/1831/139534)。

        :param request: Request instance for CreateAgentVersion.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentVersionRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentVersionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAgentVersion", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAgentVersionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAgentVersionFromSource(self, request):
        r"""基于源版本创建新版本：Manifest / Model / Description 传入即整体覆盖，未传则沿用源版本。

        :param request: Request instance for CreateAgentVersionFromSource.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentVersionFromSourceRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateAgentVersionFromSourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAgentVersionFromSource", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAgentVersionFromSourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateScheduledTask(self, request):
        r"""创建自动化任务。AgentConfig 由上游传入，managed-agent 仅做协议透传。

        :param request: Request instance for CreateScheduledTask.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateScheduledTaskRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CreateScheduledTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateScheduledTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateScheduledTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAgent(self, request):
        r"""删除指定的 Agent 及其所有版本。删除后不可恢复。

        :param request: Request instance for DeleteAgent.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DeleteAgentRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DeleteAgentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteAgent", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAgentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteScheduledTask(self, request):
        r"""删除指定的自动化任务。删除后不可恢复。

        :param request: Request instance for DeleteScheduledTask.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DeleteScheduledTaskRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DeleteScheduledTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteScheduledTask", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteScheduledTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSessionArtifactList(self, request):
        r"""删除指定的物料，删除后不可恢复。

        :param request: Request instance for DeleteSessionArtifactList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DeleteSessionArtifactListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DeleteSessionArtifactListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSessionArtifactList", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSessionArtifactListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgent(self, request):
        r"""查询单个 Agent 的详细信息，包括基础配置和路由配置。

        :param request: Request instance for DescribeAgent.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgent", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentList(self, request):
        r"""查询当前企业的 Agent 列表，支持分页、过滤和排序。

        :param request: Request instance for DescribeAgentList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentMemoryEvolution(self, request):
        r"""审批详情：变更列表、冲突组、单条驳回状态与审批历史，仅 Agent 创建人与管理员可调用。变更由服务端向 kinfra 拉全后在内存里分页（Offset / Limit 分页的是 ChangeSet），并顺带刷新计数。待审的记录读取变更失败时直接返回 ResourceUnavailable.MemoryBackend；已结束的记录读取失败时 ChangesUnavailable=true。来源只含脱敏后的 domain / topic，不返回来源 Space。

        :param request: Request instance for DescribeAgentMemoryEvolution.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentMemoryEvolutionRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentMemoryEvolutionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentMemoryEvolution", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentMemoryEvolutionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentMemoryEvolutionList(self, request):
        r"""该版本的进化记录，仅 Agent 创建人与管理员可调用。打开时服务端先立即向 kinfra 拉取一次（按 Space 限频，拉取失败不影响列表，返回已有数据）。Status=PENDING_REVIEW 时的 TotalCount 是“进化记录”页签红点的数据源。记忆关闭时仍可查看已有记录。

        :param request: Request instance for DescribeAgentMemoryEvolutionList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentMemoryEvolutionListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentMemoryEvolutionListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentMemoryEvolutionList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentMemoryEvolutionListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentMemorySummary(self, request):
        r"""一次返回该版本两级记忆的概览，以及最近一次对话修改与最近一次导入。Agent 级（AgentMemory）仅创建人与管理员可见，其他人只返回 Visible=false 且不含任何内容；个人级（UserMemory）恒为调用者本人，管理员也看不到他人的。只读平台已保存的概览，不触发重新生成，不创建 Space。记忆关闭时已有概览照常返回并带 MemoryEnabled=false。

        :param request: Request instance for DescribeAgentMemorySummary.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentMemorySummaryRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentMemorySummaryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentMemorySummary", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentMemorySummaryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentSession(self, request):
        r"""查询单个 Agent 会话详情：返回会话基础信息（会话名称 / Agent / 版本 / 状态 / 来源 / 发起人）与可用的聊天接入点列表（EndpointSet）。数据面鉴权走 DescribeUserAccessToken 的用户级访问令牌。

        :param request: Request instance for DescribeAgentSession.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentSessionRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentSessionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentSession", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentSessionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentSessionList(self, request):
        r"""分页查询企业下所有会话（跨 Agent）：支持按 SessionId / Status / AgentId / UserId 过滤，按创建 / 更新时间排序，返回会话摘要列表。

        :param request: Request instance for DescribeAgentSessionList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentSessionListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentSessionListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentSessionList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentSessionListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentVersion(self, request):
        r"""查询单个版本的详细信息，包括 Manifest、Model、状态等。

        :param request: Request instance for DescribeAgentVersion.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentVersionRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentVersionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentVersion", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentVersionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentVersionList(self, request):
        r"""查询指定 Agent 下的版本列表，支持分页和版本类型过滤。

        :param request: Request instance for DescribeAgentVersionList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentVersionListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeAgentVersionListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentVersionList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentVersionListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBuiltinModelList(self, request):
        r"""查询当前企业的内置模型列表，支持分页与过滤，内置模型由平台预置，企业可按需启用/停用。过滤字段支持：ModelId（模型ID，模糊）、Name（模型名称，模糊）、Vendor（供应商，模糊）、Status（状态，精确：enabled/disabled）。出参中的 SupportsThinking、ThinkingLevels、DefaultThinkingLevel、CanDisableThinking 描述模型的思考能力，用于配置 Agent 版本 Manifest 中的 thinking。

        :param request: Request instance for DescribeBuiltinModelList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeBuiltinModelListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeBuiltinModelListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBuiltinModelList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBuiltinModelListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeConnectorList(self, request):
        r"""查询指定企业下的连接器列表（PageNumber/PageSize 分页，支持名称模糊与状态、来源过滤）。

        :param request: Request instance for DescribeConnectorList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeConnectorListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeConnectorListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeConnectorList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeConnectorListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeExpertList(self, request):
        r"""分页查询 Expert 列表，支持关键词、分类、发布状态过滤。

        :param request: Request instance for DescribeExpertList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeExpertListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeExpertListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeExpertList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeExpertListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeExternalAgent(self, request):
        r"""查询某 managed agent 绑定的单个外部 agent 详情

        :param request: Request instance for DescribeExternalAgent.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeExternalAgentRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeExternalAgentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeExternalAgent", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeExternalAgentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeExternalAgentList(self, request):
        r"""列某 managed agent 绑定的外部 agent 列表

        :param request: Request instance for DescribeExternalAgentList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeExternalAgentListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeExternalAgentListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeExternalAgentList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeExternalAgentListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeMemoryEvolutionReviewList(self, request):
        r"""跨 Agent 的待审列表：调用者作为创建人或管理员、且已开启记忆的所有 Agent 下的进化记录，供管理台首页待办与侧栏角标使用。云下普通成员只看自己创建的 Agent，超管与云上调用者不收敛。数据来自 WMA 待办表，不实时查询 kinfra，最多滞后一个发现周期（默认 15 分钟加抖动）。角标取数传 Limit=1 只读 TotalCount（Limit=0 按默认 20 条处理）。

        :param request: Request instance for DescribeMemoryEvolutionReviewList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeMemoryEvolutionReviewListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeMemoryEvolutionReviewListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeMemoryEvolutionReviewList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeMemoryEvolutionReviewListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeMessageEventList(self, request):
        r"""按 Session 分页查询消息事件

        :param request: Request instance for DescribeMessageEventList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeMessageEventListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeMessageEventListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeMessageEventList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeMessageEventListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeScheduledTask(self, request):
        r"""查询单个自动化任务的详细信息。

        :param request: Request instance for DescribeScheduledTask.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeScheduledTaskRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeScheduledTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeScheduledTask", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeScheduledTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeScheduledTaskList(self, request):
        r"""分页查询自动化任务列表，支持按任务名称、状态、Agent 过滤。

        :param request: Request instance for DescribeScheduledTaskList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeScheduledTaskListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeScheduledTaskListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeScheduledTaskList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeScheduledTaskListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeScheduledTaskLog(self, request):
        r"""查询单条自动化任务执行日志的详细信息。

        :param request: Request instance for DescribeScheduledTaskLog.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeScheduledTaskLogRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeScheduledTaskLogResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeScheduledTaskLog", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeScheduledTaskLogResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeScheduledTaskLogList(self, request):
        r"""分页查询自动化任务执行日志列表，支持状态和时间范围过滤，可选返回聚合统计。

        :param request: Request instance for DescribeScheduledTaskLogList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeScheduledTaskLogListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeScheduledTaskLogListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeScheduledTaskLogList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeScheduledTaskLogListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSessionArtifactDownloadUrl(self, request):
        r"""获取会话物料下载链接。

        :param request: Request instance for DescribeSessionArtifactDownloadUrl.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeSessionArtifactDownloadUrlRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeSessionArtifactDownloadUrlResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSessionArtifactDownloadUrl", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSessionArtifactDownloadUrlResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSessionArtifactList(self, request):
        r"""分页查询会话物料列表。

        :param request: Request instance for DescribeSessionArtifactList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeSessionArtifactListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeSessionArtifactListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSessionArtifactList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSessionArtifactListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSkillList(self, request):
        r"""分页查询 Skill 列表，支持关键词、分类、发布状态过滤。

        :param request: Request instance for DescribeSkillList.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeSkillListRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeSkillListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSkillList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSkillListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUserAccessToken(self, request):
        r"""根据调用者的 Uin / SubAccountUin 调用 OneID 换取用户级 access_token。换取到的 token 是 OneID 用户身份的短期凭证，供调用方以用户身份访问 OneID 开平接口。默认开启 JIT，SubAccountUin 不存在时自动在目标企业下创建影子用户。

        :param request: Request instance for DescribeUserAccessToken.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeUserAccessTokenRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.DescribeUserAccessTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUserAccessToken", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUserAccessTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def MigrateAgentSession(self, request):
        r"""将指定会话迁移到目标版本。SessionID / RuntimeID 保持不变，通过 AgentOS UpdateSession 在原沙箱上更新 manifest 到新版本；AgentId 必须与原 Session 一致（禁止跨 Agent 迁移）；ChatToken 复用旧值不轮转。

        :param request: Request instance for MigrateAgentSession.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MigrateAgentSessionRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MigrateAgentSessionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("MigrateAgentSession", params, headers=headers)
            response = json.loads(body)
            model = models.MigrateAgentSessionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAgent(self, request):
        r"""修改 Agent 基础信息（名称、描述、头像）。AgentName / Description / AvatarUrl 均为可选，仅传递需要更新的字段。

        :param request: Request instance for ModifyAgent.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAgent", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAgentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAgentA2AConfig(self, request):
        r"""修改 Agent 的 A2A 配置。A2AEnabled 是 Agent 级唯一开关，与具体版本和流量分发策略无关。

        :param request: Request instance for ModifyAgentA2AConfig.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentA2AConfigRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentA2AConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAgentA2AConfig", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAgentA2AConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAgentMemoryEvolutionChange(self, request):
        r"""修正一条待审变更：标题与正文、冲突选边、驳回或取消驳回本条，仅 Agent 创建人与管理员可调用。Title / Body / Rejected 未传即不改，至少要有一项改动；RejectReason 只在 Rejected=true 时使用。这一轮必须仍在待审。修正与审批按 Run 串行，另一个操作进行中时返回 ResourceInUse.MemoryEvolutionBusy。成功后返回修正后的该条变更与重新拉全计算的计数。不开放 Domain / Topic 编辑。

        :param request: Request instance for ModifyAgentMemoryEvolutionChange.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentMemoryEvolutionChangeRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentMemoryEvolutionChangeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAgentMemoryEvolutionChange", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAgentMemoryEvolutionChangeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAgentRouting(self, request):
        r"""覆盖式写入 Agent 路由配置（版本权重）。所有 VersionId 必须属于同一 Agent 且未弃用；允许空数组（下线 Agent 对外流量）；非空时权重总和须等于 1。

        :param request: Request instance for ModifyAgentRouting.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentRoutingRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentRoutingResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAgentRouting", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAgentRoutingResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAgentSession(self, request):
        r"""修改会话名称、更新会话级配置，或两者同时进行。

        :param request: Request instance for ModifyAgentSession.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentSessionRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentSessionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAgentSession", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAgentSessionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAgentVersion(self, request):
        r"""原地更新 default 或 test 版本的 Manifest / Model / Description / SandboxTemplateId / ConnectorSet，五个可选字段至少提供一个。ConnectorSet 为全量覆盖语义：缺省表示不改动连接器绑定；空数组表示解绑全部连接器。
        Manifest v2.0结构见数据结构 AgentManifest，字段明细与校验规则见[《Agent Manifest 字段说明》](https://cloud.tencent.com/document/product/1831/139534)。

        :param request: Request instance for ModifyAgentVersion.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentVersionRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyAgentVersionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAgentVersion", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAgentVersionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyScheduledTask(self, request):
        r"""部分更新自动化任务配置（Patch 语义：仅传递需要更新的字段），支持启停状态切换。

        :param request: Request instance for ModifyScheduledTask.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyScheduledTaskRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ModifyScheduledTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyScheduledTask", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyScheduledTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def TriggerScheduledTask(self, request):
        r"""手动触发一次自动化任务执行，返回执行日志 ID。

        :param request: Request instance for TriggerScheduledTask.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.TriggerScheduledTaskRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.TriggerScheduledTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("TriggerScheduledTask", params, headers=headers)
            response = json.loads(body)
            model = models.TriggerScheduledTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnbindExternalAgent(self, request):
        r"""解除外部 agent 与 managed agent 的绑定

        :param request: Request instance for UnbindExternalAgent.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.UnbindExternalAgentRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.UnbindExternalAgentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnbindExternalAgent", params, headers=headers)
            response = json.loads(body)
            model = models.UnbindExternalAgentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UploadSessionAttachment(self, request):
        r"""向已有会话上传一份附件。调用方需要具备该会话的写入权限。文件内容使用标准 Base64 编码，保存成功后返回产物 ID，可在该会话的下一条消息中引用。

        :param request: Request instance for UploadSessionAttachment.
        :type request: :class:`tencentcloud.workbuddyenterprise.v20260709.models.UploadSessionAttachmentRequest`
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.UploadSessionAttachmentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UploadSessionAttachment", params, headers=headers)
            response = json.loads(body)
            model = models.UploadSessionAttachmentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))