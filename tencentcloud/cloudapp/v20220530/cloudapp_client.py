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
from tencentcloud.cloudapp.v20220530 import models


class CloudappClient(AbstractClient):
    _apiVersion = '2022-05-30'
    _endpoint = 'cloudapp.tencentcloudapi.com'
    _service = 'cloudapp'


    def DescribeCloudappLicense(self, request):
        r"""查询云应用 License 信息

        :param request: Request instance for DescribeCloudappLicense.
        :type request: :class:`tencentcloud.cloudapp.v20220530.models.DescribeCloudappLicenseRequest`
        :rtype: :class:`tencentcloud.cloudapp.v20220530.models.DescribeCloudappLicenseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCloudappLicense", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCloudappLicenseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLicense(self, request):
        r"""# DescribeLicense

        客户根据请求的参数获取当前名下的许可证信息

        ```json
        {
          "Filters": [
            {
              "Name": "QueryType",
              "Values": ["IncludeAddition"]
            }
          ]
        }
        ```

        返回的内容结构如下：

        - Response.RequestId 为当前请求的唯一 id
        - Response.Token 为 license 信息 jwt 加密后的 token 串

        ```json
        {
          "Response": {
            "RequestId": "cd15813b-adff-460e-b9fc-64579e96412d",
            "Token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjkzMjQ4MTc5ODAsImlhdCI6MTc1NjE3Nzk4MCwiaXNzIjoibGljZW5zZS1zZXJ2aWNlIiwicGF5bG9hZCI6eyJNYWluTGljZW5zZSI6eyJMaWNlbnNlTW9kZSI6IlN1YnNjcmlwdGlvbiIsIkJpbGxpbmdNb2RlIjoxLCJDcmVhdGVTb3VyY2UiOiJTTjE3MTk0MDc1NDc0SEJETSIsIkF1dGhvcml6ZWRDbG91ZGFwcFJvbGVJZCI6IjcwMDAwMTgzMzgwNiIsIkF1dGhvcml6ZWRDbG91ZGFwcElkIjoiY2xvdWRhcHAtc2V3ZWM2cHMiLCJBdXRob3JpemVkVXNlclVpbiI6IjcwMDAwMDkxODE1NiIsIkxpZmVTcGFuVW5pdCI6IlkiLCJMaWZlU3BhbiI6MzY1LCJTb2Z0d2FyZVBhY2thZ2VJZCI6InBrZy0xZ2xlaG9tNyIsIlNvZnR3YXJlUGFja2FnZVZlcnNpb24iOiIwLjAuMSIsIkF1dGhvcml6ZWRTcGVjaWZpY2F0aW9uIjpbeyJQYXJhbUtleSI6InZlcnNpb24iLCJQYXJhbUtleU5hbWUiOiLniYjmnKwiLCJQYXJhbVZhbHVlIjoiYmFzaWMiLCJQYXJhbVZhbHVlTmFtZSI6IuWfuuehgOeJiCJ9LHsiUGFyYW1LZXkiOiJzaXplIiwiUGFyYW1LZXlOYW1lIjoi6KeE5qC8IiwiUGFyYW1WYWx1ZSI6IjEwMCIsIlBhcmFtVmFsdWVOYW1lIjoiMTAw5Lq66KeE5qihIn1dLCJQcm92aWRlcklkIjoxMDAwMDAwNzEsIlByb3ZpZGVyVWluIjoiNzAwMDAwOTE4MTU2IiwiSXNzdWVEYXRlIjoiMjAyNC0wNi0yNlQyMToxMjozMiswODowMCIsIkFjdGl2YXRpb25EYXRlIjoiMjAyNC0wNi0yNlQyMToxMjozNSswODowMCIsIkV4cGlyYXRpb25EYXRlIjoiMjM4OS0wNi0yNlQyMToxMjozNSswODowMCIsIkxpY2Vuc2VTdGF0dXMiOiJBY3RpdmUiLCJMaWNlbnNlSWQiOiI3MDAwMDA5MTgxNTY6cGtnLTFnbGVob203OmNsb3VkYXBwLXNld2VjNnBzOjgwMDciLCJMaWNlbnNlVHlwZSI6IlN0YW5kYXJkIiwiTGljZW5zZUxldmVsIjoiTWFzdGVyIn0sIkFkZGl0aW9uTGljZW5zZXMiOltdLCJUaW1lc3RhbXAiOiIyMDI1LTA4LTI2VDExOjEzOjAwKzA4OjAwIn19.G8Lx49xZBW0Rh3lRA15XzZ-PzLJj0bAxwnklx0pTjrHWxqxQdETAdGfU_QaGI_WZfYh2IVbFcwHnRLiRj6pQb4guCMpCbcsgL28BRS4g1wnaFhjcyEQLLtpDdz4_lPnOR2VHHvnfwhLZtccAgsRpeedPMBK1hwO9D3WKisQg2LcIr0V-QB8gmgIqqyqrLW6z37QpjgB4ZyJ5bIC1J-0-VmghskA04xnQRPdGJtlyBhjzVjeDxBq5JOqm3Am0Nqu1jyTd3MuYgSRwJqkDyjVBOGFGGy6mZCIYnxU_ET6-0ZEendqYwXDkpYG4rZZv5YmRCXiSESYz0zx4czwmFWkw-TjRSvUQBxBfsoDcAgyzpY7zBOTnbrr7DyoMvVnnHo7vb0if8_vkub6o0MuRnvdDYxNJtnTtlIScCadWAIvWUQ1DlUw2kzS-h9Ju2h7JhKw9cUeutu0X_6V4arZu9JlgWT9Ns7BtS9Y5JxgQOd36Aan39Rwohy_BrVwjOkbvDuTFLc_yNUlNdq5T2GNbDjABCmi73CGhCuWyPgtRs4ftpPugDRrTe4E95F224jdhf7I0He-nY4i1MoVjz8Zzm4v0vH67cMfcu0XVhs7ywvmu5tBSwm0uuhAXFFIbSrgEzuadxNhSi6qVCFNLnjiPYplK1M9mxG8Hc-fU-0A0TPepx8Q"
          }
        }
        ```

        验签过程：
        对 Response.Token 内容使用公钥进行解码转换得到许可结构体信息，返回的内容结构如下，其中 paylod 中的信息为许可证信息结构：

        ```json
        {
          "exp": 9324758169,
          "iat": 1756118169,
          "iss": "license-service",
          "payload": {
            "MainLicense": {
              "LicenseMode": "Subscription",
              "BillingMode": 1,
              "CreateSource": "SN1719406931EJJ1E",
              "AuthorizedCloudappRoleId": "700001833621",
              "AuthorizedCloudappId": "cloudapp-992nqg9u",
              "AuthorizedUserUin": "700001833621",
              "LifeSpanUnit": "Y",
              "LifeSpan": 365,
              "SoftwarePackageId": "pkg-1glehom7",
              "SoftwarePackageVersion": "0.0.1",
              "AuthorizedSpecification": [
                {
                  "ParamKey": "version",
                  "ParamKeyName": "版本",
                  "ParamValue": "basic",
                  "ParamValueName": "基础版"
                },
                {
                  "ParamKey": "size",
                  "ParamKeyName": "规格",
                  "ParamValue": "100",
                  "ParamValueName": "100 人规模"
                }
              ],
              "ProviderId": 100000071,
              "ProviderUin": "700000918156",
              "IssueDate": "2024-06-26T21:02:16+08:00",
              "ActivationDate": "2024-06-26T21:02:19+08:00",
              "ExpirationDate": "2389-06-26T21:02:19+08:00",
              "LicenseStatus": "Active",
              "LicenseId": "700000918156:pkg-1glehom7:cloudapp-992nqg9u:3988",
              "LicenseType": "Standard",
              "LicenseLevel": "Master"
            },
            "AdditionLicenses": [
              {
                "LicenseMode": "Subscription",
                "BillingMode": 1,
                "CreateSource": "SN1719406931EJJ1E",
                "AuthorizedCloudappRoleId": "700001833621",
                "AuthorizedCloudappId": "cloudapp-992nqg9u",
                "AuthorizedUserUin": "700001833621",
                "LifeSpanUnit": "Y",
                "LifeSpan": 365,
                "SoftwarePackageId": "pkg-1glehom7",
                "SoftwarePackageVersion": "0.0.1",
                "AuthorizedSpecification": [
                  {
                    "ParamKey": "version",
                    "ParamKeyName": "版本",
                    "ParamValue": "basic",
                    "ParamValueName": "基础版"
                  },
                  {
                    "ParamKey": "size",
                    "ParamKeyName": "规格",
                    "ParamValue": "100",
                    "ParamValueName": "100 人规模"
                  }
                ],
                "ProviderId": 100000071,
                "ProviderUin": "700000918156",
                "IssueDate": "2024-06-26T21:02:16+08:00",
                "ActivationDate": "2024-06-26T21:02:19+08:00",
                "ExpirationDate": "2389-06-26T21:02:19+08:00",
                "LicenseStatus": "Active",
                "LicenseId": "700000918156:pkg-1glehom7:cloudapp-992nqg9u:3988",
                "LicenseType": "Standard",
                "LicenseLevel": "Master"
              }
            ],
            "Timestamp": "2025-08-25T18:36:09+08:00"
          }
        }
        ```

        :param request: Request instance for DescribeLicense.
        :type request: :class:`tencentcloud.cloudapp.v20220530.models.DescribeLicenseRequest`
        :rtype: :class:`tencentcloud.cloudapp.v20220530.models.DescribeLicenseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLicense", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLicenseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def IssueLicense(self, request):
        r"""颁发 License

        :param request: Request instance for IssueLicense.
        :type request: :class:`tencentcloud.cloudapp.v20220530.models.IssueLicenseRequest`
        :rtype: :class:`tencentcloud.cloudapp.v20220530.models.IssueLicenseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("IssueLicense", params, headers=headers)
            response = json.loads(body)
            model = models.IssueLicenseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def SendMeasures(self, request):
        r"""按量计费项使用量推送，用于结算费用。

        ## 调用前提
        - 已存在一条后付费资源记录（购买后付费商品后由系统创建）。
        - 该资源的 pay_mode = 0（后付费）。
        - 调用方 UIN 与该资源的服务商 UIN 一致。

        ## 注意事项
        1. 上报存在时间窗口，如果 EndTime 超过时间窗口，上报时数据会被丢弃并报错。接入时可以联系确认时间窗口大小。
        2. 需要在每月1号8点之前将上月用量尽数上报，否则可能会导致上月用量在下月结算情况。
        3. 若用量跨月且用量结束时间为0点，则用量默认归属于上个月的账单中，如需归属当月可联系对接人修改配置。例如：用量开始时间11月30日0点，用量结束时间12月1日0点，系统根据用量结束时间所在月份归属账单，针对0点临界值默认归属于11月份的账单中。
        4. 若用量跨月且结束时间非0点，则基于结束时间所在月份归属到对应月的账单中。例如：用量开始时间11月30日23:10:10，用量结束时间12月1日0:10:10，因结束时间为12月份，则该笔用量将在12月份出账。


        ## 常见错误处理
        | 错误信息 | 原因 | 排查方向 |
        |---|---|---|
        | resource not found | 未找到匹配的后付费资源 | 检查 CloudappId 是否正确，资源是否已销毁 |
        | dosage type not found | 同一 CloudappId 下存在多个后付费资源且未指定 DosageType | 请求中传入 DosageType 参数 |
        | goods config invalid | 商品配置中缺少 dosage_attributes | 联系运营确认后付费商品配置是否正确 |
        | invalid report date format | 时间格式不符合 RFC3339 规范 | 确保时间格式为 YYYY-MM-DDTHH:mm:ss+08:00 |
        | data time exceeds the processing window | 用量时间超出计费处理窗口 | 使用当前时间附近的时间窗口（建议不超过 24 小时） |

        :param request: Request instance for SendMeasures.
        :type request: :class:`tencentcloud.cloudapp.v20220530.models.SendMeasuresRequest`
        :rtype: :class:`tencentcloud.cloudapp.v20220530.models.SendMeasuresResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("SendMeasures", params, headers=headers)
            response = json.loads(body)
            model = models.SendMeasuresResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def VerifyLicense(self, request):
        r"""从软件进程读取 LICENSE。

        :param request: Request instance for VerifyLicense.
        :type request: :class:`tencentcloud.cloudapp.v20220530.models.VerifyLicenseRequest`
        :rtype: :class:`tencentcloud.cloudapp.v20220530.models.VerifyLicenseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("VerifyLicense", params, headers=headers)
            response = json.loads(body)
            model = models.VerifyLicenseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))