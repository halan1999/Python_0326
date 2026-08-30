# Create proptotype 

class Car:
    # Constructor
    def __init__(self, nhien_lieu, hang_xe):
        self.so_banh = 4
        self.nhien_lieu = nhien_lieu
        self.hang_xe = hang_xe
    
    
    def chay(self, toc_do):
        print(f"Xe {self.hang_xe} dang chay voi toc do {toc_do} km/h")

    def chieu_den(self, do_xa_cua_chieu_den):
        print(f"Xe {self.hang_xe} da bat den chieu sang voi do xa {do_xa_cua_chieu_den}")
    
# Object
xe_vinfast = Car("dien","Vinfast")

print(xe_vinfast.so_banh)
print(xe_vinfast.nhien_lieu)
print(xe_vinfast.hang_xe)

xe_vinfast.chay(80)
xe_vinfast.chieu_den(50)