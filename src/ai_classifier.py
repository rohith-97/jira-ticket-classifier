import os
import yaml
from typing import Dict, List, Tuple
import openai
from anthropic import Anthropic
import backoff
from config.config import OPENAI_API_KEY, ANTHROPIC_API_KEY

class AIClassifier:
    def __init__(self, model: str = "gpt-3.5-turbo"):
        self.model = model
        self.categories = self._load_categories()
        
        if model.startswith("gpt"):
            openai.api_key = OPENAI_API_KEY
        elif model.startswith("claude"):
            self.anthropic = Anthropic(api_key=ANTHROPIC_API_KEY)
    
    def _load_categories(self) -> Dict:
        """Load category definitions from YAML"""
        with open('config/categories.yaml', 'r') as file:
            return yaml.safe_load(file)['categories']
    
    def _build_prompt(self, summary: str, description: str, comments: str) -> str:
        """Build classification prompt"""
        categories_text = ""
        for name, info in self.categories.items():
            categories_text += f"- {name}: {info['description']}\n"
            if 'examples' in info:
                categories_text += f"  Examples: {', '.join(info['examples'][:2])}\n"
        
        prompt = f"""
You are an expert at classifying JIRA tickets. Analyze the following ticket and classify it into exactly ONE of these categories:

{categories_text}

Ticket Information:
Summary: {summary}
Description: {description}
Comments: {comments}

Instructions:
1. Choose the SINGLE most appropriate category
2. Consider the intent and primary purpose of the ticket
3. Respond ONLY with the category name in lowercase
4. If uncertain, choose the most likely category

Category:"""
        return prompt
    
    @backoff.on_exception(backoff.expo, Exception, max_tries=3)
    def classify(self, summary: str, description: str, comments: str) -> Tuple[str, float]:
        """Classify a single ticket"""
        prompt = self._build_prompt(summary, description, comments)
        
        try:
            if self.model.startswith("gpt"):
                response = openai.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.1,
                    max_tokens=10
                )
                category = response.choices[0].message.content.strip().lower()
                confidence = 0.9  # GPT doesn't provide confidence scores
                
            elif self.model.startswith("claude"):
                response = self.anthropic.messages.create(
                    model=self.model,
                    max_tokens=10,
                    temperature=0.1,
                    messages=[{"role": "user", "content": prompt}]
                )
                category = response.content[0].text.strip().lower()
                confidence = 0.9
                
            else:
                raise ValueError(f"Unsupported model: {self.model}")
            
            # Validate category
            if category not in self.categories:
                return "uncategorized", 0.0
                
            return category, confidence
            
        except Exception as e:
            print(f"Classification error: {e}")
            return "error", 0.0
    
    def batch_classify(self, tickets: List[Dict]) -> List[Dict]:
        """Classify multiple tickets"""
        from tqdm import tqdm
        
        results = []
        for ticket in tqdm(tickets, desc="Classifying tickets"):
            category, confidence = self.classify(
                ticket['summary'],
                ticket['description'],
                ticket['comments']
            )
            
            ticket['predicted_category'] = category
            ticket['confidence'] = confidence
            results.append(ticket)
        
        return results