/**
 * Resume Analyzer Page
 * Analyze resume quality and ATS compatibility
 */

import { useState, useEffect } from 'react';
import { analysisAPI, type ResumeAnalysisResponse } from '../lib/api';

export default function ResumeAnalyzerPage() {
    const [resumeText, setResumeText] = useState('');
    const [file, setFile] = useState<File | null>(null);
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState<ResumeAnalysisResponse | null>(null);
    const [error, setError] = useState('');

    useEffect(() => {
        if (result) {
            console.log('✅ Resume analysis result:', result);
        }
    }, [result]);

    const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        if (e.target.files && e.target.files[0]) {
            setFile(e.target.files[0]);
            setResumeText('');
        }
    };

    const handleAnalyze = async () => {
        if (!file && resumeText.trim().length < 100) {
            setError('Resume text must be at least 100 characters or upload a file');
            return;
        }

        setLoading(true);
        setError('');
        setResult(null);

        try {
            const response = await analysisAPI.analyzeResume(resumeText || undefined, file || undefined);
            console.log('✅ Resume analysis response:', response);
            setResult(response);
        } catch (err: any) {
            console.error('❌ Resume analysis error:', err);
            setError(err.response?.data?.error || 'Analysis failed');
        } finally {
            setLoading(false);
        }
    };

    const getScoreColor = (score: number) => {
        if (score >= 80) return '#10b981';
        if (score >= 60) return '#f59e0b';
        return '#ef4444';
    };

    return (
        <div className="min-h-screen p-8">
            <div className="max-w-6xl mx-auto">
                <div className="glass-card animate-fadeInUp">
                    <h1 className="gradient-text" style={{ fontSize: '2.5rem', fontWeight: '800', marginBottom: '1rem' }}>
                        📄 Resume Analyzer
                    </h1>
                    <p style={{ fontSize: '1.1rem', opacity: 0.9, marginBottom: '2rem' }}>
                        Get detailed feedback on your resume quality and ATS compatibility
                    </p>

                    <div className="mb-6">
                        <label style={{ fontWeight: '600', display: 'block', marginBottom: '0.5rem' }}>
                            Upload Resume File
                        </label>
                        <input
                            type="file"
                            accept=".txt,.pdf,.docx"
                            onChange={handleFileChange}
                            className="glass-card"
                            style={{ padding: '1rem', width: '100%' }}
                        />
                        {file && (
                            <p style={{ marginTop: '0.5rem', color: 'var(--success)' }}>
                                ✅ {file.name} selected
                            </p>
                        )}
                    </div>

                    <div className="text-center mb-6" style={{ opacity: 0.7 }}>
                        <p>— OR —</p>
                    </div>

                    <div className="mb-6">
                        <label style={{ fontWeight: '600', display: 'block', marginBottom: '0.5rem' }}>
                            Paste Resume Text
                        </label>
                        <textarea
                            value={resumeText}
                            onChange={(e) => {
                                setResumeText(e.target.value);
                                setFile(null);
                            }}
                            placeholder="Paste your resume text here..."
                            style={{ minHeight: '200px' }}
                            disabled={!!file}
                        />
                        <p style={{ fontSize: '0.875rem', opacity: 0.7, marginTop: '0.5rem' }}>
                            {resumeText.length} characters (minimum 100)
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
                        disabled={loading || (!file && resumeText.length < 100)}
                    >
                        {loading ? (
                            <span className="flex items-center justify-center gap-2">
                                <div className="spinner" style={{ width: '20px', height: '20px' }}></div>
                                Analyzing...
                            </span>
                        ) : (
                            '📊 Analyze Resume'
                        )}
                    </button>
                </div>


                {result && result.analysis && (
                    <div className="space-y-8 mt-8">
                        {/* Quality Scores */}
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                            <div className="glass-card animate-fadeInUp">
                                <h2 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '1rem' }}>
                                    📈 Quality Score
                                </h2>
                                <div className="text-center mb-4">
                                    <div style={{ fontSize: '4rem', fontWeight: '900', color: getScoreColor(result.analysis.quality_score) }}>
                                        {result.analysis.quality_score}
                                    </div>
                                    <p style={{ opacity: 0.8 }}>out of 100</p>
                                </div>
                                <div style={{ background: 'var(--input-bg)', borderRadius: '12px', height: '20px', overflow: 'hidden' }}>
                                    <div
                                        style={{
                                            width: `${result.analysis.quality_score}%`,
                                            height: '100%',
                                            background: getScoreColor(result.analysis.quality_score),
                                            transition: 'width 1s ease',
                                        }}
                                    ></div>
                                </div>
                            </div>

                            <div className="glass-card animate-fadeInUp" style={{ animationDelay: '0.1s' }}>
                                <h2 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '1rem' }}>
                                    🤖 ATS Compatibility
                                </h2>
                                <div className="text-center mb-4">
                                    <div style={{ fontSize: '4rem', fontWeight: '900', color: getScoreColor(result.analysis.ats_score) }}>
                                        {result.analysis.ats_score}
                                    </div>
                                    <p style={{ opacity: 0.8 }}>out of 100</p>
                                </div>
                                <div style={{ background: 'var(--input-bg)', borderRadius: '12px', height: '20px', overflow: 'hidden' }}>
                                    <div
                                        style={{
                                            width: `${result.analysis.ats_score}%`,
                                            height: '100%',
                                            background: getScoreColor(result.analysis.ats_score),
                                            transition: 'width 1s ease',
                                        }}
                                    ></div>
                                </div>
                            </div>
                        </div>

                        {/* Sections Analysis */}
                        <div className="glass-card animate-fadeInUp" style={{ animationDelay: '0.2s' }}>
                            <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '1.5rem' }}>
                                📋 Resume Sections
                            </h2>

                            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                                <div>
                                    <h3 style={{ fontWeight: '600', color: 'var(--success)', marginBottom: '0.75rem' }}>
                                        ✅ Sections Present
                                    </h3>
                                    <ul className="space-y-2">
                                        {result.analysis.sections_present?.map((section, idx) => (
                                            <li key={idx} className="glass-card" style={{ padding: '0.75rem', borderLeft: '4px solid var(--success)' }}>
                                                {section}
                                            </li>
                                        ))}
                                    </ul>
                                </div>

                                {result.analysis.missing_sections && result.analysis.missing_sections.length > 0 && (
                                    <div>
                                        <h3 style={{ fontWeight: '600', color: 'var(--warning)', marginBottom: '0.75rem' }}>
                                            ⚠️ Missing Sections
                                        </h3>
                                        <ul className="space-y-2">
                                            {result.analysis.missing_sections.map((section, idx) => (
                                                <li key={idx} className="glass-card" style={{ padding: '0.75rem', borderLeft: '4px solid var(--warning)' }}>
                                                    {section}
                                                </li>
                                            ))}
                                        </ul>
                                    </div>
                                )}
                            </div>
                        </div>

                        {/* Skills Found */}
                        {result.analysis.skills_found && (
                            <div className="glass-card animate-fadeInUp" style={{ animationDelay: '0.3s' }}>
                                <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '1.5rem' }}>
                                    🎯 Skills Identified
                                </h2>

                                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                                    {Object.entries(result.analysis.skills_found).map(([category, skills]) => (
                                        skills.length > 0 && (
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

                        {/* Recommendations */}
                        {result.analysis.recommendations && result.analysis.recommendations.length > 0 && (
                            <div className="glass-card animate-fadeInUp" style={{ animationDelay: '0.4s' }}>
                                <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '1.5rem' }}>
                                    💡 Recommendations
                                </h2>

                                <ul className="space-y-3">
                                    {result.analysis.recommendations.map((rec, idx) => (
                                        <li key={idx} className="glass-card" style={{ padding: '1rem', borderLeft: '4px solid #6366f1' }}>
                                            {rec}
                                        </li>
                                    ))}
                                </ul>
                            </div>
                        )}
                    </div>
                )}
            </div>
        </div>
    );
}
