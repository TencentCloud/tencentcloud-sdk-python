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
from tencentcloud.adp.v20260520 import models


class AdpClient(AbstractClient):
    _apiVersion = '2026-05-20'
    _endpoint = 'adp.tencentcloudapi.com'
    _service = 'adp'


    def CallMCPTool(self, request):
        r"""用户在 MCP App iframe 内触发的工具调用

        :param request: Request instance for CallMCPTool.
        :type request: :class:`tencentcloud.adp.v20260520.models.CallMCPToolRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CallMCPToolResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CallMCPTool", params, headers=headers)
            response = json.loads(body)
            model = models.CallMCPToolResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CheckLabel(self, request):
        r"""校验标签

        :param request: Request instance for CheckLabel.
        :type request: :class:`tencentcloud.adp.v20260520.models.CheckLabelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CheckLabelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CheckLabel", params, headers=headers)
            response = json.loads(body)
            model = models.CheckLabelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CopyAgentFromApp(self, request):
        r"""复制 Agent（目前仅支持claw模式））

        :param request: Request instance for CopyAgentFromApp.
        :type request: :class:`tencentcloud.adp.v20260520.models.CopyAgentFromAppRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CopyAgentFromAppResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CopyAgentFromApp", params, headers=headers)
            response = json.loads(body)
            model = models.CopyAgentFromAppResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CopyApp(self, request):
        r"""复制应用

        :param request: Request instance for CopyApp.
        :type request: :class:`tencentcloud.adp.v20260520.models.CopyAppRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CopyAppResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CopyApp", params, headers=headers)
            response = json.loads(body)
            model = models.CopyAppResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAgent(self, request):
        r"""创建Agent（目前仅支持claw模式）

        :param request: Request instance for CreateAgent.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateAgentRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateAgentResponse`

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


    def CreateApp(self, request):
        r"""创建应用

        :param request: Request instance for CreateApp.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateAppRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateAppResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateApp", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAppResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAppTrigger(self, request):
        r"""CreateAppTrigger

        :param request: Request instance for CreateAppTrigger.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateAppTriggerRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateAppTriggerResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAppTrigger", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAppTriggerResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateCategory(self, request):
        r"""创建分类

        :param request: Request instance for CreateCategory.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateCategoryRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateCategoryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateCategory", params, headers=headers)
            response = json.loads(body)
            model = models.CreateCategoryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateChannel(self, request):
        r"""创建渠道（通过scene区分B端应用发布渠道与C端IM渠道）

        :param request: Request instance for CreateChannel.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateChannelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateChannelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateChannel", params, headers=headers)
            response = json.loads(body)
            model = models.CreateChannelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateConversation(self, request):
        r"""新建会话

        :param request: Request instance for CreateConversation.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateConversationRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateConversationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateConversation", params, headers=headers)
            response = json.loads(body)
            model = models.CreateConversationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateKB(self, request):
        r"""创建知识库

        :param request: Request instance for CreateKB.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateKBRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateKBResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateKB", params, headers=headers)
            response = json.loads(body)
            model = models.CreateKBResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateLabel(self, request):
        r"""创建标签

        :param request: Request instance for CreateLabel.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateLabelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateLabelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateLabel", params, headers=headers)
            response = json.loads(body)
            model = models.CreateLabelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateMsgRecordCategory(self, request):
        r"""创建一条消息记录分类，支持指定分类名称与父分类（ParentId 为 0 时表示一级分类）

        :param request: Request instance for CreateMsgRecordCategory.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateMsgRecordCategoryRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateMsgRecordCategoryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateMsgRecordCategory", params, headers=headers)
            response = json.loads(body)
            model = models.CreateMsgRecordCategoryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreatePlugin(self, request):
        r"""获取插件详情

        :param request: Request instance for CreatePlugin.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreatePluginRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreatePluginResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreatePlugin", params, headers=headers)
            response = json.loads(body)
            model = models.CreatePluginResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreatePromptTemplate(self, request):
        r"""创建提示词模板

        :param request: Request instance for CreatePromptTemplate.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreatePromptTemplateRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreatePromptTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreatePromptTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.CreatePromptTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreatePromptTemplateLabel(self, request):
        r"""创建提示词模板标签

        :param request: Request instance for CreatePromptTemplateLabel.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreatePromptTemplateLabelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreatePromptTemplateLabelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreatePromptTemplateLabel", params, headers=headers)
            response = json.loads(body)
            model = models.CreatePromptTemplateLabelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateQAGenerationTask(self, request):
        r"""创建 QA 生成任务

        :param request: Request instance for CreateQAGenerationTask.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateQAGenerationTaskRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateQAGenerationTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateQAGenerationTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateQAGenerationTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateQAList(self, request):
        r"""批量创建 QA

        :param request: Request instance for CreateQAList.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateQAListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateQAListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateQAList", params, headers=headers)
            response = json.loads(body)
            model = models.CreateQAListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateRelease(self, request):
        r"""新增发布任务

        :param request: Request instance for CreateRelease.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateReleaseRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateReleaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateRelease", params, headers=headers)
            response = json.loads(body)
            model = models.CreateReleaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSSEToken(self, request):
        r"""创建 SSE Token

        :param request: Request instance for CreateSSEToken.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateSSETokenRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateSSETokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSSEToken", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSSETokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSimilarQuestion(self, request):
        r"""创建相似问生成任务

        :param request: Request instance for CreateSimilarQuestion.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateSimilarQuestionRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateSimilarQuestionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSimilarQuestion", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSimilarQuestionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSkill(self, request):
        r"""创建skill

        :param request: Request instance for CreateSkill.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateSkillRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateSkillResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSkill", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSkillResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSkillShare(self, request):
        r"""提交自定义Skill至企业级共享审批（两段式：提交→审批→回调创建共享任务）

        :param request: Request instance for CreateSkillShare.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateSkillShareRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateSkillShareResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSkillShare", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSkillShareResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSpace(self, request):
        r"""创建空间

        :param request: Request instance for CreateSpace.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateSpaceRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSpace", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateVariable(self, request):
        r"""创建参数变量

        :param request: Request instance for CreateVariable.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateVariableRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateVariableResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateVariable", params, headers=headers)
            response = json.loads(body)
            model = models.CreateVariableResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateWebSocketToken(self, request):
        r"""创建 WebSocket Token

        :param request: Request instance for CreateWebSocketToken.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateWebSocketTokenRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateWebSocketTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateWebSocketToken", params, headers=headers)
            response = json.loads(body)
            model = models.CreateWebSocketTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateWorkflowRun(self, request):
        r"""本接口用来创建工作流的异步运行实例，创建成功后工作流会在后台异步运行，接口返回工作流运行实例ID（WorkflowRunId）等信息。后面可通过调用DescribeWorkflowRun接口查工作流运行的详情。
        注意：工作流的异步运行是基于应用的，需要先把对应的应用配置成“单工作流模式”，才能创建成功。

        :param request: Request instance for CreateWorkflowRun.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateWorkflowRunRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateWorkflowRunResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateWorkflowRun", params, headers=headers)
            response = json.loads(body)
            model = models.CreateWorkflowRunResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateWorkspaceCredential(self, request):
        r"""创建工作空间凭证

        :param request: Request instance for CreateWorkspaceCredential.
        :type request: :class:`tencentcloud.adp.v20260520.models.CreateWorkspaceCredentialRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.CreateWorkspaceCredentialResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateWorkspaceCredential", params, headers=headers)
            response = json.loads(body)
            model = models.CreateWorkspaceCredentialResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAgent(self, request):
        r"""删除Agent

        :param request: Request instance for DeleteAgent.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteAgentRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteAgentResponse`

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


    def DeleteApp(self, request):
        r"""删除应用

        :param request: Request instance for DeleteApp.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteAppRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteAppResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteApp", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAppResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAppTrigger(self, request):
        r"""DeleteAppTrigger

        :param request: Request instance for DeleteAppTrigger.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteAppTriggerRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteAppTriggerResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteAppTrigger", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAppTriggerResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteCategory(self, request):
        r"""删除分类

        :param request: Request instance for DeleteCategory.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteCategoryRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteCategoryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteCategory", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteCategoryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteChannel(self, request):
        r"""删除渠道（通过scene区分场景）

        :param request: Request instance for DeleteChannel.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteChannelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteChannelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteChannel", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteChannelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteConversation(self, request):
        r"""删除会话

        :param request: Request instance for DeleteConversation.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteConversationRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteConversationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteConversation", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteConversationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteDocList(self, request):
        r"""批量删除文档

        :param request: Request instance for DeleteDocList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteDocListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteDocListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteDocList", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteDocListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteKB(self, request):
        r"""删除知识库

        :param request: Request instance for DeleteKB.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteKBRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteKBResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteKB", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteKBResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteLabelList(self, request):
        r"""批量删除标签

        :param request: Request instance for DeleteLabelList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteLabelListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteLabelListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteLabelList", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteLabelListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteMsgRecordCategory(self, request):
        r"""删除指定的消息记录分类

        :param request: Request instance for DeleteMsgRecordCategory.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteMsgRecordCategoryRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteMsgRecordCategoryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteMsgRecordCategory", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteMsgRecordCategoryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeletePlugin(self, request):
        r"""修改插件

        :param request: Request instance for DeletePlugin.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeletePluginRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeletePluginResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeletePlugin", params, headers=headers)
            response = json.loads(body)
            model = models.DeletePluginResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeletePromptTemplate(self, request):
        r"""删除提示词模板

        :param request: Request instance for DeletePromptTemplate.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeletePromptTemplateRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeletePromptTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeletePromptTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.DeletePromptTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeletePromptTemplateLabel(self, request):
        r"""删除提示词模板标签

        :param request: Request instance for DeletePromptTemplateLabel.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeletePromptTemplateLabelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeletePromptTemplateLabelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeletePromptTemplateLabel", params, headers=headers)
            response = json.loads(body)
            model = models.DeletePromptTemplateLabelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteQAList(self, request):
        r"""批量删除 QA

        :param request: Request instance for DeleteQAList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteQAListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteQAListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteQAList", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteQAListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSkill(self, request):
        r"""删除自定义 Skill  鉴权：创建者 ∨ (编辑权限 ∧ 删除权限） 拒绝场景：非 Custom 类型 / 已共享 / 安全检测中 / 上架审批中 / 下架审批中

        :param request: Request instance for DeleteSkill.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteSkillRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteSkillResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSkill", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSkillResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSkillShare(self, request):
        r"""提交共享 Skill 下架审批（v2，两段式：提交→审批→回调下架共享 Skill） 鉴权：删除权 拒绝场景：未共享 / 上架审批中 / 下架审批中

        :param request: Request instance for DeleteSkillShare.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteSkillShareRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteSkillShareResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSkillShare", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSkillShareResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSpace(self, request):
        r"""删除空间

        :param request: Request instance for DeleteSpace.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteSpaceRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSpace", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteVariable(self, request):
        r"""删除参数变量

        :param request: Request instance for DeleteVariable.
        :type request: :class:`tencentcloud.adp.v20260520.models.DeleteVariableRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DeleteVariableResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteVariable", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteVariableResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAccountList(self, request):
        r"""查看企业下的员工列表

        :param request: Request instance for DescribeAccountList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAccountListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAccountListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAccountList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAccountListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentDetail(self, request):
        r"""查询 Agent 详情

        :param request: Request instance for DescribeAgentDetail.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAgentDetailRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAgentDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentReleasePreviewList(self, request):
        r"""获取应用下 Agent 的发布预览列表

        :param request: Request instance for DescribeAgentReleasePreviewList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAgentReleasePreviewListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAgentReleasePreviewListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentReleasePreviewList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentReleasePreviewListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentSummaryList(self, request):
        r"""查询 Agent 摘要信息列表

        :param request: Request instance for DescribeAgentSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAgentSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAgentSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeApp(self, request):
        r"""获取应用信息

        :param request: Request instance for DescribeApp.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAppRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAppResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeApp", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAppResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAppStatisticsOverview(self, request):
        r"""查询应用视图下的调用统计总览，包含总调用次数、调用成功率、总tokens平均耗时及首tokens平均耗时；RAG 应用额外返回各回复方式的调用次数及占比，用于绘制饼图

        :param request: Request instance for DescribeAppStatisticsOverview.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAppStatisticsOverviewRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAppStatisticsOverviewResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAppStatisticsOverview", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAppStatisticsOverviewResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAppSummaryList(self, request):
        r"""获取应用摘要列表

        :param request: Request instance for DescribeAppSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAppSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAppSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAppSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAppSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAppTrigger(self, request):
        r"""DescribeAppTrigger

        :param request: Request instance for DescribeAppTrigger.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAppTriggerRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAppTriggerResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAppTrigger", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAppTriggerResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAppTriggerInstance(self, request):
        r"""DescribeAppTriggerInstance

        :param request: Request instance for DescribeAppTriggerInstance.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAppTriggerInstanceRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAppTriggerInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAppTriggerInstance", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAppTriggerInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAppTriggerRunLogList(self, request):
        r"""DescribeAppTriggerRunLogList

        :param request: Request instance for DescribeAppTriggerRunLogList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAppTriggerRunLogListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAppTriggerRunLogListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAppTriggerRunLogList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAppTriggerRunLogListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAppTriggerSummaryList(self, request):
        r"""DescribeAppTriggerSummaryList

        :param request: Request instance for DescribeAppTriggerSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAppTriggerSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAppTriggerSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAppTriggerSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAppTriggerSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAuditLogList(self, request):
        r"""查看操作日志列表

        :param request: Request instance for DescribeAuditLogList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAuditLogListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAuditLogListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAuditLogList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAuditLogListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAuditLogMeta(self, request):
        r"""获取审计日志元信息

        :param request: Request instance for DescribeAuditLogMeta.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeAuditLogMetaRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeAuditLogMetaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAuditLogMeta", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAuditLogMetaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCategoryList(self, request):
        r"""查询分类列表

        :param request: Request instance for DescribeCategoryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeCategoryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeCategoryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCategoryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCategoryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeChannel(self, request):
        r"""获取渠道详情（scene区分场景）

        :param request: Request instance for DescribeChannel.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeChannelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeChannelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeChannel", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeChannelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeChannelList(self, request):
        r"""获取渠道列表（scene区分场景）

        :param request: Request instance for DescribeChannelList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeChannelListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeChannelListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeChannelList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeChannelListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeConcurrencyLimitDetailList(self, request):
        r"""查询并发超限明细，包含QPM/TPM超限与专属并发超限记录，返回超限发生时间、空间、应用、模型及请求内容

        :param request: Request instance for DescribeConcurrencyLimitDetailList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeConcurrencyLimitDetailListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeConcurrencyLimitDetailListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeConcurrencyLimitDetailList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeConcurrencyLimitDetailListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeConflictQA(self, request):
        r"""查询冲突问详情

        :param request: Request instance for DescribeConflictQA.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeConflictQARequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeConflictQAResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeConflictQA", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeConflictQAResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeConflictQASummaryList(self, request):
        r"""查询冲突问列表

        :param request: Request instance for DescribeConflictQASummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeConflictQASummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeConflictQASummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeConflictQASummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeConflictQASummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeConsumptionDetailList(self, request):
        r"""查询资源消耗明细，包含计费相关字段（消耗类型、消耗目标、消耗场景、套餐包及PU消耗等）

        :param request: Request instance for DescribeConsumptionDetailList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeConsumptionDetailListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeConsumptionDetailListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeConsumptionDetailList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeConsumptionDetailListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeConversation(self, request):
        r"""查看会话信息

        :param request: Request instance for DescribeConversation.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeConversationRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeConversationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeConversation", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeConversationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeConversationList(self, request):
        r"""获取会话列表

        :param request: Request instance for DescribeConversationList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeConversationListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeConversationListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeConversationList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeConversationListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeConversationMessageList(self, request):
        r"""获取会话历史消息

        :param request: Request instance for DescribeConversationMessageList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeConversationMessageListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeConversationMessageListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeConversationMessageList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeConversationMessageListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDoc(self, request):
        r"""查询文档详情

        :param request: Request instance for DescribeDoc.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeDocRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeDocResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDoc", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDocResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDocSummaryList(self, request):
        r"""查询文档摘要列表

        :param request: Request instance for DescribeDocSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeDocSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeDocSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDocSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDocSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKB(self, request):
        r"""查询知识库详情

        :param request: Request instance for DescribeKB.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeKBRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeKBResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKB", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKBResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKBSummaryList(self, request):
        r"""查询知识库列表

        :param request: Request instance for DescribeKBSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeKBSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeKBSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKBSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKBSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLabel(self, request):
        r"""查询标签详情

        :param request: Request instance for DescribeLabel.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeLabelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeLabelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLabel", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLabelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLabelSummaryList(self, request):
        r"""查询标签列表

        :param request: Request instance for DescribeLabelSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeLabelSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeLabelSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLabelSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLabelSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLatestRelease(self, request):
        r"""拉取最新发布信息(包含发布时间、状态、渠道)

        :param request: Request instance for DescribeLatestRelease.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeLatestReleaseRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeLatestReleaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLatestRelease", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLatestReleaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeMetricOverviewList(self, request):
        r"""查询看板总览KPI卡片数据，通过resource_type区分资源看板与业务看板域，返回各域KPI指标列表

        :param request: Request instance for DescribeMetricOverviewList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeMetricOverviewListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeMetricOverviewListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeMetricOverviewList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeMetricOverviewListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelList(self, request):
        r"""查询模型列表

        :param request: Request instance for DescribeModelList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeModelListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeModelListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeMsgRecordCategoryList(self, request):
        r"""查询应用的消息记录分类树，返回分类及子分类、各分类下记录数量与操作权限

        :param request: Request instance for DescribeMsgRecordCategoryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeMsgRecordCategoryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeMsgRecordCategoryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeMsgRecordCategoryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeMsgRecordCategoryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeMsgRecordList(self, request):
        r"""查询应用的对话消息记录列表，支持按渠道类型、反馈类型、意图、调用结果等条件过滤，并支持游标分页与按创建时间排序

        :param request: Request instance for DescribeMsgRecordList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeMsgRecordListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeMsgRecordListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeMsgRecordList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeMsgRecordListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeNodeBatchRun(self, request):
        r"""DescribeNodeBatchRun

        :param request: Request instance for DescribeNodeBatchRun.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeNodeBatchRunRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeNodeBatchRunResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeNodeBatchRun", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeNodeBatchRunResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeNodeRunDetail(self, request):
        r"""查看工作流节点运行详情

        :param request: Request instance for DescribeNodeRunDetail.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeNodeRunDetailRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeNodeRunDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeNodeRunDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeNodeRunDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePlugin(self, request):
        r"""获取插件详情

        :param request: Request instance for DescribePlugin.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribePluginRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribePluginResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePlugin", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePluginResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePluginSummaryList(self, request):
        r"""获取插件列表

        :param request: Request instance for DescribePluginSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribePluginSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribePluginSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePluginSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePluginSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePromptTemplate(self, request):
        r"""查询提示词模板详情

        :param request: Request instance for DescribePromptTemplate.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribePromptTemplateRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribePromptTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePromptTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePromptTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePromptTemplateCategoryList(self, request):
        r"""查询提示词模板分类列表

        :param request: Request instance for DescribePromptTemplateCategoryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribePromptTemplateCategoryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribePromptTemplateCategoryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePromptTemplateCategoryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePromptTemplateCategoryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePromptTemplateLabelList(self, request):
        r"""查询提示词模板标签列表

        :param request: Request instance for DescribePromptTemplateLabelList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribePromptTemplateLabelListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribePromptTemplateLabelListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePromptTemplateLabelList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePromptTemplateLabelListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePromptTemplateSummaryList(self, request):
        r"""查询提示词模板摘要列表

        :param request: Request instance for DescribePromptTemplateSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribePromptTemplateSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribePromptTemplateSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePromptTemplateSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePromptTemplateSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeQA(self, request):
        r"""查询 QA 详情

        :param request: Request instance for DescribeQA.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeQARequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeQAResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeQA", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeQAResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeQASummaryList(self, request):
        r"""查询 QA 列表

        :param request: Request instance for DescribeQASummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeQASummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeQASummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeQASummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeQASummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeReleaseList(self, request):
        r"""发布记录列表

        :param request: Request instance for DescribeReleaseList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeReleaseListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeReleaseListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeReleaseList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeReleaseListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeReleaseSummary(self, request):
        r"""查询发布任务

        :param request: Request instance for DescribeReleaseSummary.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeReleaseSummaryRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeReleaseSummaryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeReleaseSummary", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeReleaseSummaryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeResourceSummary(self, request):
        r"""获取用户资源套餐和增值包用量信息

        :param request: Request instance for DescribeResourceSummary.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeResourceSummaryRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeResourceSummaryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeResourceSummary", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeResourceSummaryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeResourceUsageList(self, request):
        r"""查询账号资源详情，返回当前各项资源的配额与用量；每条用量均带资源类型（ResourceType）与计量单位（ResourceUnit），覆盖 PU、知识库存储容量、成员、共享知识库、空间、应用、云盘、专属并发、专属TPM、专属算力、应用接口QPM 等资源

        :param request: Request instance for DescribeResourceUsageList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeResourceUsageListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeResourceUsageListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeResourceUsageList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeResourceUsageListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSkillCategoryList(self, request):
        r"""查询 Skill 分类列表

        :param request: Request instance for DescribeSkillCategoryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeSkillCategoryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeSkillCategoryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSkillCategoryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSkillCategoryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSkillDetail(self, request):
        r"""查询skill详情

        :param request: Request instance for DescribeSkillDetail.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeSkillDetailRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeSkillDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSkillDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSkillDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSkillReferenceList(self, request):
        r"""查询某个 Skill 被引用的详情列表（按 SkillRefType 分组：OpenClaw / cloud agent / 企业助手 agent） 鉴权：同 DescribeSkillDetail（能看该 Skill 即可查）

        :param request: Request instance for DescribeSkillReferenceList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeSkillReferenceListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeSkillReferenceListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSkillReferenceList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSkillReferenceListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSkillSummaryList(self, request):
        r"""查询 Skill 列表

        :param request: Request instance for DescribeSkillSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeSkillSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeSkillSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSkillSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSkillSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSpaceList(self, request):
        r"""获取空间列表

        :param request: Request instance for DescribeSpaceList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeSpaceListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeSpaceListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSpaceList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSpaceListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSystemVariableList(self, request):
        r"""获取系统变量

        :param request: Request instance for DescribeSystemVariableList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeSystemVariableListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeSystemVariableListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSystemVariableList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSystemVariableListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUsageDetailList(self, request):
        r"""查询资源调用时序明细，支持模型和插件两类资源，按时间顺序返回每条调用记录的详细信息

        :param request: Request instance for DescribeUsageDetailList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeUsageDetailListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeUsageDetailListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUsageDetailList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUsageDetailListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUsageSummaryList(self, request):
        r"""查询资源用量聚合明细，支持模型、插件、平台三类资源，按空间/应用维度聚合展示调用次数、Token消耗等指标

        :param request: Request instance for DescribeUsageSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeUsageSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeUsageSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUsageSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUsageSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeVariable(self, request):
        r"""获取参数变量

        :param request: Request instance for DescribeVariable.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeVariableRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeVariableResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeVariable", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeVariableResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeVariableList(self, request):
        r"""获取参数变量列表

        :param request: Request instance for DescribeVariableList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeVariableListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeVariableListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeVariableList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeVariableListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeWorkflowRun(self, request):
        r"""查询工作流运行详情

        :param request: Request instance for DescribeWorkflowRun.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeWorkflowRunRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeWorkflowRunResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeWorkflowRun", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeWorkflowRunResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeWorkflowRunSummaryList(self, request):
        r"""查询工作流运行实例列表

        :param request: Request instance for DescribeWorkflowRunSummaryList.
        :type request: :class:`tencentcloud.adp.v20260520.models.DescribeWorkflowRunSummaryListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.DescribeWorkflowRunSummaryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeWorkflowRunSummaryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeWorkflowRunSummaryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ExportQA(self, request):
        r"""异步导出 QA

        :param request: Request instance for ExportQA.
        :type request: :class:`tencentcloud.adp.v20260520.models.ExportQARequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ExportQAResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ExportQA", params, headers=headers)
            response = json.loads(body)
            model = models.ExportQAResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def FavoritePlugin(self, request):
        r"""收藏插件

        :param request: Request instance for FavoritePlugin.
        :type request: :class:`tencentcloud.adp.v20260520.models.FavoritePluginRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.FavoritePluginResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("FavoritePlugin", params, headers=headers)
            response = json.loads(body)
            model = models.FavoritePluginResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def FavoritePromptTemplate(self, request):
        r"""收藏提示词模板

        :param request: Request instance for FavoritePromptTemplate.
        :type request: :class:`tencentcloud.adp.v20260520.models.FavoritePromptTemplateRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.FavoritePromptTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("FavoritePromptTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.FavoritePromptTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def FavoriteSkill(self, request):
        r"""收藏skill

        :param request: Request instance for FavoriteSkill.
        :type request: :class:`tencentcloud.adp.v20260520.models.FavoriteSkillRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.FavoriteSkillResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("FavoriteSkill", params, headers=headers)
            response = json.loads(body)
            model = models.FavoriteSkillResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ImportDocList(self, request):
        r"""批量导入文档

        :param request: Request instance for ImportDocList.
        :type request: :class:`tencentcloud.adp.v20260520.models.ImportDocListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ImportDocListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ImportDocList", params, headers=headers)
            response = json.loads(body)
            model = models.ImportDocListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAgent(self, request):
        r"""修改Agent配置信息

        :param request: Request instance for ModifyAgent.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyAgentRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyAgentResponse`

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


    def ModifyApp(self, request):
        r"""修改应用

        :param request: Request instance for ModifyApp.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyAppRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyAppResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyApp", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAppResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAppTrigger(self, request):
        r"""ModifyAppTrigger

        :param request: Request instance for ModifyAppTrigger.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyAppTriggerRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyAppTriggerResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAppTrigger", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAppTriggerResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyCategory(self, request):
        r"""修改分类

        :param request: Request instance for ModifyCategory.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyCategoryRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyCategoryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyCategory", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyCategoryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyChannel(self, request):
        r"""修改渠道（支持修改备注与企微机器人渠道回调机器人ID）

        :param request: Request instance for ModifyChannel.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyChannelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyChannelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyChannel", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyChannelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyConflictQA(self, request):
        r"""修改冲突问

        :param request: Request instance for ModifyConflictQA.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyConflictQARequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyConflictQAResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyConflictQA", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyConflictQAResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyConversation(self, request):
        r"""修改会话信息

        :param request: Request instance for ModifyConversation.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyConversationRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyConversationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyConversation", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyConversationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDoc(self, request):
        r"""修改单个文档

        :param request: Request instance for ModifyDoc.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyDocRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyDocResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDoc", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDocResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDocList(self, request):
        r"""批量修改文档

        :param request: Request instance for ModifyDocList.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyDocListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyDocListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDocList", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDocListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyKB(self, request):
        r"""修改知识库

        :param request: Request instance for ModifyKB.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyKBRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyKBResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyKB", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyKBResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyLabel(self, request):
        r"""修改标签

        :param request: Request instance for ModifyLabel.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyLabelRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyLabelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyLabel", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyLabelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyMessageRecordFeedback(self, request):
        r"""修改消息记录反馈

        :param request: Request instance for ModifyMessageRecordFeedback.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyMessageRecordFeedbackRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyMessageRecordFeedbackResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyMessageRecordFeedback", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyMessageRecordFeedbackResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyMsgRecordCategory(self, request):
        r"""修改指定消息记录分类的名称

        :param request: Request instance for ModifyMsgRecordCategory.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyMsgRecordCategoryRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyMsgRecordCategoryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyMsgRecordCategory", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyMsgRecordCategoryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyPlugin(self, request):
        r"""修改插件

        :param request: Request instance for ModifyPlugin.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyPluginRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyPluginResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyPlugin", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyPluginResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyPromptTemplate(self, request):
        r"""修改提示词模板

        :param request: Request instance for ModifyPromptTemplate.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyPromptTemplateRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyPromptTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyPromptTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyPromptTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyQA(self, request):
        r"""修改单个 QA

        :param request: Request instance for ModifyQA.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyQARequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyQAResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyQA", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyQAResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyQAList(self, request):
        r"""批量修改 QA

        :param request: Request instance for ModifyQAList.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyQAListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyQAListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyQAList", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyQAListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifySkill(self, request):
        r"""Skill修改

        :param request: Request instance for ModifySkill.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifySkillRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifySkillResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifySkill", params, headers=headers)
            response = json.loads(body)
            model = models.ModifySkillResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifySpace(self, request):
        r"""编辑空间

        :param request: Request instance for ModifySpace.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifySpaceRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifySpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifySpace", params, headers=headers)
            response = json.loads(body)
            model = models.ModifySpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyVariable(self, request):
        r"""更新参数变量

        :param request: Request instance for ModifyVariable.
        :type request: :class:`tencentcloud.adp.v20260520.models.ModifyVariableRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ModifyVariableResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyVariable", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyVariableResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def PauseAppTrigger(self, request):
        r"""PauseAppTrigger

        :param request: Request instance for PauseAppTrigger.
        :type request: :class:`tencentcloud.adp.v20260520.models.PauseAppTriggerRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.PauseAppTriggerResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("PauseAppTrigger", params, headers=headers)
            response = json.loads(body)
            model = models.PauseAppTriggerResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ReadMCPResource(self, request):
        r"""读取 MCP UI 资源（HTML），供前端 iframe 加载 MCP App 界面

        :param request: Request instance for ReadMCPResource.
        :type request: :class:`tencentcloud.adp.v20260520.models.ReadMCPResourceRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ReadMCPResourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ReadMCPResource", params, headers=headers)
            response = json.loads(body)
            model = models.ReadMCPResourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ReleaseSkill(self, request):
        r"""上架skill

        :param request: Request instance for ReleaseSkill.
        :type request: :class:`tencentcloud.adp.v20260520.models.ReleaseSkillRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ReleaseSkillResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ReleaseSkill", params, headers=headers)
            response = json.loads(body)
            model = models.ReleaseSkillResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ResetConversation(self, request):
        r"""该接口用于重置会话上下文。会话上下文重置后，对话处理中不会携带重置前的历史对话内容

        :param request: Request instance for ResetConversation.
        :type request: :class:`tencentcloud.adp.v20260520.models.ResetConversationRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ResetConversationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ResetConversation", params, headers=headers)
            response = json.loads(body)
            model = models.ResetConversationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ResumeAppTrigger(self, request):
        r"""ResumeAppTrigger

        :param request: Request instance for ResumeAppTrigger.
        :type request: :class:`tencentcloud.adp.v20260520.models.ResumeAppTriggerRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ResumeAppTriggerResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ResumeAppTrigger", params, headers=headers)
            response = json.loads(body)
            model = models.ResumeAppTriggerResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ResumeWorkflowRun(self, request):
        r"""继续运行等待输入的工作流异步运行实例

        :param request: Request instance for ResumeWorkflowRun.
        :type request: :class:`tencentcloud.adp.v20260520.models.ResumeWorkflowRunRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.ResumeWorkflowRunResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ResumeWorkflowRun", params, headers=headers)
            response = json.loads(body)
            model = models.ResumeWorkflowRunResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RetryRelease(self, request):
        r"""重试发布(发布暂停之后再次重新发布)

        :param request: Request instance for RetryRelease.
        :type request: :class:`tencentcloud.adp.v20260520.models.RetryReleaseRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.RetryReleaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RetryRelease", params, headers=headers)
            response = json.loads(body)
            model = models.RetryReleaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RollbackRelease(self, request):
        r"""回滚发布

        :param request: Request instance for RollbackRelease.
        :type request: :class:`tencentcloud.adp.v20260520.models.RollbackReleaseRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.RollbackReleaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RollbackRelease", params, headers=headers)
            response = json.loads(body)
            model = models.RollbackReleaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RunAppTriggerNow(self, request):
        r"""RunAppTriggerNow

        :param request: Request instance for RunAppTriggerNow.
        :type request: :class:`tencentcloud.adp.v20260520.models.RunAppTriggerNowRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.RunAppTriggerNowResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RunAppTriggerNow", params, headers=headers)
            response = json.loads(body)
            model = models.RunAppTriggerNowResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def SaveWorkflowDebugContext(self, request):
        r"""SaveWorkflowDebugContext

        :param request: Request instance for SaveWorkflowDebugContext.
        :type request: :class:`tencentcloud.adp.v20260520.models.SaveWorkflowDebugContextRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.SaveWorkflowDebugContextResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("SaveWorkflowDebugContext", params, headers=headers)
            response = json.loads(body)
            model = models.SaveWorkflowDebugContextResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def SaveWorkflowToolNodeOutput(self, request):
        r"""SaveWorkflowToolNodeOutput

        :param request: Request instance for SaveWorkflowToolNodeOutput.
        :type request: :class:`tencentcloud.adp.v20260520.models.SaveWorkflowToolNodeOutputRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.SaveWorkflowToolNodeOutputResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("SaveWorkflowToolNodeOutput", params, headers=headers)
            response = json.loads(body)
            model = models.SaveWorkflowToolNodeOutputResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def SearchKnowledge(self, request):
        r"""知识检索

        :param request: Request instance for SearchKnowledge.
        :type request: :class:`tencentcloud.adp.v20260520.models.SearchKnowledgeRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.SearchKnowledgeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("SearchKnowledge", params, headers=headers)
            response = json.loads(body)
            model = models.SearchKnowledgeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopWorkflowRunList(self, request):
        r"""批量停止正在进行的工作流运行实例。

        :param request: Request instance for StopWorkflowRunList.
        :type request: :class:`tencentcloud.adp.v20260520.models.StopWorkflowRunListRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.StopWorkflowRunListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopWorkflowRunList", params, headers=headers)
            response = json.loads(body)
            model = models.StopWorkflowRunListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnfavoritePlugin(self, request):
        r"""取消收藏插件

        :param request: Request instance for UnfavoritePlugin.
        :type request: :class:`tencentcloud.adp.v20260520.models.UnfavoritePluginRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.UnfavoritePluginResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnfavoritePlugin", params, headers=headers)
            response = json.loads(body)
            model = models.UnfavoritePluginResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnfavoritePromptTemplate(self, request):
        r"""取消收藏提示词模板

        :param request: Request instance for UnfavoritePromptTemplate.
        :type request: :class:`tencentcloud.adp.v20260520.models.UnfavoritePromptTemplateRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.UnfavoritePromptTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnfavoritePromptTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.UnfavoritePromptTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnfavoriteSkill(self, request):
        r"""取消收藏skill

        :param request: Request instance for UnfavoriteSkill.
        :type request: :class:`tencentcloud.adp.v20260520.models.UnfavoriteSkillRequest`
        :rtype: :class:`tencentcloud.adp.v20260520.models.UnfavoriteSkillResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnfavoriteSkill", params, headers=headers)
            response = json.loads(body)
            model = models.UnfavoriteSkillResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))