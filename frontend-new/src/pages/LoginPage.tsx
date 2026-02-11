/**
 * Login Page
 * User authentication with login and registration
 */

import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../lib/auth';
import ThemeToggle from '../components/ThemeToggle';

export default function LoginPage() {
    const [isLogin, setIsLogin] = useState(true);
    const [name, setName] = useState('');
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [confirmPassword, setConfirmPassword] = useState('');
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');
    const [loading, setLoading] = useState(false);

    const { login, register, isAuthenticated } = useAuth();
    const navigate = useNavigate();

    useEffect(() => {
        if (isAuthenticated) {
            navigate('/');
        }
    }, [isAuthenticated, navigate]);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError('');
        setSuccess('');
        setLoading(true);

        try {
            if (isLogin) {
                // Login
                const response = await login(email, password);
                if (response.success) {
                    navigate('/');
                } else {
                    setError(response.message || 'Login failed');
                }
            } else {
                // Register
                if (password !== confirmPassword) {
                    setError('Passwords do not match');
                    setLoading(false);
                    return;
                }

                const response = await register(name, email, password);
                if (response.success) {
                    setSuccess('Account created! Please login.');
                    setIsLogin(true);
                    setName('');
                    setPassword('');
                    setConfirmPassword('');
                } else {
                    setError(response.message || 'Registration failed');
                }
            }
        } catch (err: any) {
            setError(err.response?.data?.error || 'An error occurred');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="min-h-screen flex items-center justify-center p-4">
            <div className="absolute top-4 right-4">
                <ThemeToggle />
            </div>

            <div className="w-full max-w-md">
                {/* Header */}
                <div className="text-center mb-8 animate-fadeInDown">
                    <div className="animate-bounce" style={{ fontSize: '5rem', marginBottom: '1rem' }}>🛡️</div>
                    <h1 className="gradient-text" style={{ fontSize: '2.5rem', fontWeight: '900', marginBottom: '0.5rem' }}>
                        JobShieldAI
                    </h1>
                    <p style={{ fontSize: '1.1rem', opacity: 0.9 }}>AI-Powered Job Protection Platform</p>
                </div>

                {/* Login/Register Card */}
                <div className="glass-card animate-fadeInUp">
                    {/* Tabs */}
                    <div className="flex gap-4 mb-6 border-b-2" style={{ borderColor: 'var(--input-border)' }}>
                        <button
                            onClick={() => {
                                setIsLogin(true);
                                setError('');
                                setSuccess('');
                            }}
                            className={`flex-1 pb-3 font-semibold transition-all ${isLogin ? 'border-b-3' : ''
                                }`}
                            style={{
                                borderBottom: isLogin ? '3px solid var(--primary)' : 'none',
                                color: isLogin ? 'var(--primary)' : 'var(--text-secondary)',
                            }}
                        >
                            🔐 Login
                        </button>
                        <button
                            onClick={() => {
                                setIsLogin(false);
                                setError('');
                                setSuccess('');
                            }}
                            className={`flex-1 pb-3 font-semibold transition-all ${!isLogin ? 'border-b-3' : ''
                                }`}
                            style={{
                                borderBottom: !isLogin ? '3px solid var(--primary)' : 'none',
                                color: !isLogin ? 'var(--primary)' : 'var(--text-secondary)',
                            }}
                        >
                            ✨ Create Account
                        </button>
                    </div>

                    {/* Form */}
                    <form onSubmit={handleSubmit}>
                        <h3 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '0.5rem' }}>
                            {isLogin ? 'Welcome Back!' : 'Create Your Account'}
                        </h3>
                        <p style={{ opacity: 0.8, marginBottom: '1.5rem' }}>
                            {isLogin ? 'Sign in to continue protecting your job search' : 'Join thousands protecting their job search with AI'}
                        </p>

                        {error && (
                            <div className="glass-card mb-4" style={{ background: 'rgba(239, 68, 68, 0.1)', borderColor: 'var(--danger)' }}>
                                <p style={{ color: 'var(--danger)', fontWeight: '500' }}>❌ {error}</p>
                            </div>
                        )}

                        {success && (
                            <div className="glass-card mb-4" style={{ background: 'rgba(16, 185, 129, 0.1)', borderColor: 'var(--success)' }}>
                                <p style={{ color: 'var(--success)', fontWeight: '500' }}>✅ {success}</p>
                            </div>
                        )}

                        {!isLogin && (
                            <div className="mb-4">
                                <label style={{ fontWeight: '600', display: 'block', marginBottom: '0.5rem' }}>
                                    Full Name
                                </label>
                                <input
                                    type="text"
                                    value={name}
                                    onChange={(e) => setName(e.target.value)}
                                    placeholder="John Doe"
                                    required
                                />
                            </div>
                        )}

                        <div className="mb-4">
                            <label style={{ fontWeight: '600', display: 'block', marginBottom: '0.5rem' }}>
                                Email Address
                            </label>
                            <input
                                type="email"
                                value={email}
                                onChange={(e) => setEmail(e.target.value)}
                                placeholder="your.email@example.com"
                                required
                            />
                        </div>

                        <div className="mb-4">
                            <label style={{ fontWeight: '600', display: 'block', marginBottom: '0.5rem' }}>
                                Password
                            </label>
                            <input
                                type="password"
                                value={password}
                                onChange={(e) => setPassword(e.target.value)}
                                placeholder={isLogin ? 'Enter your password' : 'Create a strong password'}
                                required
                            />
                        </div>

                        {!isLogin && (
                            <div className="mb-4">
                                <label style={{ fontWeight: '600', display: 'block', marginBottom: '0.5rem' }}>
                                    Confirm Password
                                </label>
                                <input
                                    type="password"
                                    value={confirmPassword}
                                    onChange={(e) => setConfirmPassword(e.target.value)}
                                    placeholder="Re-enter your password"
                                    required
                                />
                            </div>
                        )}

                        <button
                            type="submit"
                            className="btn-primary w-full"
                            disabled={loading}
                            style={{ marginTop: '1rem' }}
                        >
                            {loading ? (
                                <span className="flex items-center justify-center gap-2">
                                    <div className="spinner" style={{ width: '20px', height: '20px' }}></div>
                                    Processing...
                                </span>
                            ) : (
                                <span>{isLogin ? '🚀 Sign In' : '✨ Create Account'}</span>
                            )}
                        </button>
                    </form>
                </div>

                {/* Features */}
                <div className="glass-card mt-6 animate-fadeInUp" style={{ animationDelay: '0.2s' }}>
                    <h3 style={{ textAlign: 'center', marginBottom: '1rem', fontWeight: '700' }}>
                        🌟 Why Choose JobShieldAI?
                    </h3>
                    <div className="space-y-3">
                        <div className="flex items-center gap-3">
                            <span style={{ fontSize: '1.5rem' }}>🔍</span>
                            <div>
                                <strong>Fraud Detection</strong>
                                <p style={{ fontSize: '0.875rem', opacity: 0.8 }}>AI-powered analysis of job postings</p>
                            </div>
                        </div>
                        <div className="flex items-center gap-3">
                            <span style={{ fontSize: '1.5rem' }}>⚖️</span>
                            <div>
                                <strong>Bias Analysis</strong>
                                <p style={{ fontSize: '0.875rem', opacity: 0.8 }}>Ensure inclusive job descriptions</p>
                            </div>
                        </div>
                        <div className="flex items-center gap-3">
                            <span style={{ fontSize: '1.5rem' }}>🎯</span>
                            <div>
                                <strong>Skill Matching</strong>
                                <p style={{ fontSize: '0.875rem', opacity: 0.8 }}>Find your perfect job match</p>
                            </div>
                        </div>
                        <div className="flex items-center gap-3">
                            <span style={{ fontSize: '1.5rem' }}>📄</span>
                            <div>
                                <strong>Resume Analysis</strong>
                                <p style={{ fontSize: '0.875rem', opacity: 0.8 }}>Optimize your resume for ATS</p>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Footer */}
                <div className="text-center mt-6" style={{ opacity: 0.8 }}>
                    <p>Protected by enterprise-grade security 🔒</p>
                    <p style={{ fontSize: '0.875rem', marginTop: '0.5rem' }}>
                        © 2026 JobShieldAI. All rights reserved.
                    </p>
                </div>
            </div>
        </div>
    );
}
