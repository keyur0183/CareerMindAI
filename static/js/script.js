/* ==========================================================================
   CareerMindAI - Master JavaScript Application (static/js/script.js)
   Combines Career Database, Auth Manager, AI Wizard, Chatbot, Profile & App Logic
   ========================================================================== */

/* ==========================================================================
   1. Career Knowledge Database
   ========================================================================== */
const CAREER_DATA = {
  streams: [
    { id: 'cs_tech', name: 'Computer Science & Software', icon: '💻', desc: 'Web, Mobile, Cloud & Systems Development' },
    { id: 'ai_data', name: 'AI, Machine Learning & Data', icon: '🧠', desc: 'GenAI, LLMs, Deep Learning & Analytics' },
    { id: 'cloud_cyber', name: 'Cloud, DevOps & Cyber Security', icon: '🛡️', desc: 'AWS, Kubernetes, Security & Infrastructure' },
    { id: 'product_business', name: 'Product & Tech Management', icon: '📊', desc: 'Product Strategy, Agile & Tech Leadership' },
    { id: 'ui_design', name: 'UI/UX & Product Design', icon: '🎨', desc: 'User Experience, Figma, Interaction & Research' },
    { id: 'fintech_finance', name: 'Fintech & Quantitative Tech', icon: '📈', desc: 'Financial Engineering, Crypto & Trading Systems' },
    { id: 'core_eng', name: 'Core Engineering & IoT', icon: '⚡', desc: 'Embedded Systems, Robotics & Electronics' },
    { id: 'custom', name: 'Custom Stream / Other', icon: '✨', desc: 'Type your custom academic or career stream' }
  ],

  skills: [
    { name: 'JavaScript / TypeScript', category: 'cs_tech' },
    { name: 'Python', category: 'ai_data' },
    { name: 'React.js / Next.js', category: 'cs_tech' },
    { name: 'Node.js & Express', category: 'cs_tech' },
    { name: 'Machine Learning (PyTorch/TensorFlow)', category: 'ai_data' },
    { name: 'Generative AI & LLM Prompting', category: 'ai_data' },
    { name: 'SQL & Database Design', category: 'ai_data' },
    { name: 'Data Structures & Algorithms', category: 'cs_tech' },
    { name: 'AWS & Cloud Architecture', category: 'cloud_cyber' },
    { name: 'Docker & Kubernetes', category: 'cloud_cyber' },
    { name: 'Cyber Security & Ethical Hacking', category: 'cloud_cyber' },
    { name: 'Figma & UI/UX Wireframing', category: 'ui_design' },
    { name: 'Product Roadmap & User Stories', category: 'product_business' },
    { name: 'Git & CI/CD Pipelines', category: 'cloud_cyber' },
    { name: 'Java / Spring Boot', category: 'cs_tech' },
    { name: 'Data Analytics & PowerBI', category: 'ai_data' },
    { name: 'System Design & Scalability', category: 'cs_tech' },
    { name: 'Agile / Scrum Methodologies', category: 'product_business' },
    { name: 'Communication & Pitching', category: 'product_business' },
    { name: 'Mobile Dev (Flutter / React Native)', category: 'cs_tech' }
  ],

  goals: [
    { id: 'remote_high_pay', title: 'High-Paying Global Remote Job', icon: '🌍', desc: 'Target US/EU/Remote salaries in $ or high CTC' },
    { id: 'mnc_placement', title: 'Top Tier MNC / FAANG Placement', icon: '🏢', desc: 'Crack Google, Microsoft, Amazon, or Top MNCs' },
    { id: 'career_switch', title: 'Fast Career Switch into Tech/AI', icon: '🔄', desc: 'Transition smoothly from non-tech or another field' },
    { id: 'startup_builder', title: 'Build / Join a High-Growth Startup', icon: '🚀', desc: 'Fast-paced growth, equity & building products' },
    { id: 'masters_research', title: 'Masters Abroad or AI Research', icon: '🎓', desc: 'Ivy League / International MS and R&D roles' },
    { id: 'leadership', title: 'Rapid Growth to Tech Lead / Manager', icon: '👑', desc: 'Transition from engineer to leadership & strategy' }
  ],

  expLevels: [
    { id: 'student', label: 'College Student (1st - 4th Year)' },
    { id: 'fresher', label: 'Recent Graduate / Fresher (0-1 Yrs)' },
    { id: 'mid', label: 'Working Professional (1-3 Yrs)' },
    { id: 'senior', label: 'Experienced Pro (3+ Yrs)' }
  ],

  careerCatalog: [
    {
      id: 'fullstack_ai',
      title: 'Full-Stack AI Application Engineer',
      stream: 'cs_tech',
      matchScore: 98,
      salary: '₹14 - ₹35 LPA ($90k - $160k)',
      demand: 'Extremely High (+34% YoY)',
      desc: 'Build modern responsive web applications integrated with GenAI, OpenAI/Gemini APIs, vector databases, and real-time backend microservices.',
      skillsRequired: ['React/Next.js', 'Node.js/FastAPI', 'Vector DBs (Pinecone/Chroma)', 'Gemini/OpenAI API', 'Cloud Deployment'],
      roadmap: [
        { phase: 'Phase 1 (Month 1-2)', title: 'Modern Frontend & REST APIs', detail: 'Master Next.js 14, Tailwind, TypeScript & Express/FastAPI.' },
        { phase: 'Phase 2 (Month 3-4)', title: 'LLM Orchestration & RAG', detail: 'LangChain, LlamaIndex, Vector embeddings, and Context caching.' },
        { phase: 'Phase 3 (Month 5-6)', title: 'Production Scaling & Portfolio', detail: 'Deploy 3 full-stack AI SaaS projects with CI/CD and auth.' }
      ]
    },
    {
      id: 'ai_ml_engineer',
      title: 'AI / Machine Learning Engineer',
      stream: 'ai_data',
      matchScore: 95,
      salary: '₹16 - ₹42 LPA ($110k - $190k)',
      demand: 'High Demand (+42% YoY)',
      desc: 'Design, fine-tune, and deploy deep learning models, LLM agents, computer vision, and predictive systems at enterprise scale.',
      skillsRequired: ['Python', 'PyTorch/TensorFlow', 'Model Fine-tuning (LoRA)', 'MLOps (MLflow/Kubeflow)', 'Docker'],
      roadmap: [
        { phase: 'Phase 1 (Month 1-2)', title: 'Math & Foundational ML', detail: 'Linear Algebra, Statistics, Scikit-learn, and EDA.' },
        { phase: 'Phase 2 (Month 3-4)', title: 'Deep Learning & Transformers', detail: 'PyTorch, Hugging Face transformers, attention mechanisms.' },
        { phase: 'Phase 3 (Month 5-6)', title: 'MLOps & LLM Deployment', detail: 'Model serving with Triton, Docker, AWS SageMaker.' }
      ]
    },
    {
      id: 'cloud_devops_architect',
      title: 'Cloud & DevOps Architect',
      stream: 'cloud_cyber',
      matchScore: 92,
      salary: '₹15 - ₹38 LPA ($100k - $175k)',
      demand: 'Surging Demand (+28% YoY)',
      desc: 'Architect resilient multi-cloud cloud infrastructure, automated CI/CD pipelines, Kubernetes clusters, and zero-downtime microservices.',
      skillsRequired: ['AWS/GCP', 'Terraform (IaC)', 'Kubernetes', 'Docker', 'GitHub Actions / Jenkins'],
      roadmap: [
        { phase: 'Phase 1 (Month 1-2)', title: 'Linux & Cloud Fundamentals', detail: 'Linux sysadmin, AWS Core (EC2, S3, IAM, VPC), Bash scripting.' },
        { phase: 'Phase 2 (Month 3-4)', title: 'Containerization & Orchestration', detail: 'Docker container optimization, Kubernetes Pods/Services/Ingress.' },
        { phase: 'Phase 3 (Month 5-6)', title: 'GitOps & Infrastructure as Code', detail: 'Terraform, Helm charts, Prometheus monitoring, ArgoCD.' }
      ]
    },
    {
      id: 'ai_product_manager',
      title: 'AI Product Manager (Technical PM)',
      stream: 'product_business',
      matchScore: 94,
      salary: '₹18 - ₹45 LPA ($120k - $200k)',
      demand: 'High Strategic Demand',
      desc: 'Define product vision, lead cross-functional engineering and design teams, and build AI-driven products with high user retention.',
      skillsRequired: ['Product Roadmapping', 'User Research & PRDs', 'AI Product Metrics', 'Agile/Scrum', 'Data Analytics'],
      roadmap: [
        { phase: 'Phase 1 (Month 1-2)', title: 'Product Strategy & Discovery', detail: 'Writing PRDs, user journey mapping, market opportunity sizing.' },
        { phase: 'Phase 2 (Month 3-4)', title: 'Technical AI Metrics & UX', detail: 'Evaluation frameworks for LLMs, user retention loops, A/B testing.' },
        { phase: 'Phase 3 (Month 5-6)', title: 'Execution & Product Launch', detail: 'GTM strategy, stakeholder communication, case studies for FAANG.' }
      ]
    },
    {
      id: 'ui_ux_product_designer',
      title: 'Senior UI/UX & Design Systems Engineer',
      stream: 'ui_design',
      matchScore: 91,
      salary: '₹12 - ₹30 LPA ($80k - $145k)',
      demand: 'Steady High Demand',
      desc: 'Craft intuitive, accessible user interfaces, interactive micro-animations, and scalable design systems for SaaS and AI web apps.',
      skillsRequired: ['Figma Mastery', 'Design Systems', 'User Research', 'Prototyping', 'Basic HTML/CSS'],
      roadmap: [
        { phase: 'Phase 1 (Month 1-2)', title: 'UX Research & Wireframing', detail: 'Information architecture, user interviews, wireframes in Figma.' },
        { phase: 'Phase 2 (Month 3-4)', title: 'Visual Design & Design Systems', detail: 'Typography, auto-layout, design tokens, responsive UI.' },
        { phase: 'Phase 3 (Month 5-6)', title: 'High-Fidelity Prototyping & Portfolio', detail: 'Interactive prototypes, usability testing, Behance case studies.' }
      ]
    }
  ],

  publicCareers: [
    {
      id: 'p1',
      title: 'AI & Machine Learning Engineer',
      category: 'Artificial Intelligence',
      salary: '₹16 - ₹45 LPA',
      demand: '🔥 Very High (+42%)',
      desc: 'Build next-gen LLMs, deep neural networks, and scalable AI inference APIs.',
      skills: ['Python', 'PyTorch', 'Transformers', 'FastAPI', 'Docker']
    },
    {
      id: 'p2',
      title: 'Full Stack Web Developer',
      category: 'Software Engineering',
      salary: '₹12 - ₹32 LPA',
      demand: '⚡ High Demand',
      desc: 'Build high-performance web applications, responsive user interfaces, and robust backend APIs.',
      skills: ['Next.js', 'React', 'Node.js', 'PostgreSQL', 'TypeScript']
    },
    {
      id: 'p3',
      title: 'Cloud Solutions & DevOps Architect',
      category: 'Cloud & Infrastructure',
      salary: '₹15 - ₹40 LPA',
      demand: '🚀 Surging Growth',
      desc: 'Deploy resilient cloud infrastructure, automated CI/CD pipelines, and secure Kubernetes pods.',
      skills: ['AWS', 'Kubernetes', 'Terraform', 'CI/CD', 'Docker']
    },
    {
      id: 'p4',
      title: 'AI Product Manager (APM/PM)',
      category: 'Product & Strategy',
      salary: '₹18 - ₹48 LPA',
      demand: '📈 Top Strategic Role',
      desc: 'Lead product roadmap, AI feature discovery, user retention loops, and team execution.',
      skills: ['PRD Writing', 'AI Metrics', 'User Research', 'Agile', 'Analytics']
    },
    {
      id: 'p5',
      title: 'UI/UX & Product Designer',
      category: 'Design & Creative',
      salary: '₹10 - ₹28 LPA',
      demand: '🎨 High Demand',
      desc: 'Design beautiful, accessible user experiences, design systems, and rapid prototypes.',
      skills: ['Figma', 'UX Research', 'Design Systems', 'Micro-interactions']
    }
  ],

  reviews: [
    {
      name: 'Aarav Sharma',
      role: 'Placed at Microsoft (L60)',
      rating: 5,
      avatar: 'AS',
      text: 'CareerMindAI helped me pivot from a confused 3rd-year CS student to landing my dream SDE internship at Microsoft! The 3-step AI roadmap gave me exact weekly milestones.'
    },
    {
      name: 'Pooja Verma',
      role: 'AI Engineer at High-Growth Startup',
      rating: 5,
      avatar: 'PV',
      text: 'The AI skill assessment immediately identified my gap in MLOps and LangChain. 4 months later, I cleared 3 interviews with a 140% salary hike!'
    },
    {
      name: 'Rohan Mehta',
      role: 'Transitioned from QA to Cloud Architect',
      rating: 5,
      avatar: 'RM',
      text: 'CareerMindAI is like having a Silicon Valley career mentor in your pocket 24/7. The personalized career recommendations were 100% spot on.'
    }
  ]
};

