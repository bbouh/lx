from django.apps import apps

def get_model_names():
    """Get model names for permissions"""
    return ['Course', 'Chapter', 'Lesson', 'Exercise', 'Quiz']


def create_workflow_groups():
    """Create Author and Reviewer groups with permissions"""
    from django.contrib.auth.models import Group, Permission
    from django.contrib.contenttypes.models import ContentType
    
    author_group, _ = Group.objects.get_or_create(name='Author')
    reviewer_group, _ = Group.objects.get_or_create(name='Reviewer')
    
    model_names = get_model_names()
    
    for model_name in model_names:
        try:
            model = apps.get_model('curriculum', model_name) if model_name in ['Course', 'Chapter', 'Lesson'] else apps.get_model('assessment', model_name)
            ct = ContentType.objects.get_for_model(model)
            
            for perm_type in ['add', 'change']:
                perm_codename = f'{perm_type}_{model_name.lower()}'
                try:
                    perm = Permission.objects.get(codename=perm_codename, content_type=ct)
                    author_group.permissions.add(perm)
                except Permission.DoesNotExist:
                    pass
            
            for perm_type in ['add', 'change', 'delete', 'view']:
                perm_codename = f'{perm_type}_{model_name.lower()}'
                try:
                    perm = Permission.objects.get(codename=perm_codename, content_type=ct)
                    reviewer_group.permissions.add(perm)
                except Permission.DoesNotExist:
                    pass
        except LookupError:
            continue
    
    return author_group, reviewer_group


def assign_user_to_group(user, group_name):
    """Assign user to a workflow group"""
    from django.contrib.auth.models import Group
    try:
        group = Group.objects.get(name=group_name)
        user.groups.add(group)
        user.save()
    except Group.DoesNotExist:
        create_workflow_groups()
        group = Group.objects.get(name=group_name)
        user.groups.add(group)
        user.save()


def remove_user_from_group(user, group_name):
    """Remove user from a workflow group"""
    from django.contrib.auth.models import Group
    try:
        group = Group.objects.get(name=group_name)
        user.groups.remove(group)
        user.save()
    except Group.DoesNotExist:
        pass


def is_author(user):
    """Check if user is an Author"""
    return user.groups.filter(name='Author').exists()


def is_reviewer(user):
    """Check if user is a Reviewer"""
    return user.groups.filter(name='Reviewer').exists()


def is_admin(user):
    """Check if user is admin/staff"""
    return user.is_staff or user.is_superuser


def can_edit_content(user, content):
    """Check if user can edit content"""
    if is_admin(user):
        return True
    if is_author(user) and content.status == 'draft':
        return True
    return False


def can_publish_content(user, content):
    """Check if user can publish content"""
    if is_admin(user):
        return True
    if is_reviewer(user) and content.status == 'in_review':
        return True
    return False
