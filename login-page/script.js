// ==================== DOM 元素 ====================
const loginForm = document.getElementById('loginForm');
const emailInput = document.getElementById('email');
const passwordInput = document.getElementById('password');
const togglePasswordBtn = document.getElementById('togglePassword');
const rememberCheckbox = document.getElementById('remember');
const loginBtn = document.querySelector('.btn-login');

// ==================== 密码显示/隐藏切换 ====================
togglePasswordBtn.addEventListener('click', () => {
    const type = passwordInput.type === 'password' ? 'text' : 'password';
    passwordInput.type = type;

    // 切换图标 (可选：添加不同的SVG图标)
    const eyeIcon = togglePasswordBtn.querySelector('.eye-icon');
    eyeIcon.style.opacity = type === 'text' ? '1' : '0.5';
});

// ==================== 表单验证 ====================
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

function validatePassword(password) {
    return password.length >= 6;
}

function showInputError(input, message) {
    const wrapper = input.closest('.input-wrapper');
    wrapper.style.animation = 'shake 0.5s';

    // 添加错误提示
    let errorMsg = wrapper.querySelector('.error-message');
    if (!errorMsg) {
        errorMsg = document.createElement('span');
        errorMsg.className = 'error-message';
        errorMsg.style.cssText = `
            color: #ff6b6b;
            font-size: 0.75rem;
            margin-top: 0.25rem;
            display: block;
        `;
        wrapper.parentElement.appendChild(errorMsg);
    }
    errorMsg.textContent = message;

    // 添加错误边框
    input.style.borderColor = '#ff6b6b';

    setTimeout(() => {
        wrapper.style.animation = '';
    }, 500);
}

function clearInputError(input) {
    const wrapper = input.closest('.input-wrapper');
    const errorMsg = wrapper.parentElement.querySelector('.error-message');
    if (errorMsg) {
        errorMsg.remove();
    }
    input.style.borderColor = '';
}

// 添加摇动动画
const style = document.createElement('style');
style.textContent = `
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        10%, 30%, 50%, 70%, 90% { transform: translateX(-5px); }
        20%, 40%, 60%, 80% { transform: translateX(5px); }
    }
`;
document.head.appendChild(style);

// ==================== 表单提交 ====================
loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    // 清除之前的错误
    clearInputError(emailInput);
    clearInputError(passwordInput);

    const email = emailInput.value.trim();
    const password = passwordInput.value;
    const remember = rememberCheckbox.checked;

    // 验证邮箱
    if (!validateEmail(email)) {
        showInputError(emailInput, '请输入有效的邮箱地址');
        return;
    }

    // 验证密码
    if (!validatePassword(password)) {
        showInputError(passwordInput, '密码至少需要6个字符');
        return;
    }

    // 显示加载状态
    loginBtn.classList.add('loading');
    loginBtn.disabled = true;

    try {
        // 模拟API请求
        await simulateLogin(email, password, remember);

        // 登录成功
        showSuccessMessage();

        // 重定向或其他操作
        setTimeout(() => {
            // window.location.href = '/dashboard';
            console.log('登录成功！重定向到仪表板...');
        }, 1500);

    } catch (error) {
        // 登录失败
        showErrorMessage(error.message);
        loginBtn.classList.remove('loading');
        loginBtn.disabled = false;
    }
});

// ==================== 模拟登录API ====================
function simulateLogin(email, password, remember) {
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            // 模拟成功登录
            if (email && password) {
                // 保存记住我状态
                if (remember) {
                    localStorage.setItem('rememberedEmail', email);
                } else {
                    localStorage.removeItem('rememberedEmail');
                }
                resolve({ success: true, user: { email } });
            } else {
                reject(new Error('登录失败：邮箱或密码错误'));
            }
        }, 1500);
    });
}

// ==================== 成功/错误提示 ====================
function showSuccessMessage() {
    const message = createToast('登录成功！正在跳转...', 'success');
    document.body.appendChild(message);
}

function showErrorMessage(text) {
    const message = createToast(text, 'error');
    document.body.appendChild(message);
}

