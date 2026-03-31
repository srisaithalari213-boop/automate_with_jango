from django.core.management.base import BaseCommand 


class Command(BaseCommand):
    help = "Prints Hello World"

    def handle(self, *args, **Kwargs):
        self.stdout.write('hello world')

    
