"""Fuel Cost Trip Calculator - estimate fuel use and trip cost."""
from dataclasses import dataclass

@dataclass
class Vehicle:
    name: str
    efficiency_km_per_litre: float
    def litres_for(self, km): return km / self.efficiency_km_per_litre

@dataclass
class Leg:
    origin: str; destination: str; distance_km: float

def trip_cost(legs, vehicle, price_per_litre, passengers=1, round_trip=False):
    km = sum(l.distance_km for l in legs) * (2 if round_trip else 1)
    litres = vehicle.litres_for(km)
    total = litres * price_per_litre
    return {"distance_km": km, "litres": round(litres,2), "total_cost": round(total,2),
            "per_passenger": round(total/max(passengers,1),2),
            "per_km": round(total/km,2) if km else 0}

def eco_saving(legs, vehicle, price, improvement_pct=15):
    base = trip_cost(legs, vehicle, price)["total_cost"]
    better = Vehicle(vehicle.name, vehicle.efficiency_km_per_litre*(1+improvement_pct/100))
    new = trip_cost(legs, better, price)["total_cost"]
    return round(base-new,2)

if __name__ == "__main__":
    car = Vehicle("Hatchback", 18.5)
    legs = [Leg("Sagwara","Udaipur",135), Leg("Udaipur","Jaipur",395)]
    for l in legs: print(f"{l.origin} -> {l.destination}: {l.distance_km} km")
    r = trip_cost(legs, car, 104.50, passengers=4)
    print("One-way:", r)
    print("Round trip:", trip_cost(legs, car, 104.50, 4, round_trip=True))
    print(f"Eco-driving (15% better) saves Rs {eco_saving(legs, car, 104.50)} one-way")
    for fuel, price, eff in [("Petrol",104.5,18.5),("Diesel",92.0,22.0),("CNG",76.0,26.0)]:
        print(fuel, trip_cost(legs, Vehicle(fuel,eff), price, 4))
