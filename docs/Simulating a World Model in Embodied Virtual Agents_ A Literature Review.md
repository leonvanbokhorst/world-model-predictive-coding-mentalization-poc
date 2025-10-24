# Simulating a World Model in Embodied Virtual Agents: A Literature Review

**Author:** Manus AI

**Date:** October 24, 2025

## 1. Introduction

The quest to create intelligent agents that can interact with the world in a human-like manner has led to the development of embodied AI. These agents, which can be virtual humans, chatbots, or robots, are designed to perceive, reason, and act within their environments. A crucial component of this endeavor is the concept of a "world model," an internal representation of the environment that allows the agent to understand and predict its dynamics. This literature review provides a comprehensive overview of the research on simulating world models in embodied virtual agents, exploring the key concepts, architectures, and challenges in this rapidly evolving field.

The review is structured as follows. Section 2 introduces the foundational concepts of world models and their importance for embodied AI. Section 3 examines the role of large language models (LLMs) and their integration with world models. Section 4 delves into cognitive architectures and their relationship to world models. Section 5 discusses the critical role of social cognition and Theory of Mind in virtual agents. Section 6 provides a technical overview of world model architectures, including spatial-temporal modeling and memory systems. Finally, Section 7 concludes with a summary of the key findings and future research directions.

## 2. Foundational Concepts of World Models

The idea of a world model is rooted in the understanding that humans do not perceive the world directly but rather through a mental model that is constantly being updated based on sensory input. As Forrester (1971) noted, "The image of the world around us, which we carry in our head, is just a model" [1]. In the context of AI, a world model is a learned, internal representation of the environment that enables an agent to simulate and predict future states. This predictive capability is essential for planning, reasoning, and decision-making.

Ha and Schmidhuber (2018) proposed a seminal architecture for a world model consisting of three components: a Vision model (V) that compresses high-dimensional observations into a latent vector, a Memory model (M) that predicts future latent vectors, and a Controller (C) that takes actions based on the representations from V and M [2]. This architecture allows an agent to learn a compressed spatial and temporal representation of its environment in an unsupervised manner and even train within its own "dream" environment.

Fung et al. (2025) further elaborate on this concept, proposing two types of world models: a **physical world model** that captures the physical properties of the environment and a **mental world model** that represents the goals, intentions, and beliefs of other agents [3]. This dual-model approach is crucial for enabling effective human-agent collaboration.

## 3. The Role of Large Language Models (LLMs)

Recent advances in LLMs have had a profound impact on the development of embodied AI. LLMs, with their ability to understand and generate natural language, provide a powerful tool for high-level reasoning and task decomposition. However, LLMs are trained on text and lack the embodied knowledge necessary for interacting with the physical world. As Xiang et al. (2023) demonstrate, LLMs often struggle with simple physical reasoning tasks [4].

To address this limitation, researchers have explored ways to integrate LLMs with world models. Feng et al. (2025) argue for a joint MLLM-WM (Multimodal Large Language Model - World Model) architecture, where the MLLM provides high-level semantic understanding and the WM provides physics-aware simulation [5]. This approach allows the agent to ground its language understanding in the physical world.

Another approach, proposed by Xiang et al. (2023), involves finetuning LLMs with embodied experiences collected from a world model simulator [4]. By deploying an agent in a virtual environment and allowing it to explore and interact with the world, the LLM can learn the physical reasoning abilities that it lacks. This approach has been shown to significantly improve the performance of LLMs on a wide range of downstream tasks.

## 4. Cognitive Architectures and World Models

Cognitive architectures provide a blueprint for designing intelligent agents, and many of these architectures incorporate the concept of a world model. Taniguchi et al. (2023) highlight the connection between world models and predictive coding, a theory from neuroscience which posits that the brain constantly predicts its sensory inputs [6]. This predictive capability is essential for learning and adaptation.

Several cognitive architectures have been proposed for virtual agents. For example, the OntoAgent architecture, described by Nirenburg (2011), is designed to support the creation of intelligent agents that can simulate both bodies and minds [7]. Sumers et al. (2023) explore the use of cognitive architectures for language agents, drawing parallels between production systems and language models [8].

## 5. Social Cognition and Theory of Mind

For embodied agents to interact effectively with humans, they must be able to understand and reason about the mental states of others. This ability, known as Theory of Mind (ToM), is a cornerstone of human social cognition. Researchers have begun to explore ways to incorporate ToM into virtual agents, enabling them to engage in more believable and socially intelligent behavior.

Belkaid et al. (2014) propose a formal model of ToM for virtual agents in the context of human-agent interaction [9]. This model allows the agent to reason about the user's goals, intentions, and beliefs, and to adapt its behavior accordingly. The development of a "mutual theory of mind," where both the human and the AI have a model of each other's mental states, is seen as a critical step towards effective human-agent collaboration [10].

## 6. World Model Architectures

### 6.1. Spatial-Temporal Modeling

