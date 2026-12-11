# Curated from the "All publications" list in index.html.
# Fields: id, type (journal|conference|workshop|chapter), area, venue (short), year, month,
#         title, authors, venue_full, pdf (file in documents/publications), url (external), award, note
A_AI, A_MLSYS, A_NET, A_STOR, A_SDN, A_REL, A_ENERGY, A_P2P, A_HEALTH = (
    "ai4sys", "mlsys", "fastnet", "cloud", "sdn", "reliable", "energy", "p2p", "health")

AREAS = [
    (A_AI,     "AI for Systems & Code"),
    (A_MLSYS,  "Systems for ML"),
    (A_NET,    "High-Speed Packet Processing & NFV"),
    (A_STOR,   "Cloud, Storage & RDMA"),
    (A_SDN,    "Software-Defined Networking"),
    (A_REL,    "Reliable Distributed Systems"),
    (A_ENERGY, "Energy Efficiency"),
    (A_P2P,    "Overlays & Peer-to-Peer"),
    (A_HEALTH, "ML for Health & Sensor Networks"),
]

V = lambda *a: a
P = []
def add(id, type, area, venue, year, month, title, authors, venue_full, pdf=None, url=None, award=None, note=None):
    P.append(dict(id=id, type=type, area=area, venue=venue, year=year, month=month, title=title,
                  authors=[s.strip() for s in authors.split(";")], venue_full=venue_full,
                  pdf=pdf, url=url, award=award, note=note))

G = "Gerald Q. Maguire Jr."
# ---------------- Journals / chapters ----------------
add("perezramirez2025tmlcn","journal",A_HEALTH,"IEEE TMLCN",2025,None,
    "Robust Generalization of Graph Neural Networks for Scheduling Backscatter Communications at Scale",
    "Daniel F. Pérez-Ramírez; Nicolas Tsiftes; Carlos Pérez-Penichet; Dejan Kostić; Thiemo Voigt; Magnus Boman",
    "IEEE Transactions on Machine Learning in Communications and Networking (TMLCN)",
    url="https://kth.diva-portal.org/smash/record.jsf?pid=diva2%3A2028592")
add("verardo2025ecgi","chapter",A_HEALTH,"LNCS (STACOM)",2025,None,
    "Reducing the number of leads for ECG Imaging with Graph Neural Networks and meaningful latent space",
    f"Giacomo Verardo; Daniel F. Pérez-Ramírez; Samuel Bruchfeld; Magnus Boman; Marco Chiesa; Sabine Koch; {G}; Dejan Kostić",
    "Statistical Atlases and Computational Models of the Heart (STACOM 2024), Lecture Notes in Computer Science, vol. 15448, Springer",
    pdf="ecgi-miccai-stacom24.pdf", url="https://link.springer.com/chapter/10.1007/978-3-031-87756-8_30")
add("verardo2025fmmhead","chapter",A_HEALTH,"LNCS (ICPRAI)",2025,None,
    "FMM-Head: Enhancing Autoencoder-based ECG anomaly detection with prior knowledge",
    f"Giacomo Verardo; Magnus Boman; Samuel Bruchfeld; Marco Chiesa; Sabine Koch; {G}; Dejan Kostić",
    "Pattern Recognition and Artificial Intelligence (ICPRAI 2024), Lecture Notes in Computer Science, vol. 14892, Springer",
    pdf="fmmhead-icprai24.pdf", url="https://link.springer.com/book/10.1007/978-981-97-8702-9")
add("farshin2023iotlb","journal",A_NET,"PeerJ CS",2023,None,
    "Overcoming the IOTLB wall for multi-100-Gbps Linux-based networking",
    "Alireza Farshin; Luigi Rizzo; Khaled Elmeleegy; Dejan Kostić",
    "PeerJ Computer Science", pdf="iotlb-peerj23.pdf")
add("verardo2023cfd","chapter",A_MLSYS,"LNAI",2023,None,
    "Fast Server Learning Rate Tuning for Coded Federated Dropout",
    f"Giacomo Verardo; Daniel Barreira; Marco Chiesa; Dejan Kostić; {G}",
    "Trustworthy Federated Learning, Lecture Notes in Artificial Intelligence, vol. 13448, pp. 85–100, Springer",
    pdf="cfd-lnai23.pdf")
add("barbette2021cheetah","journal",A_NET,"IEEE/ACM ToN",2021,None,
    "Cheetah: A High-Speed Programmable Load-Balancer Framework with Guaranteed Per-Connection-Consistency",
    f"Tom Barbette; Erfan Wu; Dejan Kostić; {G}; Panagiotis Papadimitratos; Marco Chiesa",
    "IEEE/ACM Transactions on Networking", pdf="cheetah-ton21.pdf")
add("katsikas2021metron","journal",A_NET,"ACM TOCS",2021,7,
    "Metron: High Performance NFV Service Chaining Even in the Presence of Blackboxes",
    f"Georgios P. Katsikas; Tom Barbette; Dejan Kostić; Rebecca Steinert; {G}",
    "ACM Transactions on Computer Systems (TOCS)", pdf="metron-tocs21.pdf")
