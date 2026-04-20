                                                                   Proof of execution:
Screenshot 1:                                                     
<img width="684" height="511" alt="Screenshot 2026-04-20 190757" src="https://github.com/user-attachments/assets/2374c73c-f2f0-4e53-b2e4-09884cae8edd" />



Screenshot 2:
<img width="669" height="300" alt="Screenshot 2026-04-20 192133" src="https://github.com/user-attachments/assets/d7272bd5-bf71-455e-9d42-f7c8124af57c" />



Screenshot 3:
<img width="689" height="515" alt="Screenshot 2026-04-20 190848" src="https://github.com/user-attachments/assets/6208ed36-e1bf-4eb1-a5a4-a7f63f7694f3" />



Screenshot 4:
<img width="642" height="343" alt="Screenshot 2026-04-20 190943" src="https://github.com/user-attachments/assets/a52a0042-b1fa-488c-9a09-4494ff0b464c" />



Screenshot 5:
<img width="526" height="78" alt="Screenshot 2026-04-20 191031" src="https://github.com/user-attachments/assets/1a7e67f5-9316-4a93-aa1d-70590550a341" />



Screenshot 6:
<img width="682" height="282" alt="Screenshot 2026-04-20 191120" src="https://github.com/user-attachments/assets/4a03eb7a-b472-42ba-814b-fe900faea92b" />



### Performance Observation & Analysis

In this project, we successfully measured and analyzed network delay variations across different paths using Mininet and the POX controller. During normal operations, the controller routed traffic through the optimal, low-latency path (via switch s3). This resulted in a low Round Trip Time (RTT) of approximately 10ms, as demonstrated in the initial ping tests. 

However, when a link failure was simulated by bringing down the connection between s1 and s3, the POX controller's spanning tree algorithm successfully detected the topology change and redirected traffic over the backup path. This alternate path had an artificially injected delay of 100ms. The subsequent ping tests clearly reflect this delay variation, showing a significantly higher RTT. This confirms the functional behavior of the SDN controller in dynamically handling link failures and demonstrates the successful measurement of network latency across varying network conditions.
