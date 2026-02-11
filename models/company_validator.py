"""
Company Validator Model
Analyzes company legitimacy based on domain, email, and web presence
"""

import re
import socket
from urllib.parse import urlparse

class CompanyValidator:
    """Validate company legitimacy and calculate trust score"""
    
    def __init__(self):
        self.free_email_providers = {
            'gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com',
            'aol.com', 'icloud.com', 'protonmail.com', 'zoho.com',
            'yandex.com', 'mail.com', 'gmx.com'
        }
        
    def validate(self, company_name, email=None, website=None):
        """
        Validate company and calculate trust score
        
        Args:
            company_name (str): Name of the company
            email (str, optional): Contact email
            website (str, optional): Company website URL
            
        Returns:
            dict: Validation results and trust score
        """
        score = 100
        flags = []
        details = {}
        
        # 1. Email Analysis
        if email:
            email_domain = email.split('@')[-1].lower()
            if email_domain in self.free_email_providers:
                score -= 40
                flags.append({
                    'type': 'warning',
                    'message': 'Using free email provider (e.g., Gmail/Yahoo)',
                    'impact': -40
                })
                details['email_type'] = 'free'
            else:
                details['email_type'] = 'professional'
                # Check if email domain matches company name (simple check)
                normalized_name = re.sub(r'[^a-z0-9]', '', company_name.lower())
                normalized_domain = re.sub(r'[^a-z0-9]', '', email_domain.split('.')[0])
                
                if normalized_name in normalized_domain or normalized_domain in normalized_name:
                    details['email_match'] = True
                else:
                    score -= 10
                    flags.append({
                        'type': 'info',
                        'message': 'Email domain doesn\'t match company name',
                        'impact': -10
                    })
                    details['email_match'] = False
        else:
            score -= 20
            flags.append({
                'type': 'warning',
                'message': 'No official contact email provided',
                'impact': -20
            })
            
        # 2. Website Analysis
        if website:
            try:
                parsed_url = urlparse(website)
                domain = parsed_url.netloc or parsed_url.path
                domain = domain.lower()
                
                if not domain:
                    score -= 30
                    flags.append({
                        'type': 'warning',
                        'message': 'Invalid website URL',
                        'impact': -30
                    })
                else:
                    details['website_domain'] = domain
                    # Bonus for secure site
                    if website.startswith('https'):
                        score += 5
                        details['secure_ssl'] = True
                    else:
                        score -= 5
                        flags.append({
                            'type': 'info',
                            'message': 'Website not using secure HTTPS',
                            'impact': -5
                        })
                        details['secure_ssl'] = False
            except:
                score -= 30
                flags.append({
                    'type': 'warning',
                    'message': 'Invalid website format',
                    'impact': -30
                })
        else:
            score -= 30
            flags.append({
                'type': 'warning',
                'message': 'No company website provided',
                'impact': -30
            })
            
        # 3. Name Analysis
        if len(company_name.strip()) < 3:
            score -= 10
            flags.append({
                'type': 'warning',
                'message': 'Company name looks suspicious (too short)',
                'impact': -10
            })
            
        # generic catch-all for unknown companies (simulation)
        # In a real app, we would query a company database/API
        
        # Ensure score is within 0-100
        score = max(0, min(100, score))
        
        return {
            'trust_score': score,
            'trust_level': self._get_trust_level(score),
            'flags': flags,
            'details': details
        }
        
    def _get_trust_level(self, score):
        if score >= 90: return 'Verified'
        if score >= 70: return 'High'
        if score >= 50: return 'Moderate'
        if score >= 30: return 'Low'
        return 'Untrusted'