add("reda2020portranger","journal",A_STOR,"SIGCOMM CCR",2020,4,
    "Path Persistence in the Cloud: A Study of the Effects of Inter-Region Traffic Engineering in a Large Cloud Provider's Network",
    f"Waleed Reda; Kirill Bogdanov; Alexandros Milolidakis; Hamid Ghasemirahni; Marco Chiesa; {G}; Dejan Kostić",
    "ACM SIGCOMM Computer Communication Review (CCR)", pdf="portranger-ccr20.pdf")
add("liu2020access","journal",A_SDN,"IEEE Access",2020,3,
    "Fast Deployment of Reliable Distributed Control Planes with Performance Guarantees",
    "Shaoteng Liu; Rebecca Steinert; Natalia Vesselinova; Dejan Kostić",
    "IEEE Access", url="https://doi.org/10.1109/ACCESS.2020.2984500")
add("roozbeh2018sdhi","journal",A_STOR,"IEEE COMST",2018,5,
    "Software-Defined \"Hardware\" Infrastructures: A Survey on Enabling Technologies and Open Research Directions",
    f"Amir Roozbeh; Joao Soares; {G}; Fetahi Wuhib; Chakri Padala; Mozhgan Mahloo; Daniel Turull; Vinay Yadhav; Dejan Kostić",
    "IEEE Communications Surveys & Tutorials", url="https://ieeexplore.ieee.org/document/8356736/")
add("kuzniar2018switches","journal",A_SDN,"Computer Networks",2018,None,
    "Methodology, Measurement and Analysis of Flow Table Update Characteristics in Hardware OpenFlow Switches",
    "Maciej Kuźniar; Peter Perešíni; Dejan Kostić; Marco Canini",
    "Computer Networks (Elsevier)", pdf="switches-elsevier18-author-copy.pdf")
add("peresini2018monocle","journal",A_SDN,"IEEE/ACM ToN",2018,None,
    "Dynamic, Fine-Grained Data Plane Monitoring with Monocle",
    "Peter Perešíni; Maciej Kuźniar; Dejan Kostić",
    "IEEE/ACM Transactions on Networking", pdf="monocle-ton18-author-copy.pdf")
add("katsikas2017scc","journal",A_NET,"JSS",2017,None,
    "Profiling and Accelerating Commodity NFV Service Chains with SCC",
    f"Georgios P. Katsikas; {G}; Dejan Kostić",
    "The Journal of Systems & Software (Elsevier)", pdf="scc-jss17.pdf",
    url="https://authors.elsevier.com/tracking/article/details.do?aid=9909&jid=JSS&surname=Katsikas")
add("katsikas2016snf","journal",A_NET,"PeerJ CS",2016,None,
    "SNF: Synthesizing high performance NFV service chains",
    f"Georgios P. Katsikas; Marcel Enguehard; Maciej Kuźniar; {G}; Dejan Kostić",
    "PeerJ Computer Science", pdf="snf-peerj16.pdf")
add("peresini2015nice","journal",A_SDN,"Computer Networks",2015,None,
    "Systematically Testing OpenFlow Controller Applications",
    "Peter Perešíni; Maciej Kuźniar; Marco Canini; Daniele Venzano; Dejan Kostić; Jennifer Rexford",
    "Computer Networks (Elsevier)", pdf="nice-comnet15-preprint.pdf",
    url="http://kth.diva-portal.org/smash/record.jsf?pid=diva2%3A867620")
add("yabandeh2010crystalball","journal",A_REL,"ACM TOCS",2010,3,
    "Predicting and Preventing Inconsistencies in Deployed Distributed Systems",
    "Maysam Yabandeh; Nikola Knežević; Dejan Kostić; Viktor Kuncak",
    "ACM Transactions on Computer Systems (TOCS), 28(1):2–49", pdf="crystalball-tocs10.pdf")
add("knezevic2010mx","journal",A_P2P,"ACM OSR",2010,1,
    "Towards a Cost-Effective Networking Testbed",
    "Nikola Knežević; Simon Schubert; Dejan Kostić",
    "ACM SIGOPS Operating Systems Review, 43(4):66–71", pdf="mx-roads09.pdf")
add("kostic2008bullet","journal",A_P2P,"ACM TOCS",2008,2,
    "High-Bandwidth Data Dissemination for Large-Scale Distributed Systems",
    "Dejan Kostić; Alex C. Snoeren; Amin Vahdat; Ryan Braud; Charles Killian; James W. Anderson; Jeannie Albrecht; Adolfo Rodriguez; Erik Vandekieft",
    "ACM Transactions on Computer Systems (TOCS), 26(1):3–61", pdf="bullet-tocs08.pdf")

# ---------------- Conferences & workshops ----------------
add("salomonsson2026smt","workshop",A_AI,"VeriCodeGen @ NeurIPS",2026,12,
    "Identifying What the Solver Needs: LLMs and the Missing Proof Hints in SMT Verification",
    "Knut Salomonsson; Changjie Wang; Hamed Nemati; Dejan Kostić; Marco Chiesa",
    "NeurIPS Workshop on AI for Verifiable Coding (VeriCodeGen)", url="https://openreview.net/forum?id=pDEW0n2YVV",
    note="To appear")
