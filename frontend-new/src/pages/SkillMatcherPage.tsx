/**
 * Skill Matcher Page
 * Match skills between job posting and resume
 */

import { useState, useEffect } from 'react';
import { analysisAPI, type SkillMatchResponse } from '../lib/api';
import CareerRoadmap from '../components/CareerRoadmap';

export default function SkillMatcherPage() {
    const [jobText, setJobText] = useState('');
    const [resumeText, setResumeText] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState<SkillMatchResponse | null>(null);
    const [error, setError] = useState('');

    useEffect(() => {
        if (result) {
            console.log('✅ Skill match result:', result);
        }
    }, [result]);

    const handleMatch = async () => {
        if (jobText.trim().length < 50 || resumeText.trim().length < 100) {
            setError('Job text (min 50 chars) and resume text (min 100 chars) are required');
            return;
        }

        setLoading(true);
        setError('');
        setResult(null);

        try {
            const response = await analysisAPI.matchSkills(jobText, resumeText);
            console.log('✅ Skill match response:', response);
            setResult(response);
        } catch (err: any) {
            console.error('❌ Skill match error:', err);
            setError(err.response?.data?.error || 'Matching failed');
        } finally {
            setLoading(false);
        }
    };

    const getMatchColor = (percentage: number) => {
        if (percentage >= 70) return '#10b981';
        if (percentage >= 40) return '#f59e0b';
        return '#ef4444';
    };

    return (
        <div className="min-h-screen p-8">
            <div className="max-w-6xl mx-auto">
                <div className="glass-card animate-fadeInUp">
                    <h1 className="gradient-text" style={{ fontSize: '2.5rem', fontWeight: '800', marginBottom: '1rem' }}>
                        🎯 Skill Matcher
                    </h1>
                    <p style={{ fontSize: '1.1rem', opacity: 0.9, marginBottom: '2rem' }}>
                        Compare your skills with job requirements and identify gaps
                    </p>

                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
                        <div>
                            <label style={{ fontWeight: '600', display: 'block', marginBottom: '0.5rem' }}>
                                Job Posting
                            </label>
                            <textarea
                                value={jobText}
                                onChange={(e) => setJobText(e.target.value)}
                                placeholder="Paste the job posting here..."
                                style={{ minHeight: '250px' }}
                            />
                            <p style={{ fontSize: '0.875rem', opacity: 0.7, marginTop: '0.5rem' }}>
                                {jobText.length} characters (minimum 50)
                            </p>
                        </div>

                        <div>
                            <label style={{ fontWeight: '600', display: 'block', marginBottom: '0.5rem' }}>
                                Your Resume
                            </label>
                            <textarea
                                value={resumeText}
                                onChange={(e) => setResumeText(e.target.value)}
                                placeholder="Paste your resume here..."
                                style={{ minHeight: '250px' }}
                            />
                            <p style={{ fontSize: '0.875rem', opacity: 0.7, marginTop: '0.5rem' }}>
                                {resumeText.length} characters (minimum 100)
                            </p>
                        </div>
                    </div>

                    {error && (
                        <div className="glass-card mb-4" style={{ background: 'rgba(239, 68, 68, 0.1)', borderColor: 'var(--danger)' }}>
                            <p style={{ color: 'var(--danger)', fontWeight: '500' }}>❌ {error}</p>
                        </div>
                    )}

                    <button
                        onClick={handleMatch}
                        className="btn-primary"
                        disabled={loading || jobText.length < 50 || resumeText.length < 100}
                    >
                        {loading ? (
                            <span className="flex items-center justify-center gap-2">
                                <div className="spinner" style={{ width: '20px', height: '20px' }}></div>
                                Matching...
                            </span>
                        ) : (
                            '🔄 Match Skills'
                        )}
                    </button>
                </div>

                {result && (
                    <div className="mt-8 space-y-6">
                        {/* Match Percentage */}
                        <div className="glass-card animate-fadeInUp text-center">
                            <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '1.5rem' }}>
                                Match Score
                            </h2>
                            <div style={{ fontSize: '5rem', fontWeight: '900', color: getMatchColor(result.match_result.match_percentage) }}>
                                {result.match_result.match_percentage}%
                            </div>
                            <div style={{ maxWidth: '500px', margin: '2rem auto' }}>
                                <div style={{ background: 'var(--input-bg)', borderRadius: '12px', height: '30px', overflow: 'hidden' }}>
                                    <div
                                        style={{
                                            width: `${result.match_result.match_percentage}%`,
                                            height: '100%',
                                            background: getMatchColor(result.match_result.match_percentage),
                                            transition: 'width 1s ease',
                                        }}
                                    ></div>
                                </div>
                            </div>
                            <p style={{ fontSize: '1.2rem', opacity: 0.9 }}>
                                {result.match_result.match_percentage >= 70 ? '🎉 Excellent Match!' :
                                    result.match_result.match_percentage >= 40 ? '👍 Good Match' :
                                        '⚠️ Needs Improvement'}
                            </p>
                        </div>

                        {/* Skills Breakdown */}
                        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                            <div className="glass-card animate-fadeInUp" style={{ animationDelay: '0.1s' }}>
                                <h3 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '1rem', color: 'var(--success)' }}>
                                    ✅ Matched Skills
                                </h3>
                                <p style={{ fontSize: '2rem', fontWeight: '900', marginBottom: '1rem' }}>
                                    {Array.isArray(result.match_result.matched_skills) ? result.match_result.matched_skills.length : 0}
                                </p>
                                <div className="flex flex-wrap gap-2">
                                    {Array.isArray(result.match_result.matched_skills) && result.match_result.matched_skills.map((skill, idx) => (
                                        <span
                                            key={idx}
                                            className="glass-card"
                                            style={{ padding: '0.5rem 1rem', fontSize: '0.875rem', background: 'var(--success)', color: 'white' }}
                                        >
                                            {skill}
                                        </span>
                                    ))}
                                </div>
                            </div>

                            <div className="glass-card animate-fadeInUp" style={{ animationDelay: '0.2s' }}>
                                <h3 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '1rem', color: 'var(--warning)' }}>
                                    ⚠️ Missing Skills
                                </h3>
                                <p style={{ fontSize: '2rem', fontWeight: '900', marginBottom: '1rem' }}>
                                    {Array.isArray(result.match_result.missing_skills) ? result.match_result.missing_skills.length : 0}
                                </p>
                                <div className="flex flex-wrap gap-2">
                                    {Array.isArray(result.match_result.missing_skills) && result.match_result.missing_skills.map((skill, idx) => (
                                        <span
                                            key={idx}
                                            className="glass-card"
                                            style={{ padding: '0.5rem 1rem', fontSize: '0.875rem', background: 'var(--warning)', color: 'white' }}
                                        >
                                            {skill}
                                        </span>
                                    ))}
                                </div>
                            </div>

                            {/* Additional Skills - Optional */}
                            {result.match_result.additional_skills && Array.isArray(result.match_result.additional_skills) && (
                                <div className="glass-card animate-fadeInUp" style={{ animationDelay: '0.3s' }}>
                                    <h3 style={{ fontSize: '1.5rem', fontWeight: '700', marginBottom: '1rem', color: 'var(--primary)' }}>
                                        ➕ Additional Skills
                                    </h3>
                                    <p style={{ fontSize: '2rem', fontWeight: '900', marginBottom: '1rem' }}>
                                        {result.match_result.additional_skills.length}
                                    </p>
                                    <div className="flex flex-wrap gap-2">
                                        {result.match_result.additional_skills.map((skill, idx) => (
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
                            )}
                        </div>

                        {/* Category Breakdown */}
                        <div className="glass-card animate-fadeInUp" style={{ animationDelay: '0.4s' }}>
                            <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '1.5rem' }}>
                                📊 Category Breakdown
                            </h2>

                            <div className="space-y-4">
                                {Object.entries(result.match_result.category_breakdown || {}).map(([category, data]) => (
                                    data && Array.isArray(data.required) && data.required.length > 0 && (
                                        <div key={category} className="glass-card">
                                            <h3 style={{ fontWeight: '600', textTransform: 'capitalize', fontSize: '1.2rem', marginBottom: '1rem' }}>
                                                {category}
                                            </h3>

                                            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                                                <div>
                                                    <p style={{ fontWeight: '600', marginBottom: '0.5rem', opacity: 0.8 }}>Required</p>
                                                    <div className="flex flex-wrap gap-2">
                                                        {Array.isArray(data.required) && data.required.map((skill, idx) => (
                                                            <span key={idx} className="glass-card" style={{ padding: '0.4rem 0.8rem', fontSize: '0.8rem' }}>
                                                                {skill}
                                                            </span>
                                                        ))}
                                                    </div>
                                                </div>

                                                <div>
                                                    <p style={{ fontWeight: '600', marginBottom: '0.5rem', color: 'var(--success)' }}>Matched</p>
                                                    <div className="flex flex-wrap gap-2">
                                                        {Array.isArray(data.matched) && data.matched.map((skill, idx) => (
                                                            <span key={idx} className="glass-card" style={{ padding: '0.4rem 0.8rem', fontSize: '0.8rem', background: 'var(--success)', color: 'white' }}>
                                                                {skill}
                                                            </span>
                                                        ))}
                                                    </div>
                                                </div>

                                                <div>
                                                    <p style={{ fontWeight: '600', marginBottom: '0.5rem', color: 'var(--danger)' }}>Missing</p>
                                                    <div className="flex flex-wrap gap-2">
                                                        {Array.isArray(data.missing) && data.missing.map((skill, idx) => (
                                                            <span key={idx} className="glass-card" style={{ padding: '0.4rem 0.8rem', fontSize: '0.8rem', background: 'var(--danger)', color: 'white' }}>
                                                                {skill}
                                                            </span>
                                                        ))}
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    )
                                ))}
                            </div>
                        </div>

                        {/* Career Roadmap */}
                        {result.match_result.career_roadmap && (
                            <CareerRoadmap roadmap={result.match_result.career_roadmap} />
                        )}
                    </div>
                )}
            </div>
        </div>
    );
}
