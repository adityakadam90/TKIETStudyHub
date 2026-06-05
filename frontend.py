HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TKIET StudyHub | Portal</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css">
    <style>
        :root {
            --primary: #2563eb;
            --secondary: #1e40af;
            --bg-main: #f8fafc;
            --bg-card: #ffffff;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --sidebar-bg: #0f172a;
            --border-color: #e2e8f0;
        }
        
        [data-theme="dark"] {
            --primary: #3b82f6;
            --secondary: #2563eb;
            --bg-main: #0f172a;
            --bg-card: #1e293b;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --sidebar-bg: #020617;
            --border-color: #334155;
        }

        body { 
            background-color: var(--bg-main); 
            color: var(--text-main); 
            font-family: 'Segoe UI', system-ui, sans-serif;
            transition: background 0.3s, color 0.3s;
        }
        
        .navbar-custom {
            background-color: var(--bg-card);
            border-bottom: 1px solid var(--border-color);
        }

        .classic-sidebar {
            background-color: var(--sidebar-bg);
            color: #ffffff;
            border-radius: 16px;
            padding: 24px;
        }

        .premium-card {
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 14px;
            transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
        }
        
        .premium-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 20px -5px rgba(0, 0, 0, 0.1);
            border-color: var(--primary);
        }

        .hero-banner {
            background: linear-gradient(135deg, var(--secondary), var(--primary));
            color: white;
            padding: 80px 40px;
            border-radius: 24px;
            box-shadow: 0 10px 30px -10px rgba(37, 99, 235, 0.3);
        }

        .btn-brand {
            background-color: var(--primary);
            color: white;
            border-radius: 8px;
            font-weight: 500;
        }
        .btn-brand:hover { background-color: var(--secondary); color: white; }
        
        .theme-toggle {
            cursor: pointer;
            font-size: 1.3rem;
            color: var(--text-main);
        }
        
        .text-muted-custom { color: var(--text-muted); }
    </style>