function createToast(text, type) {
    const toast = document.createElement('div');
    toast.textContent = text;
    toast.style.cssText = `
        position: fixed;
        top: 2rem;
        right: 2rem;
        padding: 1rem 1.5rem;
        background: ${type === 'success' ? 'linear-gradient(135deg, #00b894, #00cec9)' : 'linear-gradient(135deg, #ff6b6b, #ee5a6f)'};
        color: white;
        border-radius: 12px;
        font-weight: 500;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
        z-index: 1000;
        animation: slideInRight 0.5s ease-out, slideOutRight 0.5s ease-in 2.5s forwards;
    `;

    setTimeout(() => {
        toast.remove();
    }, 3000);

    return toast;
}

// 添加Toast动画
const toastStyle = document.createElement('style');
toastStyle.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(toastStyle);

// ==================== 社交登录 ====================
document.querySelectorAll('.btn-social').forEach(btn => {
    btn.addEventListener('click', (e) => {
        const provider = e.currentTarget.classList.contains('google') ? 'Google' :
            e.currentTarget.classList.contains('github') ? 'GitHub' : '微信';

        console.log(`正在使用 ${provider} 登录...`);

        // 这里可以集成真实的OAuth流程
        const toast = createToast(`正在跳转到 ${provider} 登录...`, 'success');
        document.body.appendChild(toast);
    });
});

// ==================== 记住我功能 ====================
window.addEventListener('DOMContentLoaded', () => {
    const rememberedEmail = localStorage.getItem('rememberedEmail');
    if (rememberedEmail) {
        emailInput.value = rememberedEmail;
        rememberCheckbox.checked = true;
    }
});

// ==================== 输入框实时验证反馈 ====================
emailInput.addEventListener('blur', () => {
    const email = emailInput.value.trim();
    if (email && !validateEmail(email)) {
        showInputError(emailInput, '请输入有效的邮箱地址');
    } else {
        clearInputError(emailInput);
    }
});

passwordInput.addEventListener('blur', () => {
    const password = passwordInput.value;
    if (password && !validatePassword(password)) {
        showInputError(passwordInput, '密码至少需要6个字符');
    } else {
        clearInputError(passwordInput);
    }
});

// ==================== 键盘快捷键 ====================
document.addEventListener('keydown', (e) => {
    // Enter键快速登录
    if (e.key === 'Enter' && document.activeElement.tagName !== 'BUTTON') {
        loginForm.dispatchEvent(new Event('submit'));
    }
});

// ==================== 鼠标移动视差效果 ====================
let mouseX = 0;
let mouseY = 0;

document.addEventListener('mousemove', (e) => {
    mouseX = (e.clientX / window.innerWidth) - 0.5;
    mouseY = (e.clientY / window.innerHeight) - 0.5;
});

function animateBackground() {
    const orbs = document.querySelectorAll('.gradient-orb');
    orbs.forEach((orb, index) => {
        const speed = (index + 1) * 20;
        const x = mouseX * speed;
        const y = mouseY * speed;
        orb.style.transform = `translate(${x}px, ${y}px)`;
    });

    requestAnimationFrame(animateBackground);
}

animateBackground();

// ==================== 输入框获得焦点时的微动画 ====================
document.querySelectorAll('.form-input').forEach(input => {
    input.addEventListener('focus', function () {
        this.parentElement.style.transform = 'translateY(-2px)';
        this.parentElement.style.transition = 'transform 0.3s ease';
    });

    input.addEventListener('blur', function () {
        this.parentElement.style.transform = 'translateY(0)';
    });
});

// ==================== 控制台欢迎信息 ====================
console.log('%c🎨 欢迎来到登录页面！', 'font-size: 20px; font-weight: bold; color: #667eea;');
console.log('%c💡 这是一个现代化、响应式的登录界面演示', 'font-size: 14px; color: #764ba2;');
console.log('%c✨ 特性：玻璃态效果、动态背景、表单验证、微交互', 'font-size: 12px; color: #6b7280;');
