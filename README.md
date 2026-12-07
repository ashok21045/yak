# yak
a restro management system made with django
# Django-Codeit-
here i am starting first django learning of codeit


python -m venv .venv


.venv\Scripts\activate.ps1


pip install django


django-admin startproject project1



cd .\project1\


python manage.py startapp core


python manage.py runserver

http://127.0.0.1:8000/


make models and migrate it :
python manage.py makemigrations
python manage.py migrate


create superuser:
python manage.py createsuperuser

name = admin
pass= admin
email= admin@gmail.com

http://127.0.0.1:8000/admin/



..................................................................................

DATABASE CRUD OPREATIONS

IN LECTURE 21

1, for fetching:

course.objects.all()
coures.objects.filter(id=1)

course = coures.objects.filter(id=1)
course = coures.objects.filter(id__lt=4)
course[1].name


====================================================================
DJANGO ORM - DATABASE CRUD OPERATIONS (LECTURE 21)
Model: Course (fields: id, name, description, price)
Import: from core.models import Course
====================================================================

--------------------------------------------------------------------
1. C - CREATE (Adding New Records)
--------------------------------------------------------------------
# Method 1: Create and save in one single step
Course.objects.create(
    name="UI/UX Design",
    description="Learn Figma and design principles",
    price=99.99
)

# Method 2: Create an object instance first, then call .save()
c = Course(name="Python Basics", description="Beginner Python", price=49.99)
c.save()


--------------------------------------------------------------------
2. R - READ / FETCHING (Retrieving Records)
--------------------------------------------------------------------
# Fetch all records (returns a QuerySet)
courses = Course.objects.all()

# Fetch a single specific record (returns 1 object; errors if 0 or >1 found)
course = Course.objects.get(id=1)
print(course.name)

# Filter records (returns a QuerySet / list of matching items)
courses = Course.objects.filter(id=1)
print(courses[0].name)

# Field Lookups (using double underscore __)
Course.objects.filter(id__lt=4)                # Less than 4 (< 4)
Course.objects.filter(id__lte=4)               # Less than or equal to 4 (<= 4)
Course.objects.filter(price__gt=50)            # Greater than 50 (> 50)
Course.objects.filter(price__gte=50)           # Greater than or equal to 50 (>= 50)
Course.objects.filter(name__icontains="ui")    # Case-insensitive search (LIKE '%ui%')

# Exclude specific records
Course.objects.exclude(price=0)                # All courses except free ones

# Ordering, Slicing & Counting
Course.objects.order_by('price')               # Ascending order (low to high)
Course.objects.order_by('-price')              # Descending order (high to low)
Course.objects.first()                         # Gets the first record
Course.objects.last()                          # Gets the last record
Course.objects.count()                         # Returns total number of records


--------------------------------------------------------------------
3. U - UPDATE (Modifying Existing Records)
--------------------------------------------------------------------
# Method 1: Update a single record using .get() and .save()
course = Course.objects.get(id=1)
course.price = 120.00
course.name = "Advanced UI/UX"
course.save()

# Method 2: Bulk update multiple records at once
Course.objects.filter(price__lt=50).update(price=50.00)


--------------------------------------------------------------------
4. D - DELETE (Removing Records)
--------------------------------------------------------------------
# Delete a single record
course = Course.objects.get(id=1)
course.delete()

# Delete multiple records matching a condition
Course.objects.filter(id__gt=10).delete()

# Delete all records in the table
Course.objects.all().delete()


--------------------------------------------------------------------
QUICK EXAM / VIVA NOTE: .get() vs .filter()
--------------------------------------------------------------------
* .get()    -> Returns a SINGLE object (access via: course.name).
               Raises DoesNotExist if 0 items match, or
               MultipleObjectsReturned if >1 items match.

* .filter() -> Always returns a QUERYSET (access via: courses[0].name).
               Safely returns an empty <QuerySet []> if nothing matches.
====================================================================