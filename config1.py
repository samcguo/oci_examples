from oci.config import validate_config
import oci
import logging
import json

# validate config
config = {
    "user": "ocid1.user.oc1..aaaaaaaa5gvidfqck76ggkygvxyebwunsfkxocyqrg2sqmugl56rqjnhq4cq",
    "key_file": "C:\\Users\\HP\\.oci\oci_api_key.pem",
    "fingerprint": "96:00:7f:8d:f9:f6:cc:d0:b2:58:9d:6d:42:bb:15:13",
    "tenancy": "ocid1.tenancy.oc1..aaaaaaaaabc4esylkbw3jkbquuluuq4iftuuwnfc2yg2fguo4s7j43exv6pq",
    "region": "us-ashburn-1"
}

validate_config(config) 

# read config
config = oci.config.from_file("~/.oci/config","DEFAULT")
#Create a service client
identity  = oci.identity.IdentityClient(config) 

regions = identity .list_regions()
print(regions)

# read compartment
compartment_id = config["tenancy"]

'''
# create group
from oci.identity.models import CreateGroupDetails
request = CreateGroupDetails()
request.compartment_id = "ocid1.compartment.oc1..aaaaaaaaof437xcqaqa7othjhvhay6ueujuyebhl7tg5fr2yuqfglfw3qowq"
request.name = "my-test-group_samjie"
request.description = "Created with the Python SDK"
group = identity.create_group(request)
print(group.data.id)

# create user
from oci.identity.models import CreateUserDetails
request = CreateUserDetails()
request.compartment_id = compartment_id
request.name = "my-test-user"
request.description = "Created with the Python SDK"
user = identity.create_user(request)
print(user.data.id)
'''
# list user
response = identity.list_users(compartment_id)
users = response.data

while response.has_next_page:
    response = identity.list_users(compartment_id, page=response.next_page)
    users.extend(response.data)

# delete user/group
'''
identity.remove_user_from_group(
     user_group_membership_id=membership_id).status
identity.delete_user(user_id=user.data.id).status
identity.delete_group(group_id=group.data.id).status
'''

# object storage
# namespace
object_storage = oci.object_storage.ObjectStorageClient(config)
namespace = object_storage.get_namespace().data

# create bucket
from oci.object_storage.models import CreateBucketDetails
request = CreateBucketDetails()
request.compartment_id = "ocid1.compartment.oc1..aaaaaaaaof437xcqaqa7othjhvhay6ueujuyebhl7tg5fr2yuqfglfw3qowq"
request.name = "MyTestBucket"
bucket = object_storage.create_bucket(namespace, request)
bucket.data.etag

# upload file
my_data = b"Hello, World!"
obj = object_storage.put_object(namespace,bucket.data.name,"my-object-name",my_data)

# get file
same_obj = object_storage.get_object(
    namespace,
    bucket.data.name,
    "my-object-name")

# get bucket
config = oci.config.from_file()
client = oci.object_storage.ObjectStorageClient(config)

try:
    get_object_response = client.get_object('acscloudengineering', 'mybucket', '1.txt', if_none_match='some_etag_value')
except oci.exceptions.ServiceError as e:
    if e.status == 304:
        # Object exists but has not been modified (based on the etag value)
        pass
    else:
        raise

# logging
# Enable debug logging
logging.getLogger('oci').setLevel(logging.DEBUG)

config['log_requests'] = True

logging.basicConfig()

client = oci.identity.IdentityClient(config)

# This call will emit log information to stderr
client.list_regions()    

# Disable logging
logger = logging.getLogger('oci.base_client.{}'.format(id(client.base_client)))
logger.disabled = True
# Need to manually disable http logging
oci.base_client.is_http_log_enabled(False)

config['log_requests'] = False
client = oci.identity.IdentityClient(config)