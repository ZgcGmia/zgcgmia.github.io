---
# 人员类型标识（用于模板兼容性）
person_type: "faculty"

# 教育背景
education:
  courses:
  - course: PhD in Computer Science
    institution: University of Science and Technology of China (USTC) & Microsoft Research Asia
    year: 2018
  - course: BSc in Computer Science
    institution: University of Science and Technology of China (USTC)
    year: 2014

# 扩展的学术信息
academic_info:
  # 详细简介（支持中英文）
  bio_extended:
    en: "Dr. Shuxin Zheng graduated from the MSRA-USTC Joint PhD Program. He currently serves as the Deputy Director of Zhongguancun Institute of Artificial Intelligence, Director of the Strategic Planning Office at the Beijing Zhongguancun Academy, Enterprise Mentor at Chinese Academy of Sciences, and Associate Editor of \"AI for Science\" journal. Previously, he was a Principal Researcher at Microsoft Research and Head of Microsoft Scientific Foundation Models. He has won multiple world championships in artificial intelligence and trained the largest scientific foundation model to date. Dr. Zheng has published over 20 first-author and corresponding-author papers in Nature subsidiary journals and top international AI conferences, with more than 5,000 citations. He serves as a visiting lecturer at Tsinghua University, Chinese Academy of Sciences, and Microsoft AI Academy, where he has long taught courses such as \"Fundamentals of Machine Learning Methods and Applications\" and \"Advanced Machine Learning.\""
    # zh: "郑书新博士，毕业于微软亚研院-中科大联合培养PhD项目，现任中关村人工智能研究院副院长，北京中关村学院战略规划办公室主任，中科院企业导师，《AI for Science》期刊副主编。前微软研究院首席研究员，微软科学基础模型负责人，多项人工智能世界冠军，训练了迄今最大的科学大模型。郑书新博士在《自然》大子刊及顶级国际人工智能会议发表一作和通讯论文20余篇，学术引用超过5000次。郑书新博士在清华大学、中科院和微软人工智能学院等担任客座讲师，长期讲授《机器学习方法与应用基础》和《高等机器学习》等课程。"

  # 研究活动
  research_activities:
    invited_talks:
      - title: "Distributional Graphormer: beyond AlphaFold2"
        links:
          - name: "MIT"
            url: "https://portal.valencelabs.com/events/post/towards-predicting-equilibrium-distributions-for-molecular-systems-with-duzD0kMCm5cqDwo"
          - name: "YuMuHan"
            url: "https://www.bilibili.com/video/BV1kV41137ud"
      - title: "Graphormer: a general-purpose backbone for graph data"
        links:
          - name: "ReadPaper"
            url: "https://www.bilibili.com/video/BV1GL411R7h7"
          - name: "YuMuHan"
            url: "https://www.bilibili.com/video/BV1eF411A76S/?spm_id_from=333.337.search-card.all.click&vd_source=068279d427fb47cf7a5570959a5e27a3"
          - name: "MSRA"
            url: "https://www.bilibili.com/video/BV1Sr4y1Q77m"
      - title: "AI for Sustainability, Microsoft Research Summit"
        links:
          - name: "link"
            url: "https://www.microsoft.com/en-us/research/video/research-talks-research-partners-on-innovation-for-carbon-neutralization/"
      - title: "Modeling Lost Information in Signal Processing"
        links:
          - name: "JiShi"
            url: "https://www.bilibili.com/video/BV1YT4y1L7F3"

  # 教学经历
  teaching:
    - course: "Advanced Machine Learning"
      type: "graduate course"
      institution: "Institute of Computing Technology, Chinese Academy of Sciences"
      semester: "Spring 2021"
    - course: "Foundations of Machine Learning"
      type: "undergraduate general education course"
      institution: "Tsinghua University"
      semester: "Fall 2021"
    - course: "Advanced Machine Learning"
      type: "graduate course"
      institution: "Department of EE, Tsinghua University"
      semester: "Spring 2021"
    - course: "Advanced Machine Learning"
      type: "in AI School"
      institution: "Microsoft"
      semester: "Fall 2020"
    - course: "Advanced Machine Learning"
      type: "graduate course"
      institution: "Department of EE, Tsinghua University"
      semester: "Fall 2019"

  # 专业服务
  professional_service:
    conference_reviewer:
      - "ICLR, NeurIPS, ICML, IJCAI, AAAI, ML Reproducibility Challenge"
    journal_reviewer:
      - "IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI)"
      - "IEEE Transactions on Emerging Topics in Computational Intelligence"
      - "Neurocomputing"

  # 发表论文
  publications:
    - title: "Predicting equilibrium distributions for molecular systems with deep learning"
      authors: ["S Zheng", "J He", "C Liu", "Y Shi", "Z Lu", "W Feng", "F Ju", "J Wang", "J Zhu", "Y Min", "et al."]
      venue: "Nature Machine Intelligence"
      volume: "6 (5)"
      pages: "558-567"
      year: 2024
      citations: 140

    - title: "Do Transformers Really Perform Badly for Graph Representation?"
      authors: ["C Ying", "T Cai", "S Luo", "S Zheng", "G Ke", "D He", "Y Shen", "TY Liu"]
      venue: "Thirty-Fifth Conference on Neural Information Processing Systems (NIPS)"
      year: 2021
      citations: 1760

    - title: "On layer normalization in the transformer architecture"
      authors: ["R Xiong", "Y Yang", "D He", "K Zheng", "S Zheng", "C Xing", "H Zhang", "Y Lan", "et al."]
      venue: "Proceedings of the 37th International Conference on Machine Learning"
      year: 2020
      citations: 1360

    - title: "Asynchronous stochastic gradient descent with delay compensation"
      authors: ["S Zheng", "Q Meng", "T Wang", "W Chen", "N Yu", "ZM Ma", "TY Liu"]
      venue: "Proceedings of the 34th International Conference on Machine Learning, PMLR"
      year: 2017
      citations: 406

    - title: "Invertible Image Rescaling"
      authors: ["M Xiao", "S Zheng", "C Liu", "Y Wang", "D He", "G Ke", "J Bian", "Z Lin", "TY Liu"]
      venue: "European Conference on Computer Vision (ECCV) 2020"
      pages: "126-144"
      year: 2020
      citations: 309

    - title: "Cross-Iteration Batch Normalization"
      authors: ["Z Yao", "Y Cao", "S Zheng", "G Huang", "S Lin"]
      venue: "IEEE Conference on Computer Vision and Pattern Recognition (CVPR)"
      year: 2020
      citations: 154

    - title: "One transformer can understand both 2d & 3d molecular data"
      authors: ["S Luo", "T Chen", "Y Xu", "S Zheng", "TY Liu", "L Wang", "D He"]
      venue: "ICLR 2022"
      year: 2022
      citations: 134

    - title: "Deep learning for prediction of the air quality response to emission changes"
      authors: ["J Xing", "S Zheng", "D Ding", "JT Kelly", "S Wang", "S Li", "T Qin", "M Ma", "Z Dong", "et al."]
      venue: "Environmental science & technology"
      volume: "54 (14)"
      pages: "8589-8600"
      year: 2020
      citations: 116

    - title: "Benchmarking graphormer on large-scale molecular modeling datasets"
      authors: ["Y Shi", "S Zheng", "G Ke", "Y Shen", "J You", "J He", "S Luo", "C Liu", "D He", "TY Liu"]
      venue: "arXiv preprint"
      arxiv: "2203.04810"
      year: 2022
      citations: 88

    - title: "How could Neural Networks understand Programs?"
      authors: ["D Peng", "S Zheng", "Y Li", "G Ke", "D He", "TY Liu"]
      venue: "Proceedings of International Conference on Machine Learning (ICML)"
      year: 2021
      citations: 75

    - title: "Molecule generation for target protein binding with structural motifs"
      authors: ["Z Zhang", "Y Min", "S Zheng", "Q Liu"]
      venue: "The eleventh international conference on learning representations"
      year: 2023
      citations: 72

    - title: "The impact of large language models on scientific discovery: a preliminary study using gpt-4"
      authors: ["MR AI4Science", "MA Quantum"]
      venue: "arXiv preprint"
      arxiv: "2311.07361"
      year: 2023
      citations: 70

    - title: "Your transformer may not be as powerful as you expect"
      authors: ["S Luo", "S Li", "S Zheng", "TY Liu", "L Wang", "D He"]
      venue: "Advances in Neural Information Processing Systems"
      volume: "35"
      pages: "4301-4315"
      year: 2022
      citations: 65

    - title: "Stable, Fast and Accurate: Kernelized Attention with Relative Positional Encoding"
      authors: ["S Luo", "S Li", "T Cai", "D He", "D Peng", "S Zheng", "G Ke", "L Wang", "TY Liu"]
      venue: "Advances in Neural Information Processing Systems, 2021 (NeurIPS 2021)"
      year: 2021
      citations: 60

    - title: "Scalable emulation of protein equilibrium ensembles with generative deep learning"
      authors: ["S Lewis", "T Hempel", "J Jiménez-Luna", "M Gastegger", "Y Xie", "AYK Foong", "et al."]
      venue: "Science"
      volume: "eadv9817"
      year: 2025
      citations: 41

    - title: "π-SGD: Optimizing ReLU Neural Networks in its Positively Scale-Invariant Space"
      authors: ["Q Meng", "S Zheng", "H Zhang", "W Chen", "Q Ye", "ZM Ma", "TY Liu"]
      venue: "Proceedings of the 7th International Conference on Learning Representations"
      year: 2018
      citations: 40

    - title: "Invertible rescaling network and its extensions"
      authors: ["M Xiao", "S Zheng", "C Liu", "Z Lin", "TY Liu"]
      venue: "International Journal of Computer Vision"
      volume: "131 (1)"
      pages: "134-159"
      year: 2023
      citations: 36

    - title: "Quantized training of gradient boosting decision trees"
      authors: ["Y Shi", "G Ke", "Z Chen", "S Zheng", "TY Liu"]
      venue: "Advances in neural information processing systems"
      volume: "35"
      pages: "18822-18833"
      year: 2022
      citations: 33

    - title: "Modeling Lost Information in Lossy Image Compression"
      authors: ["Y Wang", "M Xiao", "C Liu", "S Zheng", "TY Liu"]
      venue: "arXiv preprint"
      arxiv: "2006.11999"
      year: 2020
      citations: 32

    - title: "Capacity control of relu neural networks by basis-path norm"
      authors: ["S Zheng", "Q Meng", "H Zhang", "W Chen", "N Yu", "TY Liu"]
      venue: "Proceedings of the 33rd AAAI Conference on Artificial Intelligence"
      year: 2018
      citations: 27

