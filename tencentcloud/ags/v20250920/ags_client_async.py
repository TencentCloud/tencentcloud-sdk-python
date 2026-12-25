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
from tencentcloud.ags.v20250920 import models
from typing import Dict


class AgsClient(AbstractClient):
    _apiVersion = '2025-09-20'
    _endpoint = 'ags.tencentcloudapi.com'
    _service = 'ags'

    async def AcquireDeploymentToken(
            self,
            request: models.AcquireDeploymentTokenRequest,
            opts: Dict = None,
    ) -> models.AcquireDeploymentTokenResponse:
        """
        获取 Deployment 访问 Token
        """
        
        kwargs = {}
        kwargs["action"] = "AcquireDeploymentToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AcquireDeploymentTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AcquireSandboxInstanceToken(
            self,
            request: models.AcquireSandboxInstanceTokenRequest,
            opts: Dict = None,
    ) -> models.AcquireSandboxInstanceTokenResponse:
        """
        获取访问沙箱工具时所需要使用的访问Token，创建沙箱实例后需调用此接口获取沙箱实例访问Token。
        此Token可用于调用代码沙箱实例执行代码，或浏览器沙箱实例进行浏览器操作等。
        """
        
        kwargs = {}
        kwargs["action"] = "AcquireSandboxInstanceToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AcquireSandboxInstanceTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AppendEvent(
            self,
            request: models.AppendEventRequest,
            opts: Dict = None,
    ) -> models.AppendEventResponse:
        """
        追加事件。

        向指定会话追加一条事件。
        """
        
        kwargs = {}
        kwargs["action"] = "AppendEvent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AppendEventResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ApproveRegistryRecord(
            self,
            request: models.ApproveRegistryRecordRequest,
            opts: Dict = None,
    ) -> models.ApproveRegistryRecordResponse:
        """
        通过 Version 审批：PENDING_APPROVAL → APPROVED。Comment 必填。
        """
        
        kwargs = {}
        kwargs["action"] = "ApproveRegistryRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ApproveRegistryRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CancelRegistryRecord(
            self,
            request: models.CancelRegistryRecordRequest,
            opts: Dict = None,
    ) -> models.CancelRegistryRecordResponse:
        """
        PREPARING/PENDING_APPROVAL → CANCELED。Comment 必填。
        """
        
        kwargs = {}
        kwargs["action"] = "CancelRegistryRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CancelRegistryRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAPIKey(
            self,
            request: models.CreateAPIKeyRequest,
            opts: Dict = None,
    ) -> models.CreateAPIKeyResponse:
        """
        创建新的API密钥，用于调用Agent Sandbox接口。相较于腾讯云Secret ID Secret Key支持调用所有接口使用，仅有部分接口支持使用API密钥调用。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAPIKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAPIKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDeployment(
            self,
            request: models.CreateDeploymentRequest,
            opts: Dict = None,
    ) -> models.CreateDeploymentResponse:
        """
        创建 Deployment
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreatePreCacheImageCleanupPolicy(
            self,
            request: models.CreatePreCacheImageCleanupPolicyRequest,
            opts: Dict = None,
    ) -> models.CreatePreCacheImageCleanupPolicyResponse:
        """
        创建镜像预热自动清理策略
        """
        
        kwargs = {}
        kwargs["action"] = "CreatePreCacheImageCleanupPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreatePreCacheImageCleanupPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreatePreCacheImageTask(
            self,
            request: models.CreatePreCacheImageTaskRequest,
            opts: Dict = None,
    ) -> models.CreatePreCacheImageTaskResponse:
        """
        创建普通镜像或镜像卷预热任务。默认预热普通镜像，预热镜像卷请将 PreCacheType 设为 image_volume。请求成功表示任务已受理，可使用返回的 PreCacheImageId 查询预热进度。
        """
        
        kwargs = {}
        kwargs["action"] = "CreatePreCacheImageTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreatePreCacheImageTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateRegistry(
            self,
            request: models.CreateRegistryRequest,
            opts: Dict = None,
    ) -> models.CreateRegistryResponse:
        """
        创建 Agent Registry（注册中心）。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateRegistry"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateRegistryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateRegistryRecord(
            self,
            request: models.CreateRegistryRecordRequest,
            opts: Dict = None,
    ) -> models.CreateRegistryRecordResponse:
        """
        统一创建 Registry Record（含 revision 1）。MCPSource / AgentSource / SkillSource / CustomDescriptors / FileSource 五选一，必须与 DescriptorType 对应。PLUGIN 使用 FileSource.Type=FILE 上传通用文件，Registry 不校验插件内容格式和语义，运行端负责解析和加载。SupportedHarnessVersions 为该版本支持的 HarnessVersionReference 对象列表，每项同时包含 HarnessEngine 和 HarnessEngineVersion，原样使用 DescribeHarnessEngineList 返回的选项；Metadata 为 Name/Value 字符串数组，Name 非空、小写且唯一，服务内部保存 map[string]string；两项属性省略时均保存空列表，不继承其他版本。不接受 RecordId 或 ChangeLog；同名 Record 返回冲突，不隐式追加 Version。追加 Version 请使用 UpdateRegistryRecord。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateRegistryRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateRegistryRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSandboxSnapshot(
            self,
            request: models.CreateSandboxSnapshotRequest,
            opts: Dict = None,
    ) -> models.CreateSandboxSnapshotResponse:
        """
        创建沙箱快照
        该接口属于 Runtime Snapshot API ，当前为预览版本（Beta）。接口后续可能发生不兼容变更或被弃用，不保证向后兼容。接入方需关注后续版本及变更说明，并根据需要调整调用代码。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSandboxSnapshot"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSandboxSnapshotResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSandboxTool(
            self,
            request: models.CreateSandboxToolRequest,
            opts: Dict = None,
    ) -> models.CreateSandboxToolResponse:
        """
        创建沙箱工具
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSandboxTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSandboxToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSession(
            self,
            request: models.CreateSessionRequest,
            opts: Dict = None,
    ) -> models.CreateSessionResponse:
        """
        创建会话。

        为指定 Agent 和用户创建会话，创建成功后返回会话信息。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSession"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSessionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSessionSpace(
            self,
            request: models.CreateSessionSpaceRequest,
            opts: Dict = None,
    ) -> models.CreateSessionSpaceResponse:
        """
        创建会话空间。
        为当前应用在指定地域创建会话空间，创建成功后返回会话空间信息。会话空间用于隔离不同业务场景下的用户、会话、事件及状态数据。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSessionSpace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSessionSpaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateVolume(
            self,
            request: models.CreateVolumeRequest,
            opts: Dict = None,
    ) -> models.CreateVolumeResponse:
        """
        创建 Volume
        """
        
        kwargs = {}
        kwargs["action"] = "CreateVolume"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateVolumeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateVolumeTemplate(
            self,
            request: models.CreateVolumeTemplateRequest,
            opts: Dict = None,
    ) -> models.CreateVolumeTemplateResponse:
        """
        创建 VolumeTemplate
        """
        
        kwargs = {}
        kwargs["action"] = "CreateVolumeTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateVolumeTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAPIKey(
            self,
            request: models.DeleteAPIKeyRequest,
            opts: Dict = None,
    ) -> models.DeleteAPIKeyResponse:
        """
        删除API密钥。注意区别于腾讯云Secret ID Secret Key，本接口删除的是Agent Sandbox专用API key。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAPIKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAPIKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteDeployment(
            self,
            request: models.DeleteDeploymentRequest,
            opts: Dict = None,
    ) -> models.DeleteDeploymentResponse:
        """
        删除 Deployment
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteGPUResourceGroup(
            self,
            request: models.DeleteGPUResourceGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteGPUResourceGroupResponse:
        """
        同步删除当前租户的空 GPU 资源组。资源组内不能存在交付中、已生效、已隔离、销毁中或其他未完成清理的 GPU 实例，也不能有剩余占用绑定或未删除的关联沙箱工具，否则返回 ResourceInUse。已销毁或补偿清理完成的历史记录不阻止删除。同租户重复删除已删除的资源组返回成功；资源组不存在或不属于当前租户时返回 ResourceNotFound。本接口仅软删除资源组，不执行退订退款、停止沙箱或释放底层 VM，历史计费记录保留。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteGPUResourceGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteGPUResourceGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeletePreCacheImage(
            self,
            request: models.DeletePreCacheImageRequest,
            opts: Dict = None,
    ) -> models.DeletePreCacheImageResponse:
        """
        删除当前账号的普通镜像预热记录或卸载镜像卷。卸载镜像卷时，请将 PreCacheType 设为 image_volume，并指定卷 ID 或完整的镜像地址、摘要和仓库类型。被工具、实例或模板引用的卷不能卸载。卸载仅移除预热记录，保留底层镜像卷。
        """
        
        kwargs = {}
        kwargs["action"] = "DeletePreCacheImage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeletePreCacheImageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeletePreCacheImageCleanupPolicy(
            self,
            request: models.DeletePreCacheImageCleanupPolicyRequest,
            opts: Dict = None,
    ) -> models.DeletePreCacheImageCleanupPolicyResponse:
        """
        删除镜像预热自动卸载策略
        """
        
        kwargs = {}
        kwargs["action"] = "DeletePreCacheImageCleanupPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeletePreCacheImageCleanupPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteRegistry(
            self,
            request: models.DeleteRegistryRequest,
            opts: Dict = None,
    ) -> models.DeleteRegistryResponse:
        """
        删除 Registry。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteRegistry"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteRegistryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteRegistryRecord(
            self,
            request: models.DeleteRegistryRecordRequest,
            opts: Dict = None,
    ) -> models.DeleteRegistryRecordResponse:
        """
        删除 Registry Record 或指定 Version。省略 VersionId 时对整个 Record 进行软删除；传入 VersionId 时只删除指定 Version（Stable 指向的 Version 不允许删除；仅剩一个 Approved Version 时不允许删除）。取代原 DeleteRegistryRecordVersion。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteRegistryRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteRegistryRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSandboxSnapshot(
            self,
            request: models.DeleteSandboxSnapshotRequest,
            opts: Dict = None,
    ) -> models.DeleteSandboxSnapshotResponse:
        """
        删除沙箱快照
        该接口属于 Runtime Snapshot API ，当前为预览版本（Beta）。接口后续可能发生不兼容变更或被弃用，不保证向后兼容。接入方需关注后续版本及变更说明，并根据需要调整调用代码。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSandboxSnapshot"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSandboxSnapshotResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSandboxTool(
            self,
            request: models.DeleteSandboxToolRequest,
            opts: Dict = None,
    ) -> models.DeleteSandboxToolResponse:
        """
        删除沙箱工具
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSandboxTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSandboxToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSession(
            self,
            request: models.DeleteSessionRequest,
            opts: Dict = None,
    ) -> models.DeleteSessionResponse:
        """
        删除会话
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSession"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSessionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSessionSpace(
            self,
            request: models.DeleteSessionSpaceRequest,
            opts: Dict = None,
    ) -> models.DeleteSessionSpaceResponse:
        """
        删除会话空间。
        删除指定的会话空间。仅允许删除不包含会话、事件或用户状态数据的非默认会话空间；系统默认会话空间不能删除。删除成功后不再返回会话空间信息。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSessionSpace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSessionSpaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteVolume(
            self,
            request: models.DeleteVolumeRequest,
            opts: Dict = None,
    ) -> models.DeleteVolumeResponse:
        """
        删除 Volume
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteVolume"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteVolumeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteVolumeTemplate(
            self,
            request: models.DeleteVolumeTemplateRequest,
            opts: Dict = None,
    ) -> models.DeleteVolumeTemplateResponse:
        """
        删除 VolumeTemplate
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteVolumeTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteVolumeTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAPIKeyList(
            self,
            request: models.DescribeAPIKeyListRequest,
            opts: Dict = None,
    ) -> models.DescribeAPIKeyListResponse:
        """
        获取API密钥列表，包含API密钥简略信息，包含名称、创建时间等。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAPIKeyList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAPIKeyListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAsyncTask(
            self,
            request: models.DescribeAsyncTaskRequest,
            opts: Dict = None,
    ) -> models.DescribeAsyncTaskResponse:
        """
        通用异步任务查询接口，用于查询指定异步任务的相关信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAsyncTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAsyncTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeployment(
            self,
            request: models.DescribeDeploymentRequest,
            opts: Dict = None,
    ) -> models.DescribeDeploymentResponse:
        """
        查询 Deployment 信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeploymentList(
            self,
            request: models.DescribeDeploymentListRequest,
            opts: Dict = None,
    ) -> models.DescribeDeploymentListResponse:
        """
        查询 Deployment 列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeploymentList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeploymentListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEventCenterEvents(
            self,
            request: models.DescribeEventCenterEventsRequest,
            opts: Dict = None,
    ) -> models.DescribeEventCenterEventsResponse:
        """
        本接口用于查询当前账号在指定地域的事件列表，支持按事件来源、资源对象、事件类型、事件级别及时间范围等条件筛选，并支持分页和时间排序。默认查询最近 1 小时的事件，支持查询最近 7 天内的事件。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEventCenterEvents"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEventCenterEventsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvents(
            self,
            request: models.DescribeEventsRequest,
            opts: Dict = None,
    ) -> models.DescribeEventsResponse:
        """
        查询事件列表。

        查询指定会话的事件流，支持按作者和起始时间筛选。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvents"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEventsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGPUResourceGroups(
            self,
            request: models.DescribeGPUResourceGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeGPUResourceGroupsResponse:
        """
        查询当前地域、当前租户的 GPU 资源组及统计。通过 resource-group-id 精确过滤可查询组详情，仍返回数组；无匹配项返回空数组。资源组可以为空，商业期限和续费标记逐台保存。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGPUResourceGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGPUResourceGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGPUResourceSpecs(
            self,
            request: models.DescribeGPUResourceSpecsRequest,
            opts: Dict = None,
    ) -> models.DescribeGPUResourceSpecsResponse:
        """
        查询当前地域可售 GPU 规格与当前租户可购买额度。GPUType、CPU、Memory、GPUNum 必须同时提供或同时省略；精确过滤时按四项匹配。不返回底层机型、资源池或计费标签。总显存为单台全部 GPU 的显存之和。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGPUResourceSpecs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGPUResourceSpecsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGPUResources(
            self,
            request: models.DescribeGPUResourcesRequest,
            opts: Dict = None,
    ) -> models.DescribeGPUResourcesResponse:
        """
        查询当前地域、当前租户的逐台 GPU 商业资源及占用状态。仅展示当前资源，不展示已销毁或补偿完成的失败资源；先筛选（含占用状态）再统计和分页。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGPUResources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGPUResourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePreCacheImageCleanupPolicyList(
            self,
            request: models.DescribePreCacheImageCleanupPolicyListRequest,
            opts: Dict = None,
    ) -> models.DescribePreCacheImageCleanupPolicyListResponse:
        """
        查询镜像预热自动卸载策略
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePreCacheImageCleanupPolicyList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePreCacheImageCleanupPolicyListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePreCacheImageList(
            self,
            request: models.DescribePreCacheImageListRequest,
            opts: Dict = None,
    ) -> models.DescribePreCacheImageListResponse:
        """
        查询当前账号的普通镜像或镜像卷预热列表。默认查询普通镜像，查询镜像卷请将 PreCacheType 设为 image_volume。列表包含主动预热和按需挂载后自动登记的资源。游标分页与偏移量分页不能混用。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePreCacheImageList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePreCacheImageListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePreCacheImageTask(
            self,
            request: models.DescribePreCacheImageTaskRequest,
            opts: Dict = None,
    ) -> models.DescribePreCacheImageTaskResponse:
        """
        查询普通镜像或镜像卷的预热状态。查询镜像卷请将 PreCacheType 设为 image_volume。可按预热资源 ID 或镜像参数查询，两种方式互斥。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePreCacheImageTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePreCacheImageTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeQuotaOverview(
            self,
            request: models.DescribeQuotaOverviewRequest,
            opts: Dict = None,
    ) -> models.DescribeQuotaOverviewResponse:
        """
        查询当前调用账号的资源配额和当前总用量，以及账号下各配额组的资源配额和当前用量
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeQuotaOverview"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeQuotaOverviewResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRegistry(
            self,
            request: models.DescribeRegistryRequest,
            opts: Dict = None,
    ) -> models.DescribeRegistryResponse:
        """
        按 RegistryId 查询 Registry 详情。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRegistry"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRegistryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRegistryAuditLogList(
            self,
            request: models.DescribeRegistryAuditLogListRequest,
            opts: Dict = None,
    ) -> models.DescribeRegistryAuditLogListResponse:
        """
        分页查询指定Registry / Record / Version的审计日志。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRegistryAuditLogList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRegistryAuditLogListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRegistryList(
            self,
            request: models.DescribeRegistryListRequest,
            opts: Dict = None,
    ) -> models.DescribeRegistryListResponse:
        """
        分页查询当前租户可见的 Registry 列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRegistryList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRegistryListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRegistryRecord(
            self,
            request: models.DescribeRegistryRecordRequest,
            opts: Dict = None,
    ) -> models.DescribeRegistryRecordResponse:
        """
        RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。 RecordId 必填，VersionId/Label 互斥，均省略解析 stable；市场无可读 stable 返回 ResourceNotFound，不回退 latest。市场 Record/Version 使用公开字段投影，隐藏创建者、租户、审批动作和 SourceConfig。普通模式保留原 AppID/归属，由后端执行 Record 级 CAM batch 检查。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRegistryRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRegistryRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRegistryRecordList(
            self,
            request: models.DescribeRegistryRecordListRequest,
            opts: Dict = None,
    ) -> models.DescribeRegistryRecordListResponse:
        """
        RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。 返回至少有一个市场可读版本的 Record；去重、过滤、计数后分页，VersionCount/LabelSet 只反映市场可读版本，隐藏租户及创建者信息。真实 RegistryId 保留原 AppID/CAM 资源过滤，接口由后端自行鉴权。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRegistryRecordList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRegistryRecordListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRegistryRecordVersionList(
            self,
            request: models.DescribeRegistryRecordVersionListRequest,
            opts: Dict = None,
    ) -> models.DescribeRegistryRecordVersionListResponse:
        """
        RegistryId 必填。大写常量 MARKETPLACE 表示服务端主 YAML marketplace.registry_ids 配置的工具市场；真实 reg-xxx 表示具体 Registry。省略、空字符串、null 或其他大小写均拒绝。市场读取要求已认证身份，只返回配置来源内未删除、已审批的可读版本，文件还须 READY 和有效制品；不回退私有目录。 RecordId 市场可选、普通必填。固定版本查询用 DescribeRegistryRecord；record_id/version_id Filters 已删除。Filters 不扩大权限；市场默认浏览传 label=stable。普通模式保留 AppID 与 CAM，市场版本显式投影公开字段。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRegistryRecordVersionList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRegistryRecordVersionListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSandboxInstanceList(
            self,
            request: models.DescribeSandboxInstanceListRequest,
            opts: Dict = None,
    ) -> models.DescribeSandboxInstanceListResponse:
        """
        查询沙箱实例列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSandboxInstanceList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSandboxInstanceListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSandboxInstances(
            self,
            request: models.DescribeSandboxInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeSandboxInstancesResponse:
        """
        查询沙箱实例
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSandboxInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSandboxInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSandboxSnapshotList(
            self,
            request: models.DescribeSandboxSnapshotListRequest,
            opts: Dict = None,
    ) -> models.DescribeSandboxSnapshotListResponse:
        """
        查询沙箱快照
        该接口属于 Runtime Snapshot API ，当前为预览版本（Beta）。接口后续可能发生不兼容变更或被弃用，不保证向后兼容。请关注后续版本及变更说明，并根据需要调整调用代码。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSandboxSnapshotList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSandboxSnapshotListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSandboxToolList(
            self,
            request: models.DescribeSandboxToolListRequest,
            opts: Dict = None,
    ) -> models.DescribeSandboxToolListResponse:
        """
        查询沙箱工具列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSandboxToolList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSandboxToolListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSession(
            self,
            request: models.DescribeSessionRequest,
            opts: Dict = None,
    ) -> models.DescribeSessionResponse:
        """
        查询会话。

        查询指定会话的信息。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSession"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSessionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSessionSpace(
            self,
            request: models.DescribeSessionSpaceRequest,
            opts: Dict = None,
    ) -> models.DescribeSessionSpaceResponse:
        """
        查询会话空间详情。
        查询指定会话空间的详细信息，查询成功后返回会话空间的名称、描述、状态、所属地域及创建时间等信息。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSessionSpace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSessionSpaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSessionSpaces(
            self,
            request: models.DescribeSessionSpacesRequest,
            opts: Dict = None,
    ) -> models.DescribeSessionSpacesResponse:
        """
        分页查询当前应用和地域下的会话空间。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSessionSpaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSessionSpacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSessions(
            self,
            request: models.DescribeSessionsRequest,
            opts: Dict = None,
    ) -> models.DescribeSessionsResponse:
        """
        查询会话列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSessions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSessionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVolumeList(
            self,
            request: models.DescribeVolumeListRequest,
            opts: Dict = None,
    ) -> models.DescribeVolumeListResponse:
        """
        查询 Volume 列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVolumeList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVolumeListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVolumeTemplateList(
            self,
            request: models.DescribeVolumeTemplateListRequest,
            opts: Dict = None,
    ) -> models.DescribeVolumeTemplateListResponse:
        """
        查询 VolumeTemplate 列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVolumeTemplateList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVolumeTemplateListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetSkillPackageDownloadURL(
            self,
            request: models.GetSkillPackageDownloadURLRequest,
            opts: Dict = None,
    ) -> models.GetSkillPackageDownloadURLResponse:
        """
        获取 Skill 包下载 URL。VersionId 与 Label 互斥；均省略时使用 Stable。响应包含 ResolvedVersionId，便于调用方回填。
        """
        
        kwargs = {}
        kwargs["action"] = "GetSkillPackageDownloadURL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetSkillPackageDownloadURLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetSkillPackageUploadURL(
            self,
            request: models.GetSkillPackageUploadURLRequest,
            opts: Dict = None,
    ) -> models.GetSkillPackageUploadURLResponse:
        """
        为 FAILED / EXPIRED 的 TAR Skill Version 生成新的上传尝试；VersionId 与 Revision 保持不变。
        """
        
        kwargs = {}
        kwargs["action"] = "GetSkillPackageUploadURL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetSkillPackageUploadURLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDeployment(
            self,
            request: models.ModifyDeploymentRequest,
            opts: Dict = None,
    ) -> models.ModifyDeploymentResponse:
        """
        修改 Deployment
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyGPUResourceGroup(
            self,
            request: models.ModifyGPUResourceGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyGPUResourceGroupResponse:
        """
        仅同步修改当前租户 GPU 资源组的名称，允许重名、同名重试；不修改规格、数量、计费期限或续费标记。不存在或不属于当前租户的资源组返回 ResourceNotFound。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyGPUResourceGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyGPUResourceGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySession(
            self,
            request: models.ModifySessionRequest,
            opts: Dict = None,
    ) -> models.ModifySessionResponse:
        """
        修改会话信息
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySession"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySessionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySessionSpace(
            self,
            request: models.ModifySessionSpaceRequest,
            opts: Dict = None,
    ) -> models.ModifySessionSpaceResponse:
        """
        修改会话空间。
        修改指定会话空间的名称和描述，修改成功后返回更新后的会话空间信息。默认会话空间允许修改名称和描述。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySessionSpace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySessionSpaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def PauseSandboxInstance(
            self,
            request: models.PauseSandboxInstanceRequest,
            opts: Dict = None,
    ) -> models.PauseSandboxInstanceResponse:
        """
        暂停沙箱实例
        """
        
        kwargs = {}
        kwargs["action"] = "PauseSandboxInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.PauseSandboxInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def PreviewRegistryRecord(
            self,
            request: models.PreviewRegistryRecordRequest,
            opts: Dict = None,
    ) -> models.PreviewRegistryRecordResponse:
        """
        对 Record 的指定 Version 或 Label 目标发起一次预览调用。VersionId 与 Label 互斥；均省略时使用 Stable。不创建 Version、不修改 Label。
        """
        
        kwargs = {}
        kwargs["action"] = "PreviewRegistryRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.PreviewRegistryRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RejectRegistryRecord(
            self,
            request: models.RejectRegistryRecordRequest,
            opts: Dict = None,
    ) -> models.RejectRegistryRecordResponse:
        """
        驳回 Version 审批：PENDING_APPROVAL → REJECTED。Comment 必填。
        """
        
        kwargs = {}
        kwargs["action"] = "RejectRegistryRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RejectRegistryRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ResizeSandboxInstance(
            self,
            request: models.ResizeSandboxInstanceRequest,
            opts: Dict = None,
    ) -> models.ResizeSandboxInstanceResponse:
        """
        沙箱实例资源升降配
        """
        
        kwargs = {}
        kwargs["action"] = "ResizeSandboxInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ResizeSandboxInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ResumeSandboxInstance(
            self,
            request: models.ResumeSandboxInstanceRequest,
            opts: Dict = None,
    ) -> models.ResumeSandboxInstanceResponse:
        """
        恢复沙箱实例
        """
        
        kwargs = {}
        kwargs["action"] = "ResumeSandboxInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ResumeSandboxInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartSandboxInstance(
            self,
            request: models.StartSandboxInstanceRequest,
            opts: Dict = None,
    ) -> models.StartSandboxInstanceResponse:
        """
        启动沙箱实例
        """
        
        kwargs = {}
        kwargs["action"] = "StartSandboxInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartSandboxInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopSandboxInstance(
            self,
            request: models.StopSandboxInstanceRequest,
            opts: Dict = None,
    ) -> models.StopSandboxInstanceResponse:
        """
        停止沙箱实例
        """
        
        kwargs = {}
        kwargs["action"] = "StopSandboxInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopSandboxInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SyncRegistryRecord(
            self,
            request: models.SyncRegistryRecordRequest,
            opts: Dict = None,
    ) -> models.SyncRegistryRecordResponse:
        """
        触发一次从远端拉取描述符 / 元数据的同步。可通过互斥的 VersionId 或 Label 指定来源 Version，均省略时默认使用 Stable。有变化时创建新 Version 并移动 Latest；来源必须 SourceType=URL_IMPORT，否则返回 UnsupportedOperation.SourceType。
        """
        
        kwargs = {}
        kwargs["action"] = "SyncRegistryRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SyncRegistryRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdatePreCacheImageCleanupPolicy(
            self,
            request: models.UpdatePreCacheImageCleanupPolicyRequest,
            opts: Dict = None,
    ) -> models.UpdatePreCacheImageCleanupPolicyResponse:
        """
        更新镜像预热自动卸载策略
        """
        
        kwargs = {}
        kwargs["action"] = "UpdatePreCacheImageCleanupPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdatePreCacheImageCleanupPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateRegistry(
            self,
            request: models.UpdateRegistryRequest,
            opts: Dict = None,
    ) -> models.UpdateRegistryResponse:
        """
        更新 Registry 的可变元数据。
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateRegistry"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateRegistryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateRegistryRecord(
            self,
            request: models.UpdateRegistryRecordRequest,
            opts: Dict = None,
    ) -> models.UpdateRegistryRecordResponse:
        """
        更新 Registry Record。两种互斥模式：①Record 更新模式：不提交任何 Source / CustomDescriptors，可通过 Description、LabelMutations 修改元数据与 Label（至少提交一项）；②Version 创建模式：提交且仅提交一种与现有 DescriptorType 匹配的内容输入，可选 VersionName / ChangeLog / SupportedHarnessVersions / Metadata，禁止 Description / LabelMutations，服务端创建下一个 Revision。PLUGIN 使用 FileSource.Type=FILE 上传原始文件；FileSource.Type=VERSION 可为 Skill 或 Plugin 复用同一 Record 下未删除且 READY 的文件版本，填写 SourceVersionId，不复制来源版本的 Metadata 或 SupportedHarnessVersions。Metadata 以 Name/Value 字符串数组传输，所有层级 key 必须小写；两项版本属性省略时分别为空对象和空列表，不继承上一版本。取代原 ChangeRegistryRecordStableVersion / RollbackRegistryRecordVersion / Create*RegistryRecordVersion。
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateRegistryRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateRegistryRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateSandboxInstance(
            self,
            request: models.UpdateSandboxInstanceRequest,
            opts: Dict = None,
    ) -> models.UpdateSandboxInstanceResponse:
        """
        更新沙箱实例
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateSandboxInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateSandboxInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateSandboxTool(
            self,
            request: models.UpdateSandboxToolRequest,
            opts: Dict = None,
    ) -> models.UpdateSandboxToolResponse:
        """
        更新沙箱工具
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateSandboxTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateSandboxToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateVolume(
            self,
            request: models.UpdateVolumeRequest,
            opts: Dict = None,
    ) -> models.UpdateVolumeResponse:
        """
        更新 Volume
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateVolume"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateVolumeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateVolumeTemplate(
            self,
            request: models.UpdateVolumeTemplateRequest,
            opts: Dict = None,
    ) -> models.UpdateVolumeTemplateResponse:
        """
        更新 VolumeTemplate
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateVolumeTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateVolumeTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)