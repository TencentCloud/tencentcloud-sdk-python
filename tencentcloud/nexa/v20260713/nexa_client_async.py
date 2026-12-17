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
from tencentcloud.nexa.v20260713 import models
from typing import Dict


class NexaClient(AbstractClient):
    _apiVersion = '2026-07-13'
    _endpoint = 'nexa.tencentcloudapi.com'
    _service = 'nexa'

    async def CreateInstanceAccount(
            self,
            request: models.CreateInstanceAccountRequest,
            opts: Dict = None,
    ) -> models.CreateInstanceAccountResponse:
        """
        <p>在指定实例上创建数据库账号。账号在实例当前运行的数据面节点上执行创建，创建成功后自动授予全局全部权限（GRANT ALL PRIVILEGES ON *.*.*）；实例未运行到可连接状态或节点不可达时创建失败；同名同可登录主机（Host）的账号已存在时返回 InvalidParameterValue.AccountExists</p>
        """
        
        kwargs = {}
        kwargs["action"] = "CreateInstanceAccount"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateInstanceAccountResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateInstances(
            self,
            request: models.CreateInstancesRequest,
            opts: Dict = None,
    ) -> models.CreateInstancesResponse:
        """
        <p>在指定地域与可用区下新开一套 Nexa 实例，异步执行：调用成功后立即返回实例ID列表与流程ID，实例状态置为 creating，资源创建、组件部署与初始化由后台流程完成，可调用 DescribeInstances 或 DescribeInstanceDetail 按 InstanceId 轮询直至 running。支持在创建时一并开通搜索引擎、分析引擎、宽表引擎、NTS 传输服务与 AI 计算引擎，并可启用 GooseFS 缓存加速。地域与可用区需为已开放售卖的组合（见 DescribeSaleInfo），Cpu 与 Memory 需命中 DescribeSpecs 返回的售卖档位。当前版本一次请求只创建一个实例。</p>
        """
        
        kwargs = {}
        kwargs["action"] = "CreateInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceAccounts(
            self,
            request: models.DescribeInstanceAccountsRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceAccountsResponse:
        """
        <p>查询指定实例下的数据库账号列表。不返回引擎内置账号（root、nexa）；支持按账号名精确筛选与分页，账号信息实时来自引擎</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceConnection(
            self,
            request: models.DescribeInstanceConnectionRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceConnectionResponse:
        """
        <p>查询实例各引擎的接入地址和开通状态，结果按 Nexa、Search、Analysis 和 WideTable 四个引擎分别返回。</p>
        <ul>
          <li>Nexa 引擎固定返回 4 种连接方式。默认连接方式随实例创建开通，其余连接方式需调用 EnableInstanceConnection 接口开启。</li>
          <li>Search、Analysis 和 WideTable 引擎未启用或尚未建成时，对应的连接列表为空数组。</li>
        </ul>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceConnection"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceConnectionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceDetail(
            self,
            request: models.DescribeInstanceDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceDetailResponse:
        """
        <p>查询单个实例的详细信息，包括基础信息、规格、网络、各引擎配置、TDE 与 GooseFS 开关、当前状态可执行的操作，以及创建/更新/到期/隔离时间</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceEngines(
            self,
            request: models.DescribeInstanceEnginesRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceEnginesResponse:
        """
        <p>查询指定实例已启用的引擎配置，包括规格、节点数、内核版本、访问地址和创建时间。未启用的引擎不返回；宽表引擎未建成（creating 等中间态）时不返回</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceEngines"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceEnginesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceNTS(
            self,
            request: models.DescribeInstanceNTSRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceNTSResponse:
        """
        <p>查询实例的 NTS 数据同步传输服务状态与规格。NTS 由 ntsmaster（固定 2 节点）与 nts 两个组件组成，两者共用一份 CPU/内存规格；未开启时 Status 为 disabled，规格与节点数均为 0</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceNTS"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceNTSResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstances(
            self,
            request: models.DescribeInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeInstancesResponse:
        """
        <p>查询当前账号（按 AppId 隔离）下的实例列表，支持按实例ID、实例名称、状态筛选，并支持分页与排序；不传 Status 时默认排除已销毁（destroyed）的实例。</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSaleInfo(
            self,
            request: models.DescribeSaleInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeSaleInfoResponse:
        """
        <p>查询当前支持售卖的地域和可用区信息，包括每个可用区支持的磁盘类型</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSaleInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSaleInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSpecs(
            self,
            request: models.DescribeSpecsRequest,
            opts: Dict = None,
    ) -> models.DescribeSpecsResponse:
        """
        <p>查询指定引擎在购买页可选的售卖规格，包括 CPU、内存、磁盘范围和节点数范围。宽表引擎（Engine=WideTable）的档位由上游 TDSQL-B 提供，查询依赖上游服务可用；其余引擎的档位由 Nexa 维护</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSpecs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSpecsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVersions(
            self,
            request: models.DescribeVersionsRequest,
            opts: Dict = None,
    ) -> models.DescribeVersionsResponse:
        """
        <p>查询当前可供购买和使用的内核版本列表。仅返回已开放使用且属于本产品的版本，新录入的版本排在前面</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVersions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVersionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWideTableEngine(
            self,
            request: models.DescribeWideTableEngineRequest,
            opts: Dict = None,
    ) -> models.DescribeWideTableEngineResponse:
        """
        <p>查询实例所带宽表引擎的详情，包括集群实例ID、连接地址、状态、规格与逐节点磁盘明细。宽表引擎由 Nexa 代持创建外部 TDSQL-B 集群，未启用或未建成时返回 Enabled=false 且其余字段为空值；上游 TDSQL-B 不可达时不报错，返回 UpstreamUnreachable=true，上游来源的字段为零值，本地字段仍可用</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWideTableEngine"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWideTableEngineResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DestroyInstances(
            self,
            request: models.DestroyInstancesRequest,
            opts: Dict = None,
    ) -> models.DestroyInstancesResponse:
        """
        <p>销毁实例（批量）。对每个实例启动一个独立的异步销毁流程，流程内部调用云巢执行真实删除；调用成功即返回，实例状态随后收敛为 destroying → destroyed。销毁不可逆，数据按产品规则保留。当前实现注意：不存在的实例会被静默跳过且不报错，若没有任何实例启动销毁流程则返回空 FlowId；不校验实例当前状态，creating 中的实例也可发起销毁；批量时对实例ID排序去重后逐个启动，FlowId 为第一个实际启动成功的销毁流程ID，各实例进度请按 InstanceId 查询</p>
        """
        
        kwargs = {}
        kwargs["action"] = "DestroyInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DestroyInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def IsolateInstances(
            self,
            request: models.IsolateInstancesRequest,
            opts: Dict = None,
    ) -> models.IsolateInstancesResponse:
        """
        <p>隔离实例（批量）。把运行中的实例置为 isolated，隔离后实例不可访问但资源保留，可调用 ReleaseIsolatedInstances 解隔离。按状态 running 做条件更新：更新成功计入 SuccessInstanceIds；实例不存在、状态不是 running 或数据库报错均计入 FailedInstanceIds</p>
        """
        
        kwargs = {}
        kwargs["action"] = "IsolateInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.IsolateInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyInstanceAccountPassword(
            self,
            request: models.ModifyInstanceAccountPasswordRequest,
            opts: Dict = None,
    ) -> models.ModifyInstanceAccountPasswordResponse:
        """
        <p>修改指定实例下某个数据库账号的密码，修改后旧密码立即失效。内置 root 账号不允许通过本接口改密；账号不存在时返回 ResourceNotFound.Account</p>
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyInstanceAccountPassword"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyInstanceAccountPasswordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ReleaseIsolatedInstances(
            self,
            request: models.ReleaseIsolatedInstancesRequest,
            opts: Dict = None,
    ) -> models.ReleaseIsolatedInstancesResponse:
        """
        <p>解隔离实例（批量）。把已隔离（isolated）的实例恢复为 running，恢复后实例重新可访问。按状态 isolated 做条件更新：更新成功计入 SuccessInstanceIds；实例不存在、状态不是 isolated 或数据库报错均计入 FailedInstanceIds</p>
        """
        
        kwargs = {}
        kwargs["action"] = "ReleaseIsolatedInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ReleaseIsolatedInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)