add("siavashi2026hopper","conference",A_MLSYS,"IISWC",2026,9,
    "Dissecting GPU Utilization for LLM Inference on Nvidia Hopper",
    f"Mohammad Siavashi; {G}; Dejan Kostić; Marco Chiesa",
    "IEEE International Symposium on Workload Characterization (IISWC)", pdf="hopper-iiswc26.pdf", url="https://arxiv.org/abs/2609.12923")
add("scazzariello2026queuemem","conference",A_NET,"NSDI",2026,5,
    "Queue-Mem: Energy-Efficient Hardware Storage for Advanced Network Function Acceleration",
    "Mariano Scazzariello; Tommaso Caiazzi; Hamid Ghasemirahni; Dejan Kostić; Marco Chiesa",
    "23rd USENIX Symposium on Networked Systems Design and Implementation (NSDI)", pdf="queuemem-nsdi26.pdf")
add("shi2026kvcomm","conference",A_MLSYS,"ICLR",2026,4,
    "KVComm: Enabling Efficient LLM Communication through Selective KV Sharing",
    f"Xiangyu Shi; Marco Chiesa; {G}; Dejan Kostić",
    "14th International Conference on Learning Representations (ICLR)", pdf="kvcomm-iclr26.pdf",
    url="https://openreview.net/forum?id=F7rUng23nw")
add("wang2026dafny","workshop",A_AI,"Dafny @ POPL",2026,1,
    "Toward Automated, Contamination-free Dafny Benchmark Generation",
    "Changjie Wang; Mariano Scazzariello; Dejan Kostić; Marco Chiesa",
    "Dafny Workshop at POPL", pdf="taco-dafny26.pdf")
add("canini2025apsys","workshop",A_MLSYS,"APSys",2025,10,
    "Cloud abstractions for AI workloads",
    "Marco Canini; Theophilus A. Benson; Ricardo Bianchini; Íñigo Goiri; Dejan Kostić; Peter Pietzuch; Simon Peter",
    "16th ACM SIGOPS Asia-Pacific Workshop on Systems (APSys)", pdf="HarmonAIze-apsys25.pdf")
add("puccioni2025pruning","workshop",A_MLSYS,"LLM4Code",2025,5,
    "Deriving Coding-Specific Sub-Models from LLMs using Resource-Efficient Pruning",
    "Laura Puccioni; Alireza Farshin; Mariano Scazzariello; Changjie Wang; Marco Chiesa; Dejan Kostić",
    "2nd International Workshop on Large Language Models for Code (LLM4Code)", pdf="pruning-llm4code25.pdf", url="https://arxiv.org/abs/2501.05248")
add("cipollone2025vuln","workshop",A_AI,"LLM4Code",2025,5,
    "Automating the Detection of Code Vulnerabilities by Analyzing GitHub Issues",
    "Daniele Cipollone; Changjie Wang; Mariano Scazzariello; Simone Ferlin; Maliheh Izadi; Dejan Kostić; Marco Chiesa",
    "2nd International Workshop on Large Language Models for Code (LLM4Code)", pdf="vuln-llm4code25.pdf", url="https://arxiv.org/abs/2501.05258")
add("siavashi2025qllm","workshop",A_MLSYS,"EuroMLSys",2025,3,
    "Priority-Aware Preemptive Scheduling for Mixed-Priority Workloads in MoE Inference",
    "Mohammad Siavashi; Faezeh Keshmiri Dindarloo; Dejan Kostić; Marco Chiesa",
    "5th Workshop on Machine Learning and Systems (EuroMLSys)", pdf="qllm-euromlsys25.pdf")
add("ghasemirahni2024fajita","conference",A_NET,"CoNEXT",2024,12,
    "FAJITA: Stateful Packet Processing at 100 Million pps",
    f"Hamid Ghasemirahni; Alireza Farshin; Mariano Scazzariello; {G}; Dejan Kostić; Marco Chiesa",
    "20th International Conference on emerging Networking EXperiments and Technologies (ACM CoNEXT)", pdf="fajita-conext24.pdf")
add("wang2024netconfeval","conference",A_AI,"CoNEXT",2024,12,
    "NetConfEval: Can LLMs Facilitate Network Configuration?",
    "Changjie Wang; Mariano Scazzariello; Alireza Farshin; Simone Ferlin; Dejan Kostić; Marco Chiesa",
    "20th International Conference on emerging Networking EXperiments and Technologies (ACM CoNEXT)", pdf="netconfeval-conext24.pdf",
    award="IRTF Applied Networking Research Prize (ANRP)")
add("verardo2024stacom","workshop",A_HEALTH,"STACOM",2024,10,
    "Reducing the number of leads for ECG Imaging with Graph Neural Networks and meaningful latent space",
    f"Giacomo Verardo; Daniel F. Pérez-Ramírez; Samuel Bruchfeld; Magnus Boman; Marco Chiesa; Sabine Koch; {G}; Dejan Kostić",
    "15th Statistical Atlases and Computational Modeling of the Heart workshop (STACOM)", pdf="ecgi-miccai-stacom24.pdf")
