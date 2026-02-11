import { motion } from 'framer-motion';

interface CompanyAnalysis {
    trust_score: number;
    trust_level: string;
    flags: {
        type: string;
        message: string;
        impact: number;
    }[];
    details: {
        email_type?: string;
        website_domain?: string;
        secure_ssl?: boolean;
    };
}

interface CompanyTrustScoreProps {
    analysis: CompanyAnalysis;
}

export default function CompanyTrustScore({ analysis }: CompanyTrustScoreProps) {
    if (!analysis) return null;

    const getScoreColor = (score: number) => {
        if (score >= 80) return '#10b981'; // Green
        if (score >= 50) return '#f59e0b'; // Orange
        return '#ef4444'; // Red
    };

    const color = getScoreColor(analysis.trust_score);

    return (
        <div className="glass-card animate-fadeInUp mt-8">
            <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '1.5rem' }}>
                🛡️ Company Trust Score
            </h2>

            <div className="flex flex-col md:flex-row items-center gap-8">
                <div className="relative w-48 h-48 flex items-center justify-center">
                    <svg className="w-full h-full transform -rotate-90">
                        <circle
                            cx="96"
                            cy="96"
                            r="88"
                            stroke="currentColor"
                            strokeWidth="12"
                            fill="transparent"
                            className="text-gray-700 opacity-20"
                        />
                        <circle
                            cx="96"
                            cy="96"
                            r="88"
                            stroke={color}
                            strokeWidth="12"
                            fill="transparent"
                            strokeDasharray={553}
                            strokeDashoffset={553 - (553 * analysis.trust_score) / 100}
                            className="transition-all duration-1000 ease-out"
                        />
                    </svg>
                    <div className="absolute flex flex-col items-center">
                        <span style={{ fontSize: '3rem', fontWeight: '800', color }}>
                            {Math.round(analysis.trust_score)}
                        </span>
                        <span style={{ fontSize: '1rem', fontWeight: '600', opacity: 0.8, textTransform: 'uppercase' }}>
                            {analysis.trust_level}
                        </span>
                    </div>
                </div>

                <div className="flex-1 space-y-4 w-full">
                    <div className="glass-card">
                        <h3 style={{ fontSize: '1.2rem', fontWeight: '600', marginBottom: '1rem' }}>
                            🔍 Trust Analysis
                        </h3>
                        <div className="space-y-3">
                            <div className="flex items-center gap-3">
                                {analysis.details.email_type === 'professional' ? (
                                    <span style={{ color: '#10b981', fontSize: '1.2rem' }}>📧</span>
                                ) : (
                                    <span style={{ color: '#ef4444', fontSize: '1.2rem' }}>⚠️</span>
                                )}
                                <div>
                                    <p style={{ fontWeight: '600' }}>Email Status</p>
                                    <p style={{ fontSize: '0.9rem', opacity: 0.7 }}>
                                        {analysis.details.email_type === 'professional'
                                            ? 'Verified Professional Email'
                                            : 'Free Email Provider Detected'}
                                    </p>
                                </div>
                            </div>

                            <div className="flex items-center gap-3">
                                {analysis.details.secure_ssl ? (
                                    <span style={{ color: '#10b981', fontSize: '1.2rem' }}>🔒</span>
                                ) : (
                                    <span style={{ color: '#f59e0b', fontSize: '1.2rem' }}>🔓</span>
                                )}
                                <div>
                                    <p style={{ fontWeight: '600' }}>Website Security</p>
                                    <p style={{ fontSize: '0.9rem', opacity: 0.7 }}>
                                        {analysis.details.secure_ssl
                                            ? 'Secure SSL Connection'
                                            : 'Unsecured Website / Domain'}
                                    </p>
                                </div>
                            </div>
                        </div>
                    </div>

                    {analysis.flags.length > 0 && (
                        <div className="glass-card" style={{ background: 'rgba(239, 68, 68, 0.1)', borderColor: 'var(--danger)' }}>
                            <h4 style={{ color: 'var(--danger)', fontWeight: '600', marginBottom: '0.5rem' }}>
                                🚨 Trust Flags
                            </h4>
                            <ul className="list-disc list-inside space-y-1">
                                {analysis.flags.map((flag, idx) => (
                                    <li key={idx} style={{ fontSize: '0.9rem', opacity: 0.9 }}>
                                        {flag.message}
                                    </li>
                                ))}
                            </ul>
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
}
