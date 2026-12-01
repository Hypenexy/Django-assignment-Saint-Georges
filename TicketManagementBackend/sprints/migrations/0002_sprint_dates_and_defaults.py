from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("sprints", "0001_initial"),
    ]

    operations = [
        migrations.RemoveConstraint(
            model_name="sprint",
            name="start_date_is_lt_end_date",
        ),
        migrations.AlterField(
            model_name="sprint",
            name="description",
            field=models.TextField(blank=True),
        ),
        migrations.AlterField(
            model_name="sprint",
            name="status",
            field=models.CharField(
                choices=[
                    ("active", "Active"),
                    ("closed", "Closed"),
                    ("upcoming", "Upcoming"),
                ],
                default="active",
                max_length=20,
            ),
        ),
        migrations.AddConstraint(
            model_name="sprint",
            constraint=models.CheckConstraint(
                condition=models.Q(("start_date__lte", models.F("end_date"))),
                name="start_date_is_lt_end_date",
                violation_error_message="End date must be on or after start date",
            ),
        ),
    ]