add("verardo2024icprai","conference",A_HEALTH,"ICPRAI",2024,7,
    "FMM-Head: Enhancing Autoencoder-based ECG anomaly detection with prior knowledge",
    f"Giacomo Verardo; Magnus Boman; Samuel Bruchfeld; Marco Chiesa; Sabine Koch; {G}; Dejan Kostić",
    "4th International Conference on Pattern Recognition and Artificial Intelligence (ICPRAI)", pdf="fmmhead-icprai24.pdf")
add("girondi2024gpu","workshop",A_NET,"EdgeSys",2024,4,
    "Toward GPU-centric Networking on Commodity Hardware",
    f"Massimo Girondi; Mariano Scazzariello; {G}; Dejan Kostić",
    "7th International Workshop on Edge Systems, Analytics and Networking (ACM EdgeSys)", pdf="gpucentric-edgesys24.pdf")
add("ghasemirahni2024flowmage","workshop",A_AI,"EuroMLSys",2024,4,
    "Deploying Stateful Network Functions Efficiently using Large Language Models",
    "Hamid Ghasemirahni; Alireza Farshin; Mariano Scazzariello; Marco Chiesa; Dejan Kostić",
    "4th Workshop on Machine Learning and Systems (EuroMLSys)", pdf="flowmage-euromlsys24.pdf")
add("perezramirez2023deepgantt","conference",A_HEALTH,"IPSN",2023,5,
    "DeepGANTT: A Scalable Deep Learning Scheduler for Backscatter Networks",
    "Daniel F. Pérez-Ramírez; Carlos Pérez-Penichet; Nicolas Tsiftes; Thiemo Voigt; Dejan Kostić; Magnus Boman",
    "22nd ACM/IEEE International Conference on Information Processing in Sensor Networks (IPSN)", pdf="deepgantt-ipsn23.pdf")
add("scazzariello2023ribosome","conference",A_NET,"NSDI",2023,4,
    "A High-Speed Stateful Packet Processing Approach for Tbps Programmable Switches",
    "Mariano Scazzariello; Tommaso Caiazzi; Hamid Ghasemirahni; Tom Barbette; Dejan Kostić; Marco Chiesa",
    "20th USENIX Symposium on Networked Systems Design and Implementation (NSDI)", pdf="ribosome-nsdi23.pdf")
add("verardo2022cfd","workshop",A_MLSYS,"FL-IJCAI",2022,6,
    "Fast Server Learning Rate Tuning for Coded Federated Dropout",
    f"Giacomo Verardo; Daniel Barreira; Marco Chiesa; Dejan Kostić; {G}",
    "International Workshop on Trustworthy Federated Learning, in conjunction with IJCAI (FL-IJCAI)",
    pdf="cfd-flijcai22.pdf", url="https://arxiv.org/abs/2201.11036")
add("ghasemirahni2022ordermatters","conference",A_NET,"NSDI",2022,4,
    "Packet Order Matters! Improving Application Performance by Deliberately Delaying Packets",
    f"Hamid Ghasemirahni; Tom Barbette; Georgios P. Katsikas; Alireza Farshin; Amir Roozbeh; Massimo Girondi; Marco Chiesa; {G}; Dejan Kostić",
    "19th USENIX Symposium on Networked Systems Design and Implementation (NSDI)", pdf="ordermatters-nsdi22.pdf",
    award="Community Award")
add("reda2022redn","conference",A_STOR,"NSDI",2022,4,
    "RDMA is Turing complete, we just did not know it yet!",
    "Waleed Reda; Marco Canini; Dejan Kostić; Simon Peter",
    "19th USENIX Symposium on Networked Systems Design and Implementation (NSDI)", pdf="redn-nsdi22.pdf")
add("kim2021linefs","conference",A_STOR,"SOSP",2021,10,
    "LineFS: Efficient SmartNIC Offload of a Distributed File System with Pipeline Parallelism",
    "Jongyul Kim; Insu Jang; Waleed Reda; Marco Canini; Dejan Kostić; Youngjin Kwon; Simon Peter; Emmett Witchel",
    "28th ACM Symposium on Operating Systems Principles (SOSP)", pdf="linefs-sosp21.pdf", award="Best Paper Award")
add("farshin2021packetmill","conference",A_NET,"ASPLOS",2021,4,
    "PacketMill: Toward per-core 100-Gbps Networking",
    f"Alireza Farshin; Tom Barbette; Amir Roozbeh; {G}; Dejan Kostić",
    "26th International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS)", pdf="packetmill-asplos21.pdf")
add("katsikas2021nicbench","conference",A_NET,"PAM",2021,4,
    "What you need to know about (Smart) Network Interface Cards",
    f"Georgios P. Katsikas; Tom Barbette; Marco Chiesa; Dejan Kostić; {G}",
    "Passive and Active Measurement Conference (PAM)", pdf="nicbench-pam21.pdf")
add("anderson2020assise","conference",A_STOR,"OSDI",2020,11,
    "Assise: Performance and Availability via Client-local NVM in a Distributed File System",
    "Thomas E. Anderson; Marco Canini; Jongyul Kim; Dejan Kostić; Youngjin Kwon; Simon Peter; Waleed Reda; Henry N. Schuh; Emmett Witchel",
    "14th USENIX Symposium on Operating Systems Design and Implementation (OSDI)", pdf="assise-osdi20.pdf")
