/**
 * Navbar Component
 * Navigation bar with user profile and logout
 */

import { Link } from 'react-router-dom';
import { useAuth } from '../lib/auth';
import ThemeToggle from './ThemeToggle';

export default function Navbar() {
    const { user, logout } = useAuth();

    return (
        <nav className="glass-card mb-8" style={{ padding: '1rem 2rem' }}>
            <div className="flex items-center justify-between">
                <Link to="/" className="flex items-center gap-3" style={{ textDecoration: 'none', color: 'inherit' }}>
                    <span style={{ fontSize: '2rem' }}>🛡️</span>
                    <span className="gradient-text" style={{ fontSize: '1.5rem', fontWeight: '800' }}>
                        JobShieldAI
                    </span>
                </Link>

                <div className="flex items-center gap-4">
                    <Link to="/job-analyzer" className="hover:text-blue-500 transition-colors font-medium">
                        Job Analyzer
                    </Link>
                    <Link to="/resume-analyzer" className="hover:text-blue-500 transition-colors font-medium">
                        Resume Analyzer
                    </Link>
                    <Link to="/skill-matcher" className="hover:text-blue-500 transition-colors font-medium">
                        Skill Matcher
                    </Link>

                    <div className="h-6 w-px bg-gray-300 dark:bg-gray-600"></div>

                    <ThemeToggle />

                    {user && (
                        <>
                            <div className="text-sm">
                                <div className="font-semibold">{user.name}</div>
                                <div className="text-xs opacity-70">{user.email}</div>
                            </div>
                            <button
                                onClick={logout}
                                className="btn-primary"
                                style={{ padding: '0.5rem 1rem', fontSize: '0.875rem' }}
                            >
                                🚪 Logout
                            </button>
                        </>
                    )}
                </div>
            </div>
        </nav>
    );
}
