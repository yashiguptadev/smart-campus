# Execution record: Smart Campus Resource Optimizer

- Run: 22 Oct 2026, 13:20
- Application: http://127.0.0.1:5000
- Browser: Chrome 155.0.8059.85; tool: Selenium WebDriver (Python)

| Test ID | Scenario | Test data | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Login with valid credentials | Email: student@muj.edu; Password: Stu@123 | User should login successfully | Logged in; dashboard displayed ('Hello, Demo') | Pass |
| TC02 | Login with invalid credentials | Email: student@muj.edu; Password: wrong123 | Login denied and error displayed | Login rejected; error shown: 'Incorrect email or password.' | Pass |
| TC03 | Search for an existing resource | Resource: Computer Lab | Matching resource should be displayed | Search returned 1 result(s); Computer Lab displayed | Pass |
| TC04 | Check resource availability | Computer Lab; auto-selected free future date | Available time slots should be displayed | 10 of 10 slots shown as free on 23 Aug 2027 | Pass |
| TC05 | Book an available resource | Computer Lab; 10:00-11:00; Purpose: Project Work | Booking request should be created | Booking request B107 created for 10:00-11:00 on 23 Aug 2027; status Pending | Pass |
| TC06 | Attempt overlapping booking | Computer Lab; occupied slot 10:00-11:00 | System should prevent conflicting booking | Conflicting booking prevented: 'This slot is unavailable. Computer Lab is already booked 10:00–11:00 on 23 Aug 2027. Choos'; existing booking unchanged | Pass |
| TC07 | Cancel an existing booking | Student's own booking, 12:00-13:00 | Booking should be cancelled and resource released | Booking B108 cancelled; 12:00 slot is free again | Pass |
| TC08 | Administrator approves booking | New pending booking, 14:00-15:00; Approve | Booking status should become Approved | Booking B109 status changed from Pending to Approved | Pass |
| TC09 | Report an issue with a resource | Projector; Not Working | Issue should be recorded for maintenance | Issue I103 recorded for Projector; status Open | Pass |
| TC10 | Maintenance staff resolves issue | Issue from TC09; Resolved | Issue/resource status should be updated | WebDriverException: Message: unknown error: unhandled inspector error: {"code":-32000,"message":"Node with given id does not belong to the document"} | Fail |
| TC11 | Administrator rejects booking | New pending booking, 16:00-17:00; Reject | Booking status should become Rejected | TimeoutException: Message: | Fail |
| TC12 | Check booking notification | Booking approved in TC08 | User should receive status notification | Notification received (1 unread): 'Your booking B109 for Computer Lab on 23 Aug 2027, 14:00–15:00 was approved.' | Pass |

Total: 12; Passed: 10; Failed: 2; Pass percentage: 83%
