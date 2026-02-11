/**
 * Theme Toggle Component
 * Button to switch between light and dark themes
 */

import { useTheme } from '../lib/ThemeProvider';

export default function ThemeToggle() {
    const { theme, toggleTheme } = useTheme();

    return (
        <button
            onClick={toggleTheme}
            className="glass-card p-3 hover:scale-110 transition-transform"
            aria-label="Toggle theme"
            style={{ padding: '0.75rem', borderRadius: '12px' }}
        >
            <span style={{ fontSize: '1.5rem' }}>
                {theme === 'light' ? '🌙' : '☀️'}
            </span>
        </button>
    );
}