add("farshin2020ddio","conference",A_NET,"ATC",2020,7,
    "Reexamining Direct Cache Access to Optimize I/O Intensive Applications for Multi-hundred-gigabit Networks",
    f"Alireza Farshin; Amir Roozbeh; {G}; Dejan Kostić",
    "USENIX Annual Technical Conference (USENIX ATC)", pdf="ddio-atc20.pdf")
add("barbette2020cheetah","conference",A_NET,"NSDI",2020,2,
    "A High-Speed Load-Balancer Design with Guaranteed Per-Connection-Consistency",
    f"Tom Barbette; Chen Tang; Haoran Yao; Dejan Kostić; {G}; Panagiotis Papadimitratos; Marco Chiesa",
    "17th USENIX Symposium on Networked Systems Design and Implementation (NSDI)", pdf="cheetah-nsdi20.pdf")
add("barbette2019rsspp","conference",A_NET,"CoNEXT",2019,12,
    "RSS++: load and state-aware receive side scaling",
    f"Tom Barbette; Georgios P. Katsikas; {G}; Dejan Kostić",
    "15th International Conference on emerging Networking EXperiments and Technologies (ACM CoNEXT)", pdf="rsspp-conext19.pdf")
add("farshin2019cachedirector","conference",A_NET,"EuroSys",2019,3,
    "Make the Most out of Last Level Cache in Intel Processors",
    f"Alireza Farshin; Amir Roozbeh; {G}; Dejan Kostić",
    "14th European Conference on Computer Systems (EuroSys)", pdf="slice-aware-eurosys19.pdf")
add("bogdanov2018kurma","conference",A_STOR,"SoCC",2018,10,
    "Fast and Accurate Load Balancing for Geo-Distributed Storage Systems",
    f"Kirill Bogdanov; Waleed Reda; {G}; Dejan Kostić; Marco Canini",
    "ACM Symposium on Cloud Computing (SoCC)", pdf="kurma-socc18.pdf")
add("katsikas2018metron","conference",A_NET,"NSDI",2018,4,
    "Metron: NFV Service Chains at the True Speed of the Underlying Hardware",
    f"Georgios P. Katsikas; Tom Barbette; Dejan Kostić; Rebecca Steinert; {G}",
    "15th USENIX Symposium on Networked Systems Design and Implementation (NSDI)", pdf="metron-nsdi18.pdf")
add("reda2017rein","conference",A_STOR,"EuroSys",2017,4,
    "Rein: Taming Tail Latency in Key-Value Stores via Multiget Scheduling",
    "Waleed Reda; Marco Canini; Lalith Suresh; Dejan Kostić; Sean Braithwaite",
    "12th European Conference on Computer Systems (EuroSys)", pdf="rein-eurosys17.pdf")
add("peresini2015monocle","conference",A_SDN,"CoNEXT",2015,12,
    "Monocle: Dynamic, Fine-Grained Data Plane Monitoring",
    "Peter Perešíni; Maciej Kuźniar; Dejan Kostić",
    "11th International Conference on emerging Networking EXperiments and Technologies (ACM CoNEXT)", pdf="monocle-conext15.pdf")
add("bogdanov2015geoperf","conference",A_STOR,"SoCC",2015,8,
    "The Nearest Replica Can Be Farther Than You Think",
    f"Kirill Bogdanov; Miguel Peón-Quirós; {G}; Dejan Kostić",
    "ACM Symposium on Cloud Computing (SoCC)", pdf="geoperf-socc15.pdf")
add("kuzniar2015pam","conference",A_SDN,"PAM",2015,3,
    "What You Need to Know About SDN Flow Tables",
    "Maciej Kuźniar; Peter Perešíni; Dejan Kostić",
    "Passive and Active Measurement Conference (PAM)", pdf="switches-pam15.pdf")
add("kuzniar2014rum","conference",A_SDN,"CoNEXT",2014,12,
    "Providing Reliable FIB Update Acknowledgments in SDN",
    "Maciej Kuźniar; Peter Perešíni; Dejan Kostić",
    "10th International Conference on emerging Networking EXperiments and Technologies (ACM CoNEXT)", pdf="rum-conext14.pdf")
add("peresini2014espres","workshop",A_SDN,"HotSDN",2014,8,
    "ESPRES: Transparent SDN Update Scheduling",
    "Peter Perešíni; Maciej Kuźniar; Marco Canini; Dejan Kostić",
    "ACM SIGCOMM Workshop on Hot Topics in Software Defined Networking (HotSDN)", pdf="espres-hotsdn14.pdf")
add("peresini2014espresons","workshop",A_SDN,"ONS",2014,3,
    "ESPRES: Easy Scheduling and Prioritization for SDN",
    "Peter Perešíni; Maciej Kuźniar; Marco Canini; Dejan Kostić",
    "Open Networking Summit (ONS), Research Track", pdf="espres-ons14.pdf")
add("peresini2013api","workshop",A_SDN,"EWSDN",2013,10,
    "OpenFlow Needs You! A Call for a Discussion About a Cleaner OpenFlow API",
    "Peter Perešíni; Maciej Kuźniar; Dejan Kostić",
    "2nd European Workshop on Software Defined Networks (EWSDN)", pdf="api-ewsdn13.pdf")
