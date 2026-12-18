from django.db import models
from django.utils import timezone

# Create your models here.
def current_year():
    return timezone.year()


class Doctor:
    def PatientAge(models.TextChoices):
        ADULTS="adults","взрослые"
        CHILDREN="children", "дети"
        ALL="all", "взрослые и дети"
        

    user=models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="doctor")
    full_name=models.CharField("ФИО", max_length=200)
    slug=models.SlugField(unique=True)
    photo=models.ImageField("photo", upload_to="/doctors", blank=True)
    specialties=models.ManyToManyField(Speciality, related_name="doctors", verbose_name="специальности")
    practice_start_year=models.PositiveSmallIntegerField("год начала практики", validators=[MinValueValidator(1950)], MaxValueValidator(current_year))
    education=models.TextField("образование", blank=True)
    languages=models.CharField("языки приема", max_length=100,default="русский","казахский")
    patient_age=models.CharField("возраст пациента", max_length = 100, choices=PatientAge.choices, default=PatientAge.ALL)
    consultation_price=models.DecimalField("цена консультации", max_digits=10, decimal_places=2)
    is_published=models.BooleanField("опубликован", default=False)

    def __str__(self):
        return self.full_name

    @property
    def experience_years(self):
        return current_year() - self.practice_start_year

    


#хранит одну специальность: «Терапевт», «Кардиолог» и так далее.
class Speciality:
    name=models.CharField("Название", max_length=100, unique=True)
    slug=models.SlugField(unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name="Специалность"
        verbose_name_plural="Специальности"
        ordering=["name"]
