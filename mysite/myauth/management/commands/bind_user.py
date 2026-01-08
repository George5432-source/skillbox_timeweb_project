from django.core.management import BaseCommand
from django.contrib.auth.models import User, Permission, Group



class Command(BaseCommand):
    def handle(self, *args, **options):
        # Get or create groups for clarity (optional)
        group_creation, _ = Group.objects.get_or_create(name='product_creation')


        # Fetch existing Django permissions automatically created for Product model
        permission_for_creation = Permission.objects.get(codename='add_product')


        # Assign permissions to the respective groups
        group_creation.permissions.add(permission_for_creation)


        group_creation.save()


        # Loop through all users and add them to these groups
        for user in User.objects.all():
            user.groups.add(group_creation)

            user.save()

        self.stdout.write(
            self.style.SUCCESS("✅ All users granted add_product permission.")
        )
        