/* ==========================================================================
   2. Authentication & User Session Manager
   ========================================================================== */
const AuthManager = {
  STORAGE_USERS: 'careermind_registered_users',
  STORAGE_CURRENT_USER: 'careermind_session_user',

  init() {
    this.bindEvents();
    this.syncProfileUI();
  },

  getAllUsers() {
    try {
      return JSON.parse(localStorage.getItem(this.STORAGE_USERS)) || [];
    } catch (e) {
      return [];
    }
  },

  getCurrentUser() {
    try {
      return JSON.parse(localStorage.getItem(this.STORAGE_CURRENT_USER));
    } catch (e) {
      return null;
    }
  },

  setCurrentUser(user) {
    localStorage.setItem(this.STORAGE_CURRENT_USER, JSON.stringify(user));
  },

  clearSession() {
    localStorage.removeItem(this.STORAGE_CURRENT_USER);
  },

  bindEvents() {
    // Register Form Handler
    const regForm = document.getElementById('register-form');
    if (regForm) {
      regForm.addEventListener('submit', (e) => {
        e.preventDefault();
        this.handleRegister();
      });
    }

    // Login Form Handler
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
      loginForm.addEventListener('submit', (e) => {
        e.preventDefault();
        this.handleLogin();
      });
    }

    // Demo login is intentionally disabled. Users must use their own account.
    const demoBtn = document.getElementById('demo-login-btn');
    if (demoBtn) {
      demoBtn.addEventListener('click', () => {
        App.showToast('Demo login is disabled. Please create or use your own account.', 'info');
      });
    }

    // Password Toggles
    document.querySelectorAll('.password-toggle').forEach(toggle => {
      toggle.addEventListener('click', () => {
        const input = toggle.parentElement.querySelector('input');
        if (input.type === 'password') {
          input.type = 'text';
          toggle.textContent = '👁️‍🗨️';
        } else {
          input.type = 'password';
          toggle.textContent = '👁️';
        }
      });
    });

    // Profile Round Avatar Dropdown Toggle
    const avatarBtns = document.querySelectorAll('.profile-avatar-btn');
    const dropdownMenu = document.getElementById('profile-dropdown-menu');
    
    avatarBtns.forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        if (dropdownMenu) dropdownMenu.classList.toggle('show');
      });
    });

    document.addEventListener('click', (e) => {
      if (dropdownMenu && !dropdownMenu.contains(e.target) && !e.target.closest('.profile-avatar-btn')) {
        dropdownMenu.classList.remove('show');
      }
    });

    // Logout triggers
    document.querySelectorAll('.logout-trigger-btn').forEach(btn => {
      btn.addEventListener('click', () => this.handleLogout());
    });

    // Profile Edit Form Submit
    const editForm = document.getElementById('profile-edit-form');
    if (editForm) {
      editForm.addEventListener('submit', (e) => {
        e.preventDefault();
        this.saveProfileChanges();
      });
    }
  },

  handleRegister() {
    const firstName = document.getElementById('reg-first-name').value.trim();
    const lastName = document.getElementById('reg-last-name').value.trim();
    const username = document.getElementById('reg-username').value.trim();
    const email = document.getElementById('reg-email').value.trim().toLowerCase();
    const password = document.getElementById('reg-password').value;
    const confirmPassword = document.getElementById('reg-confirm-password').value;

    if (!firstName || !username || !email || !password) {
      App.showToast('Please fill in all required fields.', 'error');
      return;
    }

    if (password.length < 6) {
      App.showToast('Password must be at least 6 characters.', 'error');
      return;
    }

    if (password !== confirmPassword) {
      App.showToast('Passwords do not match.', 'error');
      return;
    }

    const users = this.getAllUsers();
    const exists = users.find(u => u.email === email || u.username.toLowerCase() === username.toLowerCase());
    if (exists) {
      App.showToast('An account with this email or username already exists.', 'error');
      return;
    }

    const newUser = {
      firstName,
      lastName,
      username,
      email,
      password,
      bio: '',
      careerAspirations: '',
      stream: '',
      skills: [],
      createdAt: new Date().toISOString()
    };

    users.push(newUser);
    localStorage.setItem(this.STORAGE_USERS, JSON.stringify(users));

    App.showToast('🎉 Account created successfully! Redirecting to Login...', 'success');
    
    setTimeout(() => {
      window.location.href = '/login/?registered=true&email=' + encodeURIComponent(email);
    }, 1000);
  },

  handleLogin() {
    const identifier = document.getElementById('login-identifier').value.trim().toLowerCase();
    const password = document.getElementById('login-password').value;

    if (!identifier || !password) {
      App.showToast('Please enter your email/username and password.', 'error');
      return;
    }

    const users = this.getAllUsers();
    const foundUser = users.find(
      u => (u.email.toLowerCase() === identifier || u.username.toLowerCase() === identifier) && u.password === password
    );

    if (!foundUser) {
      App.showToast('Invalid credentials. Please verify username/password.', 'error');
      return;
    }

    this.setCurrentUser(foundUser);
    App.showToast(`Welcome back, ${foundUser.firstName}! 🚀`, 'success');

    setTimeout(() => {
      window.location.href = '/chatbot/';
    }, 600);
  },

  handleLogout() {
    this.clearSession();
    App.showToast('Logged out successfully. See you soon!', 'info');
    setTimeout(() => {
      window.location.href = '/';
    }, 600);
  },

  syncProfileUI() {
    const user = this.getCurrentUser();
    if (!user) return;

    const first = user.firstName || '';
    const last = user.lastName || '';
    const initials = ((first.charAt(0) || 'U') + (last.charAt(0) || '')).toUpperCase();

    document.querySelectorAll('.profile-avatar-btn').forEach(btn => {
      btn.innerHTML = `${initials}<span class="avatar-online-dot"></span>`;
    });

    const largeAvatar = document.getElementById('profile-avatar-large');
    if (largeAvatar) largeAvatar.textContent = initials;

    document.querySelectorAll('.profile-display-name').forEach(e => e.textContent = `${first} ${last}`.trim() || 'User');
    document.querySelectorAll('.profile-display-email').forEach(e => e.textContent = user.email || '');
    document.querySelectorAll('.profile-display-username').forEach(e => e.textContent = user.username ? `@${user.username}` : '@username');
    document.querySelectorAll('.profile-display-bio').forEach(e => e.textContent = user.bio || '');

    const fields = {
      'prof-first-name': first,
      'prof-last-name': last,
      'prof-email': user.email || '',
      'prof-username': user.username || '',
      'prof-stream': user.stream || '',
      'prof-bio': user.bio || '',
      'prof-career-aspirations': user.careerAspirations || ''
    };

    Object.entries(fields).forEach(([id, value]) => {
      const el = document.getElementById(id);
      if (el) el.value = value;
    });
  },

  saveProfileChanges() {
    const user = this.getCurrentUser();
    if (!user) return;

    const firstName = document.getElementById('prof-first-name')?.value.trim();
    const lastName = document.getElementById('prof-last-name')?.value.trim() || '';
    const email = document.getElementById('prof-email')?.value.trim().toLowerCase();
    const username = document.getElementById('prof-username')?.value.trim();
    const stream = document.getElementById('prof-stream')?.value.trim() || '';
    const bio = document.getElementById('prof-bio')?.value.trim() || '';
    const careerAspirations = document.getElementById('prof-career-aspirations')?.value.trim() || '';

    if (!firstName || !email || !username) {
      App.showToast('First name, email and username are required.', 'error');
      return;
    }

    const users = this.getAllUsers();
    const duplicate = users.find(u => u !== user && (u.email === email || (u.username || '').toLowerCase() === username.toLowerCase()));
    if (duplicate) {
      App.showToast('That email or username is already in use.', 'error');
      return;
    }

    const oldEmail = user.email;
    user.firstName = firstName;
    user.lastName = lastName;
    user.email = email;
    user.username = username;
    user.stream = stream;
    user.bio = bio;
    user.careerAspirations = careerAspirations;

    const idx = users.findIndex(u => u.email === oldEmail);
    if (idx !== -1) users[idx] = user;
    localStorage.setItem(this.STORAGE_USERS, JSON.stringify(users));
    this.setCurrentUser(user);
    this.syncProfileUI();
    AIWizard.loadHistorySidebar();
    AIWizard.renderProfileHistory();
    App.showToast('Profile updated successfully! ✨', 'success');
  }
};

