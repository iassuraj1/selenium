
import barcode
from barcode.writer import ImageWriter

# Product information
product_id = "LAP001"

# Generate Code 128 barcode
barcode_type = barcode.get_barcode_class("code128")

my_barcode = barcode_type(
    product_id,
    writer=ImageWriter()
)

# Save barcode as PNG
filename = my_barcode.save("laptop_barcode")

print("Barcode generated successfully!")
print("File:", filename)
