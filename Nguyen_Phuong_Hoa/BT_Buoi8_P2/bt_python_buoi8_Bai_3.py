# Bài 3: Tính đa hình (Polymorphism) - Giao hàng
class MotobikeDelivery:
    def calculate_fee(self, distance_km):
        return distance_km*5000
class GrabDelivery:
    def calculate_fee(self, distance_km):
        return distance_km*7000
class TruckDelivery:
    def calculate_fee(self, distance_km):
        return distance_km*20000
def get_shipping_cost(delivery_method, distance):
    fee = delivery_method.calculate_fee(distance)
    print (f"Phi giao hang la: {fee}")
    
motobike = MotobikeDelivery()
grab = GrabDelivery()
truck = TruckDelivery()


Ship_cost_moto = get_shipping_cost(motobike, 50)
Ship_cost_grab = get_shipping_cost(grab, 20)
Ship_cost_truck = get_shipping_cost(truck, 10)