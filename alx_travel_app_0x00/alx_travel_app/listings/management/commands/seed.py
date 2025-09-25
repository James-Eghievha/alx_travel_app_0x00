from django.core.management.base import BaseCommand
from listings.models import Listing, Booking
from datetime import date
import random

class Command(BaseCommand):
    help = 'Seed the database with sample listings and bookings'

    def handle(self, *args, **kwargs):
        Listing.objects.all().delete()
        Booking.objects.all().delete()

        for i in range(5):
            listing = Listing.objects.create(
                title=f"Listing {i+1}",
                description="A cozy place to stay.",
                location="Lagos",
                price_per_night=random.randint(50, 300),
                available=True
            )

            Booking.objects.create(
                listing=listing,
                customer_name=f"Customer {i+1}",
                check_in=date(2025, 10, 1),
                check_out=date(2025, 10, 5)
            )

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))