add("facca2013netide","workshop",A_SDN,"EWSDN",2013,10,
    "NetIDE: First steps towards an integrated development environment for portable network apps",
    "Federico M. Facca; Elio Salvadori; Holger Karl; Diego R. López; Pedro Andrés Aranda Gutiérrez; Dejan Kostić; Roberto Riggio",
    "2nd European Workshop on Software Defined Networks (EWSDN)", pdf="netide-ewsdn13.pdf")
add("peresini2013compute","workshop",A_SDN,"WRiPE",2013,10,
    "Is the Network Capable of Computation?",
    "Peter Perešíni; Dejan Kostić",
    "3rd International Workshop on Rigorous Protocol Engineering (WRiPE)", pdf="compute-wripe13.pdf")
add("peresini2013ofcpp","workshop",A_SDN,"HotSDN",2013,8,
    "OF.CPP: Consistent Packet Processing for OpenFlow",
    "Peter Perešíni; Maciej Kuźniar; Nedeljko Vasić; Marco Canini; Dejan Kostić",
    "ACM SIGCOMM Workshop on Hot Topics in Software Defined Networking (HotSDN)", pdf="ofcpp-hotsdn13.pdf")
add("kuzniar2013afro","workshop",A_SDN,"HotSDN",2013,8,
    "Automatic Failure Recovery for Software-Defined Networks",
    "Maciej Kuźniar; Peter Perešíni; Nedeljko Vasić; Marco Canini; Dejan Kostić",
    "ACM SIGCOMM Workshop on Hot Topics in Software Defined Networking (HotSDN)", pdf="afro-hotsdn13-poster.pdf",
    note="Short paper")
add("novakovic2013deepdive","conference",A_STOR,"ATC",2013,6,
    "DeepDive: Transparently Identifying and Managing Performance Interference in Virtualized Environments",
    "Dejan Novaković; Nedeljko Vasić; Stanko Novaković; Dejan Kostić; Ricardo Bianchini",
    "USENIX Annual Technical Conference (USENIX ATC)", pdf="deepdive-usenix13.pdf")
add("kuzniar2012soft","conference",A_SDN,"CoNEXT",2012,12,
    "A SOFT Way for OpenFlow Switch Interoperability Testing",
    "Maciej Kuźniar; Peter Perešíni; Marco Canini; Daniele Venzano; Dejan Kostić",
    "8th International Conference on emerging Networking EXperiments and Technologies (ACM CoNEXT)", pdf="soft-conext12.pdf")
add("schubert2012eprof","conference",A_ENERGY,"GreenCom",2012,11,
    "Profiling Software for Energy Consumption",
    "Simon Schubert; Dejan Kostić; Willy Zwaenepoel; Kang G. Shin",
    "IEEE International Conference on Green Computing and Communications (GreenCom)", pdf="eprof-greencom12.pdf")
add("kuzniar2012often","workshop",A_SDN,"EWSDN",2012,10,
    "OFTEN Testing OpenFlow Networks",
    "Maciej Kuźniar; Marco Canini; Dejan Kostić",
    "1st European Workshop on Software Defined Networks (EWSDN)", pdf="often-ewsdn12.pdf")
add("canini2012nice","conference",A_SDN,"NSDI",2012,4,
    "A NICE Way to Test OpenFlow Applications",
    "Marco Canini; Daniele Venzano; Peter Perešíni; Dejan Kostić; Jennifer Rexford",
    "9th USENIX Symposium on Networked Systems Design and Implementation (NSDI)", pdf="nice-nsdi12.pdf")
add("vasic2012dejavu","conference",A_STOR,"ASPLOS",2012,3,
    "DejaVu: Accelerating Resource Allocation in Virtualized Environments",
    "Nedeljko Vasić; Dejan Novaković; Svetozar Miučin; Dejan Kostić; Ricardo Bianchini",
    "17th International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS)", pdf="dejavu-asplos12.pdf")
add("vasic2011response","conference",A_ENERGY,"CoNEXT",2011,12,
    "Identifying and Using Energy-Critical Paths",
    "Nedeljko Vasić; Dejan Novaković; Satyam Shekhar; Prateek Bhurat; Marco Canini; Dejan Kostić",
    "7th International Conference on emerging Networking EXperiments and Technologies (ACM CoNEXT)", pdf="response-conext11.pdf")
add("yabandeh2011avenger","conference",A_REL,"SRDS",2011,10,
    "Finding Almost-Invariants in Distributed Systems",
    "Maysam Yabandeh; Abhishek Anand; Marco Canini; Dejan Kostić",
    "30th IEEE Symposium on Reliable Distributed Systems (SRDS)", pdf="avenger-srds11.pdf", note="Short paper")
add("canini2011nice","workshop",A_SDN,"WRiPE",2011,10,
    "Automating the Testing of OpenFlow Applications",
    "Marco Canini; Dejan Kostić; Jennifer Rexford; Daniele Venzano",
    "1st International Workshop on Rigorous Protocol Engineering (WRiPE)", pdf="nice-wripe11.pdf")
