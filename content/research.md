+++
title = "Research"
subtitle = "Intelligence Optimization for Networks (ION)"
+++

<p>
The <b>Intelligence Optimization for Networks</b> (ION) Lab at Purdue University conducts research at the intersection of network science/optimization and machine learning. This includes devising techniques for intelligence management in contemporary networked systems (i.e., networks for learning), and data-driven methodologies to optimize/defend how wireless networks operate (i.e., learning for networks).
</p>

<p>
ION produces methodologies spanning both communication network architectures (e.g., fog/edge computing, 5G/6G/NextG wireless, IoT) and certain social applications that run on top of these architectures (content delivery, online education, recommendation systems). Most of our efforts include significant theoretical (e.g., convergence analysis) and experimental (e.g., evaluations on real-world datasets) components.
</p>

<p>
The following summarizes a few key thrusts of ION's current research, with selected publications in each case. More publications can be found <a href="/publications/">here</a>.
</p>

<div class="figure-grid two-up research-intro-figures">
<img src="/files/Nx90xphoto_ion.png.pagespeed.ic.7a1EtXBKQX.png" alt="ION logo" />
<img src="/files/Nx200xphoto_venn.png.pagespeed.ic.4UhdOboAr9.png" alt="ION research areas diagram" />
</div>

<hr>





<h3> T1: Federated Learning in Heterogeneous Networks </h3>

<div class="entry-figure"><img src="/files/Nx175xphoto_flh.png.pagespeed.ic.UwJO5jHksm.png" style="border:10px solid #eae4d0;"/></div>

<p>
Federated learning has emerged as a popular technique for distributing the training of a machine learning model across a set of intelligent devices. In practice, these are often wireless edge/IoT devices, which are heterogeneous in their communication and computation resources, and tend to have diverse local dataset statistics. These heterogeneity factors must be carefully accounted for in optimizing the training process based on both learning quality and resource efficiency metrics.
</p>

<p>
Architecturally, we are considering how to migrate from the star topology of conventional federated learning to more distributed topologies that can manage these different dimensions of heterogeneity. In particular, we can blend the local update/global aggregation framework of federated learning with techniques such as intelligent device sampling (communication/computation heterogeneity) and direct device-to-device (D2D) communications (statistical diversity). We have developed new analytical results for model convergence based on these techniques, and employed them as the basis for control algorithms that optimize learning. Our experiments have demonstrated e.g., 50% faster convergence speed with a 3x improvement in resource efficiency.
</p>

<p>
<b>Select/Recent Publications</b>
<ul>
<li style="margin-bottom:10px;"> S. Azam, S. Hosseinalipour, Q. Qiu, C. Brinton. <a href="https://arxiv.org/abs/2202.00280">Recycling Model Updates in Federated Learning: Are Gradient Subspaces Low-Rank?</a> <i>International Conference on Learning Representations (ICLR)</i>, 2022.</li>

<li style="margin-bottom:10px;"> S. Hosseinalipour, S. Wang, N. Michelusi, V. Aggarwal, C. Brinton, D. Love, M. Chiang. <a href="https://arxiv.org/abs/2202.02947">Parallel Successive Learning for Dynamic Distributed Model Training over Heterogeneous Wireless Networks.</a> <i>IEEE/ACM Transactions on Networking</i>, 2023.</li>

<li style="margin-bottom:10px;"> S. Wang, S. Hosseinalipour, C. Brinton. <a href="https://arxiv.org/abs/2304.12422">Multi-Source to Multi-Target Decentralized Federated Domain Adaptation</a>. <i>IEEE Transactions on Cognitive Communications and Networking</i>, 2024.
</ul>
</p>

<hr>






<h3> T2: Optimizing Model Learning over Fog Networks </h3>

<div class="entry-figure"><img src="/files/Nx225xphoto_oml.png.pagespeed.ic.aG4BjRiCfd.png" style="border:10px solid #eae4d0;"/></div>

<p>
Another key challenge faced by existing distributed computing techniques is the volume and geographical span of edge devices. The central datacenter coordinating the computing task may be removed from the devices by several layers of a network hierarchy. Fog computing has recently emerged as an architecture for distributing network data processing tasks across this cloud-to-things continuum. Machine learning tasks require careful consideration in fog computing, especially when coupled with the challenges mentioned in the previous thrust.
</p>

<p>
To address this, we have been developing <i>fog learning</i>, a new paradigm for intelligently distributing machine learning across fog networks while accounting for heterogeneity and scalability properties. Fog learning aims to adapt device, fog, and cloud-level decision-making to jointly optimize model quality, service latency, and energy consumption metrics. In one case, we are considering how to augment federated learning with localized model aggregations throughout the fog hierarchy. To do so, we have experimented with novel local aggregation approaches via cooperative consensus formation within D2D-enabled local networks. Our resulting adaptive orchestration algorithms achieve the convergence speed of centralized training, with experiments demonstrating up to 50% reductions in energy consumption and service delay for the same model quality.
</p>

