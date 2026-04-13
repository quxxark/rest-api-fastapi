# Limitations

## API limitations

In the square brackets, I have indicated the implementation priority.  

- [1] Not all CRUD operations were implemented in accordance with the task. The absence of a DELETE method hindered "clean" testing, preventing the clearing of the claims list before/after testing and between tests.  
- [1] In the current API implementation, all claims are stored in memory (for development and debugging speed). It is necessary to add some kind of database.  
- [1] Authentication and Authorization. User roles with different access levels (e.g., ADMIN, AGENT, USER). At a minimum: JWT tokens, implementation of their storage, hashing.  
- [1] Enhanced logging.  
- [2] Add Docker  
- [2] File attachments. For example, for various documents, certificates, etc.  
- [2] Comments and activity  
- [2] Statistics and reports for users, groups, companies, etc.  
- [2] Monitoring, metrics. For example, for a specific user.  
- [3] Enhanced Claim Workflow capabilities. More statuses. Also, I proceeded from the assumption that we have a strict forward-only workflow.  
- [3] Caching and performance optimization to speed up operation with a large number of users.  

## Testing limitations

- [1] Add checks for API behavior in edge cases.  
- [1] The functionality of the current tests could be expanded by using parameterization ( @pytest.mark.parametrize ).  
- [2] I could improve the current tests, make them more independent, given that I now have all CRUD operations.  
- [2] Add Docker  
- [2] The test structure could be improved. Unit tests, component tests (with mocks) could be added, and e2e scenarios could be implemented if the API were broader.  
- [2] With different roles in place, tests for various roles with their different permissions could be added.  
- [2] With a database in place, security testing could be added (SQL injections, token forgery, header validation).  
- [2] I could implement automatic upload of test results directly to JIRA using the JIRA API.  
- [3] I could add extended reporting. Generating "before-after" principle reports. Add test coverage calculation to the report.  
- [3] I could improve test stability through more in-depth event handling if the API had a wider range of endpoints and operations.  
- [4] Performance tests could be added, given some documentation on expected metrics.  
- [4] I could conduct research on automatic test generation. I know FastAPI has its own TestClient, but I have never used it.  

## Infrascructure improvements
- [1] I would have set up the deployment differently. It's necessary to add approvers for merges. However, since I was working alone, there was no one to approve, so I didn't enable that feature.  
- [2] I could set up nightly test runs, given a paid/wide GitHub account, with automatic result upload.  