add("bachwani2011sahara","conference",A_REL,"ICSM",2011,9,
    "Sahara: Guiding the Debugging of Failed Software Upgrades",
    "Rekha Bachwani; Olivier Crameri; Ricardo Bianchini; Dejan Kostić; Willy Zwaenepoel",
    "27th IEEE International Conference on Software Maintenance (ICSM)", pdf="sahara-icsm11.pdf")
add("goma2011insomnia","conference",A_ENERGY,"SIGCOMM",2011,8,
    "Insomnia in the Access (or How to Curb Access Network Related Energy Consumption)",
    "Eduard Goma; Marco Canini; Alberto López Toledo; Nikolaos Laoutaris; Dejan Kostić; Pablo Rodriguez; Rade Stanojević; Pablo Yagüe Valentín",
    "ACM SIGCOMM Conference", pdf="bh2-sigcomm11.pdf")
add("canini2011dice","conference",A_REL,"ATC",2011,6,
    "Toward Online Testing of Federated and Heterogeneous Distributed Systems",
    "Marco Canini; Vojin Jovanović; Daniele Venzano; Boris Spasojević; Olivier Crameri; Dejan Kostić",
    "USENIX Annual Technical Conference (USENIX ATC)", pdf="dice-usenix11.pdf", note="Short paper")
add("canini2010dice","workshop",A_REL,"LADIS",2010,7,
    "Fault Prediction in Distributed Systems Gone Wild",
    "Marco Canini; Dejan Novaković; Vojin Jovanović; Dejan Kostić",
    "4th ACM SIGOPS/SIGACT Workshop on Large Scale Distributed Systems and Middleware (LADIS)", pdf="dice-ladis10.pdf")
add("vasic2010eate","conference",A_ENERGY,"e-Energy",2010,4,
    "Energy-Aware Traffic Engineering",
    "Nedeljko Vasić; Dejan Kostić",
    "1st International Conference on Energy-Efficient Computing and Networking (e-Energy)", pdf="eate-eenergy10.pdf")
add("schubert2010gatekeeper","conference",A_P2P,"COMSNETS",2010,1,
    "Bandwidth Adaptation in Streaming Overlays",
    "Simon Schubert; Frank Uyeda; Nedeljko Vasić; Naveen Cherukuri; Dejan Kostić",
    "2nd International Conference on COMmunication Systems and NETworkS (COMSNETS)", pdf="gatekeeper-comsnets10.pdf")
add("knezevic2009roads","workshop",A_P2P,"ROADS",2009,10,
    "Towards a Cost-Effective Networking Testbed",
    "Nikola Knežević; Simon Schubert; Dejan Kostić",
    "4th Workshop on Real Overlays and Distributed Systems (ROADS)", pdf="mx-roads09.pdf")
add("vasic2009clusters","workshop",A_ENERGY,"ACDC",2009,6,
    "Making Cluster Applications Energy-Aware",
    "Nedeljko Vasić; Martin Barisits; Vincent Salzgeber; Dejan Kostić",
    "1st Workshop on Automated Control for Datacenters and Clouds (ACDC)", pdf="clusters-acdc07.pdf")
add("yabandeh2009prophet","workshop",A_REL,"HotOS",2009,5,
    "Simplifying Distributed System Development",
    "Maysam Yabandeh; Nedeljko Vasić; Dejan Kostić; Viktor Kuncak",
    "12th Workshop on Hot Topics in Operating Systems (HotOS XII)", pdf="prophet-hotos09.pdf")
add("yabandeh2009crystalball","conference",A_REL,"NSDI",2009,4,
    "CrystalBall: Predicting and Preventing Inconsistencies in Deployed Distributed Systems",
    "Maysam Yabandeh; Nikola Knežević; Dejan Kostić; Viktor Kuncak",
    "6th USENIX Symposium on Networked Systems Design and Implementation (NSDI)", pdf="crystalball-nsdi09.pdf")
add("vasic2009uno","conference",A_P2P,"COMSNETS",2009,1,
    "One Bit Is Enough: a Framework for Deploying Explicit Feedback Congestion Control Protocols",
    "Nedeljko Vasić; Srinidhi Kuntimaddi; Dejan Kostić",
    "1st International Conference on COMmunication Systems and NETworkS (COMSNETS)", pdf="uno-comsnets09.pdf",
    award="Best Student Paper Award")
add("dagand2009opis","workshop",A_REL,"TLDI",2009,1,
    "Opis: Reliable Distributed Systems in OCaml",
    "Pierre-Évariste Dagand; Dejan Kostić; Viktor Kuncak",
    "ACM SIGPLAN Workshop on Types in Language Design and Implementation (TLDI)", pdf="opis-tldi09.pdf")
add("klemm2009ccdht","conference",A_P2P,"COMSNETS",2009,1,
    "Handling Very Large Numbers of Messages in Distributed Hash Tables",
    "Fabius Klemm; Jean-Yves Le Boudec; Dejan Kostić; Karl Aberer",
    "1st International Conference on COMmunication Systems and NETworkS (COMSNETS)", pdf="ccdht-comsnets09.pdf")
