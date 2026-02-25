from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class UserDetails(models.Model):
    user = models.AutoField(primary_key=True)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField()
    name = models.CharField(max_length=200)
    password = models.CharField(max_length=255)
    
    class Meta:
        db_table = "user_details"
        indexes = [models.Index(fields=["email"]), models.Index(fields=['mobile_number']) ]
    
    
    def set_password(self, raw_password: str):
        self.password = make_password(raw_password)

    def verify_password(self, raw_password: str) -> bool:
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.email