</head>
<body>

    <nav class="navbar navbar-expand-lg navbar-custom sticky-top py-3 mb-4">
        <div class="container">
            <a class="navbar-brand fw-bold text-primary d-flex align-items-center gap-2" href="/">
                <i class="bi bi-mortarboard-fill"></i> TKIET StudyHub
            </a>
            <div class="d-flex align-items-center gap-3 ms-auto">
                <i class="bi bi-moon-stars-fill theme-toggle" id="themeBtn" onclick="toggleTheme()"></i>
                {% if session.get('user_id') %}
                    <a href="/dashboard" class="btn btn-sm btn-outline-primary d-none d-md-inline-block">Workspace</a>
                    <a href="/logout" class="btn btn-sm btn-danger px-3"><i class="bi bi-box-arrow-right"></i></a>
                {% endif %}
            </div>
        </div>
    </nav>

    <div class="container">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ category }} border-0 shadow-sm alert-dismissible fade show">
                        <i class="bi bi-info-circle-fill me-2"></i>{{ message }}
                        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                    </div>
                {% endfor %}
            {% endif %}
        {% endwith %}

        {% if page == 'home' %}
        <div class="hero-banner text-center my-5">
            <span class="badge bg-white text-primary mb-3 px-3 py-2 rounded-pill fw-bold uppercase tracking-wider">TKIET Academic Hub</span>
            <h1 class="display-3 fw-extrabold mb-3">Your Branch Network Resource Desk</h1>
            <p class="lead opacity-75 mb-4 max-w-2xl mx-auto">Access filtered structural references, syllabus tracking maps, and question archives unique to your exact enrolled platform trajectory.</p>
            <div class="d-flex justify-content-center gap-3">
                <a href="/login" class="btn btn-light btn-lg px-5 shadow fw-bold text-primary">Login Workspace</a>
                <a href="/register" class="btn btn-outline-light btn-lg px-4">Register Membership</a>
            </div>
        </div>

        {% elif page == 'register' %}
        <div class="row justify-content-center my-5">
            <div class="col-md-6 col-lg-5">
                <div class="card p-4 premium-card">
                    <h3 class="fw-bold mb-1">Create Student Profile</h3>
                    <p class="text-muted-custom small mb-4">Provide accurate track information to load corresponding documentation desks.</p>
                    <form method="POST">
                        <div class="mb-3"><label class="form-label small fw-bold">Full Name</label><input type="text" name="name" class="form-control" required></div>
                        <div class="mb-3"><label class="form-label small fw-bold">Institutional Email ID</label><input type="email" name="email" class="form-control" required></div>
                        <div class="mb-3"><label class="form-label small fw-bold">Secure Password</label><input type="password" name="password" class="form-control" required></div>
                        <div class="mb-3">
                            <label class="form-label small fw-bold">Department / Engineering Branch</label>
                            <select name="department" class="form-select" required>
                               <option>Computer Science & Engineering</option>
                               <option>Artificial Intelligence & Data Science</option>
                               <option>Electronics & Telecommunication</option>
                               <option>Mechanical Engineering</option>
                               <option>Civil Engineering</option>
                               <option>Electrical Engineering</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small fw-bold">Current Academic Year Track</label>
                            <select name="year" class="form-select" required>
                               <option>First Year</option><option>Second Year</option><option>Third Year</option><option>Final Year</option>
                            </select>
                        </div>
                        <button class="btn btn-brand w-100 py-2.5 mt-2" type="submit">Complete Setup</button>
                    </form>
                </div>
            </div>
        </div>

        {% elif page == 'login' %}
        <div class="row justify-content-center my-5">
            <div class="col-md-5 col-lg-4">
                <div class="card p-4 premium-card">
                    <div class="text-center mb-4">
                        <i class="bi bi-shield-lock text-primary display-5"></i>
                        <h4 class="fw-bold mt-2">Portal Authenticator</h4>
                    </div>
                    <form method="POST">
                        <div class="mb-3"><label class="form-label small fw-bold">Email Address</label><input type="email" name="email" class="form-control" required></div>
                        <div class="mb-3"><label class="form-label small fw-bold">Password</label><input type="password" name="password" class="form-control" required></div>
                        <button class="btn btn-brand w-100 py-2" type="submit">Verify & Open Hub</button>
                    </form>
                </div>
            </div>
        </div>

        {% elif page == 'dashboard' %}
        <div class="row g-4">
            <div class="col-lg-4">
                <div class="classic-sidebar sticky-top shadow-sm" style="top: 100px;">
                    <div class="d-flex align-items-center gap-3 mb-4">
                        <div class="bg-primary rounded-circle d-flex align-items-center justify-content-center text-white font-bold fw-bold" style="width: 50px; height: 50px; font-size: 1.4rem;">
                            {{ session.user_name[0]|upper }}
                        </div>
                        <div>
                            <h5 class="fw-bold mb-0 text-white">{{ session.user_name }}</h5>
                            <span class="badge bg-success mt-1">Active Student</span>
                        </div>
                    </div>
                    <hr class="border-secondary">
                    <div class="mb-3 small">
                        <div class="text-muted mb-1"><i class="bi bi-building me-2"></i>DEPARTMENT</div>
                        <div class="fw-semibold text-white">{{ session.user_dept }}</div>
                    </div>
                    <div class="mb-4 small">
                        <div class="text-muted mb-1"><i class="bi bi-calendar-event me-2"></i>CURRENT YEAR</div>
                        <div class="fw-semibold text-white">{{ session.user_year }}</div>
                    </div>
                    <a href="/upload" class="btn btn-light text-primary w-100 fw-bold py-2"><i class="bi bi-cloud-arrow-up-fill me-2"></i>Share Resource</a>
                </div>
            </div>

            <div class="col-lg-8">
                <div class="d-flex justify-content-between align-items-center mb-4">
                    <div>
                        <h3 class="fw-bold mb-0">Academic Streams Desk</h3>
                        <p class="text-muted-custom mb-0">Displaying documents verified for your current registry track mapping only.</p>
                    </div>
                </div>

                <div class="row g-3">
                    {% if resources %}
                        {% for item in resources %}
                        <div class="col-md-6">
                            <div class="card p-3 premium-card h-100 d-flex flex-column justify-content-between">
                                <div>
                                    <div class="d-flex justify-content-between align-items-center mb-3">
                                        <span class="badge bg-primary-subtle text-primary border border-primary-subtle px-2.5 py-1.5">{{ item.type }}</span>
                                        <i class="bi {% if item.type == 'Notes' %}bi-file-text{% elif item.type == 'PYQ' %}bi-journal-check{% else %}bi-file-earmark-slides{% endif %} text-muted-custom fs-5"></i>
                                    </div>
                                    <h5 class="fw-bold card-title text-truncate mb-1">{{ item.title }}</h5>
                                    <p class="text-muted-custom small mb-0"><i class="bi bi-journal-bookmark me-1"></i> Course: <strong>{{ item.subject }}</strong></p>
                                </div>
                                <div class="border-top border-dashed pt-3 mt-3 d-flex justify-content-between align-items-center">
                                    <div class="small text-muted-custom text-truncate" style="max-width: 140px;">
                                        <i class="bi bi-person-circle me-1"></i> {{ item.uploaded_by }}
                                    </div>
                                    <a href="/{{ item.file_path }}" class="btn btn-sm btn-outline-primary px-3 rounded-pill" download>
                                        <i class="bi bi-download me-1"></i> Fetch
                                    </a>
                                </div>
                            </div>
                        </div>
                        {% endfor %}
                    {% else %}
                        <div class="col-12 text-center py-5 bg-white rounded premium-card">
                            <i class="bi bi-folder-x display-4 text-muted-custom d-block mb-3"></i>
                            <h5 class="fw-bold">No Records For Your Class Profile</h5>
                            <p class="text-muted-custom small px-4">Files uploaded by other classmates registered under your exact same class tracking domain will display inside this container pipeline automatically.</p>
                            <a href="/upload" class="btn btn-sm btn-brand px-4 mt-2">Publish First Document</a>
                        </div>
                    {% endif %}
                </div>
            </div>
        </div>

        {% elif page == 'upload' %}
        <div class="row justify-content-center my-5">
            <div class="col-md-7 col-lg-6">
                <div class="card p-4 premium-card shadow-sm">
                    <div class="d-flex align-items-center gap-3 mb-3">
                        <a href="/dashboard" class="btn btn-sm btn-light border"><i class="bi bi-arrow-left"></i></a>
                        <h4 class="fw-bold mb-0">Deploy Shared Vault File</h4>
                    </div>
                    <div class="alert alert-info border-0 bg-info-subtle text-info-emphasis small mb-4">
                        <i class="bi bi-info-circle me-1"></i> This document will only deploy visibility access pipelines onto matching <strong>{{ session.user_dept }} - {{ session.user_year }}</strong> student terminals.
                    </div>
                    <form method="POST" enctype="multipart/form-data">
                        <div class="mb-3"><label class="form-label small fw-bold">Document Title / Topic Header</label><input type="text" name="title" class="form-control" placeholder="e.g., Unit 3 Network Layer Notes" required></div>
                        <div class="mb-3"><label class="form-label small fw-bold">Course / Subject Scope Reference</label><input type="text" name="subject" class="form-control" placeholder="e.g., Computer Networks" required></div>
                        <div class="mb-3">
                            <label class="form-label small fw-bold">Categorization Profile Category Type</label>
                            <select name="type" class="form-select"><option>Notes</option><option>PYQ</option><option>PPT</option><option>Syllabus</option></select>
                        </div>
                        <div class="mb-4">
                            <label class="form-label small fw-bold">Attach Archive Payload Document</label>
                            <input type="file" name="file" class="form-control py-2" required>
                        </div>
                        <button type="submit" class="btn btn-brand w-100 py-2.5"><i class="bi bi-cloud-arrow-up me-1"></i> Broadcast Vault Segment</button>
                    </form>
                </div>
            </div>
        </div>
        {% endif %}
    </div>

    <script>
        // Smooth persistent Client UI Layout Dark Mode functionality
        function applySavedTheme() {
            const savedTheme = localStorage.getItem('studyhub-theme') || 'light';
            document.documentElement.setAttribute('data-theme', savedTheme);
            const icon = document.getElementById('themeBtn');
            if(icon) {
                if(savedTheme === 'dark') {
                    icon.classList.replace('bi-moon-stars-fill', 'bi-sun-fill');
                } else {
                    icon.classList.replace('bi-sun-fill', 'bi-moon-stars-fill');
                }
            }
        }
        
        function toggleTheme() {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const targetTheme = currentTheme === 'dark' ? 'light' : 'dark';
            localStorage.setItem('studyhub-theme', targetTheme);
            applySavedTheme();
        }
        
        document.addEventListener('DOMContentLoaded', applySavedTheme);
    </script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
"""