add("crameri2007mirage","conference",A_REL,"SOSP",2007,10,
    "Staged Deployment in Mirage, an Integrated Software Upgrade Testing and Distribution System",
    "Olivier Crameri; Nikola Knežević; Dejan Kostić; Ricardo Bianchini; Willy Zwaenepoel",
    "21st ACM Symposium on Operating Systems Principles (SOSP)", pdf="mirage-sosp07.pdf")
add("vratonjic2007bulletmedia","workshop",A_P2P,"P2P-TV",2007,8,
    "Enabling DVD-like Features in P2P Video-on-demand Systems",
    "Nevena Vratonjić; Priya Gupta; Nikola Knežević; Dejan Kostić; Antony Rowstron",
    "ACM SIGCOMM Peer-to-Peer Streaming and IP-TV Workshop (P2P-TV)", pdf="bulletmedia-p2ptv07.pdf")
add("guerraoui2007htas","conference",A_REL,"ICDCS",2007,6,
    "A High Throughput Atomic Storage Algorithm",
    "Rachid Guerraoui; Dejan Kostić; Ron R. Levy; Vivien Quéma",
    "27th International Conference on Distributed Computing Systems (ICDCS)", pdf="htas-icdcs07.pdf")
add("klemm2007car","workshop",A_P2P,"IPTPS",2007,2,
    "Improving the Throughput of Distributed Hash Tables Using Congestion-Aware Routing",
    "Fabius Klemm; Jean-Yves Le Boudec; Dejan Kostić; Karl Aberer",
    "6th International Workshop on Peer-to-Peer Systems (IPTPS)", pdf="car-iptps07.pdf")
add("kostic2005bullet","conference",A_P2P,"ATC",2005,4,
    "Maintaining High Bandwidth under Dynamic Network Conditions",
    "Dejan Kostić; Ryan Braud; Charles Killian; Erik Vandekieft; James W. Anderson; Alex C. Snoeren; Amin Vahdat",
    "USENIX Annual Technical Conference (USENIX ATC)", pdf="bullet-usenix05.pdf")
add("dunagan2004fuse","conference",A_REL,"OSDI",2004,12,
    "FUSE: Lightweight Guaranteed Distributed Failure Notification",
    "John Dunagan; Nicholas J. A. Harvey; Michael B. Jones; Dejan Kostić; Marvin Theimer; Alec Wolman",
    "6th Symposium on Operating Systems Design and Implementation (OSDI)", pdf="fuse-osdi04.pdf")
add("rodriguez2004macedon","conference",A_P2P,"NSDI",2004,3,
    "MACEDON: Methodology for Automatically Creating, Evaluating, and Designing Overlay Networks",
    "Adolfo Rodriguez; Charles Killian; Sooraj Bhat; Dejan Kostić; Amin Vahdat",
    "1st USENIX/ACM Symposium on Networked Systems Design and Implementation (NSDI)", pdf="macedon-nsdi04.pdf")
add("rodriguez2004ammo","conference",A_P2P,"ICDCS",2004,3,
    "Scalability in Adaptive Multi-Metric Overlays",
    "Adolfo Rodriguez; Dejan Kostić; Amin Vahdat",
    "24th International Conference on Distributed Computing Systems (ICDCS)", pdf="ammo-icdcs04.pdf")
add("kostic2003bullet","conference",A_P2P,"SOSP",2003,10,
    "Bullet: High Bandwidth Data Dissemination Using an Overlay Mesh",
    "Dejan Kostić; Adolfo Rodriguez; Jeannie Albrecht; Amin Vahdat",
    "19th ACM Symposium on Operating Systems Principles (SOSP)", pdf="bullet-sosp03.pdf")
add("kostic2003ransub","conference",A_P2P,"USITS",2003,3,
    "Using Random Subsets to Build Scalable Network Services",
    "Dejan Kostić; Adolfo Rodriguez; Jeannie Albrecht; Abhijeet Bhirud; Amin Vahdat",
    "4th USENIX Symposium on Internet Technologies and Systems (USITS)", pdf="ransub-usits03.pdf")
add("vahdat2002modelnet","conference",A_P2P,"OSDI",2002,12,
    "Scalability and Accuracy in a Large-Scale Network Emulator",
    "Amin Vahdat; Ken Yocum; Kevin Walsh; Priya Mahadevan; Dejan Kostić; Jeff Chase; David Becker",
    "5th Symposium on Operating Systems Design and Implementation (OSDI)", pdf="modelnet-osdi02.pdf")
add("braynard2002opus","conference",A_P2P,"OPENARCH",2002,6,
    "Opus: an Overlay Peer Utility Service",
    "Rebecca Braynard; Dejan Kostić; Adolfo Rodriguez; Jeffrey Chase; Amin Vahdat",
    "5th International Conference on Open Architectures and Network Programming (OPENARCH)", pdf="opus-openarch02.pdf")
add("vahdat2002self","workshop",A_P2P,"IPTPS",2002,3,
    "Self-Organizing Subsets: From Each According to His Abilities, To Each According to His Needs",
    "Amin Vahdat; Jeffrey Chase; Rebecca Braynard; Dejan Kostić; Adolfo Rodriguez",
    "1st International Workshop on Peer-to-Peer Systems (IPTPS)", pdf="self-iptps02.pdf")
