# import number_plate

# assert number_plate.valid_number_plate("AB12 CDE")
# assert not number_plate.valid_number_plate("A12B CD3")

import number_plate as mv

assert mv.is_valid_number_plate("AB12 CDE")
assert not mv.is_valid_number_plate("A12B CD3")