<p>
More information on our investigations into fog learning can be found at my <a href="/career/">NSF CAREER project</a> webpage.
</p>

<p>
<b>Select/Recent Publications</b>
<ul>
<li style="margin-bottom:10px;"> F. Lin, S. Hosseinalipour, S. Azam, C. Brinton, N. Michelusi. <a href="https://arxiv.org/abs/2103.10481">Semi-Decentralized Federated Learning with Cooperative D2D Local Model Aggregations.</a> <i>IEEE Journal on Selected Areas in Communications</i>, 2021.</li>

<li style="margin-bottom:10px;"> S. Hosseinalipour, S. Azam, C. Brinton, N. Michelusi, V. Aggarwal, D. Love, H. Dai. <a href="https://arxiv.org/abs/2007.09511">Multi-Stage Hybrid Federated Learning over Large-Scale D2D-Enabled Fog Networks.</a> <i>IEEE/ACM Transactions on Networking</i>, 2022.</li>

<li style="margin-bottom:10px;"> D. Han, S. Hosseinalipour, D. Love, M. Chiang, C. Brinton. <a href="https://arxiv.org/abs/2304.12422">Cooperative Federated Learning over Ground-to-Satellite Integrated Networks: Joint Local Computation and Data Offloading</a>. <i>IEEE Journal on Selected Areas in Communications</i>, 2023.
</ul>
</p>

<hr>






<h3> T3: Data-Driven Wireless Network Optimization </h3>

<div class="entry-figure"><img src="/files/Nx275xphoto_dwn.png.pagespeed.ic.NUrj6e4rWc.png" style="border:10px solid #eae4d0;"/></div>

<p>
The convergence of today's wireless communication protocols with intelligent user applications is generating a plethora of data about network operation. The availability of these measurements presents a novel opportunity to re-examine existing network protocols from a data-driven perspective, and to develop intelligent protocols for NextG wireless services at the edge. While each use-case presents its own interesting questions, a few fundamental challenges exist: physical-layer measurement noise, input data size, and protocol delay sensitivity.
</p>

<p>
In investigating different use-cases we have been pursuing a <i>cross-layer</i> wireless learning approach, where learning of physical and link-layer processes takes place across the network protocol stack. In one line of work, we have been investigating wireless signal detection techniques, including building robustness to adversarial threats through adapting between time and frequency domain representations of input signals. Another direction of work has been considering MIMO beamforming design for communication and computation overhead minimization, leading to provably optimal beamformer strategies. Yet another direction has been considering configuration of intelligent reflecting surfaces (IRS) through multi-agent reinforcement learning techniques, so far yielding up to 35% improvements in uplink cellular data rates. 
</p>

<p>
<b>Select/Recent Publications</b>
<ul>
<li style="margin-bottom:10px;"> J. Kim, S. Hosseinalipour, A. Marcum, T. Kim, D. Love, C. Brinton. <a href="https://arxiv.org/abs/2112.01874">Learning-Based Adaptive IRS Control with Limited Feedback Codebooks.</a> <i>IEEE Transactions on Wireless Communications</i>, 2022.</li>

<li style="margin-bottom:10px;"> R. Sahay, M. Zhang, D. Love, C. Brinton. <a href="https://arxiv.org/abs/2211.15365"> Defending Adversarial Attacks on Deep Learning Based Power Allocation in Massive MIMO Using Denoising Autoencoders.</a> <i>IEEE Transactions on Cognitive Communications and Networking</i>, 2023.</li>

<li style="margin-bottom:10px;"> J. Kim, T. Kim, D. Love, C. Brinton. <a href="https://arxiv.org/abs/2304.13178">Robust Non-Linear Feedback Coding via Power-Constrained Deep Learning.</a> <i>International Conference on Machine Learning (ICML)</i>, 2023.</li>
</ul>
</p>






<hr>

<h3> T4: Social Learning Network Personalization </h3>

<div class="entry-figure"><img src="/files/Nx250xphoto_sln.png.pagespeed.ic.FrVtJRZ38Q.png" style="border:10px solid #eae4d0;"/></div>

<p>
Contemporary social and communication networks are innovating when and how human learning takes place, as evidenced by the proliferation of online education during COVID-19. The fine-granular behavioral data (e.g., video-watching clickstream measurements) generated as users interact with online content and with one another in their social learning networks (SLN) presents an opportunity to optimize human learning with machine learning intelligence embedded in user devices. In doing so, we must also preserve the privacy of sensitive educational records.
</p>

