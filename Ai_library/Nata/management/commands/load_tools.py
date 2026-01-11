from django.core.management.base import BaseCommand
from Nata.models import Tool
from Nata.tools_data import ai_tools

class Command(BaseCommand):
    help = 'Load AI tools from static data to database'

    def handle(self, *args, **kwargs):
        self.stdout.write('Loading tools...')
        
        count = 0
        for tool_data in ai_tools:
            Tool.objects.get_or_create(
                name=tool_data['name'],
                defaults={
                    'description': tool_data['description'],
                    'url': tool_data['url'],
                    'category': tool_data['category']
                }
            )
            count += 1
            
        self.stdout.write(self.style.SUCCESS(f'Successfully loaded {count} tools.'))
