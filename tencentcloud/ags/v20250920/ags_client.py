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
from tencentcloud.ags.v20250920 import models


class AgsClient(AbstractClient):
    _apiVersion = '2025-09-20'
    _endpoint = 'ags.tencentcloudapi.com'
    _service = 'ags'


    def AcquireDeploymentToken(self, request):
        r"""获取 Deployment 访问 Token

        :param request: Request instance for AcquireDeploymentToken.
        :type request: :class:`tencentcloud.ags.v20250920.models.AcquireDeploymentTokenRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.AcquireDeploymentTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("AcquireDeploymentToken", params, headers=headers)
            response = json.loads(body)
            model = models.AcquireDeploymentTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def AcquireSandboxInstanceToken(self, request):
        r"""获取访问沙箱工具时所需要使用的访问Token，创建沙箱实例后需调用此接口获取沙箱实例访问Token。
        此Token可用于调用代码沙箱实例执行代码，或浏览器沙箱实例进行浏览器操作等。

        :param request: Request instance for AcquireSandboxInstanceToken.
        :type request: :class:`tencentcloud.ags.v20250920.models.AcquireSandboxInstanceTokenRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.AcquireSandboxInstanceTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("AcquireSandboxInstanceToken", params, headers=headers)
            response = json.loads(body)
            model = models.AcquireSandboxInstanceTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def AppendEvent(self, request):
        r"""追加事件。

        向指定会话追加一条事件。

        :param request: Request instance for AppendEvent.
        :type request: :class:`tencentcloud.ags.v20250920.models.AppendEventRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.AppendEventResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("AppendEvent", params, headers=headers)
            response = json.loads(body)
            model = models.AppendEventResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ApproveRegistryRecord(self, request):
        r"""通过 Version 审批：PENDING_APPROVAL → APPROVED。Comment 必填。

        :param request: Request instance for ApproveRegistryRecord.
        :type request: :class:`tencentcloud.ags.v20250920.models.ApproveRegistryRecordRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.ApproveRegistryRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ApproveRegistryRecord", params, headers=headers)
            response = json.loads(body)
            model = models.ApproveRegistryRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CancelRegistryRecord(self, request):
        r"""PREPARING/PENDING_APPROVAL → CANCELED。Comment 必填。

        :param request: Request instance for CancelRegistryRecord.
        :type request: :class:`tencentcloud.ags.v20250920.models.CancelRegistryRecordRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CancelRegistryRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CancelRegistryRecord", params, headers=headers)
            response = json.loads(body)
            model = models.CancelRegistryRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAPIKey(self, request):
        r"""创建新的API密钥，用于调用Agent Sandbox接口。相较于腾讯云Secret ID Secret Key支持调用所有接口使用，仅有部分接口支持使用API密钥调用。

        :param request: Request instance for CreateAPIKey.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateAPIKeyRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateAPIKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAPIKey", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAPIKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDeployment(self, request):
        r"""创建 Deployment

        :param request: Request instance for CreateDeployment.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateDeploymentRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreatePreCacheImageCleanupPolicy(self, request):
        r"""创建镜像预热自动清理策略

        :param request: Request instance for CreatePreCacheImageCleanupPolicy.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreatePreCacheImageCleanupPolicyRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreatePreCacheImageCleanupPolicyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreatePreCacheImageCleanupPolicy", params, headers=headers)
            response = json.loads(body)
            model = models.CreatePreCacheImageCleanupPolicyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreatePreCacheImageTask(self, request):
        r"""创建普通镜像或镜像卷预热任务。默认预热普通镜像，预热镜像卷请将 PreCacheType 设为 image_volume。请求成功表示任务已受理，可使用返回的 PreCacheImageId 查询预热进度。

        :param request: Request instance for CreatePreCacheImageTask.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreatePreCacheImageTaskRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreatePreCacheImageTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreatePreCacheImageTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreatePreCacheImageTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateRegistry(self, request):
        r"""创建 Agent Registry（注册中心）。

        :param request: Request instance for CreateRegistry.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateRegistryRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateRegistryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateRegistry", params, headers=headers)
            response = json.loads(body)
            model = models.CreateRegistryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateRegistryRecord(self, request):
        r"""统一创建 Registry Record（含 revision 1）。MCPSource / AgentSource / SkillSource / CustomDescriptors / FileSource 五选一，必须与 DescriptorType 对应。PLUGIN 使用 FileSource.Type=FILE 上传通用文件，Registry 不校验插件内容格式和语义，运行端负责解析和加载。SupportedHarnessVersions 为该版本支持的 HarnessVersionReference 对象列表，每项同时包含 HarnessEngine 和 HarnessEngineVersion，原样使用 DescribeHarnessEngineList 返回的选项；Metadata 为 Name/Value 字符串数组，Name 非空、小写且唯一，服务内部保存 map[string]string；两项属性省略时均保存空列表，不继承其他版本。不接受 RecordId 或 ChangeLog；同名 Record 返回冲突，不隐式追加 Version。追加 Version 请使用 UpdateRegistryRecord。

        :param request: Request instance for CreateRegistryRecord.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateRegistryRecordRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateRegistryRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateRegistryRecord", params, headers=headers)
            response = json.loads(body)
            model = models.CreateRegistryRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSandboxSnapshot(self, request):
        r"""创建沙箱快照
        该接口属于 Runtime Snapshot API ，当前为预览版本（Beta）。接口后续可能发生不兼容变更或被弃用，不保证向后兼容。接入方需关注后续版本及变更说明，并根据需要调整调用代码。

        :param request: Request instance for CreateSandboxSnapshot.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateSandboxSnapshotRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateSandboxSnapshotResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSandboxSnapshot", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSandboxSnapshotResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSandboxTool(self, request):
        r"""创建沙箱工具

        :param request: Request instance for CreateSandboxTool.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateSandboxToolRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateSandboxToolResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSandboxTool", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSandboxToolResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSession(self, request):
        r"""创建会话。

        为指定 Agent 和用户创建会话，创建成功后返回会话信息。

        :param request: Request instance for CreateSession.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateSessionRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateSessionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSession", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSessionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSessionSpace(self, request):
        r"""创建会话空间。
        为当前应用在指定地域创建会话空间，创建成功后返回会话空间信息。会话空间用于隔离不同业务场景下的用户、会话、事件及状态数据。

        :param request: Request instance for CreateSessionSpace.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateSessionSpaceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateSessionSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSessionSpace", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSessionSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateVolume(self, request):
        r"""创建 Volume

        :param request: Request instance for CreateVolume.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateVolumeRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateVolumeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateVolume", params, headers=headers)
            response = json.loads(body)
            model = models.CreateVolumeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateVolumeTemplate(self, request):
        r"""创建 VolumeTemplate

        :param request: Request instance for CreateVolumeTemplate.
        :type request: :class:`tencentcloud.ags.v20250920.models.CreateVolumeTemplateRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.CreateVolumeTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateVolumeTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.CreateVolumeTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAPIKey(self, request):
        r"""删除API密钥。注意区别于腾讯云Secret ID Secret Key，本接口删除的是Agent Sandbox专用API key。

        :param request: Request instance for DeleteAPIKey.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteAPIKeyRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteAPIKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteAPIKey", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAPIKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteDeployment(self, request):
        r"""删除 Deployment

        :param request: Request instance for DeleteDeployment.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteDeploymentRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteGPUResourceGroup(self, request):
        r"""同步删除当前租户的空 GPU 资源组。资源组内不能存在交付中、已生效、已隔离、销毁中或其他未完成清理的 GPU 实例，也不能有剩余占用绑定或未删除的关联沙箱工具，否则返回 ResourceInUse。已销毁或补偿清理完成的历史记录不阻止删除。同租户重复删除已删除的资源组返回成功；资源组不存在或不属于当前租户时返回 ResourceNotFound。本接口仅软删除资源组，不执行退订退款、停止沙箱或释放底层 VM，历史计费记录保留。

        :param request: Request instance for DeleteGPUResourceGroup.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteGPUResourceGroupRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteGPUResourceGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteGPUResourceGroup", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteGPUResourceGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeletePreCacheImage(self, request):
        r"""删除当前账号的普通镜像预热记录或卸载镜像卷。卸载镜像卷时，请将 PreCacheType 设为 image_volume，并指定卷 ID 或完整的镜像地址、摘要和仓库类型。被工具、实例或模板引用的卷不能卸载。卸载仅移除预热记录，保留底层镜像卷。

        :param request: Request instance for DeletePreCacheImage.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeletePreCacheImageRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeletePreCacheImageResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeletePreCacheImage", params, headers=headers)
            response = json.loads(body)
            model = models.DeletePreCacheImageResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeletePreCacheImageCleanupPolicy(self, request):
        r"""删除镜像预热自动卸载策略

        :param request: Request instance for DeletePreCacheImageCleanupPolicy.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeletePreCacheImageCleanupPolicyRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeletePreCacheImageCleanupPolicyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeletePreCacheImageCleanupPolicy", params, headers=headers)
            response = json.loads(body)
            model = models.DeletePreCacheImageCleanupPolicyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteRegistry(self, request):
        r"""删除 Registry。

        :param request: Request instance for DeleteRegistry.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteRegistryRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteRegistryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteRegistry", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteRegistryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteRegistryRecord(self, request):
        r"""删除 Registry Record 或指定 Version。省略 VersionId 时对整个 Record 进行软删除；传入 VersionId 时只删除指定 Version（Stable 指向的 Version 不允许删除；仅剩一个 Approved Version 时不允许删除）。取代原 DeleteRegistryRecordVersion。

        :param request: Request instance for DeleteRegistryRecord.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteRegistryRecordRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteRegistryRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteRegistryRecord", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteRegistryRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSandboxSnapshot(self, request):
        r"""删除沙箱快照
        该接口属于 Runtime Snapshot API ，当前为预览版本（Beta）。接口后续可能发生不兼容变更或被弃用，不保证向后兼容。接入方需关注后续版本及变更说明，并根据需要调整调用代码。

        :param request: Request instance for DeleteSandboxSnapshot.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteSandboxSnapshotRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteSandboxSnapshotResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSandboxSnapshot", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSandboxSnapshotResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSandboxTool(self, request):
        r"""删除沙箱工具

        :param request: Request instance for DeleteSandboxTool.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteSandboxToolRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteSandboxToolResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSandboxTool", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSandboxToolResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSession(self, request):
        r"""删除会话

        :param request: Request instance for DeleteSession.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteSessionRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteSessionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSession", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSessionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSessionSpace(self, request):
        r"""删除会话空间。
        删除指定的会话空间。仅允许删除不包含会话、事件或用户状态数据的非默认会话空间；系统默认会话空间不能删除。删除成功后不再返回会话空间信息。

        :param request: Request instance for DeleteSessionSpace.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteSessionSpaceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteSessionSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSessionSpace", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSessionSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteVolume(self, request):
        r"""删除 Volume

        :param request: Request instance for DeleteVolume.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteVolumeRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteVolumeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteVolume", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteVolumeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteVolumeTemplate(self, request):
        r"""删除 VolumeTemplate

        :param request: Request instance for DeleteVolumeTemplate.
        :type request: :class:`tencentcloud.ags.v20250920.models.DeleteVolumeTemplateRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DeleteVolumeTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteVolumeTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteVolumeTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAPIKeyList(self, request):
        r"""获取API密钥列表，包含API密钥简略信息，包含名称、创建时间等。

        :param request: Request instance for DescribeAPIKeyList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeAPIKeyListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeAPIKeyListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAPIKeyList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAPIKeyListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAsyncTask(self, request):
        r"""通用异步任务查询接口，用于查询指定异步任务的相关信息

        :param request: Request instance for DescribeAsyncTask.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeAsyncTaskRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeAsyncTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAsyncTask", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAsyncTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeployment(self, request):
        r"""查询 Deployment 信息

        :param request: Request instance for DescribeDeployment.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeDeploymentRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeploymentList(self, request):
        r"""查询 Deployment 列表

        :param request: Request instance for DescribeDeploymentList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeDeploymentListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeDeploymentListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeploymentList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeploymentListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEventCenterEvents(self, request):
        r"""本接口用于查询当前账号在指定地域的事件列表，支持按事件来源、资源对象、事件类型、事件级别及时间范围等条件筛选，并支持分页和时间排序。默认查询最近 1 小时的事件，支持查询最近 7 天内的事件。

        :param request: Request instance for DescribeEventCenterEvents.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeEventCenterEventsRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeEventCenterEventsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEventCenterEvents", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEventCenterEventsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvents(self, request):
        r"""查询事件列表。

        查询指定会话的事件流，支持按作者和起始时间筛选。

        :param request: Request instance for DescribeEvents.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeEventsRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeEventsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvents", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEventsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeGPUResourceGroups(self, request):
        r"""查询当前地域、当前租户的 GPU 资源组及统计。通过 resource-group-id 精确过滤可查询组详情，仍返回数组；无匹配项返回空数组。资源组可以为空，商业期限和续费标记逐台保存。

        :param request: Request instance for DescribeGPUResourceGroups.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeGPUResourceGroupsRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeGPUResourceGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeGPUResourceGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeGPUResourceGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeGPUResourceSpecs(self, request):
        r"""查询当前地域可售 GPU 规格与当前租户可购买额度。GPUType、CPU、Memory、GPUNum 必须同时提供或同时省略；精确过滤时按四项匹配。不返回底层机型、资源池或计费标签。总显存为单台全部 GPU 的显存之和。

        :param request: Request instance for DescribeGPUResourceSpecs.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeGPUResourceSpecsRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeGPUResourceSpecsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeGPUResourceSpecs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeGPUResourceSpecsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeGPUResources(self, request):
        r"""查询当前地域、当前租户的逐台 GPU 商业资源及占用状态。仅展示当前资源，不展示已销毁或补偿完成的失败资源；先筛选（含占用状态）再统计和分页。

        :param request: Request instance for DescribeGPUResources.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeGPUResourcesRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeGPUResourcesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeGPUResources", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeGPUResourcesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePreCacheImageCleanupPolicyList(self, request):
        r"""查询镜像预热自动卸载策略

        :param request: Request instance for DescribePreCacheImageCleanupPolicyList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribePreCacheImageCleanupPolicyListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribePreCacheImageCleanupPolicyListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePreCacheImageCleanupPolicyList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePreCacheImageCleanupPolicyListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePreCacheImageList(self, request):
        r"""查询当前账号的普通镜像或镜像卷预热列表。默认查询普通镜像，查询镜像卷请将 PreCacheType 设为 image_volume。列表包含主动预热和按需挂载后自动登记的资源。游标分页与偏移量分页不能混用。

        :param request: Request instance for DescribePreCacheImageList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribePreCacheImageListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribePreCacheImageListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePreCacheImageList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePreCacheImageListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePreCacheImageTask(self, request):
        r"""查询普通镜像或镜像卷的预热状态。查询镜像卷请将 PreCacheType 设为 image_volume。可按预热资源 ID 或镜像参数查询，两种方式互斥。

        :param request: Request instance for DescribePreCacheImageTask.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribePreCacheImageTaskRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribePreCacheImageTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePreCacheImageTask", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePreCacheImageTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeQuotaOverview(self, request):
        r"""查询当前调用账号的资源配额和当前总用量，以及账号下各配额组的资源配额和当前用量

        :param request: Request instance for DescribeQuotaOverview.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeQuotaOverviewRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeQuotaOverviewResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeQuotaOverview", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeQuotaOverviewResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRegistry(self, request):
        r"""按 RegistryId 查询 Registry 详情。

        :param request: Request instance for DescribeRegistry.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRegistry", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRegistryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRegistryAuditLogList(self, request):
        r"""分页查询指定Registry / Record / Version的审计日志。

        :param request: Request instance for DescribeRegistryAuditLogList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryAuditLogListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryAuditLogListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRegistryAuditLogList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRegistryAuditLogListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRegistryList(self, request):
        r"""分页查询当前租户可见的 Registry 列表。

        :param request: Request instance for DescribeRegistryList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRegistryList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRegistryListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRegistryRecord(self, request):
        r"""RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。 RecordId 必填，VersionId/Label 互斥，均省略解析 stable；市场无可读 stable 返回 ResourceNotFound，不回退 latest。市场 Record/Version 使用公开字段投影，隐藏创建者、租户、审批动作和 SourceConfig。普通模式保留原 AppID/归属，由后端执行 Record 级 CAM batch 检查。

        :param request: Request instance for DescribeRegistryRecord.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryRecordRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRegistryRecord", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRegistryRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRegistryRecordList(self, request):
        r"""RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。 返回至少有一个市场可读版本的 Record；去重、过滤、计数后分页，VersionCount/LabelSet 只反映市场可读版本，隐藏租户及创建者信息。真实 RegistryId 保留原 AppID/CAM 资源过滤，接口由后端自行鉴权。

        :param request: Request instance for DescribeRegistryRecordList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryRecordListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryRecordListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRegistryRecordList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRegistryRecordListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRegistryRecordVersionList(self, request):
        r"""RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。 RecordId 市场可选、普通必填。固定版本查询用 DescribeRegistryRecord；record_id/version_id Filters 已删除。Filters 不扩大权限；市场默认浏览传 label=stable。普通模式保留 AppID 与 CAM，市场版本显式投影公开字段。

        :param request: Request instance for DescribeRegistryRecordVersionList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryRecordVersionListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeRegistryRecordVersionListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRegistryRecordVersionList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRegistryRecordVersionListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSandboxInstanceList(self, request):
        r"""查询沙箱实例列表

        :param request: Request instance for DescribeSandboxInstanceList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeSandboxInstanceListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeSandboxInstanceListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSandboxInstanceList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSandboxInstanceListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSandboxInstances(self, request):
        r"""查询沙箱实例

        :param request: Request instance for DescribeSandboxInstances.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeSandboxInstancesRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeSandboxInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSandboxInstances", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSandboxInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSandboxSnapshotList(self, request):
        r"""查询沙箱快照
        该接口属于 Runtime Snapshot API ，当前为预览版本（Beta）。接口后续可能发生不兼容变更或被弃用，不保证向后兼容。请关注后续版本及变更说明，并根据需要调整调用代码。

        :param request: Request instance for DescribeSandboxSnapshotList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeSandboxSnapshotListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeSandboxSnapshotListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSandboxSnapshotList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSandboxSnapshotListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSandboxToolList(self, request):
        r"""查询沙箱工具列表

        :param request: Request instance for DescribeSandboxToolList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeSandboxToolListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeSandboxToolListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSandboxToolList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSandboxToolListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSession(self, request):
        r"""查询会话。

        查询指定会话的信息。

        :param request: Request instance for DescribeSession.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeSessionRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeSessionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSession", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSessionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSessionSpace(self, request):
        r"""查询会话空间详情。
        查询指定会话空间的详细信息，查询成功后返回会话空间的名称、描述、状态、所属地域及创建时间等信息。

        :param request: Request instance for DescribeSessionSpace.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeSessionSpaceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeSessionSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSessionSpace", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSessionSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSessionSpaces(self, request):
        r"""分页查询当前应用和地域下的会话空间。

        :param request: Request instance for DescribeSessionSpaces.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeSessionSpacesRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeSessionSpacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSessionSpaces", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSessionSpacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSessions(self, request):
        r"""查询会话列表

        :param request: Request instance for DescribeSessions.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeSessionsRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeSessionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSessions", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSessionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeVolumeList(self, request):
        r"""查询 Volume 列表

        :param request: Request instance for DescribeVolumeList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeVolumeListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeVolumeListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeVolumeList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeVolumeListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeVolumeTemplateList(self, request):
        r"""查询 VolumeTemplate 列表

        :param request: Request instance for DescribeVolumeTemplateList.
        :type request: :class:`tencentcloud.ags.v20250920.models.DescribeVolumeTemplateListRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.DescribeVolumeTemplateListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeVolumeTemplateList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeVolumeTemplateListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetSkillPackageDownloadURL(self, request):
        r"""获取 Skill 包下载 URL。VersionId 与 Label 互斥；均省略时使用 Stable。响应包含 ResolvedVersionId，便于调用方回填。

        :param request: Request instance for GetSkillPackageDownloadURL.
        :type request: :class:`tencentcloud.ags.v20250920.models.GetSkillPackageDownloadURLRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.GetSkillPackageDownloadURLResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetSkillPackageDownloadURL", params, headers=headers)
            response = json.loads(body)
            model = models.GetSkillPackageDownloadURLResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetSkillPackageUploadURL(self, request):
        r"""为 FAILED / EXPIRED 的 TAR Skill Version 生成新的上传尝试；VersionId 与 Revision 保持不变。

        :param request: Request instance for GetSkillPackageUploadURL.
        :type request: :class:`tencentcloud.ags.v20250920.models.GetSkillPackageUploadURLRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.GetSkillPackageUploadURLResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetSkillPackageUploadURL", params, headers=headers)
            response = json.loads(body)
            model = models.GetSkillPackageUploadURLResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDeployment(self, request):
        r"""修改 Deployment

        :param request: Request instance for ModifyDeployment.
        :type request: :class:`tencentcloud.ags.v20250920.models.ModifyDeploymentRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.ModifyDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyGPUResourceGroup(self, request):
        r"""仅同步修改当前租户 GPU 资源组的名称，允许重名、同名重试；不修改规格、数量、计费期限或续费标记。不存在或不属于当前租户的资源组返回 ResourceNotFound。

        :param request: Request instance for ModifyGPUResourceGroup.
        :type request: :class:`tencentcloud.ags.v20250920.models.ModifyGPUResourceGroupRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.ModifyGPUResourceGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyGPUResourceGroup", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyGPUResourceGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifySession(self, request):
        r"""修改会话信息

        :param request: Request instance for ModifySession.
        :type request: :class:`tencentcloud.ags.v20250920.models.ModifySessionRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.ModifySessionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifySession", params, headers=headers)
            response = json.loads(body)
            model = models.ModifySessionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifySessionSpace(self, request):
        r"""修改会话空间。
        修改指定会话空间的名称和描述，修改成功后返回更新后的会话空间信息。默认会话空间允许修改名称和描述。

        :param request: Request instance for ModifySessionSpace.
        :type request: :class:`tencentcloud.ags.v20250920.models.ModifySessionSpaceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.ModifySessionSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifySessionSpace", params, headers=headers)
            response = json.loads(body)
            model = models.ModifySessionSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def PauseSandboxInstance(self, request):
        r"""暂停沙箱实例

        :param request: Request instance for PauseSandboxInstance.
        :type request: :class:`tencentcloud.ags.v20250920.models.PauseSandboxInstanceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.PauseSandboxInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("PauseSandboxInstance", params, headers=headers)
            response = json.loads(body)
            model = models.PauseSandboxInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def PreviewRegistryRecord(self, request):
        r"""对 Record 的指定 Version 或 Label 目标发起一次预览调用。VersionId 与 Label 互斥；均省略时使用 Stable。不创建 Version、不修改 Label。

        :param request: Request instance for PreviewRegistryRecord.
        :type request: :class:`tencentcloud.ags.v20250920.models.PreviewRegistryRecordRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.PreviewRegistryRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("PreviewRegistryRecord", params, headers=headers)
            response = json.loads(body)
            model = models.PreviewRegistryRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RejectRegistryRecord(self, request):
        r"""驳回 Version 审批：PENDING_APPROVAL → REJECTED。Comment 必填。

        :param request: Request instance for RejectRegistryRecord.
        :type request: :class:`tencentcloud.ags.v20250920.models.RejectRegistryRecordRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.RejectRegistryRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RejectRegistryRecord", params, headers=headers)
            response = json.loads(body)
            model = models.RejectRegistryRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ResizeSandboxInstance(self, request):
        r"""沙箱实例资源升降配

        :param request: Request instance for ResizeSandboxInstance.
        :type request: :class:`tencentcloud.ags.v20250920.models.ResizeSandboxInstanceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.ResizeSandboxInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ResizeSandboxInstance", params, headers=headers)
            response = json.loads(body)
            model = models.ResizeSandboxInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ResumeSandboxInstance(self, request):
        r"""恢复沙箱实例

        :param request: Request instance for ResumeSandboxInstance.
        :type request: :class:`tencentcloud.ags.v20250920.models.ResumeSandboxInstanceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.ResumeSandboxInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ResumeSandboxInstance", params, headers=headers)
            response = json.loads(body)
            model = models.ResumeSandboxInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StartSandboxInstance(self, request):
        r"""启动沙箱实例

        :param request: Request instance for StartSandboxInstance.
        :type request: :class:`tencentcloud.ags.v20250920.models.StartSandboxInstanceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.StartSandboxInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StartSandboxInstance", params, headers=headers)
            response = json.loads(body)
            model = models.StartSandboxInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopSandboxInstance(self, request):
        r"""停止沙箱实例

        :param request: Request instance for StopSandboxInstance.
        :type request: :class:`tencentcloud.ags.v20250920.models.StopSandboxInstanceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.StopSandboxInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopSandboxInstance", params, headers=headers)
            response = json.loads(body)
            model = models.StopSandboxInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def SyncRegistryRecord(self, request):
        r"""触发一次从远端拉取描述符 / 元数据的同步。可通过互斥的 VersionId 或 Label 指定来源 Version，均省略时默认使用 Stable。有变化时创建新 Version 并移动 Latest；来源必须 SourceType=URL_IMPORT，否则返回 UnsupportedOperation.SourceType。

        :param request: Request instance for SyncRegistryRecord.
        :type request: :class:`tencentcloud.ags.v20250920.models.SyncRegistryRecordRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.SyncRegistryRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("SyncRegistryRecord", params, headers=headers)
            response = json.loads(body)
            model = models.SyncRegistryRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdatePreCacheImageCleanupPolicy(self, request):
        r"""更新镜像预热自动卸载策略

        :param request: Request instance for UpdatePreCacheImageCleanupPolicy.
        :type request: :class:`tencentcloud.ags.v20250920.models.UpdatePreCacheImageCleanupPolicyRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.UpdatePreCacheImageCleanupPolicyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdatePreCacheImageCleanupPolicy", params, headers=headers)
            response = json.loads(body)
            model = models.UpdatePreCacheImageCleanupPolicyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateRegistry(self, request):
        r"""更新 Registry 的可变元数据。

        :param request: Request instance for UpdateRegistry.
        :type request: :class:`tencentcloud.ags.v20250920.models.UpdateRegistryRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.UpdateRegistryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateRegistry", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateRegistryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateRegistryRecord(self, request):
        r"""更新 Registry Record。两种互斥模式：①Record 更新模式：不提交任何 Source / CustomDescriptors，可通过 Description、LabelMutations 修改元数据与 Label（至少提交一项）；②Version 创建模式：提交且仅提交一种与现有 DescriptorType 匹配的内容输入，可选 VersionName / ChangeLog / SupportedHarnessVersions / Metadata，禁止 Description / LabelMutations，服务端创建下一个 Revision。PLUGIN 使用 FileSource.Type=FILE 上传原始文件；FileSource.Type=VERSION 可为 Skill 或 Plugin 复用同一 Record 下未删除且 READY 的文件版本，填写 SourceVersionId，不复制来源版本的 Metadata 或 SupportedHarnessVersions。Metadata 以 Name/Value 字符串数组传输，所有层级 key 必须小写；两项版本属性省略时分别为空对象和空列表，不继承上一版本。取代原 ChangeRegistryRecordStableVersion / RollbackRegistryRecordVersion / Create*RegistryRecordVersion。

        :param request: Request instance for UpdateRegistryRecord.
        :type request: :class:`tencentcloud.ags.v20250920.models.UpdateRegistryRecordRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.UpdateRegistryRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateRegistryRecord", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateRegistryRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateSandboxInstance(self, request):
        r"""更新沙箱实例

        :param request: Request instance for UpdateSandboxInstance.
        :type request: :class:`tencentcloud.ags.v20250920.models.UpdateSandboxInstanceRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.UpdateSandboxInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateSandboxInstance", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateSandboxInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateSandboxTool(self, request):
        r"""更新沙箱工具

        :param request: Request instance for UpdateSandboxTool.
        :type request: :class:`tencentcloud.ags.v20250920.models.UpdateSandboxToolRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.UpdateSandboxToolResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateSandboxTool", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateSandboxToolResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateVolume(self, request):
        r"""更新 Volume

        :param request: Request instance for UpdateVolume.
        :type request: :class:`tencentcloud.ags.v20250920.models.UpdateVolumeRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.UpdateVolumeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateVolume", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateVolumeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateVolumeTemplate(self, request):
        r"""更新 VolumeTemplate

        :param request: Request instance for UpdateVolumeTemplate.
        :type request: :class:`tencentcloud.ags.v20250920.models.UpdateVolumeTemplateRequest`
        :rtype: :class:`tencentcloud.ags.v20250920.models.UpdateVolumeTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateVolumeTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateVolumeTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))