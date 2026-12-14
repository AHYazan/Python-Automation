PROJECT NAME: 



Corporate Resource Access Assistant (ACCESS GUIDE AI)



\-----



Target Technical Area/Problem: 



Support engineers spend approximately 1-2 hours per business week reviewing, communicating, and redirecting end-users on queries regarding corporate application and resource access. 

They receive large volumes of requests relating to; Application Access, MFA Registration, Access Request Procedures, etc.

This consumes valuable support engineer time and increases the "time to resolution" of the end-user.



\-----



Project Goal(s): 



Reducing the time/requirement for support engineers to do the manual communications and tasks of the above problem.

Reduce the "time to resolution" for the end users.



\-----



Overview:



Corporate Resource Access Assistant is a Retrieval-Augmented Generation (RAG) chatbot designed to reduce the volume of repetitive IT support requests.



The solution enables employees to ask natural language questions such as:



* Why can't I access Salesforce?
* How do I request SAP access?
* Is VPN required for Jira?
* How do I resolve MFA issues?



Responses are generated using Azure AI models and grounded using organisation-approved IT documentation stored within Azure.



The solution prevents AI hallucinations by retrieving relevant knowledge before generating responses.



\-----





Solution:



A combination of the following technologies to create a secure enterprise chatbot/assistant that provides correct answers based from a knowledge base of internal IT documentation:



* Azure AI Foundry
* Azure AI Search
* Azure Blob Storage
* ENTRA ID
* Azure App Service



\-----



Architecture:



The process pipeline/architecture is as follows;



* User authenticates using Microsoft Entra ID
* User submits a support question
* Azure AI Search retrieves relevant documentation
* Retrieved content is supplied to the LLM
* Azure AI Foundry generates a grounded response
* Source references are returned to the user



\-----



Features:



Authentication

* Microsoft Entra ID integration
* Enterprise identity controls



Knowledge Retrieval

* Document indexing
* Semantic search
* Vector search
* Hybrid search



AI Response Generation

* Retrieval-Augmented Generation (RAG)
* Source citations
* Hallucination reduction



Escalation

* Low confidence detection
* Service desk escalation recommendations



\-----



MS Services Used:



To demonstrate my competency in Cloud Engineering and the services provided by Microsoft Azure, below are the services used on Azure Cloud and the purpose for their utilization:



* AI Foundry - used for LLM inference.
* AI Search - used for semantic and vector retrieval.
* Blob Storage - where the knowledge base is stored, which is used by the AI tool to produce responses.
* App Service - where the application is hosted.
* Entra-ID - IAM/Authentication of access to the chatbot.
* App Insights - used for monitoring the service and the performance.
* Key Vault - secret management platform for the AI tool's configuration.



\----



Knowledge Base Architecture:



Documents are ingested into the AI Search where they are chunked, embedded and indexed for retrieval. Examples of these documents are such as; 

* VPN Troubleshooting Guide, 
* Corporate Application Access Requirement Policy, 
* Password Reset Policy, 
* Device Compliance Policy, 
* MFA Registration/Configuration Guide.



\----



Security Considerations:



The following enterprise security practices were followed with importance during this project's creation;



* Authentication via Microsoft Entra ID
* Role-based access control
* Azure Key Vault for secret storage
* HTTPS-only communication
* Restricted access to indexed documents
* Audit logging via Application Insights







\----------------------------------------------------



**Deployment Guide:**



Prerequisites



1. Azure Subscription
2. Azure AI Foundry Project
3. Azure AI Search Service
4. Storage Account
5. App Service
6. Microsoft Entra ID Tenant



Deployment Steps



1. Create Azure resources
2. Upload knowledge documents
3. Configure search index
4. Configure LLM endpoint
5. Configure Entra ID authentication
6. Deploy web application





**Conclusive Project Statement:**



This AI Solution demonstrates the design and implementation of an enterprise-grade Azure AI solution using Retrieval- Augmented Generation (RAG).



The project showcases practical experience with the following Azure Cloud:



Azure AI Foundry

Azure AI Search

Microsoft Entra ID

Vector search

Semantic search

Enterprise AI security

AI solution architecture















































