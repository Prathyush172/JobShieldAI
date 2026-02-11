import { useState, useEffect } from 'react';
import { analysisAPI, type JobAnalysisResponse } from '../lib/api';
import CompanyTrustScore from '../components/CompanyTrustScore';

export default function JobAnalyzerPage() {
    const [jobText, setJobText] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState<JobAnalysisResponse | null>(null);
    const [error, setError] = useState('');

    useEffect(() => {
        if (result) {
            console.log('✅ Analysis result:', result);
        }
    }, [result]);

    const handleAnalyze = async () => {
        if (jobText.trim().length < 50) {
            setError('Job text must be at least 50 characters');
            return;
        }

        setLoading(true);
        setError('');
        setResult(null);

        try {
            const response = await analysisAPI.analyzeJob(jobText);
            console.log('✅ Analysis response received:', response);
            setResult(response);
        } catch (err: any) {
            console.error('❌ Analysis error:', err);
            setError(err.response?.data?.error || 'Analysis failed');
        } finally {
            setLoading(false);
        }
    };

    const getRiskColor = (score: number) => {
        if (score >= 70) return '#ef4444';
        if (score >= 40) return '#f59e0b';
        return '#10b981';
    };

    return (
        <div className="min-h-screen p-8">
            <div className="max-w-6xl mx-auto">
                <div className="glass-card animate-fadeInUp">
                    <h1 className="gradient-text" style={{ fontSize: '2.5rem', fontWeight: '800', marginBottom: '1rem' }}>
                        🔍 Job Analyzer
                    </h1>
                    <p style={{ fontSize: '1.1rem', opacity: 0.9, marginBottom: '2rem' }}>
                        Analyze job postings for fraud indicators and discriminatory bias
                    </p>

                    <div className="mb-6">
                        <label style={{ fontWeight: '600', display: 'block', marginBottom: '0.5rem' }}>
                            Job Posting Text
                        </label>
                        <textarea
                            value={jobText}
                            onChange={(e) => setJobText(e.target.value)}
                            placeholder="Paste the job posting here..."
                            style={{ minHeight: '200px' }}
                        />
                        <p style={{ fontSize: '0.875rem', opacity: 0.7, marginTop: '0.5rem' }}>
                            {jobText.length} characters (minimum 50)
                        </p>
                    </div>

                    {error && (
                        <div className="glass-card mb-4" style={{ background: 'rgba(239, 68, 68, 0.1)', borderColor: 'var(--danger)' }}>
                            <p style={{ color: 'var(--danger)', fontWeight: '500' }}>❌ {error}</p>
                        </div>
                    )}

                    <button
                        onClick={handleAnalyze}
                        className="btn-primary"
                        disabled={loading || jobText.length < 50}
                    >
                        {loading ? (
                            <span className="flex items-center justify-center gap-2">
                                <div className="spinner" style={{ width: '20px', height: '20px' }}></div>
                                Analyzing...
                            </span>
                        ) : (
                            '🔍 Analyze Job Posting'
                        )}
                    </button>
                </div>

                {result && result.fraud_analysis && result.fraud_analysis.company_analysis && (
                    <CompanyTrustScore analysis={result.fraud_analysis.company_analysis} />
                )}

                {result && result.fraud_analysis && (
                    <div className="glass-card animate-fadeInUp mt-8">
                        <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '1.5rem' }}>
                            🚨 Fraud Detection
                        </h2>

                        <div className="mb-6">
                            <div className="flex items-center justify-between mb-2">
                                <span style={{ fontWeight: '600' }}>Risk Score</span>
                                <span style={{ fontSize: '2rem', fontWeight: '900', color: getRiskColor(result.fraud_analysis.risk_score) }}>
                                    {result.fraud_analysis.risk_score}/100
                                </span>
                            </div>
                            <div style={{ background: 'var(--input-bg)', borderRadius: '12px', height: '20px', overflow: 'hidden' }}>
                                <div
                                    style={{
                                        width: `${result.fraud_analysis.risk_score}%`,
                                        height: '100%',
                                        background: getRiskColor(result.fraud_analysis.risk_score),
                                        transition: 'width 1s ease',
                                    }}
                                ></div>
                            </div>
                            <p style={{ marginTop: '0.5rem', fontWeight: '600', color: getRiskColor(result.fraud_analysis.risk_score) }}>
                                Risk Level: {result.fraud_analysis.risk_level}
                            </p>
                        </div>

                        {result.fraud_analysis.fraud_indicators && result.fraud_analysis.fraud_indicators.length > 0 && (
                            <div className="mb-4">
                                <h3 style={{ fontWeight: '700', marginBottom: '0.75rem' }}>⚠️ Fraud Indicators</h3>
                                <ul className="space-y-2">
                                    {result.fraud_analysis.fraud_indicators.map((indicator, idx) => (
                                        <li key={idx} className="glass-card" style={{ padding: '0.75rem' }}>
                                            • {indicator}
                                        </li>
                                    ))}
                                </ul>
                            </div>
                        )}

                        {result.fraud_analysis.recommendations && result.fraud_analysis.recommendations.length > 0 && (
                            <div>
                                <h3 style={{ fontWeight: '700', marginBottom: '0.75rem' }}>💡 Recommendations</h3>
                                <ul className="space-y-2">
                                    {result.fraud_analysis.recommendations.map((rec, idx) => (
                                        <li key={idx} className="glass-card" style={{ padding: '0.75rem', borderLeft: '4px solid #10b981' }}>
                                            {rec}
                                        </li>
                                    ))}
                                </ul>
                            </div>
                        )}
                    </div>
                )}

                {result && result.bias_analysis && (
                    <div className="glass-card animate-fadeInUp mt-8">
                        <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '1.5rem' }}>
                            ⚖️ Bias Detection
                        </h2>

                        <div className="mb-4">
                            <p style={{ fontSize: '1.2rem', fontWeight: '600' }}>
                                {result.bias_analysis.has_bias ? '⚠️ Bias Detected' : '✅ No Bias Detected'}
                            </p>
                            <p style={{ opacity: 0.8, marginTop: '0.5rem' }}>
                                Bias Score: {result.bias_analysis.bias_score}/100
                            </p>
                        </div>

                        {result.bias_analysis.bias_categories && Object.keys(result.bias_analysis.bias_categories).length > 0 && (
                            <div className="mb-4">
                                <h3 style={{ fontWeight: '700', marginBottom: '0.75rem' }}>📋 Bias Categories Found</h3>
                                {Object.entries(result.bias_analysis.bias_categories).map(([category, items]) => (
                                    <div key={category} className="glass-card mb-3" style={{ padding: '1rem' }}>
                                        <h4 style={{ fontWeight: '600', textTransform: 'capitalize', marginBottom: '0.5rem' }}>
                                            {category} Bias
                                        </h4>
                                        <ul className="space-y-1">
                                            {items.map((item, idx) => (
                                                <li key={idx} style={{ opacity: 0.9 }}>• {item}</li>
                                            ))}
                                        </ul>
                                    </div>
                                ))}
                            </div>
                        )}

                        {result.bias_analysis.recommendations && result.bias_analysis.recommendations.length > 0 && (
                            <div>
                                <h3 style={{ fontWeight: '700', marginBottom: '0.75rem' }}>💡 Recommendations</h3>
                                <ul className="space-y-2">
                                    {result.bias_analysis.recommendations.map((rec, idx) => (
                                        <li key={idx} className="glass-card" style={{ padding: '0.75rem', borderLeft: '4px solid #8b5cf6' }}>
                                            {rec}
                                        </li>
                                    ))}
                                </ul>
                            </div>
                        )}
                    </div>
                )}

                {result && result.required_skills && (
                    <div className="glass-card animate-fadeInUp mt-8">
                        <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '1.5rem' }}>
                            🎯 Required Skills
                        </h2>

                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            {Object.entries(result.required_skills).map(([category, skills]) => (
                                Array.isArray(skills) && skills.length > 0 && (
                                    <div key={category} className="glass-card">
                                        <h3 style={{ fontWeight: '600', textTransform: 'capitalize', marginBottom: '0.75rem' }}>
                                            {category}
                                        </h3>
                                        <div className="flex flex-wrap gap-2">
                                            {skills.map((skill, idx) => (
                                                <span
                                                    key={idx}
                                                    className="glass-card"
                                                    style={{ padding: '0.5rem 1rem', fontSize: '0.875rem', background: 'var(--primary)', color: 'white' }}
                                                >
                                                    {skill}
                                                </span>
                                            ))}
                                        </div>
                                    </div>
                                )
                            ))}
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}