A key challenge in building world models is representing the spatial and temporal aspects of the environment. Li et al. (2025) propose a taxonomy of spatial representations, including global latent vectors, token feature sequences, spatial latent grids, and decomposed rendering representations [11]. The choice of representation depends on the specific task and the desired level of detail.

Continuous Scene Representations (CSR), proposed by Gadre et al. (2022), use continuous embeddings to model the relationships between objects in a scene [12]. This allows the agent to track objects as it moves through the environment and to update its representation on the fly. The integration of 3D vision and language is another active area of research, with the goal of grounding language understanding in the 3D world [13].

### 6.2. Memory Systems

Memory is a critical component of any intelligent agent, and researchers have explored various memory systems for embodied agents. Wang et al. (2024) introduce KARMA, a memory system that integrates long-term and short-term memory modules to enhance the planning capabilities of LLMs [14].

Episodic memory, the ability to recall specific past events, is another important area of research. Zulfikar (2024) explores the use of AI interfaces to augment episodic memory, allowing users to interact with their memories in a conversational manner [15].

## 7. Conclusion

The simulation of world models in embodied virtual agents is a rapidly advancing field with the potential to revolutionize human-computer interaction. This literature review has provided a comprehensive overview of the key concepts, architectures, and challenges in this area. From the foundational work on world models and cognitive architectures to the latest research on LLMs, social cognition, and memory systems, the field is making significant progress towards creating truly intelligent agents that can understand and interact with the world in a human-like manner.

However, several challenges remain. The development of unified datasets and evaluation metrics is crucial for comparing different approaches and measuring progress. The trade-off between model performance and computational efficiency needs to be addressed to enable real-time control. And the core modeling difficulty of achieving long-horizon temporal consistency while mitigating error accumulation remains a key open problem. Despite these challenges, the future of embodied AI is bright, with the potential to create agents that can assist us in our personal and professional lives in ways that we are only beginning to imagine.

## References

[1] Forrester, J. W. (1971). World dynamics. Wright-Allen Press.

[2] Ha, D., & Schmidhuber, J. (2018). World models. arXiv preprint arXiv:1803.10122.

[3] Fung, P., Bachrach, Y., Celikyilmaz, A., Chaudhuri, K., Chen, D., Chung, W., ... & Malik, J. (2025). Embodied AI Agents: Modeling the World. arXiv preprint arXiv:2506.22355.

[4] Xiang, J., Tao, T., Gu, Y., Shu, T., Wang, Z., Yang, Z., & Hu, Z. (2023). Language Models Meet World Models: Embodied Experiences Enhance Language Models. Advances in Neural Information Processing Systems, 36.

[5] Feng, T., Wang, X., Jiang, Y. G., & Zhu, W. (2025). Embodied AI: From LLMs to World Models. arXiv preprint arXiv:2509.20021.

[6] Taniguchi, T., Murata, S., Suzuki, M., Ognibene, D., Lanillos, P., & Ugur, E. (2023). World models and predictive coding for cognitive and developmental robotics: frontiers and challenges. Advanced Robotics, 37(13), 780-806.

[7] Nirenburg, S. (2011). A cognitive architecture for simulating bodies and minds. In International conference on intelligent virtual agents (pp. 15-28). Springer, Berlin, Heidelberg.

[8] Sumers, T., Yao, S., Narasimhan, K., & Lieder, F. (2023). Cognitive architectures for language agents. Transactions on Machine Learning Research.

[9] Belkaid, M., Riot, V., & Buche, C. (2014). A logical model of Theory of Mind for virtual agents in the context of human-agent interaction. In International Conference on Principles and Practice of Multi-Agent Systems (pp. 26-40). Springer, Cham.

[10] Wang, Q., Allen, R., Lee, H. R., & Riedl, M. O. (2021). Toward mutual theory of mind in human-AI interaction. In 26th International Conference on Intelligent User Interfaces (pp. 53-63).

[11] Li, X., He, X., Zhang, L., & Liu, Y. (2025). A Comprehensive Survey on World Models for Embodied AI. arXiv preprint arXiv:2510.16732.

[12] Gadre, S. Y., Gurnee, W., Gwak, J., Ling, E., Maksymets, O., & Malik, J. (2022). Continuous scene representations for embodied ai. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (pp. 15993-16003).

[13] Jia, B., Chen, Y., Yu, H., Wang, Y., Niu, X., Liu, T., ... & Li, Q. (2024). SceneVerse: Scaling 3D Vision-Language Learning for Grounded Scene Understanding. In European Conference on Computer Vision (pp. 257-277). Springer Nature Switzerland.

[14] Wang, Z., Liu, S., Huang, Z., Li, B., & Anandkumar, A. (2024). KARMA: Augmenting Embodied AI Agents with Long-and-Short Term Memory Systems. arXiv preprint arXiv:2409.14908.

[15] Zulfikar, W. D. (2024). AI Interfaces for Augmenting Episodic Memory. ProQuest Dissertations & Theses Global.