# 联系方式
# contact_info:
#   email: "sz[at]zgci.ai"
# Display name
title: Shuxin Zheng

# Username (this should match the folder name)
authors:
- Shuxin Zheng

# Is this the primary user of the site?
superuser: false

# Weight for People widget
weight: 10

# Role/position
role: Deputy Director of Zhongguancun Institute of Artificial Intelligence

# Organizations/Affiliations
# organizations:
# - name: ZGC
#   url: "https://www.bjzgca.edu.cn/PicDetail.aspx?ID=327"

# Short bio (displayed in user profile at end of posts)
bio: From medical school to training in psychiatry and Computational Neuroscience PhD, moving on contributing to machine learning research and currently at the interface between neuroscience, machine learning, and computational psychiatry.

interests:
- general artificial intelligence
- Generative AI
- scientific intelligence


# Social/Academic Networking
# For available icons, see: https://sourcethemes.com/academic/docs/page-builder/#icons
#   For an email link, use "fas" icon pack, "envelope" icon, and a link in the
#   form "mailto:your-email@example.com" or "#contact" for contact widget.
social:
- icon: link
  icon_pack: fas
  link: https://www.bjzgca.edu.cn/PicDetail.aspx?ID=327
# - icon: envelope
#   icon_pack: fas
#   link: "mailto:ahummos@mit.edu"
- icon: google-scholar
  icon_pack: ai
  link: https://scholar.google.com/citations?user=rPhGUw0AAAAJ&hl=en
# - icon: github
#   icon_pack: fab
#   link: https://zhengsx.github.io/
# Link to a PDF of your resume/CV from the About widget.
# To enable, copy your resume/CV to `static/files/cv.pdf` and uncomment the lines below.
# - icon: cv
#   icon_pack: ai
#   link: files/CV_ali_Hummos.pdf

# Enter email to display Gravatar (if Gravatar enabled in Config)
# email: "ahummos@mit.edu"

# Organizational groups that you belong to (for People widget)
#   Set this to `[]` or comment out if you are not using People widget.
user_groups:
- Faculty
---
