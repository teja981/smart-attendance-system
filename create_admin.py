import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Project101.settings")
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()
username = os.environ.get("ADMIN_USERNAME")
password = os.environ.get("ADMIN_PASSWORD")
email = os.environ.get("ADMIN_EMAIL", "")

print("ADMIN_USERNAME set:", bool(username), "| ADMIN_PASSWORD set:", bool(password))

if username and password:
    user, created = User.objects.get_or_create(username=username, defaults={"email": email})
    user.is_staff = True
    user.is_superuser = True
    user.is_active = True
    user.set_password(password)
    user.save()
    print("Admin user", "created" if created else "updated", username)

print("Users in database:", list(User.objects.values_list("username", "is_staff", "is_superuser")))