/* ==========================================================================
   3. AI Career Discovery Wizard & Conversational Chatbot
   ========================================================================== */
const AIWizard = {
  currentStep: 1,
  currentMode: 'wizard',
  selectedStream: null,
  customStream: '',
  selectedSkills: new Set(),
  selectedGoal: null,
  selectedExp: 'student',
  currentSessionId: null,
  fullChatMessages: [],
  currentRecommendations: [],

  STORAGE_HISTORY: 'careermind_chat_history',

  getHistoryStorageKey() {
    const user = AuthManager.getCurrentUser();
    const identity = user?.email || user?.username || 'guest';
    return `${this.STORAGE_HISTORY}_${identity.toLowerCase()}`;
  },

  init() {
    const isChatbotPage = document.body.classList.contains('dashboard-layout');
    const currentUser = AuthManager.getCurrentUser();

    if (isChatbotPage && !currentUser) {
      document.body.style.visibility = 'hidden';
      const redirect = encodeURIComponent('/chatbot/');
      window.location.replace(`/login/?redirect=${redirect}`);
      return;
    }

    this.renderStreams();
    this.renderSkills();
    this.renderGoals();
    this.bindEvents();
    this.bindChatbotEvents();
    this.loadHistorySidebar();
  },

  setWorkspaceMode(mode) {
    this.currentMode = mode;
    const wizardView = document.getElementById('ai-wizard-workspace-view');
    const chatbotView = document.getElementById('ai-full-chatbot-view');

    document.querySelectorAll('[data-ws-mode]').forEach(btn => {
      btn.classList.toggle('active', btn.dataset.wsMode === mode);
    });

    if (mode === 'wizard') {
      if (wizardView) wizardView.style.display = 'block';
      if (chatbotView) chatbotView.style.display = 'none';
      const titleElem = document.getElementById('active-session-title');
      if (titleElem) titleElem.innerHTML = '💬 AI Career Chatbot';
    } else {
      if (wizardView) wizardView.style.display = 'none';
      if (chatbotView) chatbotView.style.display = 'flex';
      const titleElem = document.getElementById('active-session-title');
      if (titleElem) titleElem.innerHTML = '💬 AI Career Assistant Live Chat';
    }
  },

  resetWizard() {
    this.currentStep = 1;
    this.selectedStream = null;
    this.customStream = '';
    this.selectedSkills.clear();
    this.selectedGoal = null;
    this.selectedExp = 'student';
    this.currentSessionId = 'session_' + Date.now();

    const customStreamInput = document.getElementById('custom-stream-input');
    const customSkillInput = document.getElementById('custom-skill-input');
    if (customStreamInput) customStreamInput.value = '';
    if (customSkillInput) customSkillInput.value = '';

    document.querySelectorAll('.select-card').forEach(c => c.classList.remove('selected'));
    document.querySelectorAll('.tag-select-item').forEach(t => t.classList.remove('selected'));

    this.goToStep(1);
    this.setWorkspaceMode('wizard');

    const resultsPane = document.getElementById('wizard-step-results');
    if (resultsPane) resultsPane.classList.remove('active-step');
  },

  goToStep(stepNumber) {
    this.currentStep = stepNumber;

    for (let i = 1; i <= 3; i++) {
      const pane = document.getElementById(`wizard-step-${i}`);
      const node = document.getElementById(`step-node-${i}`);
      if (pane) pane.classList.toggle('active-step', i === stepNumber);
      if (node) {
        node.classList.toggle('active', i === stepNumber);
        node.classList.toggle('completed', i < stepNumber);
      }
    }

    const resultsPane = document.getElementById('wizard-step-results');
    if (resultsPane && stepNumber <= 3) resultsPane.classList.remove('active-step');

    const fill = document.getElementById('stepper-progress-fill');
    if (fill) {
      fill.style.width = stepNumber === 1 ? '0%' : stepNumber === 2 ? '50%' : '100%';
    }
  },

  renderStreams() {
    const container = document.getElementById('streams-grid');
    if (!container) return;

    container.innerHTML = CAREER_DATA.streams.map(stream => `
      <div class="select-card" data-stream-id="${stream.id}">
        <div class="select-card-icon">${stream.icon}</div>
        <div class="select-card-title">${stream.name}</div>
        <div style="font-size: 0.78rem; color: var(--text-muted);">${stream.desc}</div>
      </div>
    `).join('');

    container.querySelectorAll('.select-card').forEach(card => {
      card.addEventListener('click', () => {
        container.querySelectorAll('.select-card').forEach(c => c.classList.remove('selected'));
        card.classList.add('selected');
        this.selectedStream = card.dataset.streamId;
      });
    });
  },

  renderSkills() {
    const container = document.getElementById('skills-tags-container');
    if (!container) return;

    container.innerHTML = CAREER_DATA.skills.map(skill => `
      <div class="tag-select-item" data-skill-name="${skill.name}">
        + ${skill.name}
      </div>
    `).join('');

    container.querySelectorAll('.tag-select-item').forEach(tag => {
      tag.addEventListener('click', () => {
        const skillName = tag.dataset.skillName;
        if (this.selectedSkills.has(skillName)) {
          this.selectedSkills.delete(skillName);
          tag.classList.remove('selected');
          tag.textContent = `+ ${skillName}`;
        } else {
          this.selectedSkills.add(skillName);
          tag.classList.add('selected');
          tag.textContent = `✓ ${skillName}`;
        }
      });
    });
  },

  renderGoals() {
    const goalsContainer = document.getElementById('goals-grid');
    if (goalsContainer) {
      goalsContainer.innerHTML = CAREER_DATA.goals.map(goal => `
        <div class="select-card" data-goal-id="${goal.id}">
          <div class="select-card-icon">${goal.icon}</div>
          <div class="select-card-title">${goal.title}</div>
          <div style="font-size: 0.78rem; color: var(--text-muted);">${goal.desc}</div>
        </div>
      `).join('');

      goalsContainer.querySelectorAll('.select-card').forEach(card => {
        card.addEventListener('click', () => {
          goalsContainer.querySelectorAll('.select-card').forEach(c => c.classList.remove('selected'));
          card.classList.add('selected');
          this.selectedGoal = card.dataset.goalId;
        });
      });
    }

    const expContainer = document.getElementById('exp-levels-select');
    if (expContainer) {
      expContainer.innerHTML = CAREER_DATA.expLevels.map(exp => `
        <option value="${exp.id}">${exp.label}</option>
      `).join('');
      expContainer.addEventListener('change', (e) => {
        this.selectedExp = e.target.value;
      });
    }
  },

  bindEvents() {
    document.querySelectorAll('[data-ws-mode]').forEach(btn => {
      btn.addEventListener('click', () => {
        this.setWorkspaceMode(btn.dataset.wsMode);
      });
    });

    const step1Next = document.getElementById('btn-step1-next');
    if (step1Next) {
      step1Next.addEventListener('click', () => {
        const customInput = document.getElementById('custom-stream-input').value.trim();
        if (customInput) {
          this.customStream = customInput;
          this.selectedStream = 'custom';
        }

        if (!this.selectedStream && !this.customStream) {
          App.showToast('Please select a stream or enter your custom academic field.', 'error');
          return;
        }
        this.goToStep(2);
      });
    }

    const step2Back = document.getElementById('btn-step2-back');
    const step2Next = document.getElementById('btn-step2-next');

    if (step2Back) step2Back.addEventListener('click', () => this.goToStep(1));
    if (step2Next) {
      step2Next.addEventListener('click', () => {
        const customSkillInput = document.getElementById('custom-skill-input').value.trim();
        if (customSkillInput) {
          customSkillInput.split(',').forEach(s => {
            if (s.trim()) this.selectedSkills.add(s.trim());
          });
        }

        if (this.selectedSkills.size === 0) {
          App.showToast('Please select at least 1 skill or add custom skills.', 'error');
          return;
        }
        this.goToStep(3);
      });
    }

    const step3Back = document.getElementById('btn-step3-back');
    const btnGetRecommendations = document.getElementById('btn-get-recommendations');

    if (step3Back) step3Back.addEventListener('click', () => this.goToStep(2));
    if (btnGetRecommendations) {
      btnGetRecommendations.addEventListener('click', () => this.generateRecommendations());
    }

    const newChatBtns = document.querySelectorAll('.new-chat-trigger-btn');
    newChatBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        this.resetWizard();
        App.showToast('Started fresh AI Career Consultation session ✨', 'info');
      });
    });

    const addSkillBtn = document.getElementById('btn-add-custom-skill');
    if (addSkillBtn) {
      addSkillBtn.addEventListener('click', () => {
        const input = document.getElementById('custom-skill-input');
        const val = input.value.trim();
        if (val) {
          this.selectedSkills.add(val);
          const container = document.getElementById('skills-tags-container');
          const pill = document.createElement('div');
          pill.className = 'tag-select-item selected';
          pill.textContent = `✓ ${val}`;
          pill.addEventListener('click', () => {
            this.selectedSkills.delete(val);
            pill.remove();
          });
          container.appendChild(pill);
          input.value = '';
          App.showToast(`Added skill: "${val}"`, 'info');
        }
      });
    }
  },

  generateRecommendations() {
    if (!this.selectedGoal) this.selectedGoal = 'remote_high_pay';

    App.showToast('🧠 Matching your profile with 2,400+ career paths...', 'info');

    setTimeout(() => {
      this.renderRecommendationResults();
    }, 600);
  },

  renderRecommendationResults(careersOverride = null, saveHistory = true) {
    let matchedCareers = careersOverride || [];
    if (!careersOverride && this.selectedStream === 'ai_data') {
      matchedCareers = [CAREER_DATA.careerCatalog[1], CAREER_DATA.careerCatalog[0], CAREER_DATA.careerCatalog[3]];
    } else if (!careersOverride && this.selectedStream === 'cloud_cyber') {
      matchedCareers = [CAREER_DATA.careerCatalog[2], CAREER_DATA.careerCatalog[0], CAREER_DATA.careerCatalog[1]];
    } else if (!careersOverride && this.selectedStream === 'ui_design') {
      matchedCareers = [CAREER_DATA.careerCatalog[4], CAREER_DATA.careerCatalog[3], CAREER_DATA.careerCatalog[0]];
    } else if (!careersOverride) {
      matchedCareers = [CAREER_DATA.careerCatalog[0], CAREER_DATA.careerCatalog[1], CAREER_DATA.careerCatalog[2]];
    }

    this.currentRecommendations = matchedCareers;

    for (let i = 1; i <= 3; i++) {
      const pane = document.getElementById(`wizard-step-${i}`);
      if (pane) pane.classList.remove('active-step');
    }

    const resultsPane = document.getElementById('wizard-step-results');
    if (resultsPane) resultsPane.classList.add('active-step');

    const resultsContainer = document.getElementById('top-careers-cards-container');
    if (resultsContainer) {
      resultsContainer.innerHTML = matchedCareers.map((career, idx) => {
        const youtubeQuery = encodeURIComponent(`${career.title} roadmap tutorial for beginners`);
        const youtubeUrl = `https://www.youtube.com/results?search_query=${youtubeQuery}`;
        const rankIcon = idx === 0 ? '🥇' : idx === 1 ? '🥈' : '🥉';

        return `
          <div class="top-career-card rank-${idx + 1}">
            <div>
              <div class="match-score-badge ${idx === 0 ? 'match-high' : 'match-med'}">
                ${rankIcon} ${career.matchScore}% AI Match • Rank #${idx + 1}
              </div>

              <h3 class="career-role-name">${career.title}</h3>
              <p class="career-why-fit">${career.desc}</p>

              <div class="career-stats-row">
                <div>
                  <div style="color: var(--text-muted); font-size: 0.75rem;">ESTIMATED SALARY</div>
                  <div style="font-weight: 700; color: var(--brand-emerald);">${career.salary}</div>
                </div>
                <div style="text-align: right;">
                  <div style="color: var(--text-muted); font-size: 0.75rem;">CAREER SCOPE</div>
                  <div style="font-weight: 700; color: var(--brand-primary);">${career.demand}</div>
                </div>
              </div>

              <div style="margin-top: 1rem;">
                <div style="font-size: 0.8rem; font-weight: 700; color: var(--text-secondary); margin-bottom: 0.4rem;">SKILLS TO MASTER</div>
                <div style="display: flex; flex-wrap: wrap; gap: 0.35rem;">
                  ${career.skillsRequired.map(skill => `<span class="skill-tag">${skill}</span>`).join('')}
                </div>
              </div>

              <div class="career-roadmap-steps">
                <div style="font-size: 0.8rem; font-weight: 700; color: var(--text-primary); margin-bottom: 0.6rem;">🗺️ CAREER ROADMAP</div>
                ${career.roadmap.map((step, sIdx) => `
                  <div class="roadmap-step-item">
                    <span class="step-num-pill">${sIdx + 1}</span>
                    <div>
                      <strong style="color: var(--text-primary);">${step.title}</strong>
                      <div style="color: var(--text-muted); font-size: 0.78rem;">${step.detail}</div>
                    </div>
                  </div>
                `).join('')}
              </div>
            </div>

            <div style="margin-top: 1.5rem; display: grid; grid-template-columns: 1fr 1fr; gap: 0.5rem;">
              <a class="btn btn-primary btn-sm" href="${youtubeUrl}" target="_blank" rel="noopener noreferrer">▶️ YouTube Learning</a>
              <button class="btn btn-secondary btn-sm" onclick="AIWizard.showCareerDetails('${career.id}')">📚 Learn More</button>
              <a class="btn btn-secondary btn-sm" href="/career-detail/?career=${encodeURIComponent(career.id)}">📚 Learn More</a>
              <button class="btn btn-secondary btn-sm" onclick="AIWizard.saveCareer('${career.id}')">💾 Save Career</button>
            </div>
          </div>
        `;
      }).join('');
    }

    if (saveHistory && matchedCareers.length) this.saveSessionToHistory(matchedCareers);
  },

  saveCareer(careerId) {
    const career = CAREER_DATA.careerCatalog.find(c => c.id === careerId);
    if (!career) return;

    const key = `careermind_saved_careers_${AuthManager.getCurrentUser()?.email || 'guest'}`;
    let saved = [];
    try { saved = JSON.parse(localStorage.getItem(key)) || []; } catch (e) { saved = []; }

    if (!saved.some(item => item.id === careerId)) {
      saved.unshift({ id: career.id, title: career.title, savedAt: new Date().toISOString() });
      localStorage.setItem(key, JSON.stringify(saved));
      App.showToast('Career saved to your profile! 📁', 'success');
    } else {
      App.showToast('This career is already saved.', 'info');
    }
  },

  showCareerDetails(careerId) {
    const career = CAREER_DATA.careerCatalog.find(c => c.id === careerId);
    if (!career) return;

    const oldModal = document.getElementById('career-detail-modal');
    if (oldModal) oldModal.remove();

    const youtubeQuery = encodeURIComponent(`${career.title} roadmap tutorial for beginners`);
    const modal = document.createElement('div');
    modal.id = 'career-detail-modal';
    modal.style.cssText = 'position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,.72);display:flex;align-items:center;justify-content:center;padding:1rem;';
    modal.innerHTML = `
      <div style="width:min(760px,100%);max-height:90vh;overflow:auto;background:var(--bg-card, #111827);border:1px solid var(--border-glass);border-radius:20px;padding:1.5rem;box-shadow:0 20px 60px rgba(0,0,0,.35);">
        <div style="display:flex;justify-content:space-between;gap:1rem;align-items:flex-start;">
          <div>
            <span class="badge badge-cyan">Career Details</span>
            <h2 style="margin:.65rem 0 .35rem;">${career.title}</h2>
            <p style="color:var(--text-secondary);line-height:1.6;">${career.desc}</p>
          </div>
          <button class="btn btn-secondary btn-sm" id="close-career-detail">✕</button>
        </div>

        <div class="career-stats-row" style="margin-top:1rem;">
          <div><div style="color:var(--text-muted);font-size:.75rem;">SALARY</div><strong style="color:var(--brand-emerald);">${career.salary}</strong></div>
          <div style="text-align:right;"><div style="color:var(--text-muted);font-size:.75rem;">SCOPE</div><strong>${career.demand}</strong></div>
        </div>

        <div style="margin-top:1.25rem;">
          <strong>🛠️ Skills</strong>
          <div style="display:flex;flex-wrap:wrap;gap:.35rem;margin-top:.55rem;">${career.skillsRequired.map(s => `<span class="skill-tag">${s}</span>`).join('')}</div>
        </div>

        <div style="margin-top:1.25rem;">
          <strong>🗺️ Roadmap</strong>
          <div class="career-roadmap-steps" style="margin-top:.55rem;">
            ${career.roadmap.map((step, i) => `<div class="roadmap-step-item"><span class="step-num-pill">${i+1}</span><div><strong>${step.title}</strong><div style="color:var(--text-muted);font-size:.78rem;">${step.detail}</div></div></div>`).join('')}
          </div>
        </div>

        <div style="display:flex;gap:.6rem;flex-wrap:wrap;margin-top:1.25rem;">
          <a class="btn btn-primary btn-sm" href="https://www.youtube.com/results?search_query=${youtubeQuery}" target="_blank" rel="noopener noreferrer">▶️ Learn on YouTube</a>
          <a class="btn btn-secondary btn-sm" href="/career-detail/?career=${encodeURIComponent(career.id)}">📚 Learn More</a>
        </div>
      </div>`;

    document.body.appendChild(modal);
    document.getElementById('close-career-detail').addEventListener('click', () => modal.remove());
    modal.addEventListener('click', e => { if (e.target === modal) modal.remove(); });
  },

  initDefaultChatbotMessages() {
    this.fullChatMessages = [
      {
        sender: 'ai',
        text: `👋 Hello! I am **CareerMindAI**, your personal AI career advisor.\n\nYou can ask me about:\n- 🎯 **Career Transitions** (e.g., Non-tech to Software or AI)\n- 💻 **Tech Roadmaps** (Full-Stack, GenAI, DevOps, Data Science)\n- 📄 **ATS Resume & Portfolio Reviews**\n- 🎙️ **Mock Interview Questions & STAR Answers**\n- 💰 **Salary Benchmarks & Offer Negotiation**\n\nHow can I help you accelerate your career today?`
      }
    ];
    this.renderFullChatMessages();
  },

  bindChatbotEvents() {
    const form = document.getElementById('full-chatbot-form');
    if (form) {
      form.addEventListener('submit', (e) => {
        e.preventDefault();
        this.sendFullChatMessage();
      });
    }

    document.querySelectorAll('.prompt-chip').forEach(chip => {
      chip.addEventListener('click', () => {
        const input = document.getElementById('full-chatbot-input');
        if (input) {
          input.value = chip.dataset.prompt || chip.textContent.replace(/^[^\w]+/, '').trim();
          this.sendFullChatMessage();
        }
      });
    });
  },

  sendFullChatMessage() {
    const input = document.getElementById('full-chatbot-input');
    const text = input.value.trim();
    if (!text) return;

    this.fullChatMessages.push({ sender: 'user', text });
    input.value = '';
    this.renderFullChatMessages();

    setTimeout(() => {
      const response = this.generateSmartAIResponse(text);
      this.fullChatMessages.push({ sender: 'ai', text: response });
      this.renderFullChatMessages();
    }, 550);
  },

  renderFullChatMessages() {
    const container = document.getElementById('full-chatbot-messages-scroll');
    if (!container) return;

    container.innerHTML = this.fullChatMessages.map(msg => `
      <div class="chat-bubble-row ${msg.sender === 'user' ? 'user-row' : ''}">
        <div class="chat-avatar ${msg.sender}">${msg.sender === 'ai' ? '✨' : '👤'}</div>
        <div class="chat-bubble-content ${msg.sender}">
          ${this.formatMarkdown(msg.text)}
        </div>
      </div>
    `).join('');

    container.scrollTop = container.scrollHeight;
  },

  formatMarkdown(text) {
    return text
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/\n/g, '<br>');
  },

  openChatForRole(roleName) {
    this.setWorkspaceMode('chatbot');
    const input = document.getElementById('full-chatbot-input');
    if (input) {
      input.value = `I want to prepare for ${roleName}. Give me a 90-day day-by-day plan and top interview questions.`;
      this.sendFullChatMessage();
    }
  },

  generateSmartAIResponse(query) {
    const lower = query.toLowerCase();

    if (lower.includes('salary') || lower.includes('package') || lower.includes('ctc') || lower.includes('money')) {
      return `### 💰 Salary & Compensation Insights\n\nBased on Q3 2026 tech compensation benchmarks:\n- **Fresher / Entry (0-1 Yrs):** ₹10 - ₹18 LPA ($80k - $100k Remote)\n- **Mid-Level (2-4 Yrs):** ₹22 - ₹42 LPA ($120k - $160k Remote)\n- **Senior / Lead (5+ Yrs):** ₹45 - ₹80+ LPA ($180k - $240k Remote)\n\n💡 **Pro Tip:** Key leverage points: live deployed portfolio & system design clarity.`;
    } 
    else if (lower.includes('resume') || lower.includes('cv') || lower.includes('ats')) {
      return `### 📄 High-Impact ATS Resume Strategy\n\n1. **Use Action + Context + Metric Formula:**\n   *Example:* "Architected real-time dashboard in Next.js & Fastify, reducing latency by 42% for 20k DAU."\n2. **Include High-Yield Tech Keywords:** Vector DBs, PyTorch, Docker, Kubernetes, Next.js, Redis, CI/CD.\n3. **Keep format single-column**, clean PDF, and under 1 page.`;
    }
    else if (lower.includes('interview') || lower.includes('mock') || lower.includes('questions')) {
      return `### 🎙️ Top Technical & Behavioral Interview Framework\n\n1. **STAR Method for Behavioral:**\n   - **Situation:** Project context\n   - **Task:** Your responsibility\n   - **Action:** Architectural decision or code fix\n   - **Result:** Measurable outcome (% speedup)\n\n2. **Core Technical Areas:**\n   - System Design: Caching (Redis), Load Balancing, Database Sharding\n   - DSA: Dynamic Programming, Graph Traversals, Sliding Window.`;
    }
    else {
      return `### 💡 CareerMindAI Recommendation\n\nTo achieve rapid career growth, we recommend following a 3-pillar strategy:\n1. **Deep Foundational Clarity:** Build strong DSA and system fundamentals.\n2. **Proof of Work:** Publish 2 end-to-end full-stack projects on GitHub with live demos.\n3. **Network & Visibility:** Share your learning journeys on LinkedIn/Twitter.`;
    }
  },

  saveSessionToHistory(recommendations) {
    let history = [];
    try {
      history = JSON.parse(localStorage.getItem(this.getHistoryStorageKey())) || [];
    } catch (e) {
      history = [];
    }

    const careers = Array.isArray(recommendations) ? recommendations : [];
    if (!careers.length) return;

    const sessionItem = {
      id: this.currentSessionId || ('session_' + Date.now()),
      title: careers[0].title,
      date: new Date().toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' }),
      stream: this.selectedStream === 'custom' ? (this.customStream || 'Custom Stream') : this.selectedStream,
      customStream: this.customStream || '',
      skills: Array.from(this.selectedSkills),
      goal: this.selectedGoal || '',
      experience: this.selectedExp || 'student',
      recommendations: careers
    };

    history = [sessionItem, ...history.filter(h => h.id !== sessionItem.id)].slice(0, 15);
    localStorage.setItem(this.getHistoryStorageKey(), JSON.stringify(history));
    this.loadHistorySidebar();
    this.renderProfileHistory();
  },

  loadHistorySidebar() {
    const list = document.getElementById('sidebar-history-list');
    if (!list) return;

    let history = [];
    try {
      history = JSON.parse(localStorage.getItem(this.getHistoryStorageKey())) || [];
    } catch (e) {
      history = [];
    }

    if (!history.length) {
      list.innerHTML = `<div style="padding:1.5rem .75rem;text-align:center;color:var(--text-muted);font-size:.82rem;line-height:1.6;"><div style="font-size:1.8rem;margin-bottom:.5rem;">💬</div><div style="font-weight:600;color:var(--text-secondary);">No recent chats</div><div style="margin-top:.25rem;">Your career assessments will appear here.</div></div>`;
      return;
    }

    list.innerHTML = history.map(item => `
      <div class="history-item" data-session-id="${item.id}">
        <div class="history-label">
          <span>💬</span>
          <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${this.escapeHtml(item.title || 'Career Assessment')}</span>
        </div>
        <span class="history-delete-btn" title="Delete Session" onclick="event.stopPropagation(); AIWizard.deleteHistory('${item.id}')">✕</span>
      </div>
    `).join('');

    list.querySelectorAll('.history-item').forEach(item => {
      item.addEventListener('click', () => {
        this.loadHistorySession(item.dataset.sessionId);
      });
    });
  },

  loadHistorySession(id) {
    let history = [];
    try {
      history = JSON.parse(localStorage.getItem(this.getHistoryStorageKey())) || [];
    } catch (e) {
      history = [];
    }

    const session = history.find(h => h.id === id);
    if (!session || !Array.isArray(session.recommendations) || !session.recommendations.length) {
      App.showToast('This older session does not contain its recommendation data.', 'error');
      return;
    }

    this.currentSessionId = session.id;
    this.selectedStream = session.stream || null;
    this.customStream = session.customStream || '';
    this.selectedSkills = new Set(session.skills || []);
    this.selectedGoal = session.goal || null;
    this.selectedExp = session.experience || 'student';

    this.renderRecommendationResults(session.recommendations, false);
    App.showToast(`Opened your previous recommendation: ${session.title}`, 'info');
  },

  renderProfileHistory() {
    const list = document.getElementById('profile-history-list');
    if (!list) return;

    let history = [];
    try {
      history = JSON.parse(localStorage.getItem(this.getHistoryStorageKey())) || [];
    } catch (e) {
      history = [];
    }

    if (!history.length) {
      list.innerHTML = `<div style="text-align:center;padding:2.5rem 1rem;color:var(--text-muted);"><div style="font-size:3rem;margin-bottom:.75rem;">🕘</div><h3 style="color:var(--text-primary);margin-bottom:.5rem;">No recommendation history yet</h3><p>Complete an AI Career Assessment and your previous Top 3 recommendations will appear here.</p><a href="/chatbot/" class="btn btn-primary btn-sm" style="margin-top:1rem;">🚀 Start AI Assessment</a></div>`;
      return;
    }

    list.innerHTML = history.map((item, index) => `
      <div class="saved-roadmap-card" style="margin-bottom:1rem;">
        <div>
          <div class="badge ${index === 0 ? 'badge-emerald' : 'badge-cyan'}" style="margin-bottom:.5rem;">${index === 0 ? 'Latest Assessment' : 'Previous Assessment'}</div>
          <h3 style="font-size:1.15rem;">${this.escapeHtml(item.title || 'Career Assessment')}</h3>
          <p style="color:var(--text-secondary);font-size:.88rem;margin-top:.25rem;">${this.escapeHtml(item.date || '')} • Top ${Array.isArray(item.recommendations) ? item.recommendations.length : 0} career recommendations</p>
          <p style="color:var(--text-muted);font-size:.82rem;margin-top:.35rem;">${this.escapeHtml((item.recommendations || []).map(c => c.title).join(' • '))}</p>
        </div>
        <button class="btn btn-primary btn-sm" data-history-open="${item.id}">View Recommendation</button>
      </div>
    `).join('');

    list.querySelectorAll('[data-history-open]').forEach(btn => {
      btn.addEventListener('click', () => {
        window.location.href = `/chatbot/?history=${encodeURIComponent(btn.dataset.historyOpen)}`;
      });
    });
  },

  escapeHtml(value) {
    return String(value ?? '').replace(/[&<>'"]/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[char]));
  },

  deleteHistory(id) {
    let history = [];
    try {
      history = JSON.parse(localStorage.getItem(this.getHistoryStorageKey())) || [];
    } catch (e) {
      history = [];
    }
    history = history.filter(h => h.id !== id);
    localStorage.setItem(this.getHistoryStorageKey(), JSON.stringify(history));
    this.loadHistorySidebar();
    App.showToast('Session removed from history.', 'info');
  }
};

/* ==========================================================================
   4. App Controller & Page Initializer
   ========================================================================== */
const App = {
  theme: 'dark',

  init() {
    const isProtectedPage = document.body.classList.contains('dashboard-layout') || document.body.classList.contains('profile-page-container');
    const currentUser = AuthManager.getCurrentUser();

    if (isProtectedPage && !currentUser) {
      document.body.style.visibility = 'hidden';
      const redirect = encodeURIComponent(window.location.pathname.split('/').pop() + window.location.search);
      window.location.replace(`/login/?redirect=${redirect}`);
      return;
    }

    this.initTheme();
    this.renderPublicCareers();
    this.renderReviews();
    this.bindContactForm();
    this.bindProfileTabs();
    this.checkUrlParams();

    AuthManager.init();
    AIWizard.init();
    AIWizard.renderProfileHistory();

    const historyId = new URLSearchParams(window.location.search).get('history');
    if (historyId && document.body.classList.contains('dashboard-layout')) {
      setTimeout(() => AIWizard.loadHistorySession(historyId), 0);
    }
  },

  initTheme() {
    const savedTheme = localStorage.getItem('careermind_theme') || 'dark';
    this.setTheme(savedTheme);

    document.querySelectorAll('.theme-toggle-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const nextTheme = this.theme === 'dark' ? 'light' : 'dark';
        this.setTheme(nextTheme);
      });
    });
  },

  setTheme(theme) {
    this.theme = theme;
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('careermind_theme', theme);

    document.querySelectorAll('.theme-toggle-icon').forEach(icon => {
      icon.textContent = theme === 'dark' ? '☀️' : '🌙';
    });
  },

  showToast(message, type = 'info') {
    const container = document.getElementById('toast-container');
    if (!container) return;

    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    let icon = 'ℹ️';
    if (type === 'success') icon = '✅';
    if (type === 'error') icon = '⚠️';

    toast.innerHTML = `<span>${icon}</span> <div>${message}</div>`;
    container.appendChild(toast);

    setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transform = 'translateY(10px)';
      toast.style.transition = 'all 0.3s ease';
      setTimeout(() => toast.remove(), 300);
    }, 3500);
  },

  renderPublicCareers(filterCategory = 'all') {
    const grid = document.getElementById('public-careers-grid');
    if (!grid) return;

    let items = CAREER_DATA.publicCareers;
    if (filterCategory !== 'all') {
      items = items.filter(c => c.category.toLowerCase().includes(filterCategory.toLowerCase()));
    }

    grid.innerHTML = items.map(c => `
      <div class="career-card">
        <div>
          <div class="career-header">
            <div>
              <h3 class="career-role-title">${c.title}</h3>
              <span class="career-category">${c.category}</span>
            </div>
            <div class="career-salary-box">${c.salary}</div>
          </div>
          <p class="career-desc">${c.desc}</p>
        </div>

        <div class="career-meta">
          <div class="meta-row">
            <span class="meta-label">Demand Growth</span>
            <span class="meta-value" style="color: var(--brand-emerald);">${c.demand}</span>
          </div>
          <div class="career-skills">
            ${c.skills.map(s => `<span class="skill-tag">${s}</span>`).join('')}
          </div>
          <a href="/chatbot/" class="btn btn-secondary btn-sm" style="width: 100%;">
            Explore with AI 🚀
          </a>
        </div>
      </div>
    `).join('');
  },

  renderReviews() {
    const container = document.getElementById('reviews-container');
    if (!container) return;

    container.innerHTML = CAREER_DATA.reviews.map(r => `
      <div class="review-card">
        <div class="review-top">
          <div class="reviewer-info">
            <div class="reviewer-avatar">${r.avatar}</div>
            <div>
              <div class="reviewer-name">${r.name}</div>
              <div class="reviewer-role">${r.role}</div>
            </div>
          </div>
          <div class="review-stars">${'⭐'.repeat(r.rating)}</div>
        </div>
        <p class="review-text">"${r.text}"</p>
      </div>
    `).join('');
  },

  bindContactForm() {
    const form = document.getElementById('public-contact-form');
    if (!form) return;

    const starBtns = form.querySelectorAll('.star-rating-btn');
    let selectedRating = 5;

    starBtns.forEach(star => {
      star.addEventListener('click', () => {
        selectedRating = parseInt(star.dataset.star);
        starBtns.forEach((s, idx) => {
          s.classList.toggle('selected', idx < selectedRating);
        });
      });
    });

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('contact-name').value.trim();
      const email = document.getElementById('contact-email').value.trim();
      const message = document.getElementById('contact-message').value.trim();

      if (!name || !email || !message) {
        this.showToast('Please complete all contact form fields.', 'error');
        return;
      }

      const newReview = {
        name,
        role: 'Community Candidate',
        rating: selectedRating,
        avatar: name.substring(0, 2).toUpperCase(),
        text: message
      };

      CAREER_DATA.reviews.unshift(newReview);
      this.renderReviews();
      this.showToast('Thank you! Your review has been published ✨', 'success');
      form.reset();
    });
  },

  bindProfileTabs() {
    const tabBtns = document.querySelectorAll('.profile-tab-btn');
    tabBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        const targetTab = btn.dataset.profileTab;
        tabBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        document.querySelectorAll('.profile-tab-pane').forEach(pane => {
          pane.classList.toggle('active-pane', pane.id === `profile-pane-${targetTab}`);
        });
      });
    });
  },

  checkUrlParams() {
    const params = new URLSearchParams(window.location.search);
    if (params.get('registered') === 'true') {
      const email = params.get('email');
      const idInput = document.getElementById('login-identifier');
      if (idInput && email) idInput.value = email;
      this.showToast('Account created! Please enter your password to sign in.', 'success');
    }
  }
};

document.addEventListener('DOMContentLoaded', () => {
  App.init();
});
