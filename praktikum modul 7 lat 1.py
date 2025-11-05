# -*- coding: utf-8 -*-
"""
Created on Wed Nov  5 10:55:19 2025

@author: LENOVO
"""

def bil_prima():

    def is_prime(n):
        """
        """
        if n < 2:
            return False
            
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
                
        return True

    try:
        angka = int(input("Masukkan angka: "))
        
        if is_prime(angka):
            print(f"{angka} adalah bilangan Prima")
        else:
            print(f"{angka} bukanlah bilangan Prima")
            
    except ValueError:
        print("Input tidak valid. Harap masukkan angka.")

bil_prima()
