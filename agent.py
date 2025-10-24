import os
import oci
import click
from logs import logger_conf

class Agents():
    def __init__(self,logger,agent_id,compartment_id):
        self.logger = logger
        self.logger.info("Initiated agent handler")
        self.agent_id = agent_id
        self.compartment_id = compartment_id
        self.logger.info(f"Using agent - {agent_id} with in compartment {compartment_id}")
        self.generative_ai_agent_client = self._init_controller()
        
    def _init_controller(self):
        """
        Initiate OCI Agent client
        """
        try:
            CONFIG_PROFILE = os.getenv("OCI_CONFIG_PROFILE", default="DEFAULT")
            oci_config = oci.config.from_file(profile_name=CONFIG_PROFILE)
            if self.agent_id != "":
                region=self.agent_id.split('.')[3]
            else:
                region = os.getenv("OCI_REGION",default="us-chicago-1")

            generative_ai_agent_client = oci.generative_ai_agent.GenerativeAiAgentClient(config=oci_config,
                                                                                         service_endpoint=f"https://agent.generativeai.{region}.oci.oraclecloud.com")
            return generative_ai_agent_client
        except Exception as error:
            self.logger.error(f"Error during agent controller init {error}")
            print("🔴 Unable to init agent controller ,check logs for more ")

    def list_agents(self):
        """
        List all agents for a compartment

        """
        try:
            list_agents_response = self.generative_ai_agent_client.list_agents(
                    compartment_id=self.compartment_id,
                    sort_order="ASC",
                    sort_by="timeCreated")
            if not list_agents_response.data.items:
                print(f"🔵 No agents found")
                return list_agents_response
            if list_agents_response.status == 200:
                return list_agents_response
            else:
                print("🔴 Unable to list agents due to errors - refer logs for more")
                self.logger.error(f"Unable to list tools - {list_agents_response.status} {list_agents_response.data}")
            
        except Exception as error:
            print("🔴 Unable to list agents  - refer logs for more")
            self.logger.error(f"Unable to list agents - {error}")


    def list_endpoints(self):
        """
        List all the endpoints for an agent based on agent id and compartment id
        """
        self.logger.info("Trying to list the endpoints")
        try:
            list_agent_endpoints_response = self.generative_ai_agent_client.list_agent_endpoints(
                compartment_id=self.compartment_id,
                agent_id=self.agent_id,
                sort_order="DESC",
                lifecycle_state="ACTIVE",
                sort_by="timeCreated")
            if list_agent_endpoints_response.status == 200:
                return list_agent_endpoints_response
            else:
                print("🔴 Unable to list endpoints due to errors - refer logs for more")
                self.logger.error(f"Unable to list tools - {list_agent_endpoints_response.status} {list_agent_endpoints_response.data}")
            
        except Exception as error:
            print("🔴 Unable to list endpoints - refer logs for more")
            self.logger.error(f"Unable to list endpoints - {error}")


    def list_tools(self):
        """
        List all tools for an agent
        """
        self.logger.info("Trying to list the tools")
        try:
            list_tools_response = self.generative_ai_agent_client.list_tools(
                    compartment_id=self.compartment_id,
                    agent_id=self.agent_id,
                    sort_order="ASC",
                    lifecycle_state="ACTIVE",
                    sort_by="timeCreated",)
            if list_tools_response.status == 200:
                return list_tools_response
            else:
                print("🔴 Unable to list tools due to errors - refer logs for more")
                self.logger.error(f"Unable to list tools - {list_tools_response.status} {list_tools_response.data}")
            
        except Exception as error:
            print("Unable to list tools - refer logs for more")
            self.logger.error(f"Unable to list tools - {error}")
    
    def delete_tools(self):
        """
        Delete all tools
        """
        try:
            self.logger.info(f"Trying to fetch tools for agent {self.agent_id}")
            all_tools = self.list_tools()
            if not all_tools.data.items:
                print(f"🔵 No tools found to delete")
                return None
            for tool_id in all_tools.data.items:
                delete_tool_response = self.generative_ai_agent_client.delete_tool(
                            tool_id=tool_id.id,)
                if  delete_tool_response.status == 202:
                    self.logger.info(f"Initiated deletion for tool - {tool_id.id}")
                    print(f"🟢 Initiated deletion for tool - {tool_id.id}")
                else:
                    self.logger.error(f"!!! Failed to  delete tool  - {tool_id.id}")
                    print(f"🔴 Failed to  delete tool  - {tool_id.id}")
            
        except Exception as error:
            print("🔴 Unable to delete tools - refer logs for more")
            self.logger.error(f"Unable to delete tools - {error}")

    def delete_endpoints(self):
        """
        Delete all endpoints
        """
        try:
            self.logger.info(f"Trying to fetch endpoints for agent {self.agent_id}")
            all_endpoints = self.list_endpoints()
            if not all_endpoints.data.items:
                print(f"🔵 No endpoints found to delete")
                return None
            for endpoint_id in all_endpoints.data.items:
                delete_agent_endpoint_response = self.generative_ai_agent_client.delete_agent_endpoint(
                            agent_endpoint_id=endpoint_id.id,)
                if  delete_agent_endpoint_response.status == 202:
                    self.logger.info(f"Initiated deletion for endpoint - {endpoint_id.id}")
                    print(f"🟢 Initiated deletion for endpoint - {endpoint_id.id}")
                else:
                    self.logger.error(f"!!! Failed to  delete endpoint  - {endpoint_id.id}")
                    print(f"🔴 Failed to  delete endpoint  - {endpoint_id.id}")
            
        except Exception as error:
            print("🔴 Unable to delete tools - refer logs for more")
            self.logger.error(f"Unable to delete tools - {error}")

    def clean_up(self):
        """
        Delete endpoints & tools
        """
        try:
            self.delete_endpoints()
            self.delete_tools()
            self.logger.error(f"Cleanup of tools and endpoints initiated for agent {self.agent_id}")
            print(f"🟢 Cleanup of tools and endpoints initiated for agent {self.agent_id}")
            try:
                delete_agent_response = self.generative_ai_agent_client.delete_agent(
                    agent_id=self.agent_id)
                if delete_agent_response.status != 202:
                       print(f"🔴 Unable to delete agent {self.agent_id}")
                       self.logger.error(f"Unable to delete agent - {self.agent_id}")
                else:
                    print(f"✅ Agent deletion initiated {self.agent_id}")
            except Exception as error:
                print(f"🔴 Unable to delete agent {self.agent_id}")
                self.logger.error(f"Unable to delete agent - {self.agent_id}")
        except Exception as error:
            print(f"🔴 Unable to cleanup for agent {self.agent_id}")
            self.logger.error(f"Unable to do cleanup - {error}")