<p>
We are developing learner modeling and content optimization methodologies that account for the multi-modal nature of behavioral data. In one direction, we are adapting our distributed learning tools from the prior thrusts to facilitate private and personalized learning analytics. This includes federated meta-learning methodologies that personalize user models based on identified or pre-existing student groups. Additionally, we have been developing statistical signal signal processing approaches for extracting knowledge-seeking behaviors from student clickstream sequences. Our multi-modal personalization methodologies consistently obtain 20% predictive gain over baselines, especially on underrepresented student subgroups. Large-scale experiments of our individualization system have shown statistically significant improvements in engagement and knowledge transfer.
</p>

<p>
<b>Select/Recent Publications</b>
<ul>
<li style="margin-bottom:10px;"> C. Brinton, S. Buccapatnam, L. Zheng, D. Cao, A. Lan, F. Wong, S. Ha, M. Chiang, H.V. Poor. <a href="/files/SLNOpt_TON.pdf">On the Efficiency of Online Social Learning Networks</a>. <i>IEEE/ACM Transactions on Networking</i>, 2018. </li>

<li style="margin-bottom:10px;"> Y. Chu, S. Hosseinalipour, E. Tenorio, L. Cruz, K. Douglas, A. Lan, C. Brinton. <a href="https://arxiv.org/abs/2208.01182">Mitigating Biases in Student Performance Prediction via Attention-Based Personalized Federated Learning</a>. <i>Conference on Information and Knowledge Management (CIKM)</i>, 2022.</li>

<li style="margin-bottom:10px;"> R. Sahay, S. Nicoll, M. Zhang, T. Yang, C. Joe-Wong, K. Douglas, C. Brinton. <a href="https://arxiv.org/abs/2301.01606">Predicting Learning Interactions in Social Learning Networks: A Deep Learning Enabled Approach.</a> <i>IEEE/ACM Transactions on Networking</i>, 2023.</li>
</ul>
</p>






<hr>

<h3>Current Personnel</h3>

<p>
<b>Postdoctoral Research Associates</b>
<ul>
<li> Sunjung Kang </li>
<li> Mehdi Karbalayghareh </li>
<li> Kamran Shisher </li>
<li> Ziqiao Zhang </li>
</ul>
</p>

<p>
<b>PhD Students</b>
<ul>
<li> Shams Azam </li>
<li> Evan Chen </li>
<li> Zhan-Lun Chang </li>
<li> Shengli Ding </li>
<li> Tom Fang </li>
<li> Surojit Ganguli </li>
<li> Guangchen Lan </li>
<li> Xiaoyan Ma </li>
<li> David Nickel </li>
<li> Adam Piaseczny </li>
<li> Abhishek Rajasekaran </li>
<li> Satyavrat Wagle </li>
<li> Liangqi Yuan </li>
<li> Shahryar Zehtabi </li>
<li> Jianing Zhang </li>
<li> Yinan Zhou </li>
</ul>
</p>

<p>
<b>Masters Students</b>
<ul>
<li> Rebecca Horwatt </li>
<li> Joseph Lee </li>
<li> George Ziavras </li>
</ul>
</p>

<p>
<b>Undergraduate Student Researchers</b>
<ul>
<li> Kareem Olama </li>
<li> Juanes Vargas </li>
</ul>
</p>






<hr>

<h3>Sponsors</h3>

<div class="sponsor-row sponsor-row-compact">
<img src="/files/Nx120xphoto_onr.png.pagespeed.ic.FbJLaxrRot.png" alt="ONR logo" />
<img src="/files/Nx120xphoto_nsf.png.pagespeed.ic.bz3bOn-8US.png" alt="NSF logo" />
<img src="/files/Nx120xphoto_darpa.png.pagespeed.ic.qDbcsv0-ed.png" alt="DARPA logo" />
<img src="/files/Nx120xphoto_afosr.png.pagespeed.ic.CKeLj4KMlE.png" alt="AFOSR logo" />
<img src="/files/Nx110xphoto_saab.png.pagespeed.ic.ElHCow3ICE.png" alt="SAAB logo" />
<img src="/files/Nx110xphoto_ford.png.pagespeed.ic.uQlLmG6JMQ.png" alt="Ford logo" />
<img src="/files/Nx110xphoto_mitll.png.pagespeed.ic.nRSc-i4Xg8.png" alt="MIT LL logo" />
<img src="/files/Nx110xphoto_hp.png.pagespeed.ic.1hQOwweBrJ.png" alt="HP logo" />
<img src="/files/Nx70xphoto_nsc.png.pagespeed.ic.h49VrdHxCV.png" alt="NSC logo" />
<img src="/files/Nx70xphoto_crane.jpeg.pagespeed.ic.1N8zxjjF39.jpg" alt="Crane logo" />
<img src="/files/Nx70xphoto_ng.png.pagespeed.ic.MFeWJVnA-V.png" alt="Northrop Grumman logo" />
<img src="/files/Nx70xphoto_koch.png.pagespeed.ic.ViWCnBWVjM.png" alt="Koch logo" />
</div>
