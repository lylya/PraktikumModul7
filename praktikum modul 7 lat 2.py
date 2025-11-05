# -*- coding: utf-8 -*-
"""
Created on Wed Nov  5 11:05:07 2025

@author: LENOVO
"""

def ordinal_number_app():
    """
    """
    
    def get_ordinal_suffix(number):
        """
        """
        if 11 <= number % 100 <= 13:
            return 'th'
        
        last_digit = number % 10
        if last_digit == 1:
            return 'st'
        elif last_digit == 2:
            return 'nd'
        elif last_digit == 3:
            return 'rd'
        else:
            return 'th'
    
    print("Ordinal Number")
    print("ketik 0 untuk menghentikan program")
    
    while True:
        try:
            input_str = input("masukkan angka: ")
            
            number = int(input_str)
            
            if number == 0:
                print(f"({number}, '{get_ordinal_suffix(number)}')")
                print("terima kasih telah menggunakan program saya")
                break
            
            if number < 0:
                print("Angka harus bilangan bulat non-negatif. Coba lagi.")
                continue

            suffix = get_ordinal_suffix(number)
            
            print(f"({number}, '{suffix}')")
            
        except ValueError:
            print("Input tidak valid. Harap masukkan bilangan bulat.")

ordinal_number_app()