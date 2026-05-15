:root {
    --bg-color: #0b0f19;
    --panel-bg: rgba(22, 28, 45, 0.45);
    --panel-border: rgba(255, 255, 255, 0.08);
    --text-primary: #f8fafc;
    --text-secondary: #94a3b8;
    
    --accent-blue: #3b82f6;
    --accent-cyan: #06b6d4;
    --accent-purple: #8b5cf6;
    --accent-green: #10b981;
    --accent-red: #ef4444;

    --font-main: 'Inter', sans-serif;
    --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    background-color: var(--bg-color);
    color: var(--text-primary);
    font-family: var(--font-main);
    min-height: 100vh;
    overflow-x: hidden;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 2rem;
}

.background-orbs {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    z-index: -1;
    overflow: hidden;
}

.orb {
    position: absolute;
    border-radius: 50%;
    filter: blur(100px);
    opacity: 0.5;
    animation: float 20s infinite alternate ease-in-out;
}

.orb-1 {
    width: 500px; height: 500px;
    background: radial-gradient(circle, var(--accent-blue), transparent);
    top: -10%; left: 10%;
}

.orb-2 {
    width: 400px; height: 400px;
    background: radial-gradient(circle, var(--accent-purple), transparent);
    bottom: 10%; right: 5%;
    animation-delay: -5s; opacity: 0.3;
}

.view-container {
    width: 100%;
    max-width: 1300px;
    display: none;
    animation: fadeIn 0.5s ease;
}

.view-container.active {
    display: block;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

.dashboard-header {
    width: 100%;
    max-width: 1300px;
    text-align: center;
    margin-bottom: 2rem;
    position: relative;
}

.dashboard-header h1 span {
    background: linear-gradient(135deg, var(--accent-cyan), var(--accent-blue));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.user-pill {
    position: absolute;
    top: 0;
    right: 0;
    background: rgba(255, 255, 255, 0.1);
    padding: 0.5rem 1rem;
    border-radius: 20px;
    display: flex;
    align-items: center;
    gap: 1rem;
    border: 1px solid var(--panel-border);
}

.btn-logout {
    background: transparent;
    border: 1px solid var(--accent-red);
    color: var(--accent-red);
    padding: 0.25rem 0.75rem;
    border-radius: 10px;
    cursor: pointer;
    transition: var(--transition);
}

.btn-logout:hover {
    background: var(--accent-red);
    color: white;
}

.glass-panel {
    background: var(--panel-bg);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid var(--panel-border);
    border-radius: 20px;
    padding: 2rem;
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
}

.login-panel {
    max-width: 450px;
    margin: 10vh auto;
}

.panel-layout {
    display: grid;
    grid-template-columns: 1fr 1.5fr;
    gap: 2rem;
}

.panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.5rem;
    padding-bottom: 1rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.form-group { margin-bottom: 1.25rem; }
.form-group label { display: block; font-size: 0.875rem; color: var(--text-secondary); margin-bottom: 0.5rem; }
.form-group input, .form-group select {
    width: 100%;
    background: rgba(0, 0, 0, 0.2);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: var(--text-primary);
    padding: 0.75rem 1rem;
    border-radius: 10px;
    outline: none;
}
.form-group input:focus, .form-group select:focus {
    border-color: var(--accent-blue);
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.2);
}
.form-group select { appearance: none; }

.btn {
    padding: 0.875rem;
    border-radius: 12px;
    border: none;
    font-weight: 600;
    cursor: pointer;
    color: white;
    transition: var(--transition);
}
.btn-encrypt {
    background: linear-gradient(135deg, var(--accent-purple), var(--accent-blue));
}
.btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 20px -10px var(--accent-blue);
}

.status-badge {
    font-size: 0.75rem;
    padding: 0.25rem 0.75rem;
    border-radius: 20px;
    background: rgba(255, 255, 255, 0.1);
    color: var(--text-secondary);
}
.status-badge.active { background: rgba(16, 185, 129, 0.2); color: var(--accent-green); }

.data-block { margin-bottom: 1rem; }
code {
    display: block;
    background: rgba(0, 0, 0, 0.3);
    padding: 1rem;
    border-radius: 8px;
    font-family: monospace;
    font-size: 0.85rem;
    word-break: break-all;
    max-height: 120px;
    overflow-y: auto;
    border: 1px solid rgba(255,255,255,0.05);
}

.table-responsive {
    overflow-x: auto;
}

.datatable {
    width: 100%;
    border-collapse: collapse;
    text-align: left;
}

.datatable th, .datatable td {
    padding: 1rem;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}

.datatable th {
    color: var(--text-secondary);
    font-weight: 500;
}

.btn-sm {
    padding: 0.5rem 1rem;
    font-size: 0.875rem;
    background: rgba(59, 130, 246, 0.2);
    border: 1px solid var(--accent-blue);
    border-radius: 8px;
    color: white;
    cursor: pointer;
    transition: var(--transition);
}

.btn-sm:hover {
    background: var(--accent-blue);
}

.modal {
    position: fixed;
    top: 0; left: 0; width: 100vw; height: 100vh;
    background: rgba(0,0,0,0.8);
    display: flex; justify-content: center; align-items: center;
    z-index: 100;
}

.modal-content {
    width: 100%;
    max-width: 600px;
    max-height: 80vh;
    overflow-y: auto;
}

.btn-close {
    background: transparent; border: none;
    color: white; font-size: 1.5rem; cursor: pointer;
}

.hidden { display: none !important; }
.code-output {
    background: rgba(0,0,0,0.4);
    padding: 1rem;
    border-radius: 8px;
    white-space: pre-wrap;
    color: var(--accent-green);
    font-family: monospace;
}
