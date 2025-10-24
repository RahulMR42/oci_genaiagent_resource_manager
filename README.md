## Script to delete OCI Generative AI Agents / tools and endpoints 

### Pre requisites  

- Install pre-requisites 

```
$pip install -r requirements.txt
```

- User need to have access to `manage` resource family `genai-agent-family` - Refer [here](https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/iam-policies.htm) for more.

### Run the scripts 

```
 % python agent.py --help
Usage: agent.py [OPTIONS]

Options:
  -a, --action [list_agents|list_endpoints|list_tools|delete_endpoints|delete_tools|clean_up]
                                  Option to run agent handler  [required]
  -id, --agent_id TEXT            Agent OCID  [required]
  -c, --compartment_id TEXT       Compartment OCID  [required]
  -o, --output [full|short]       Optional - output format (short or full)
  --help                          Show this message and exit.
```
### Options 

#### List all agents in a compartment 

```
python agent.py -a list_agents -c <compartment ocid>
```
![](images/list_agents.png)

```
python agent.py -a list_agents -c <compartment ocid> -o short #For a shorter view 
```

![](images/list_short.png)

#### List all active endpoints for an agent

```
python agent.py -a list_endpoints -id <agent ocid> -c <compartment ocid>  -o short
```

![](images/list_endpoints.png)

#### List all active tools for an agent 

```
python agent.py -a list_tools -id <Agent ocid>  -c <Compartment ocid> -o short
```

![](images/list_tools.png)

#### Delete all active tools (❗Disruptive)

```
python agent.py -a delete_tools -id <Agent OCID>  -c <Compartment OCID>
```

![](images/delete_tools.png)


#### Delete all active endpoints (❗Disruptive)

```
python agent.py -a delete_endpoints -id <Agent OCID>  -c <Compartment OCID>
```

![](images/delete_endpoints.png)

### Delete tools /endpoints and agent (❗Disruptive)

```
python agent.py -a clean_up -c <Compartment OCID> -id <Agent OCID>
```

![](images/cleanup.png)

## Optional 
### Status indicator 
- The script provides various status indicator accordingly (Green - OK , Blue - No action , Red - failures )

![](images/none.png)

![](images/error.png)

### Logs 

- Refer file `agent.log` for details .

![](images/logs.png)

### Environment variables 

```
LOG_PATH - for log path ,default is agent.log
OCI_CONFIG_PROFILE - OCI config profile name , default is DEFAULT
OCI_REGION - OCI Region ,default is us-chicago-1
```


