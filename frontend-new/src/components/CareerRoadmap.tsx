import { motion } from 'framer-motion';

interface RoadmapWeek {
    week: number;
    theme: string;
    goals: string[];
    resources: string[];
}

interface CareerRoadmapProps {
    roadmap: {
        target_role: string;
        duration: string;
        focus_skills: string[];
        weeks: RoadmapWeek[];
    };
}

export default function CareerRoadmap({ roadmap }: CareerRoadmapProps) {
    if (!roadmap) return null;

    return (
        <div className="glass-card animate-fadeInUp mt-8">
            <div className="flex items-center justify-between mb-6">
                <div>
                    <h2 style={{ fontSize: '2rem', fontWeight: '700', marginBottom: '0.5rem' }}>
                        🗺️ Your 4-Week Career Roadmap
                    </h2>
                    <p style={{ opacity: 0.8 }}>
                        Personalized plan to master <strong>{roadmap.focus_skills.join(', ')}</strong>
                    </p>
                </div>
                <div className="glass-card" style={{ padding: '0.5rem 1rem', background: 'var(--primary)', color: 'white' }}>
                    {roadmap.duration}
                </div>
            </div>

            <div className="space-y-6">
                {roadmap.weeks.map((week, idx) => (
                    <motion.div
                        key={week.week}
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: idx * 0.1 }}
                        className="glass-card"
                        style={{ borderLeft: '4px solid var(--primary)' }}
                    >
                        <div className="flex flex-col md:flex-row gap-6">
                            <div className="md:w-1/4">
                                <h3 style={{ fontSize: '1.25rem', fontWeight: '700', color: 'var(--primary)' }}>
                                    Week {week.week}
                                </h3>
                                <p style={{ fontWeight: '600', opacity: 0.9 }}>{week.theme}</p>
                            </div>

                            <div className="md:w-3/4">
                                <div className="mb-4">
                                    <h4 style={{ fontSize: '0.9rem', fontWeight: '600', marginBottom: '0.5rem', opacity: 0.7, textTransform: 'uppercase' }}>
                                        🎯 Goals
                                    </h4>
                                    <ul className="list-disc list-inside space-y-1">
                                        {week.goals.map((goal, i) => (
                                            <li key={i}>{goal}</li>
                                        ))}
                                    </ul>
                                </div>

                                {week.resources.length > 0 && (
                                    <div>
                                        <h4 style={{ fontSize: '0.9rem', fontWeight: '600', marginBottom: '0.5rem', opacity: 0.7, textTransform: 'uppercase' }}>
                                            📚 Resources
                                        </h4>
                                        <div className="flex flex-wrap gap-2">
                                            {week.resources.map((resource, i) => (
                                                <span
                                                    key={i}
                                                    className="glass-card"
                                                    style={{ padding: '0.25rem 0.75rem', fontSize: '0.8rem', background: 'rgba(255,255,255,0.1)' }}
                                                >
                                                    {resource}
                                                </span>
                                            ))}
                                        </div>
                                    </div>
                                )}
                            </div>
                        </div>
                    </motion.div>
                ))}
            </div>

            <div className="mt-6 text-center">
                <p style={{ fontSize: '0.9rem', opacity: 0.7, fontStyle: 'italic' }}>
                    "Consistency is key. Dedicate at least 5 hours per week to this plan."
                </p>
            </div>
        </div>
    );
}
