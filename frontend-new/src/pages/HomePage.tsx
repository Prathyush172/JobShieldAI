/**
 * Home Page - Dashboard
 * Main landing page for authenticated users
 */

import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../lib/auth';

export default function HomePage() {
    const { user, loading, isAuthenticated } = useAuth();
    const navigate = useNavigate();

    useEffect(() => {
        if (!loading && !isAuthenticated) {
            navigate('/login');
        }
    }, [loading, isAuthenticated, navigate]);

    if (loading) {
        return (
            <div className="flex items-center justify-center min-h-screen">
                <div className="spinner"></div>
            </div>
        );
    }

    if (!isAuthenticated) {
        return null;
    }

    return (
        <div className="min-h-screen p-8">
            <div className="max-w-7xl mx-auto">
                {/* Navbar is now handled in App.tsx layout, but we can keep it here if needed, 
            or better yet, remove it if it's already in the Layout. 
            However, App.tsx has Layout that conditionally renders Navbar. 
            So we don't need to render it here again.
            Wait, App.tsx renders Navbar OUTSIDE Routes. 
            So we should NOT render Navbar here.
            
            Let's remove Navbar from here.
        */}

                {/* Hero Section */}
                <div className="text-center py-12 animate-fadeInDown">
                    <div style={{ fontSize: '4.5rem', marginBottom: '1rem' }}>🛡️</div>
                    <h1 className="gradient-text" style={{ fontSize: '3.5rem', fontWeight: '900', marginBottom: '1rem' }}>
                        JobShieldAI
                    </h1>
                    <p style={{ fontSize: '1.3rem', opacity: 0.9, maxWidth: '800px', margin: '0 auto' }}>
                        AI-Powered Job Posting Fraud & Bias Detection
                    </p>
                </div>

                {/* Feature Cards */}
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mt-12">
                    <div className="feature-card animate-fadeInUp">
                        <span className="feature-icon">🔍</span>
                        <h3 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '1rem' }}>
                            Fraud Detection
                        </h3>
                        <p style={{ opacity: 0.8, lineHeight: '1.7' }}>
                            Advanced AI analyzes job postings to identify scams, phishing attempts, and fraudulent schemes with high accuracy.
                        </p>
                    </div>

                    <div className="feature-card animate-fadeInUp" style={{ animationDelay: '0.1s' }}>
                        <span className="feature-icon">⚖️</span>
                        <h3 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '1rem' }}>
                            Bias Analysis
                        </h3>
                        <p style={{ opacity: 0.8, lineHeight: '1.7' }}>
                            Detect discriminatory language and ensure job descriptions are inclusive and compliant with equal opportunity laws.
                        </p>
                    </div>

                    <div className="feature-card animate-fadeInUp" style={{ animationDelay: '0.2s' }}>
                        <span className="feature-icon">🎯</span>
                        <h3 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '1rem' }}>
                            Skill Matching
                        </h3>
                        <p style={{ opacity: 0.8, lineHeight: '1.7' }}>
                            Intelligent matching between your skills and job requirements, with personalized gap analysis and recommendations.
                        </p>
                    </div>

                    <div className="feature-card animate-fadeInUp" style={{ animationDelay: '0.3s' }}>
                        <span className="feature-icon">📄</span>
                        <h3 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '1rem' }}>
                            Resume Analysis
                        </h3>
                        <p style={{ opacity: 0.8, lineHeight: '1.7' }}>
                            Comprehensive resume evaluation with ATS compatibility checks and actionable improvement suggestions.
                        </p>
                    </div>
                </div>

                {/* Getting Started */}
                <div className="glass-card mt-12 animate-fadeInUp" style={{ animationDelay: '0.4s' }}>
                    <h2 className="gradient-text" style={{ fontSize: '2.5rem', fontWeight: '800', marginBottom: '1.5rem' }}>
                        🚀 Getting Started
                    </h2>
                    <p style={{ fontSize: '1.1rem', marginBottom: '1.5rem' }}>
                        Welcome to JobShieldAI, {user?.name}! Protect yourself from job scams and find the perfect opportunities:
                    </p>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <div className="glass-card" style={{ borderLeft: '4px solid #6366f1' }}>
                            <strong style={{ color: '#6366f1', fontSize: '1.2rem' }}>📊 Job Analyzer</strong>
                            <p style={{ marginTop: '0.5rem', opacity: 0.8 }}>Analyze job postings for fraud and bias indicators</p>
                        </div>
                        <div className="glass-card" style={{ borderLeft: '4px solid #8b5cf6' }}>
                            <strong style={{ color: '#8b5cf6', fontSize: '1.2rem' }}>📝 Resume Analyzer</strong>
                            <p style={{ marginTop: '0.5rem', opacity: 0.8 }}>Get detailed feedback on your resume quality</p>
                        </div>
                        <div className="glass-card" style={{ borderLeft: '4px solid #06b6d4' }}>
                            <strong style={{ color: '#06b6d4', fontSize: '1.2rem' }}>🔄 Skill Matcher</strong>
                            <p style={{ marginTop: '0.5rem', opacity: 0.8 }}>Compare your skills with job requirements</p>
                        </div>
                        <div className="glass-card" style={{ borderLeft: '4px solid #10b981' }}>
                            <strong style={{ color: '#10b981', fontSize: '1.2rem' }}>✨ ML-Powered</strong>
                            <p style={{ marginTop: '0.5rem', opacity: 0.8 }}>Advanced machine learning for accurate results</p>
                        </div>
                    </div>
                </div>

                {/* Statistics */}
                <div className="glass-card mt-12 text-center animate-fadeInUp" style={{ animationDelay: '0.5s' }}>
                    <h2 className="gradient-text" style={{ fontSize: '2.5rem', fontWeight: '800', marginBottom: '2rem' }}>
                        📈 Why JobShieldAI?
                    </h2>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-8">
                    <div className="stat-card animate-pulse">
                        <div className="stat-number">14%</div>
                        <div className="stat-label">of job postings are fraudulent</div>
                    </div>
                    <div className="stat-card animate-pulse" style={{ animationDelay: '0.2s' }}>
                        <div className="stat-number">$2B</div>
                        <div className="stat-label">lost to job scams annually</div>
                    </div>
                    <div className="stat-card animate-pulse" style={{ animationDelay: '0.4s' }}>
                        <div className="stat-number">63%</div>
                        <div className="stat-label">of job ads contain biased language</div>
                    </div>
                </div>

                {/* Footer */}
                <div className="text-center mt-16 pb-8" style={{ opacity: 0.9 }}>
                    <p style={{ fontSize: '1.1rem', fontWeight: '500' }}>
                        Made with ❤️ by JobShieldAI | Protecting job seekers with AI
                    </p>
                    <p style={{ fontSize: '0.9rem', opacity: 0.8, marginTop: '0.5rem' }}>
                        Powered by Machine Learning • Privacy-First • Open Source
                    </p>
                </div>
            </div>
        </div>
    );
}
