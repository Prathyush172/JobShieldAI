"""
Career Roadmap Generator
Generates personalized learning plans based on skill gaps
"""

import random

class RoadmapGenerator:
    """Generate personalized career roadmaps"""
    
    def __init__(self):
        # Database of learning resources and topics
        self.skill_resources = {
            'python': {
                'courses': ['Python for Everybody (Coursera)', 'Automate the Boring Stuff'],
                'projects': ['cli_tool', 'web_scraper', 'data_analyzer'],
                'topics': ['Syntax & Data Structures', 'OOP', 'File I/O', 'Libraries']
            },
            'sql': {
                'courses': ['SQLBolt', 'Mode SQL Tutorial'],
                'projects': ['database_design', 'query_optimizer', 'inventory_system'],
                'topics': ['Basic Queries', 'Joins', 'Aggregations', 'Database Design']
            },
            'react': {
                'courses': ['React Docs (Official)', 'Full Stack Open'],
                'projects': ['todo_app', 'weather_dashboard', 'e-commerce_uI'],
                'topics': ['Components', 'State & Props', 'Hooks', 'Context API']
            },
            'machine learning': {
                'courses': ['Andrew Ng ML Course', 'Fast.ai'],
                'projects': ['house_price_prediction', 'image_classifier', 'spam_detector'],
                'topics': ['Supervised Learning', 'Model Evaluation', 'Neural Networks', 'Deployment']
            },
            'data analysis': {
                'courses': ['Google Data Analytics Certificate', 'DataCamp'],
                'projects': ['sales_dashboard', 'customer_segmentation', 'stock_analysis'],
                'topics': ['Data Cleaning', 'Visualization', 'Statistical Analysis', 'Storytelling']
            }
        }
        
    def generate_roadmap(self, missing_skills, job_title="Target Role"):
        """
        Generate a 4-week learning roadmap for missing skills
        
        Args:
            missing_skills (list): List of skill names missing from candidate
            job_title (str): Target job title
            
        Returns:
            dict: Structured roadmap
        """
        # Normalize skills
        missing = [s.lower() for s in missing_skills]
        
        # Select top 3 priority skills to focus on
        priority_skills = missing[:3] if missing else ['general improvement']
        
        roadmap = {
            'target_role': job_title,
            'duration': '4 Weeks',
            'focus_skills': priority_skills,
            'weeks': []
        }
        
        # Generate weekly plan
        for week_num in range(1, 5):
            week_plan = self._generate_week_plan(week_num, priority_skills)
            roadmap['weeks'].append(week_plan)
            
        return roadmap
        
    def _generate_week_plan(self, week_num, skills):
        """Generate plan for a specific week"""
        if week_num == 1:
            focus = "Foundations & Basics"
            activities = [f"Learn basics of {s}" for s in skills]
        elif week_num == 2:
            focus = "Advanced Concepts & Practice"
            activities = [f"Deep dive into {s} concepts" for s in skills]
        elif week_num == 3:
            focus = "Mini-Projects & Application"
            activities = [f"Build a small project using {skills[0] if skills else 'your skills'}"]
        else:
            focus = "Portfolio & Certification"
            activities = ["Polish your projects", "Update resume", "Apply for jobs"]
            
        # Add specific resources if available
        resources = []
        for skill in skills:
            if skill in self.skill_resources:
                resources.extend(self.skill_resources[skill]['courses'])
        
        return {
            'week': week_num,
            'theme': focus,
            'goals': activities,
            'resources': list(set(resources))[:3]  # Limit to 3 unique resources
        }
