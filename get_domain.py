import oci
from oci.config import from_file
from oci.apm_control_plane import ApmDomainClient
from oci.apm_control_plane.models import CreateApmDomainDetails

# 初始化配置和客户端
config = from_file()
apm_client = ApmDomainClient(config)

# 指定 Compartment OCID
compartment_id = "ocid1.tenancy.oc1..aaaaaaaaabc4esylkbw3jkbquuluuq4iftuuwnfc2yg2fguo4s7j43exv6pq"

# 调用列表方法
response = apm_client.list_apm_domains(compartment_id=compartment_id)
domains = response.data

# 提取 Domain 信息
for domain in domains:
    print(f"Name: {domain.display_name}, OCID: {domain.id}, State: {domain.lifecycle_state}")
    
# 定义域参数
create_details = CreateApmDomainDetails(
    compartment_id=compartment_id,
    display_name="samjiedomain",
    description="APM Domain for production monitoring",
    is_free_tier=True  # 启用免费套餐
)

# 4. 发送创建请求
response = apm_client.create_apm_domain(create_details)

# 5. 等待域创建完成（异步操作）
work_request_id = response.headers["opc-work-request-id"]
work_request_client = oci.work_requests.WorkRequestClient(config)
work_request = work_request_client.get_work_request(work_request_id).data

# 检查状态（可选）
if work_request.status == "SUCCEEDED":
    apm_domain_id = work_request.resources[0].identifier
    print(f"APM Domain created! OCID: {apm_domain_id}")