# Using click to provide command line arguments.
@click.command()
@click.option(
    "--action",
    "-a",
    required=True,
    help="Option to run agent handler",
    default="run",
    type=click.Choice(["list_agents","list_endpoints","list_tools","delete_endpoints","delete_tools","clean_up"]),
)
@click.option(
    "--agent_id",
    "-id",
    required=True,
    default = "",
    help="Agent OCID",
)
@click.option(
    "--compartment_id",
    "-c",
    required=True,
    help="Compartment OCID",
)

@click.option(
    "--output",
    "-o",
    type=click.Choice(["full", "short"]),
    default = "full",
    help="Optional - output format (short or full)",
)
def manage_agent(action,agent_id,compartment_id,output):
    logger = logger_conf()
    agent_handler = Agents(logger=logger,agent_id=agent_id,compartment_id=compartment_id)
    if action not in  ("delete_agent","list_agents") and agent_id == "":
        raise ValueError("🔴 agent endpoint is missing")
    if action == "list_tools":
        response = agent_handler.list_tools()
        display_output(user_option=output,response=response)
    elif action == "list_agents":
        response = agent_handler.list_agents()
        display_output(user_option=output,response=response)
    elif action == "list_endpoints":
        response = agent_handler.list_endpoints()
        display_output(user_option=output,response=response)
    elif action == "delete_tools":
        response = agent_handler.delete_tools()
    elif action == "delete_endpoints":
        response = agent_handler.delete_endpoints()
    elif action == "clean_up":
        response = agent_handler.clean_up()

def display_output(user_option,response):
    if user_option == "short":
        for item in response.data.items:
            print(f"{item.id},{item.display_name},{item.lifecycle_state}")
    else:
        print(response.data)

if __name__ == "__main__":
    manage_agent()